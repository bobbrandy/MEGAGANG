"""Benchmark the local web release in Chrome with Playwright, including the first flash."""
import sys
from playwright.sync_api import sync_playwright

test = """async()=>{
 scene.requestPointerLock=()=>{}
 document.getElementById('enterGuest')?.click()
 const results=[]
 document.querySelector('#arsenalOpen').click()
 const demo=[]
 let at=performance.now()
 for(let n=0;n<180;n++){
  if(n%15===0)document.querySelector('#nextWeapon').click()
  if(n===60||n===150)document.querySelector('#changeView').click()
  await new Promise(requestAnimationFrame)
  const now=performance.now()
  demo.push(now-at)
  at=now
 }
 demo.sort((a,b)=>a-b)
 results.push({arsenal:true,p95:Math.round(demo[171]),max:Math.round(demo.at(-1)),over50:demo.filter(t=>t>50).length})
 document.querySelector('#closeArsenal').click()
 let seed=123456
 Math.random=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296)
 for(const [x,z,n,photo] of [[794,106,305,true],[794,106,300],[529,402,180],[420,691,180],[535,820,180]]){
  menu(false)
  if(photo)battle.items[0].id='camera'
  hero.position.set(x,footHeight(x,z),z)
  resetCombat()
  battle.elapsed=580
  keys=photo?{}:{KeyW:1,ShiftLeft:1}
  const times=[],programs=renderer.info.programs.length
  let t=performance.now()
  for(let i=0;i<n;i++){
   battle.hp=100
   if(battle.paused)battle.key({key:'1'})
   yaw=photo?0:i*.035
   if(photo&&i%65===0){
    const m=streetCrew[0]
    m.body.position.set(x,hero.position.y+.9,z-2)
    m.hp=999;m.body.visible=true
   }
   if(i===90||i===150)toggleView()
   await new Promise(requestAnimationFrame)
   const now=performance.now()
   times.push(now-t)
   t=now
  }
  times.sort((a,b)=>a-b)
  results.push({x,z,photo:!!photo,frames:n,over50:times.filter(t=>t>50).length,
    p95:Math.round(times[Math.floor(.95*n)]),max:Math.round(times.at(-1)),
    newPrograms:renderer.info.programs.length-programs})
 }
 return results
}"""
with sync_playwright() as pw:
    browser=pw.chromium.launch(channel='chrome',headless=True,args=['--enable-gpu'])
    page=browser.new_page(viewport={'width':1440,'height':900},device_scale_factor=2)
    errors=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('console',lambda msg: print(msg.text[:240]) if msg.type in ('error','warning') else None)
    page.goto(sys.argv[1] if len(sys.argv)>1 else 'http://127.0.0.1:18791/',timeout=90000)
    page.wait_for_selector('#waitWeb',state='detached',timeout=90000)
    for result in page.evaluate(test):
        print(result)
    assert not errors,errors
    browser.close()
