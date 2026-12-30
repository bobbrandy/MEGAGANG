const heldModels=[handCamera,brush,bottle,phone,jug,handMud,wrapMeal,heatStick,coffeeCup,pastry]
// The held item has its own depth buffer so walls cannot cut through the hand.
function createViewHand(){
 const stage=new T.Scene(),lens=new T.PerspectiveCamera(62,1,.015,2)
 const key=new T.DirectionalLight(0xffefd6,2.4)
 key.position.set(-2,3,1)
 stage.add(key,new T.HemisphereLight(0xfffaff,0x939fa9,1.9))
 const pivot=group(stage,0,0,0)
 const items=heldModels
 const models=items.map(item=>{
  const model=item.clone()
  pivot.add(model)
  model.position.set(0,0,0)
  model.rotation.set(0,0,0)
  return model
 })
 const bristles=models[1].getObjectByProperty('geometry',brush.bundle.geometry)
 const destination=new V(),pose=[]
 const knuckles=group(pivot,0,0,0)
 handAnatomy(knuckles,flesh,1,true)
 knuckles.rotation.set(1.97,-.35,0,"YXZ")
 oval(knuckles,flesh,.002,.014,0,.03,.052,.041)
 const palm=oval(pivot,flesh,.014,0,.038,.033,.036,.042)
 const cuff=group(stage,0,0,0)
 sections(cuff,[[0,.03,.029],[.03,.04,.034],[.049,.04,.034],[.051,.045,.045],[.07,.046,.046],[.075,.044,.044],[.1,.053,.051],[.18,.059,.055],[.25,.065,.064],[.4,.07,.07]],fabric(0x243b42))
 const wrist=new V(),up=new V(0,1,0),elbow=new V()
 let stride=0,sway=0
 return (t,dt,speed)=>{
  const slot=items.findIndex(item=>item.visible)
  models.forEach((m,i)=>m.visible=i===slot)
  knuckles.visible=slot<0
  const gripY=slot===4?.137:slot===2?-.013:slot===7?-.014:0
  palm.position.set(slot===0?.077:.014,gripY,.038)
  stride+=speed*dt*2.7
  sway+=(speed/6.8-sway)*(1-Math.exp(-dt*12))
  const x=Math.min(.21,.158*camera.aspect)
  pivot.position.set(x+.013*sway*Math.sin(stride),-.158+.009*sway*Math.cos(2*stride)+.003*Math.sin(t*.003),-.425)
  pivot.rotation.set(-.13,-.12,slot===1?.21:.07)
  const a=casting.current
  if(slot===1)bristles.morphTargetInfluences[0]=brush.bundle.morphTargetInfluences[0]
  if(a){
   const {ease,lift,snap}=weaponMotion(a)
   const move=(dx,y,z,amount)=>pivot.position.lerp(destination.set(dx,y,z),amount)
   switch(a.id){
    // The Blender clips begin at the resting hand. Keep the centre of
    // the frame fixed when a narrower viewport moves the resting hand.
    default:{
     let time=a.time
     if(a.id==='phone'&&time>.28){
      // Higher ranks extend only the conversation between pickup and return.
      time=time>a.duration-.3?3-(a.duration-time):.28+(time-.28)*2.42/(a.duration-.58)
     }
     sampleWeapon(a.id,time,pose)
     pivot.position.x+=pose[0]*x/.21
     pivot.position.y+=pose[1]
     pivot.position.z+=pose[2]
     pivot.quaternion.fromArray(pose,3).normalize()
     break
    }
    case 'voice':
     move(.11,-.023,-.235,lift)
     pivot.rotation.z+=.84*lift
     break
    case 'spit':
     move(.082,-.092,-.29,(ease(0,.12)-ease(.12,.22))*.45)
     pivot.position.y-=.066*snap
     pivot.rotation.z+=.57*snap
   }
  }
  // Show the label above the sleeve, blending out before the mouth or release.
  const rest=a?1-T.MathUtils.smoothstep(a.time,0,.28)+T.MathUtils.smoothstep(a.time,a.duration-.22,a.duration):1
  if(slot===2||slot===4||slot===7||slot===8){
   pivot.position.y+=(slot===4?.124:.058)*rest
   pivot.position.z+=(slot===7?.115:slot===8?.064:0)*rest
   pivot.position.x-=.034*rest
   if(slot===4)pivot.rotateY(-.04*rest)
  }
  wrist.set(slot===0?.066:.014,gripY,.035).applyQuaternion(pivot.quaternion)
  cuff.position.copy(pivot.position).add(wrist)
  cuff.quaternion.setFromUnitVectors(up,elbow.set(x+(slot===4?.36:.12),-.33,-.05).sub(cuff.position).normalize())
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
