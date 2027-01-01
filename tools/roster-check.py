"""Check the real menu, barber and shared raid rewards in an isolated Chrome profile."""
from pathlib import Path
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    browser=pw.chromium.launch(channel='chrome',args=['--allow-file-access-from-files'])
    page=browser.new_page(viewport={'width':1280,'height':800})
    errors=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.goto((Path(__file__).resolve().parents[1]/'maps/center.html').as_uri())
    page.click('#enterGuest')
    page.evaluate("""()=>{
      const check=(v,msg)=>{if(!v)throw Error(heroName+' '+msg)}
      const click=q=>document.querySelector(q).click()
      check(heroIds.length===8 && picker.length===8 && !picker.disabled,'picker')
      let saved
      career.load({inventory:['peak','shades']},data=>saved=structuredClone(data))
      for(let j=0;j<8;j++){
       click('#heroNext')
       const id=heroIds[picker.selectedIndex],h=career.data.heroes[id]
       check(!h.talents.length&&!h.worn.some(Boolean),'shared choices')
       click('#pickHero');click('#salonOpen')
       check(document.querySelector('#salon small').textContent.startsWith(heroName.toUpperCase()),'mirror')
       document.querySelectorAll('.branches button')[5*(j%3)].click()
       click('#saveCut')
       check(h.talents[0]===5*(j%3),'save')
       click('#gearOpen')
       click('[data-item="peak"]');click('[data-item="shades"]')
       check(h.worn[0]==='peak'&&h.worn[11]==='shades','gear slots')
       for(const item of ['peak','shades'])check(head.getObjectByName('worn/'+item)?.visible,item)
       click('.gearTitle button');click('#backHero')
      }
      career.load(saved,()=>{})
      check(Object.values(career.data.heroes).every(h=>h.talents.length===1&&h.worn[0]==='peak'&&h.worn[11]==='shades'),'reload')
      click('#heroNext');click('#heroNext')
      check(classes[0]==='Музикант'&&startingWeapons()[0]==='guitar','starting weapon')
      click('#pickHero');click('#gearOpen')
    }""")
    page.wait_for_timeout(600)
    assert page.evaluate("!guitar.instrument.visible")
    page.click('.gearTitle button')
    page.wait_for_function('guitar.instrument.visible')
    assert not errors,errors
    browser.close()
    print('Eight heroes, salon, equipment and save/load passed')
