// Use the real casting and projectile simulation with one stationary target.
// The lobby stays active so movement, pointer lock and run rewards stay off.
const showroom=(()=>{
 const panel=document.querySelector('#showcase'),list=panel.querySelector('select')

 let eyes=false
 function load(){
  const id=list.value
  reset()
  hero.rotation.set(0,0,0)
  battle.demo=id
  battle.items=[{id,rank:1,time:.25}]
  battle.wave={...battle.wave,count:0}
  battle.immune=Infinity
  battle.running=id==='coffee'
  for(const m of mobs)m.body.visible=false
  const dummy=mobs[0],p=hero.position
  dummy.body.visible=!battle.running
  dummy.hp=Infinity
  dummy.body.position.set(p.x,p.y+.9,p.z+(id==='revo'?-.93:id==='shawarma'||id==='cheburek'?2.7:-2.7))
  panel.querySelector('p').textContent=arsenal.weapons[id][1]
 }
 function close(){
  battle.demo=null
  panel.hidden=true;lobby.hidden=false
  hero.visible=true;hero.rotation.z=0
  reset()
  for(const m of mobs)m.body.visible=false
  document.querySelector('#arsenalOpen').focus()
 }
 function cycle(direction){
  list.selectedIndex=(list.selectedIndex+direction+list.length)%list.length
  load()
 }
 function toggle(){
  eyes=!eyes
  panel.classList.toggle('eyes',eyes)
 }
 document.querySelector('#arsenalOpen').onclick=()=>{
  if(eyes)toggle()
  list.replaceChildren()
  for(const [id,[name]] of Object.entries(arsenal.weapons)){
   if((id!=='crypto'||startingWeapons()===arsenal.yoda)&&personalWeaponAllowed(id,heroIds[picker.selectedIndex]))list.add(new Option(name,id))
  }
  list.value=startingWeapons()[subclass]
  lobby.hidden=true;panel.hidden=false
  load()
  panel.querySelector('#nextWeapon').focus()
 }
 list.onchange=load
 panel.querySelector('#prevWeapon').onclick=()=>cycle(-1)
 panel.querySelector('#nextWeapon').onclick=()=>cycle(1)
 panel.querySelector('#changeView').onclick=toggle
 panel.querySelector('#closeArsenal').onclick=close
 function key(e){
  if(e.code==='Escape')close()
  else if(e.code==='KeyV'&&!e.repeat)toggle()
  else if(e.code==='ArrowLeft'||e.code==='ArrowRight'){
   e.preventDefault()
   cycle(e.code==='ArrowLeft'?-1:1)
  }
 }
 function advance(t,dt){
  const speed=battle.running?3.8*districtRun.motion(dt):0
  hero.rotation.z=battle.coffee>0&&battle.coffee<=.5?.105*Math.sin(battle.coffee*Math.PI*4):0
  const wasRaging=revo.active
  combat(dt)
  const a=casting.current
  if(wasRaging&&!a)battle.items[0].time=1
  // Shorten idle time between demonstrations, leaving the full attack intact.
  if(a&&a.time>=a.duration)battle.items[0].time=a.id==='coffee'?3.7:a.id==='cheburek'?2.65:1
  animateStyle(t,battle.running,dt,speed)
  return speed
 }
 function step(t,dt){
  const steps=Math.max(1,Math.ceil(dt/.05)),slice=dt/steps
  let speed
  for(let i=0;i<steps;i++)speed=advance(t-(steps-1-i)*slice*1000,slice)
  const p=hero.position
  hero.visible=!eyes
  if(eyes){
   camera.position.set(p.x,p.y+1.64+(deskMode.active?pelvis.position.y-.877:0),p.z)
   camera.rotation.set(-.12,0,0,'YXZ')
  }else{
   const side=battle.demo==='shawarma'||battle.demo==='cheburek'?1:battle.running?0:-1
   const distance=Math.max(1,1.35/camera.aspect)
   camera.position.set(p.x+2.55*distance,p.y+1.58,p.z+side*1.6*distance)
   camera.lookAt(p.x,p.y+.59,p.z+side*1.19)
  }
  sky.position.copy(camera.position)
  renderView()
  if(eyes){
   drawHand??=createViewHand()
   if(!deskMode.active)drawHand(t,dt,speed)
  }
 }
 return {key,step,advance}
})()
