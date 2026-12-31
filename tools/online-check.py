"""Run against an isolated, empty tools/accounts.cjs after building the web game."""
import os
from playwright.sync_api import sync_playwright

url='http://127.0.0.1:'+os.getenv('PORT','18792')+'/'
errors=[]

def visit():
    page=browser.new_page(viewport={'width':960,'height':600})
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('console',lambda msg: print(msg.text[:240]) if msg.type in ('warning','error') else None)
    page.add_init_script("""const raf=window.requestAnimationFrame.bind(window)
      window.requestAnimationFrame=fn=>fn.name==='loop'&&window.frozen?0:raf(fn)""")
    page.goto(url)
    page.wait_for_selector('#waitWeb',state='detached',timeout=90000)
    page.click('#enterGuest')
    page.evaluate("""()=>{
      window.frozen=true
      scene.requestPointerLock=()=>{}
      document.querySelector('#start').click()
    }""")
    return page

with sync_playwright() as pw:
    browser=pw.chromium.launch(channel='chrome',args=['--disable-background-timer-throttling','--disable-renderer-backgrounding'])
    a=visit()
    a.wait_for_function('onlineCity.peers.length===0 && document.querySelector("#online").textContent==="Онлайн · 1"')
    b=visit()
    for page in [a,b]:
        page.wait_for_function('onlineCity.targets.some(t=>t.slot===-1)')
        assert page.inner_text('#online')=='Онлайн · 2'
        assert page.evaluate('onlineCity.targets.some(t=>t.slot>=0)')
    print('Connected')
    b.evaluate('''()=>{
      const m=mobs.find(m=>m.body.visible)
      window.testMob=m
      m.hp=40
      m.body.position.set(794,hero.position.y+.9,104)
    }''')
    a.wait_for_function('onlineCity.targets.some(t=>t.hp===40)')
    a.evaluate("onlineCity.hit(onlineCity.targets.find(t=>t.hp===40),6,'voice')")
    b.wait_for_function('()=>{onlineCity.step(.05);return window.testMob.hp===34}')
    a.wait_for_function('onlineCity.targets.some(t=>t.hp===34)')
    print('Shared enemy damage passed')
    a.evaluate("""()=>{
      for(const m of mobs){m.body.visible=false;m.delay=999}
      hero.position.set(794,footHeight(794,106),106)
      yaw=0;keys.KeyW=true
      simulateRun(100,.05,false,true);keys={}
    }""")
    b.wait_for_function('onlineCity.peers[0].z<105.9 && onlineCity.targets.length===1')
    b.evaluate("""()=>{
      for(const m of mobs){m.body.visible=false;m.delay=999}
      hero.position.set(794,footHeight(794,103),103)
      battle.immune=0
    }""")
    a.wait_for_function('onlineCity.targets.length===1 && onlineCity.peers[0].z===103')
    a.evaluate("""()=>{
      for(let i=0;i<38;i++){
       onlineCity.step(.05)
       simulateRun(200+i*50,.05,false,true)
      }
      loop(performance.now())
    }""")
    assert a.evaluate('battle.damageByWeapon.desk>0')
    b.wait_for_function('()=>{onlineCity.step(.05);return battle.hp<battle.maxHp}')
    print('Movement and PvP passed')
    a.evaluate('toggleMap(true)')
    assert a.is_visible('#route a')
    a.evaluate('toggleMap(false)')
    b.evaluate('battle.hp=1;battle.immune=0;battle.revives=0')
    a.wait_for_timeout(350)
    a.evaluate("onlineCity.hit(onlineCity.targets.find(t=>t.slot===-1),5,'desk')")
    b.wait_for_function('()=>{onlineCity.step(.05);return battle.hp===0&&battle.paused}')
    a.wait_for_function('()=>{onlineCity.step(.05);return battle.notice?.includes("Здолано гравця")}')
    assert a.evaluate('onlineCity.peers.length===0')
    b.evaluate('menu(false,false)')
    a.wait_for_function('onlineCity.peers.length===1 && onlineCity.peers[0].safe')
    print('Defeat and new run passed')
    a.evaluate('menu(true)')
    b.wait_for_function('onlineCity.peers.length===0 && document.querySelector("#online").textContent==="Онлайн · 1"')
    a.evaluate('menu(false,true)')
    a.wait_for_timeout(500)
    assert b.evaluate('onlineCity.peers.length===0')
    browser.close()
    assert not errors,errors
    print('Map, leave and tutorial passed')
