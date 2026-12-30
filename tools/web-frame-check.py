"""Measure 280 browser frames during a street fight on the local web build. Requires Playwright and Chrome."""
from playwright.sync_api import sync_playwright
from pathlib import Path
url='http://127.0.0.1:18791/'
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='chrome',headless=True,args=['--enable-gpu'])
 p=b.new_page(viewport={'width':1440,'height':900},device_scale_factor=2)
 p.on('pageerror',lambda e: print('ERROR',str(e)[:280]))
 p.on('console',lambda msg:print(msg.text[:240]) if msg.type=='error' else None)
 p.on('response',lambda r:print('http',r.status) if r.status>=400 else None)
 p.goto(url,timeout=90000)
 p.wait_for_selector('#waitWeb',state='detached',timeout=20000)
 print(p.evaluate('''()=>[performance.now(),scene.width,scene.height,renderer.getContext().getParameter(renderer.getContext().getExtension("WEBGL_debug_renderer_info").UNMASKED_RENDERER_WEBGL)]'''))
 print(p.evaluate("""async()=>{
 scene.requestPointerLock=()=>{}
 document.querySelector('#spawnSite').value='market'
 menu(false)
 const frames=[]
 let n=0
 let t=performance.now()
 for(n=0;n<280;n++){
  battle.hp=100
  if(battle.paused)battle.key({key:'1'})
  await new Promise(requestAnimationFrame)
  const now=performance.now()
  frames.push([Math.round(now-t),n,battle.stage,webScale])
  t=now
 }
 frames.sort((a,b)=>b[0]-a[0])
 return {worst:frames.slice(0,8),p99:frames[2],p95:frames[14],p50:frames[140],long:frames.filter(f=>f[0]>50).length,heap:performance.memory.usedJSHeapSize}
 }"""))
 assert not p.page_errors(),p.page_errors()
 b.close()
