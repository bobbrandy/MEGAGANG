"""Use an isolated local accounts server. Never register on a public site."""
import os
from secrets import token_hex
from playwright.sync_api import sync_playwright

url = 'http://127.0.0.1:' + os.environ.get('PORT','18792')
name, password = 'Test'+token_hex(5), token_hex(14)
with sync_playwright() as pw:
    browser = pw.webkit.launch()
    page = browser.new_page(**pw.devices['iPhone 13'])
    page.set_default_timeout(90000)
    errors, loads, polls = [], [], []
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.on('framenavigated', lambda f: loads.append(f.url) if f == page.main_frame else None)
    response = page.request.post(url+'/api/register', headers={'Origin':url},
                                 data=dict(name=name,password=password,home='center'))
    assert response.ok, response.status
    page.goto(url)
    page.wait_for_selector('#waitWeb', state='detached')
    page.tap('#enterAccount')
    def login():
        page.fill('#account input[name=nick]',name)
        page.fill('#account input[type=password]',password)
        page.tap('#account button[value=login]')
        page.wait_for_selector('#account',state='hidden')
    login()
    page.tap('.heroes button:last-child')
    hero = page.input_value('#character')
    def poll(route):
        polls.append(1)
        if len(polls)==1:
            route.fulfill(status=401,json={})
        else:
            route.continue_()
    page.route('**/api/support',poll)
    page.tap('#pickHero')
    page.wait_for_selector('#start')
    page.wait_for_timeout(11000)
    assert len(polls)>=2 and len(loads)==1 and page.is_visible('#start'), (polls,loads,errors)
    page.unroute('**/api/support')
    page.route('**/api/support',lambda route: route.fulfill(status=401,json={}))
    page.wait_for_selector('#account form',timeout=20000)
    page.unroute('**/api/support')
    login()
    assert page.input_value('#character')==hero
    page.tap('#start')
    with page.expect_response(lambda r:r.url.endswith('/api/world') and 'runner' in (r.request.post_data or '')) as joined:
        page.tap('#weaponPicker [data-weapon]:first-child')
    assert joined.value.ok and len(loads)==1 and not errors, (loads,errors)
    browser.close()
    print('WebKit account, temporary 401, re-login, same hero and online run passed.')
