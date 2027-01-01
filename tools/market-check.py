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
        page.click('#pickHero')
        page.click('#marketOpen')
        page.keyboard.down('w')
        page.wait_for_function('hero.position.z < 1.4')
        page.keyboard.up('w')
        assert page.evaluate('hero.position.z >= .83')
        page.click('#inspect')
        page.keyboard.press('ArrowLeft')
        assert 'Фотоапарат' in page.inner_text('#offer strong')
        page.click('#wheel [data-id="voice"]')
        assert 'Крик' in page.inner_text('#offer strong')

    enter()
    assert page.is_disabled('#buyUpgrade')
    page.keyboard.press('Escape')
    page.keyboard.press('Escape')
    # Pass all four shelves via the right aisle and check the personal item.
    page.click('#marketOpen')
    for key, condition in [('d', 'x>5.5'), ('w', 'z< -4.1'), ('a', 'x<3.8')]:
        page.keyboard.down(key)
        page.wait_for_function('hero.position.' + condition)
        page.keyboard.up(key)
    page.click('#inspect')
    assert 'Робоче місце' in page.inner_text('#offer strong')
    page.click('#leaveMarket')
    page.click('#leaveMarket')
    page.select_option('#character', label='ЙОДА')
    page.click('#marketOpen')
    for key, condition in [('d', 'x>5.5'), ('w', 'z< -15.4'), ('a', 'x<3.8')]:
        page.keyboard.down(key)
        page.wait_for_function('hero.position.' + condition)
        page.keyboard.up(key)
    page.click('#inspect')
    assert 'Крипта' in page.inner_text('#offer strong')
    assert page.locator('#wheel button').count() == 4
    page.click('#leaveMarket')
    page.click('#leaveMarket')
    page.select_option('#character', index=0)
    page.evaluate('career.data.silver=70')
    page.click('#marketOpen')
    page.keyboard.down('ArrowUp')
    page.wait_for_function('hero.position.z < 1.8')
    page.keyboard.up('ArrowUp')
    page.keyboard.press('e')
    page.keyboard.press('e')
    assert page.evaluate('career.data.upgrades.voice===1 && career.data.silver===66')
    enter()
    assert page.evaluate('career.data.upgrades.voice===1 && career.data.silver===66')
    for _ in range(6):
        page.keyboard.press('e')
    assert page.evaluate('career.data.upgrades.voice===5 && career.data.silver===10')
    assert page.is_disabled('#buyUpgrade')
    page.click('#leaveMarket')
    page.click('#leaveMarket')
    page.click('#start')
    assert page.evaluate('Math.abs(battle.cooldown("voice")-1.1*.85)<1e-6')
    assert not errors, errors
    browser.close()
    print('Market OK')
