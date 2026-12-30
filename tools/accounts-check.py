"""Run against the local accounts server after building the web edition."""
from pathlib import Path
from secrets import token_hex
from playwright.sync_api import sync_playwright

url='http://127.0.0.1:18792/'
nick='Гравець'+token_hex(4)
password=token_hex(12)
errors=[]

def visit(target):
    page=browser.new_page()
    page.add_init_script("const raf=window.requestAnimationFrame.bind(window);window.requestAnimationFrame=fn=>fn.name==='loop'?0:raf(fn)")
    page.on('pageerror',lambda error: errors.append(str(error)))
    page.goto(target)
    page.wait_for_selector('#accountOpen')
    page.wait_for_selector('#lobby:not([inert])')
    page.click('#accountOpen')
    return page

def auth(page,action,name=nick):
    page.fill('#account input[name=nick]',name)
    if page.url.startswith('http'):
        page.fill('#account input[type=password]',password)
    page.click('#account button[value='+action+']')
    page.wait_for_selector('#signOut')

with sync_playwright() as pw:
    browser=pw.chromium.launch(channel='chrome',args=['--enable-unsafe-swiftshader'])
    for target in [Path('maps/center.html').resolve().as_uri(),url]:
        page=visit(target)
        auth(page,'register')
        page.click('#account .heading button')
        page.evaluate("""()=>{
          scene.requestPointerLock=()=>{}
          menu(false)
          keys={KeyW:1}
          const start=hero.position.clone()
          for(let i=0;i<10;i++)simulateRun(i*50,.05,false,true)
          if(hero.position.distanceTo(start)<.1)throw Error("movement")
          keys={}
          battle.kills=80;battle.won=true;battle.update(.05)
          menu(true)
          document.querySelector('#career button').click()
        }""")
        page.click('#accountOpen')
        page.wait_for_selector('#signOut:enabled')
        assert page.evaluate('career.has(0)&&career.data.silver===14')
        page.click('#signOut')
        page.wait_for_selector('#account form')
        assert page.evaluate('career.data.kills===0')
        auth(page,'login')
        page.reload()
        page.wait_for_selector('#lobby:not([inert])')
        page.wait_for_function('career.data.kills===80')
        assert page.evaluate("""()=>{
          menu(false)
          if(battle.maxHp!==115||Math.abs(battle.cooldown("voice")-1.034)>.0001||battle.rerolls!==3)return false
          menu(true);picker.selectedIndex=1;selectHero();menu(false)
          return battle.maxHp===100&&battle.mastery.voice===0
        }""")
        page.close()
    page=visit(url)
    auth(page,'login')
    assert page.evaluate('career.data.heroes.nikita.kills===80')
    assert page.evaluate("""async()=>{
      const post=async(path,data)=>fetch('/api/'+path,{method:'POST',
        headers:{'Content-Type':'application/json'},body:JSON.stringify(data)})
      const {name,version}=await (await post('session',{})).json()
      return (await post('save',{name,version:version-1,progress:{}})).status===409
        &&(await post('save',{name:'Another',version,progress:{}})).status===401
        &&(await post('login',{name,password:'incorrect-password'})).status===401
    }""")
    page.click('#signOut')
    auth(page,'register','Новачок'+token_hex(4))
    assert page.evaluate('career.data.kills===0&&!career.has(0)')
    browser.close()
    assert not errors,errors
    print('Local profiles, server accounts, purchases, mastery and isolation passed.')
