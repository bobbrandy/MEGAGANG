"""Run against an isolated, empty tools/accounts.cjs after building the web game."""
import os
from secrets import token_hex
from playwright.sync_api import sync_playwright

url='http://127.0.0.1:'+os.getenv('PORT','18792')+'/'
errors=[]

def visit(name=None):
    page=browser.new_page(viewport={'width':960,'height':600})
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('console',lambda msg: print(msg.text[:240]) if msg.type in ('warning','error') else None)
    page.add_init_script("""const raf=window.requestAnimationFrame.bind(window)
      window.requestAnimationFrame=fn=>fn.name==='loop'&&window.frozen?0:raf(fn)""")
    page.goto(url,wait_until='commit',timeout=120000)
    page.wait_for_selector('#waitWeb',state='detached',timeout=90000)
    page.click('#enterAccount')
    page.nick='Тест'+token_hex(5)
    page.fill('[name=nick]',page.nick)
    page.fill('[name=password]',token_hex(12))
    page.click('#account button[value=register]')
    page.select_option('#account form select','center' if name else 'levan')
    page.click('#account button[value=register]')
    page.wait_for_selector('#pickHero')
    if name: page.evaluate("name=>{picker.value=name;selectHero()}",name)
    page.evaluate("""async()=>{
      window.frozen=true
      await new Promise(resolve=>requestAnimationFrame(resolve))
      scene.requestPointerLock=()=>{}
      document.querySelector('#start').click();document.querySelector('#weaponPicker [data-weapon]').click()
    }""")
    return page

with sync_playwright() as pw:
    browser=pw.chromium.launch(channel='chrome',args=['--disable-background-timer-throttling','--disable-renderer-backgrounding'])
    a=visit('Мамка')
    a.wait_for_function('onlineCity.peers.length===0 && document.querySelector("#online").textContent==="Онлайн · 1"')
    b=visit()
    a.wait_for_function("onlineCity.peers[0]?.hero===5 && onlineCity.targets.some(t=>t.slot===-1 && t.rig.skin.material.customProgramCacheKey().startsWith('bydloPanels'))")
    for page,other in [(a,b),(b,a)]:
        page.wait_for_function("nick=>onlineCity.targets.some(t=>t.slot===-1 && t.rig.stamp?.startsWith(nick+' · '))",arg=other.nick)
        assert page.text_content('#online')=='Онлайн · 2'
    def separate(distance,expected):
        b.evaluate("d=>hero.position.set(794,footHeight(794,106-d),106-d)",distance)
        a.wait_for_function("onlineCity.peers[0].z==="+str(106-distance))
        for page in [a,b]:
            count=page.evaluate("""()=>{
              combat(.05)
              return streetCrew.filter(m=>m.body.visible).length
            }""")
            assert count==expected,(distance,count)
    a.evaluate('hero.position.set(794,footHeight(794,106),106)')
    b.wait_for_function('onlineCity.peers[0].z===106')
    separate(6,0)
    separate(12,1)
    separate(18,2)
    separate(24,3)
    separate(30,4)
    b.evaluate("battle.elapsed=29.99;combat(.02);combat(.02)")
    a.wait_for_function("onlineCity.targets.filter(t=>t.slot>=0&&t.rig.kind==='vape').length===4")
    assert a.evaluate("streetCrew.filter(m=>m.body.visible).every(m=>m.kind==='alt')")
    separate(3,4)  # Existing enemies stay alive.
    for page in [a,b]:
        page.wait_for_function('onlineCity.targets.some(t=>t.slot>=0)')
    assert a.evaluate("""()=>{
      const previous=battle.nextBoss
      battle.nextBoss=0
      for(const m of streetCrew){m.body.visible=false;m.delay=0}
      for(let i=0;i<80;i++)combat(.05)
      battle.nextBoss=previous
      return !mobs.some(m=>m.body.visible)
    }""")
    b.evaluate("hero.position.z=88")
    a.wait_for_function('onlineCity.peers[0].z===88')
    assert a.evaluate("""()=>{
      for(const m of streetCrew)m.delay=3
      for(let i=0;i<100;i++)combat(.05)
      if(streetCrew.some(m=>m.body.visible))return false
      for(let i=0;i<22;i++)combat(.05)
      return streetCrew.filter(m=>m.body.visible).length===2
    }""")
    b.evaluate("hero.position.z=103")
    a.wait_for_function('onlineCity.peers[0].z===103')
    print('Proximity limits, survivors, slower respawns and zero spawns passed')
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
    b.wait_for_function("onlineCity.peers[0].attack?.id==='desk'")
    assert b.evaluate("""()=>{
      const rig=onlineCity.targets.find(t=>t.slot===-1).rig
      return rig.body.children.some(o=>o.visible&&o.children.some(c=>c.material?.uniforms?.pulse))
    }""")
    print('Movement, desk aura and PvP passed')
    b.evaluate("""()=>{
      casting.reset();battle.items[0].id='paint';battle.items[0].time=0
      for(let i=0;i<6;i++)simulateRun(500+i*50,.05,false,true)
    }""")
    a.wait_for_function("onlineCity.peers[0].attack?.id==='paint'&&onlineCity.peers[0].launches.length>0")
    assert a.evaluate("""()=>{
      if(onlineCity.peers[0].attack.torso?.length!==8)return false
      const remote=onlineCity.targets.find(t=>t.slot===-1)
      onlineCity.step(.25)
      const ball=world.children.find(o=>o!==shot&&o.geometry===shot.geometry)
      if(!ball?.visible||!remote.rig.hands[0].children.some(o=>o.children.some(c=>c.visible&&c.children.some(m=>m.name.startsWith('paint/')))))return false
      const start=ball.position.clone()
      onlineCity.step(.03)
      if(start.distanceTo(ball.position)<.01)return false
      if(!world.getObjectByName('trail/paint')?.visible)return false
      onlineCity.step(.25)
      onlineCity.step(.25)
      return !ball.parent&&!world.getObjectByName('trail/paint')
    }""")
    a.wait_for_timeout(240)
    assert a.evaluate("!world.children.some(o=>o!==shot&&o.geometry===shot.geometry)")
    print('Remote brush, projectile flight and deduplication passed')
    b.evaluate("""()=>{
      const from=hero.position.clone();from.y+=1
      for(const id of ['beer','spit','voice','mud','cheburek'])
        onlineCity.launch(id,from,from.clone().add(new V(0,0,6)),0)
    }""")
    a.wait_for_function("world.children.filter(o=>o.name.startsWith('remote/')).length===5")
    assert a.evaluate("""()=>{
      onlineCity.step(.05)
      return ['beer','spit','voice','mud','cheburek'].every(id=>world.getObjectByName('remote/'+id)?.visible)
    }""")
    # A level-up can pause the sender before the first network poll after firing.
    b.evaluate("""()=>{
      const q=hero.position.clone()
      onlineCity.launch('paint',q,q.clone().add(new V(0,0,2)),0xff5599)
      battle.xp=battle.need;battle.update(.01)
    }""")
    a.wait_for_function("onlineCity.peers[0].paused&&!!world.getObjectByName('remote/paint')")
    assert a.evaluate("!onlineCity.targets.some(t=>t.slot===-1)")
    b.evaluate("battle.key({key:'1'})")
    a.wait_for_function("onlineCity.targets.some(t=>t.slot===-1)")
    print('Flight across upgrade pause passed')
    a.evaluate('toggleMap(true)')
    assert a.is_visible('#route a')
    a.evaluate('toggleMap(false)')
    b.evaluate('battle.hp=1;battle.immune=0;battle.revives=0')
    a.wait_for_timeout(350)
    a.evaluate("onlineCity.hit(onlineCity.targets.find(t=>t.slot===-1),5,'desk')")
    b.wait_for_function('()=>{onlineCity.step(.05);return battle.hp===0&&battle.paused}')
    a.wait_for_function('()=>{onlineCity.step(.05);return battle.notice?.includes("Здолано гравця")}')
    assert b.nick in a.evaluate("battle.notice")
    assert a.evaluate('onlineCity.peers.length===0')
    b.evaluate('menu(false,false)')
    a.wait_for_function('onlineCity.peers.length===1 && onlineCity.peers[0].safe')
    print('Defeat and new run passed')
    a.evaluate('menu(true)')
    b.wait_for_function('onlineCity.peers.length===0 && document.querySelector("#online").textContent==="Онлайн · 1"')
    a.evaluate('menu(false,true)')
    a.wait_for_timeout(500)
    assert b.evaluate('onlineCity.peers.length===0')
    a.evaluate("""()=>{
      menu(true);picker.value='Максім';selectHero();menu(false)
      combat(.05)
      const origin=guitar.instrument.localToWorld(new V(0,0,-.05))
      onlineCity.launch('guitar',origin,origin.clone().add(new V(0,0,-7)),0)
    }""")
    b.wait_for_function("onlineCity.peers[0]?.hero===6 && onlineCity.peers[0].attack?.id==='guitar'")
    b.wait_for_function("world.getObjectByName('remote/guitar')?.visible")
    b.wait_for_function("onlineCity.targets.some(t=>t.slot===-1)")
    assert b.evaluate("""()=>{
      const rig=onlineCity.targets.find(t=>t.slot===-1).rig
      return !!rig.chest.getObjectByProperty('geometry',guitar.instrument.children[0].geometry)
    }""")
    print('Musician, guitar and wave passed')
    a.evaluate('menu(true)')
    b.wait_for_function('onlineCity.peers.length===0')
    a.evaluate("""()=>{
      const h=career.data.heroes.guitarist
      h.talents=[0];h.worn[0]='cap'
      picker.selectedIndex=heroIds.indexOf('guitarist');selectHero();menu(false)
    }""")
    b.wait_for_function("onlineCity.peers[0]?.hero===7 && onlineCity.targets.some(t=>t.slot===-1)")
    assert b.evaluate("""()=>{
      const head=onlineCity.targets.find(t=>t.slot===-1).rig.head
      return head.getObjectByName('worn/cap')?.visible && onlineCity.peers[0].cut[0]===0
    }""")
    print('Guitarist gear and haircut passed')
    browser.close()
    assert not errors,errors
    print('Map, leave and tutorial passed')
