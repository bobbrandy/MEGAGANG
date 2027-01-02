"""Run against an isolated accounts server after building the web edition."""
import os
from secrets import token_hex
from playwright.sync_api import sync_playwright

url='http://127.0.0.1:'+os.environ.get('PORT','18792')+'/'
nick='Hero'+token_hex(5)
password=token_hex(10)
with sync_playwright() as pw:
    browser=pw.chromium.launch(channel='chrome',args=['--enable-unsafe-swiftshader'])
    errors=[]
    for first in [True,False]:
        page=browser.new_page()
        page.on('pageerror',lambda e: errors.append(str(e)))
        page.add_init_script("const raf=window.requestAnimationFrame.bind(window);window.requestAnimationFrame=fn=>fn.name==='loop'?0:raf(fn)")
        page.goto(url,wait_until='commit')
        page.click('#enterAccount',timeout=90000)
        page.fill('[name=nick]',nick)
        page.fill('[name=password]',password)
        if first:
            page.click('[value=register]')
            page.select_option('form [name=home]','dns')
            page.click('[value=register]')
        else:
            page.click('[value=login]')
        page.wait_for_selector('#pickHero')
        page.evaluate("""first=>{
          scene.requestPointerLock=()=>{}
          const check=(v,msg)=>{if(!v)throw Error(msg)}
          const run=id=>{picker.selectedIndex=heroIds.indexOf(id);selectHero();menu(false)}
          run('yarik')
          if(first){
            for(let i=0;i<11;i++)battle.kill({xp:2})
            check(battle.heroLevel===2&&battle.maxHp===101,'level during run')
            check(document.querySelector('.xpTrack span').textContent==='10 / 120 XP','hero XP')
            menu(false)
            check(battle.heroLevel===2&&battle.items[0].rank===1&&battle.level===1,'restart')
            battle.kill({xp:2});battle.kill({xp:2})
            menu(true)
            run('nikita')
            check(battle.heroLevel===1,'separate character')
            menu(true);run('yarik')
            check(battle.heroProgress.xp===30,'leave before boss')
            battle.kill(leader);battle.hp=0;battle.update(.05)
            menu(true)
          }
          check(career.data.kills===14&&career.data.heroes.yarik.kills===14,'duplicate credit')
          check(career.data.heroes.yarik.bosses===1,'boss')
          if(!first)check(battle.heroLevel===2&&battle.heroProgress.xp===40,'login')
        }""",first)
        page.wait_for_function("!document.querySelector('#signOut').disabled")
        page.close()
    assert not errors,errors
    browser.close()
    print('Hero XP, restart, leave, switching, death, boss and repeat login passed')
