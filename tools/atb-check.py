"""Check glass entrance and purchases in Chrome."""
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
      career.load({kopecks:200},()=>{})
      menu(false)
      const x=650,z=376
      if(!free(x,z))throw Error('entrance blocked')
      hero.position.set(x,footHeight(x,z),z)
      atb.show()
    }""")
    page.keyboard.down('w')
    page.evaluate("""()=>{
      yaw=-crystalEntrance.a
      for(let i=0;i<85;i++){
        const before=hero.position.clone()
        simulateRun(i*50,.05,false,true)
        if(before.distanceTo(hero.position)>.3||hero.parent!==world||yaw!==-crystalEntrance.a)
          throw Error('discontinuous movement')
        if(i===23||i===50){
          loop(last+10)
          if(!atb.active||firstPerson||cameraReach<5)throw Error('camera switched')
        }
      }
      keys.KeyW=0;keys.KeyD=1
      for(let i=0;i<16;i++)simulateRun(4500+i*50,.05,false,true)
      keys.KeyD=0
      loop(last+10)
    }""")
    page.keyboard.up('w')
    page.screenshot(path='/tmp/atb.png')
    page.keyboard.press('e')
    page.keyboard.press('e')
    page.evaluate("""()=>{
      const check=(v,m)=>{if(!v)throw Error(m)}
      check(career.data.kopecks===175&&battle.stride===1.15,'duplicate')
      const hp=battle.hp,elapsed=battle.elapsed,cd=battle.cooldown('beer')
      battle.immune=0;battle.contact(40)
      loop(last+50)
      check(battle.hp===hp&&battle.elapsed===elapsed,'safe zone')
      const position=(u,v)=>{
        const {x,z,a}=crystalEntrance,c=Math.cos(a),r=Math.sin(a)
        hero.position.set(x+c*u+r*v,1.69,z-r*u+c*v)
      }
      const buy=i=>{position(i%2?-2:2,-12-8*Math.floor(i/2));atb.act()}
      career.data.kopecks=34;buy(1)
      check(battle.reloadFactor===1&&career.data.kopecks===34,'insufficient balance')
      career.data.kopecks=175
      const {guard,power}=battle.gear
      for(let i=1;i<6;i++)buy(i)
      check(career.data.kopecks===0&&battle.cooldown('beer')===cd*.85,'balance or cooldown')
      check(battle.hp===hp+20&&battle.gear.power===power+10&&battle.gear.guard===guard+5&&battle.dashInterval===2.25,'stats')
      position(0,-3)
      if(!firstPerson)toggleView()
      keys.KeyS=1
      for(let i=0;i<20;i++)simulateRun(6000+i*50,.05,true,true)
      keys.KeyS=0
      check(!atb.active&&firstPerson&&hero.parent===world,'return')
      loop(last+50)
      check(battle.elapsed>elapsed&&battle.stride===1.15,'resume')
      menu(true);menu(false)
      check(battle.stride===1&&battle.reloadFactor===1&&battle.dashInterval===3,'reset')
    }""")
    browser.close()
    print('ATB passed')
