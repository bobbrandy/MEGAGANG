// Use device capabilities so a narrow desktop window keeps mouse controls.
const touchMode=matchMedia('(pointer: coarse)').matches||
 (navigator.maxTouchPoints>0&&matchMedia('(hover: none)').matches)
document.body.classList.toggle('touch',touchMode)
// Keep world coordinates unchanged while reducing canvas backing stores.
const atlasScale=touchMode ? .5 : 1

function lockCamera(){
 if(!touchMode)scene.requestPointerLock?.()?.catch(()=>{})
}
function lookAround(dx,dy){
 if(revo.active)return
 yaw+=dx
 pitch=T.MathUtils.clamp(pitch+dy,firstPerson?-1.52:-.65,firstPerson?1.52:.53)
}

function setupTouch(){
 if(!touchMode)return
 const controls=document.createElement('div')
 controls.id='touchControls'
 controls.innerHTML=`
  <div id="stick" aria-label="Рух і біг"><i></i></div>
  <button id="touchView">Вид</button>
  <button id="touchDash">Ривок</button>
  <button id="touchJump">Стрибок</button>
  <div id="busActions" hidden><button id="board">Сісти</button><button id="switchLine">Рейс</button></div>`
 document.body.append(controls)
 const stick=controls.querySelector('#stick'),knob=stick.firstElementChild
 const active=()=>!selecting&&!expanded&&!battle.paused&&!runMenu.open
 let moveId=null,lookId=null,x,y
 function stop(){
  if(moveId!==null){
   keys.KeyW=keys.KeyA=keys.KeyS=keys.KeyD=keys.ShiftLeft=0
   moveId=null
   knob.style.transform=''
   stick.classList.remove('running')
  }
 }
 function clear(){stop();lookId=null}
 function move(e){
  if(e.pointerId!==moveId)return
  if(!active()){clear();return}
  const box=stick.getBoundingClientRect(),radius=box.width*.36
  const dx=e.clientX-box.left-box.width/2,dy=e.clientY-box.top-box.height/2
  const length=Math.hypot(dx,dy),scale=Math.min(1,radius/(length||1))
  knob.style.transform='translate('+dx*scale+'px,'+dy*scale+'px)'
  const axis=length>radius*.15?1/length:0
  keys.KeyW=Math.max(0,-dy*axis);keys.KeyS=Math.max(0,dy*axis)
  keys.KeyA=Math.max(0,-dx*axis);keys.KeyD=Math.max(0,dx*axis)
  keys.ShiftLeft=length>radius*.78
  stick.classList.toggle('running',keys.ShiftLeft)
 }
 stick.onpointerdown=e=>{
  if(moveId!==null||!active())return
  moveId=e.pointerId;stick.setPointerCapture(moveId);move(e)
 }
 stick.onpointermove=move
 stick.onpointerup=stick.onpointercancel=stick.onlostpointercapture=e=>{
  if(moveId===e.pointerId)stop()
 }
 scene.addEventListener('pointerdown',e=>{
  if(!active()||lookId!==null||e.pointerType==='mouse')return
  lookId=e.pointerId;x=e.clientX;y=e.clientY
  scene.setPointerCapture(lookId)
 })
 scene.addEventListener('pointermove',e=>{
  if(e.pointerId!==lookId||!active())return
  lookAround((e.clientX-x)*.007,(e.clientY-y)*.005)
  x=e.clientX;y=e.clientY
 })
 for(const event of ['pointerup','pointercancel','lostpointercapture']){
  scene.addEventListener(event,e=>{if(lookId===e.pointerId)lookId=null})
 }
 for(const event of ['blur','resize','pagehide'])addEventListener(event,clear)
 document.addEventListener('visibilitychange',()=>{
  clear()
  if(document.hidden&&active())pauseRun()
 })
 const observer=new MutationObserver(()=>{if(!active())clear()})
 for(const node of [runMenu,route,lobby,document.querySelector('#reward')]){
  observer.observe(node,{attributes:true,attributeFilter:['hidden','open']})
 }
 const actions={
  touchJump:()=>districtRun.input('Space'),touchDash:()=>districtRun.input('KeyQ'),
  touchView:()=>toggleView(),board:()=>{stop();minibus.input('KeyF')},switchLine:()=>minibus.input('KeyG')
 }
 for(const [id,action] of Object.entries(actions)){
  const button=controls.querySelector('#'+id)
  button.onpointerdown=e=>{if(active()){e.preventDefault();action()}}
  button.onclick=e=>{if(!e.detail&&active())action()}
 }
 mode.textContent='Пауза'
 document.querySelector('#changeView').textContent='Змінити вид'
 document.querySelector('#closeArsenal').textContent='Назад'
 document.querySelector('#closeMap').textContent='Закрити'
 document.querySelector('#busLegend').textContent='Торкнися мапи, щоб поставити позначку'
 const zoom=document.createElement('div')
 zoom.id='touchZoom'
 for(const [symbol,factor] of [['−',1.6],['+',1/1.6]]){
  const button=document.createElement('button')
  button.textContent=symbol
  button.onclick=()=>{
   mapWidth=T.MathUtils.clamp(mapWidth*factor,350,fullWidth)
   moveMap(mapX,mapZ)
  }
  zoom.append(button)
 }
 bigMap.after(zoom)
}
