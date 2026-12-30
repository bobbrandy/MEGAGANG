// The held item has its own depth buffer so walls cannot cut through the hand.
function createViewHand(){
 const stage=new T.Scene(),lens=new T.PerspectiveCamera(62,1,.015,2)
 const key=new T.DirectionalLight(0xffefd6,2.4)
 key.position.set(-2,3,1)
 stage.add(key,new T.HemisphereLight(0xfffaff,0x939fa9,1.9))
 const pivot=group(stage,0,0,0)
 const items=[handCamera,brush,bottle,phone,jug,handMud,wrapMeal,heatStick,coffeeCup]
 const models=items.map(item=>{
  const model=item.clone()
  pivot.add(model)
  model.rotation.set(0,0,0)
  return model
 })
 const knuckles=group(pivot,0,0,0)
 handAnatomy(knuckles,flesh,1,true)
 knuckles.rotation.set(1.97,-.35,0,"YXZ")
 oval(knuckles,flesh,.002,.014,0,.03,.052,.041)
 oval(pivot,flesh,.014,0,.038,.033,.036,.042)
 const cuff=group(stage,0,0,0)
 sections(cuff,[[0,.03,.029],[.03,.04,.034],[.049,.04,.034],[.051,.045,.045],[.07,.046,.046],[.075,.044,.044],[.1,.053,.051],[.18,.059,.055],[.25,.065,.064],[.4,.07,.07]],fabric(0x243b42))
 const wrist=new V(),up=new V(0,1,0),elbow=new V()
 let stride=0,sway=0
 return (t,dt,speed)=>{
  const slot=items.findIndex(item=>item.visible)
  models.forEach((m,i)=>m.visible=i===slot)
  knuckles.visible=slot<0
  stride+=speed*dt*2.7
  sway+=(speed/6.8-sway)*(1-Math.exp(-dt*12))
  const swing=slot===2||slot===1?items[slot].rotation.x:0
  const lift=slot===0?flash.emissive.r*.005:0
  const x=Math.min(.21,.158*camera.aspect)
  pivot.position.set(x+.013*sway*Math.sin(stride),-.158+.009*sway*Math.cos(2*stride)+.003*Math.sin(t*.003)+lift,-.425+lift)
  pivot.rotation.set(-.13+.48*swing,-.12,slot===1?.21:.07)
  const a=casting.current
  if(slot===4){
   const lift=T.MathUtils.smoothstep(a.time,0,.4)-T.MathUtils.smoothstep(a.time,.85,1.1)
   pivot.position.lerp(new V(.04,-.09,-.26),lift);pivot.rotation.x=.15+1.94*lift
  }
  if(slot===8){
   const lift=T.MathUtils.smoothstep(a.time,0,.3)-T.MathUtils.smoothstep(a.time,.68,.94)
   pivot.position.lerp(new V(.018,-.073,-.127),lift)
   pivot.rotation.x=.1+1.35*lift
  }
  if(slot===7){
   const lift=T.MathUtils.smoothstep(a.time,0,.29)-T.MathUtils.smoothstep(a.time,.68,.96)
   pivot.position.lerp(new V(.024,-.085,-.146),lift)
   pivot.rotation.x=.22+1.08*lift
  }
  if(slot===6){
   const lift=T.MathUtils.smoothstep(a.time,0,.35)-T.MathUtils.smoothstep(a.time,.63,.98)
   pivot.position.lerp(new V(.028,-.147,-.157),lift)
   pivot.rotation.x=.14+1.01*lift
  }
  if(a?.id==='mud'){
   pivot.position.y-=.22*Math.sin(Math.PI*Math.min(1,a.time/.76))
   pivot.position.z-=.16*T.MathUtils.smoothstep(a.time,.68,.86)*(1-T.MathUtils.smoothstep(a.time,.86,1.22))
  }
  wrist.set(.014,0,.035).applyQuaternion(pivot.quaternion)
  cuff.position.copy(pivot.position).add(wrist)
  cuff.quaternion.setFromUnitVectors(up,elbow.set(x+.12,-.33,-.05).sub(cuff.position).normalize())
  if(lens.aspect!==camera.aspect){lens.aspect=camera.aspect;lens.updateProjectionMatrix()}
  renderer.autoClear=false
  renderer.clearDepth()
  renderer.render(stage,lens)
  renderer.autoClear=true
 }
}
let drawHand
const sight=document.getElementById('sight')
function toggleView(){
 sfx.play('click',1,.7)
 firstPerson=!firstPerson
 pitch=firstPerson?0:T.MathUtils.clamp(pitch,-.65,.53)
 cameraReach=Infinity
 resetFacing()
}
