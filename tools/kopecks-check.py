"""Check mob rewards and account balance in Chrome."""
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
      career.load({},save)
      check(career.balance()==='0,00 ₴','legacy profile')
      career.load({kopecks:99},save)
      menu(false)
      const random=Math.random
      const hud=()=>document.querySelector('.runClock span').textContent
      Math.random=()=>0
      battle.kill({})
      check(hud().includes('1,00 ₴ (+1 коп.)'),'carry')
      Math.random=()=>.99999
      battle.kill({boss:true})
      Math.random=random
      check(saved.kopecks===105&&hud().includes('+5 коп.'),'boss payout')
      battle.elapsed+=2
      battle.update(.01)
      check(!hud().includes('коп.'),'expired notice')
      battle.kill({})
      battle.hp=0
      battle.update(.01)
      check(saved.kopecks>=106&&saved.kopecks<=110,'death payout')
      menu(true)
      career.load(saved,save)
      cycleHero(1)
      check(document.querySelector('#heroStats').textContent.includes(career.balance()),'shared wallet')
    }""")
    browser.close()
    print('Kopecks passed')
