"""Check rendered third-person PvP on an isolated local server, with both loops running."""
import os
from secrets import token_hex
from playwright.sync_api import sync_playwright

url='http://127.0.0.1:'+os.getenv('PORT','18792')+'/'
errors=[]
with sync_playwright() as pw:
    browser=pw.chromium.launch(channel='chrome',args=['--disable-background-timer-throttling','--disable-renderer-backgrounding'])
    pages=[]
    for i in range(2):
        page=browser.new_page(viewport={'width':960,'height':560})
        page.on('pageerror',lambda e: errors.append(str(e)))
        page.goto(url,wait_until='commit',timeout=120000)
        page.wait_for_selector('#waitWeb',state='detached',timeout=90000)
        page.click('#enterAccount')
        page.fill('[name=nick]','Test'+token_hex(5))
        page.fill('[name=password]',token_hex(12))
        page.click('#account button[value=register]')
        page.select_option('#account form select','center' if i else 'levan')
        page.click('#account button[value=register]')
        page.wait_for_selector('#pickHero')
        pages.append(page)

    for i,page in enumerate(pages):
        page.evaluate("""i=>{
          scene.requestPointerLock=()=>{}
          picker.selectedIndex=1;selectHero();menu(false);battle.items[0].id=i?'camera':'paint'
          hero.position.set(794,footHeight(794,106-i*6),106-i*6)
          yaw=i?Math.PI:0;pitch=.12
          for(const m of mobs){m.body.visible=false;m.delay=999}
          if(i)battle.items[0].time=999
        }""",i)

    viewer=pages[1]
    result=viewer.evaluate("""async()=>{
      const frame=()=>new Promise(requestAnimationFrame)
      const gl=renderer.getContext()
      function pixels(){
        const data=new Uint8Array(gl.drawingBufferWidth*gl.drawingBufferHeight*4)
        gl.readPixels(0,0,gl.drawingBufferWidth,gl.drawingBufferHeight,gl.RGBA,gl.UNSIGNED_BYTE,data)
        return data
      }
      // Compare the same frame with and without the object. A mesh behind
      // the local character contributes no pixels, even if visible=true.
      function contribution(obj){
        renderView()
        const before=pixels()
        obj.visible=false;renderView()
        const after=pixels()
        obj.visible=true;renderView()
        let count=0
        for(let i=0;i<before.length;i+=4){
          if(Math.abs(before[i]-after[i])+Math.abs(before[i+1]-after[i+1])+Math.abs(before[i+2]-after[i+2])>45)count++
        }
        return count
      }
      let start,armAngle=0,paintPixels=0,weaponPixels=0
      const end=performance.now()+14000
      while(performance.now()<end){
        await frame()
        const rig=onlineCity.targets.find(t=>t.slot===-1)?.rig
        if(!rig)continue
        const joint=rig.arms[0].quaternion
        start??=joint.clone()
        armAngle=Math.max(armAngle,start.angleTo(joint))
        const brush=rig.hands[0].children.find(o=>o.children.some(c=>c.visible&&c.children.some(m=>m.name.startsWith('paint/'))))
        if(brush&&weaponPixels<4)weaponPixels=Math.max(weaponPixels,contribution(brush))
        const shot=world.getObjectByName('remote/paint')
        if(shot&&paintPixels<20)paintPixels=Math.max(paintPixels,contribution(shot))
        if(armAngle>.45&&paintPixels>=20&&weaponPixels>=4)break
      }
      return {armAngle,paintPixels,weaponPixels}
    }""")
    print(result)
    for page in pages:
        page.evaluate('menu(true)')
    browser.close()
    assert not errors,errors
    assert result['armAngle']>.45 and result['paintPixels']>=20 and result['weaponPixels']>=4,result
