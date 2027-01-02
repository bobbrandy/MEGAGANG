"""Exercise a real WebKit frame with an iPhone viewport and touch events."""
import os
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    browser = pw.webkit.launch()
    page = browser.new_page(**pw.devices['iPhone 13'])
    page.set_default_timeout(90000)
    errors = []
    page.on('pageerror', lambda error: errors.append(str(error)))
    page.on('console', lambda msg: errors.append(msg.text) if 'Shader Error' in msg.text else None)
    page.goto(os.environ.get('GAME_URL', 'http://127.0.0.1:18792/'))
    page.wait_for_selector('#waitWeb', state='detached')
    for selector in ['#enterGuest', '#pickHero', '#start',
                     '#weaponPicker [data-weapon]:first-child', '#touchJump']:
        page.tap(selector)
    # WebKit's wait_for_function uses eval, blocked by the live site's CSP.
    def wait_until(expression):
        for _ in range(100):
            if page.evaluate(expression):
                return
            page.wait_for_timeout(50)
        raise AssertionError((expression, errors))

    wait_until('!selecting && battle.air > 0')
    assert page.evaluate('touchMode && webLight.checked && !renderer.shadowMap.enabled')
    for width, height in [(390, 844), (844, 390)]:
        page.set_viewport_size(dict(width=width, height=height))
        wait_until('Math.abs(camera.aspect-innerWidth/innerHeight)<.001')
        # Read before the compositor clears the default framebuffer.
        assert page.evaluate("""() => {
          renderView()
          const gl=renderer.getContext(), w=gl.drawingBufferWidth,h=gl.drawingBufferHeight
          const pixels=new Uint8Array(w*h*4)
          gl.readPixels(0,0,w,h,gl.RGBA,gl.UNSIGNED_BYTE,pixels)
          const colors=new Set()
          for(let i=0;i<pixels.length;i+=256)colors.add(pixels[i])
          return !gl.isContextLost() && gl.getError()===gl.NO_ERROR && colors.size>10
        }"""), errors
    assert not errors, errors
    browser.close()
    print('WebKit guest run, jump and nonblank frames in both orientations passed.')
