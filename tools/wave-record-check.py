"""Check wave boundaries and per-hero records in Chrome."""
from pathlib import Path
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    browser = pw.chromium.launch(channel='chrome', args=['--enable-unsafe-swiftshader'])
    page = browser.new_page()
    page.add_init_script("const raf=requestAnimationFrame.bind(window);window.requestAnimationFrame=f=>f.name==='loop'?0:raf(f)")
    page.goto(Path('maps/center.html').resolve().as_uri())
    page.click('#enterGuest')
    page.evaluate("""()=>{
      scene.requestPointerLock=()=>{}
      const check=(ok,message)=>{if(!ok)throw Error(message)}
      let saved
      const save=data=>{saved=structuredClone(data)}
      career.load({heroes:{nikita:{best:6,kills:446}}},save)
      picker.selectedIndex=heroIds.indexOf('nikita')
      selectHero()
      const shown=n=>document.querySelector('#heroStats').textContent.endsWith('Рекорд хвиль '+n)
      check(shown(0),'legacy level counted as wave')
      menu(false)
      battle.elapsed=29.95
      battle.update(.04)
      check(!saved,'partial first wave')
      battle.update(.01)
      check(saved.heroes.nikita.bestWave===1,'first full wave')
      battle.elapsed=149.99
      battle.update(.01)
      check(saved.heroes.nikita.bestWave===5,'start of sixth wave')
      battle.hp=0
      battle.update(.01)
      menu(true)
      career.load(saved,save)
      check(shown(5),'reload')
      cycleHero(1)
      check(shown(0),'other hero')
      cycleHero(-1)
      menu(false)
      battle.elapsed=29.99
      battle.update(.01)
      menu(true)
      check(shown(5),'shorter run')
    }""")
    browser.close()
    print('Wave records passed')
