"""Run with Playwright and local Chrome in an isolated guest profile."""
from pathlib import Path
from playwright.sync_api import sync_playwright

url = (Path(__file__).resolve().parents[1] / 'maps/center.html').as_uri()
with sync_playwright() as pw:
    browser = pw.chromium.launch(channel='chrome', args=['--allow-file-access-from-files'])
    page = browser.new_page(viewport={'width': 1152, 'height': 720})
    errors = []
    page.on('pageerror', lambda error: errors.append(str(error)))

    def enter():
        page.goto(url)
        page.click('#enterGuest')
        page.click('#marketOpen')
        page.keyboard.down('w')
        page.wait_for_function('hero.position.z < 1.4')
        page.keyboard.up('w')
        assert page.evaluate('hero.position.z >= 1')
        assert 'Крик' in page.inner_text('#offer strong')

    enter()
    assert page.is_disabled('#offer button')
    page.keyboard.press('Escape')
    page.evaluate('career.data.silver=70')
    page.click('#marketOpen')
    page.keyboard.down('ArrowUp')
    page.wait_for_function('hero.position.z < 1.8')
    page.keyboard.up('ArrowUp')
    page.keyboard.press('e')
    assert page.evaluate('career.data.upgrades.voice===1 && career.data.silver===66')
    enter()
    assert page.evaluate('career.data.upgrades.voice===1 && career.data.silver===66')
    for _ in range(6):
        page.keyboard.press('e')
    assert page.evaluate('career.data.upgrades.voice===5 && career.data.silver===10')
    assert page.is_disabled('#offer button')
    page.click('#leaveMarket')
    page.click('#start')
    assert page.evaluate('Math.abs(battle.cooldown("voice")-1.1*.85)<1e-6')
    assert not errors, errors
    browser.close()
    print('Market OK')
