"""Run against the local accounts server after building the web edition."""
from pathlib import Path
from secrets import token_hex
from playwright.sync_api import sync_playwright

import os
url='http://127.0.0.1:'+os.environ.get('PORT','18792')+'/'
nick='Гравець'+token_hex(4)
password=token_hex(12)
errors=[]

def visit(target):
    page=browser.new_page()
    page.add_init_script("const raf=window.requestAnimationFrame.bind(window);window.requestAnimationFrame=fn=>fn.name==='loop'?0:raf(fn)")
    page.on('pageerror',lambda error: errors.append(str(error)))
    page.goto(target)
    page.wait_for_selector('#enterAccount:enabled')
    assert not page.is_visible('#character') and not page.is_visible('#start')
    page.click('#enterAccount')
    page.wait_for_selector('#account form')
    page.keyboard.press('Escape')
    assert page.is_visible('#enterGuest')
    page.click('#enterAccount')
    return page

def auth(page,action,name=nick):
    entering=page.is_visible('#entry')
    page.fill('#account input[name=nick]',name)
    page.fill('#account input[type=password]',password)
    page.click('#account button[value='+action+']')
    if entering:
        page.wait_for_selector('#character')
    else:
        page.wait_for_selector('#signOut')

with sync_playwright() as pw:
    browser=pw.chromium.launch(channel='chrome',args=['--enable-unsafe-swiftshader'])
    local=Path('maps/center.html').resolve().as_uri()
    page=visit(local)
    page.evaluate("""()=>{
      localStorage.setItem('megagang.profile.admin','{"kills":99}')
      localStorage.setItem('megagang.active','admin')
      localStorage.setItem('megagang.career.1','{"silver":88}')
    }""")
    page.reload()
    page.click('#enterAccount')
    auth(page,'register','admin')
    assert page.evaluate('career.data.kills===0 && !localStorage.getItem("megagang.profile.admin")')
    page.reload()
    page.click('#enterAccount')
    page.fill('[name=nick]','admin')
    page.fill('[name=password]',token_hex(12))
    page.click('#account button[value=login]')
    page.wait_for_selector('#account .warning')
    auth(page,'login','admin')
    page.close()
    def check_run(target):
        page=visit(target)
        auth(page,'register')
        assert not page.is_visible('#entry')
        page.evaluate("""()=>{
          scene.requestPointerLock=()=>{}
          picker.selectedIndex=heroIds.indexOf('nikita');selectHero();menu(false)
          keys={KeyW:1}
          const start=hero.position.clone()
          for(let i=0;i<10;i++)simulateRun(i*50,.05,false,true)
          if(hero.position.distanceTo(start)<.1)throw Error("movement")
          keys={}
          battle.kills=79;battle.kill(leader);battle.update(.05)
          menu(true)
          document.querySelector('#career button').click()
        }""")
        page.click('#accountOpen')
        page.wait_for_selector('#signOut:enabled')
        assert not page.locator('#account section').count()
        assert page.evaluate('career.has(0)&&career.data.silver===12')
        page.click('#signOut')
        page.wait_for_selector('#account form')
        assert page.evaluate('career.data.kills===0')
        auth(page,'login')
        page.reload()
        calls=[]
        page.on('request',lambda r: calls.append(r.url) if r.url.endswith('/api/world') else None)
        page.evaluate('''localStorage.setItem("megagang.career.2",'{"silver":77}')''')
        page.click('#enterGuest')
        page.wait_for_selector('#character')
        assert page.evaluate('''()=>{
          if(career.data.silver||career.data.kills||career.has(0))return false
          scene.requestPointerLock=()=>{}
          menu(false)
          battle.kills=80
          career.settle(battle,true)
          return !career.data.kills&&!career.data.silver&&onlineCity.targets.length===0
        }''')
        page.wait_for_timeout(500)
        assert not calls and page.inner_text('#online')=='PvE'
        assert page.evaluate('''()=>{
          career.data.silver=40
          menu(true)
          return career.data.silver===0&&JSON.parse(localStorage.getItem('megagang.career.2')).silver===77
        }''')
        page.reload()
        page.click('#enterAccount')
        page.wait_for_selector('#account form')
        auth(page,'login')
        page.wait_for_function('career.data.kills===80')
        assert page.evaluate("""()=>{
          picker.selectedIndex=heroIds.indexOf('nikita');selectHero();menu(false)
          if(battle.maxHp!==115||Math.abs(battle.cooldown("voice")-1.034)>.0001||battle.rerolls!==3)return false
          menu(true);picker.selectedIndex=heroIds.indexOf('bogdan');selectHero();menu(false)
          return battle.maxHp===100&&battle.mastery.voice===0
        }""")
        page.close()
    check_run(local)
    check_run(url)
    page=visit(url)
    auth(page,'login')
    assert page.evaluate('career.data.heroes.nikita.kills===80')
    assert page.evaluate("""async([name,password])=>{
      const post=async(path,data)=>fetch('/api/'+path,{method:'POST',
        headers:{'Content-Type':'application/json'},body:JSON.stringify(data)})
      const {session,version}=await (await post('login',{name,password})).json()
      if((await post('world',{runner:{}})).status!==401)return false
      if((await post('session',{})).status!==404)return false
      if((await post('save',{name,version,progress:{}})).status!==401)return false
      return (await post('save',{session,name,version:version-1,progress:{}})).status===409
        &&(await post('save',{session,name:'Another',version,progress:{}})).status===401
        &&(await post('login',{name,password:'incorrect-password'})).status===401
    }""",[nick,password])
    page.click('#accountOpen')
    page.click('#signOut')
    auth(page,'register','Новачок'+token_hex(4))
    assert page.evaluate('career.data.kills===0&&!career.has(0)')
    browser.close()
    assert not errors,errors
    print('Guest mode, server accounts, purchases, mastery and isolation passed.')
