const webLight=document.createElement('input')
webLight.type='checkbox'
webLight.checked=touchMode
try{
 const setting=localStorage.getItem('megagang.lowGPU')
 if(setting!==null)webLight.checked=setting==='1'
}catch{}
const webSetting=document.createElement('label')
webSetting.style.cssText='display:flex;align-items:center;justify-content:center;gap:8px;margin:12px 0;color:#dec397;cursor:pointer'
webSetting.append(webLight,'Знизити навантаження на графіку')
document.getElementById('resumeRun').after(webSetting)
webLight.onchange=()=>{
 try{localStorage.setItem('megagang.lowGPU',webLight.checked?'1':'0')}catch{}
 webScale=1;webFast=webTime=webFrames=0
 webResize()
}
let webShadowAt=-Infinity,webWarming=true
const webShadowOrigin=new T.Vector3()
function webShadowUpdate(){
 const now=performance.now()
 renderer.shadowMap.autoUpdate=false
 if(webWarming||now-webShadowAt>=(webLight.checked?63:30)||webShadowOrigin.distanceToSquared(hero.position)>1){
  renderer.shadowMap.needsUpdate=true
  webShadowAt=now
  webShadowOrigin.copy(hero.position)
 }
}
let webScale=1, webTime=0, webFrames=0, webNav=-100, webFast=0
let viewWidth=0,viewHeight=0
function webResize(){
 if(!innerWidth||!innerHeight)return
 viewWidth=innerWidth;viewHeight=innerHeight
 renderer.shadowMap.enabled=!(touchMode&&webLight.checked)
 camera.aspect=innerWidth/innerHeight
 camera.updateProjectionMatrix()
 const ratio=Math.min(devicePixelRatio,1.25,Math.sqrt((webLight.checked?(touchMode?320000:660000):1300000)/(innerWidth*innerHeight)))
 renderer.setSize(Math.round(innerWidth*ratio*webScale),Math.round(innerHeight*ratio*webScale),false)
}
function webFrame(ms){
 // WebKit can finish rotating after the last resize event.
 if(touchMode&&(viewWidth!==innerWidth||viewHeight!==innerHeight))webResize()
 if(ms<=0||ms>1000||runMenu.open||(selecting&&!battle.demo)||expanded||battle.paused){
  webTime=webFrames=webFast=0
  return
 }
 webTime+=Math.min(ms,120)
 webFrames++
 if(webTime<850)return
 const fps=1000*webFrames/webTime
 webFast=fps>54?webFast+1:0
 const next=fps<46?Math.max(.55,webScale-.15):webFast>=15?Math.min(1,webScale+.075):webScale
 if(next!==webScale){webScale=next;webFast=0;webResize()}
 webTime=webFrames=0
}

// Hidden enemies keep their pose. Refresh their entire hierarchy on reappearance.
for(const {body} of mobs){
 const update=body.updateMatrixWorld
 let skipped=false
 body.updateMatrixWorld=function(force){
  if(!this.visible){skipped=true;return}
  update.call(this,force||skipped)
  skipped=false
 }
}
let webPreviewAt=-Infinity
function webPreview(t){
 if(t-webPreviewAt<32)return
 webPreviewAt=t
 preview(t)
}

// Enemies and bin markers move even if the player stands still.
function webRadar(t){
 if(t-webNav<66)return
 webNav=t
 renderNav()
}

async function startScene(){
 let wait=document.getElementById('waitWeb')
 if(!wait){
  wait=document.createElement('div')
  wait.id='waitWeb'
  wait.style.cssText='position:fixed;inset:0;display:grid;place-items:center;background:#171428;color:#ffdc43;font:bold 22px system-ui;z-index:9999'
  document.body.append(wait)
 }
 // On phones upload only the models visible in the first frame.
 if(touchMode&&webLight.checked){
  webWarming=false
  webResize()
 }else try{await warmWebScene()}
 catch(error){console.warn('Пропущено підготовку сцени',error)}
 requestAnimationFrame(t=>{
  last=t
  loop(t)
  wait.remove()
 })
}

// Upload character buffers and exercise common lighting/shadow variants before play.
async function warmWebScene(){
 const frame=()=>new Promise(requestAnimationFrame)
 const p=hero.position,actors=[...mobs.map(m=>m.body),combatFX.voice,shot,...projectiles,breathCloud]
 const saved=actors.map(m=>[m.position.clone(),m.visible])
 const wait=document.getElementById('waitWeb')
 const block=e=>{e.preventDefault();e.stopImmediatePropagation()}
 document.addEventListener('keydown',block,true)
 try{
  wait.textContent='МІСТО ДОБРА · Підготовка міста…'
  await frame()
  renderer.setSize(320,180,false)
  camera.position.copy(p);camera.position.y+=1.65
  sun.target.position.copy(p);sun.position.set(p.x-39,p.y+37,p.z+28)
  sky.position.copy(camera.position)
  actors.forEach((m,i)=>{
   m.position.set(p.x+(i%6-2.5)*1.25,p.y+.9,p.z-6-Math.floor(i/6)*1.6)
   m.visible=true
  })
  splashBatch.setColorAt(0,new T.Color(0xffffff))
  splashBatch.count=1
  // Compile hidden materials with the same linear color space as the scene pass.
  // This includes effects and buildings outside the spawn camera.
  const scratch=new T.WebGLRenderTarget(1,1)
  renderer.setRenderTarget(scratch)
  try{
   // Compile only renderable objects. Some rig groups use material as metadata.
   const batch=new T.Scene()
   batch.children=world.children.filter(o=>o.geometry&&o.material&&!o.children.length)
   await renderer.compileAsync(batch,camera,world)
  }catch(error){
   console.warn('Попередня підготовка матеріалів недоступна',error)
  }finally{
   renderer.setRenderTarget(null)
   scratch.dispose()
  }
  footWaves.hits[0].w=0
  for(const angle of [0,Math.PI*.5,Math.PI,Math.PI*1.5]){
   camera.lookAt(p.x+Math.sin(angle),p.y+1.6,p.z-Math.cos(angle))
   renderView()
   await frame()
   for(const m of actors)m.visible=false
  }
  // The chase camera and the lobby see different material variants.
  wait.textContent='МІСТО ДОБРА · Підготовка персонажів…'
  const originalPicker=picker.selectedIndex
  camera.position.set(p.x+.32,p.y+1.48,p.z+5.3)
  camera.lookAt(p.x,p.y+1.04,p.z)
  sky.position.copy(camera.position)
  updateGrass(p)
  try{
   for(const index of heroIds.keys()){
    if(picker.options[index].disabled)continue
    picker.selectedIndex=index;selectHero()
    renderView()
    await frame()
   }
  }finally{
   picker.selectedIndex=originalPicker;selectHero()
  }
  wait.textContent='МІСТО ДОБРА · Підготовка зброї…'
  drawHand=createViewHand()
  const items=heldModels
  const visibility=items.map(o=>o.visible)
  try{
   for(let i=-1;i<items.length;i++){
    items.forEach((o,j)=>o.visible=i===j)
    drawHand(0,0,0)
   }
  }finally{
   items.forEach((o,i)=>o.visible=visibility[i])
  }
  await frame()
 }finally{
  webWarming=false
  webShadowAt=-Infinity
  splashBatch.count=0
  footWaves.hits[0].w=1
  actors.forEach((m,i)=>{m.position.copy(saved[i][0]);m.visible=saved[i][1]})
  document.removeEventListener('keydown',block,true)
  webResize()
 }
}
