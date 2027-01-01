const heldModels=[handCamera,brush,bottle,phone,jug,handMud,wrapMeal,heatStick,coffeeCup,pastry,trading.tablet]
// The held item has its own depth buffer so walls cannot cut through the hand.
function createViewHand(){
 const stage=new T.Scene(),lens=new T.PerspectiveCamera(62,1,.015,2)
 const key=new T.DirectionalLight(0xffefd6,2.4)
 key.position.set(-2,3,1)
 stage.add(key,new T.HemisphereLight(0xfffaff,0x939fa9,1.9))
 const strings=guitar.instrument.clone()
 stage.add(strings)
 strings.rotation.set(.85,Math.PI,.17,'YXZ')
 strings.scale.setScalar(.68)
 const pivot=group(stage,0,0,0)
 const items=heldModels
 const models=items.map(item=>{
  const model=item.clone()
  pivot.add(model)
  model.position.set(0,0,0)
  model.rotation.set(0,0,0)
  return model
 })
 const tabletHand=models[items.indexOf(trading.tablet)].getObjectByName('Bet hand')
 const drink=revo.can.clone()
 pivot.add(drink)
 const hot=cloth(0xe94832)
 hot.emissive.setHex(0x750600)
 const gloves=[-1,1].map(side=>{
  const hand=fist(stage,hot,side,true)
  const sleeve=group(stage,0,0,0)
  sections(sleeve,[[-.018,.034,.034],[0,.034,.034],[.04,.04,.04],[.06,.049,.048],[.35,.07,.07]],cloth(0x942024))
  return {hand,sleeve,side}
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
 const leftCuff=cuff.clone()
 stage.add(leftCuff)
 const wrist=new V(),up=new V(0,1,0),elbow=new V()
 let stride=0,sway=0
 return (t,dt,speed)=>{
  strings.visible=guitar.instrument.visible
  const slot=items.findIndex(item=>item.visible)
  models.forEach((m,i)=>m.visible=i===slot)
  drink.visible=revo.can.visible
  pivot.visible=cuff.visible=!revo.active
  knuckles.visible=slot<0&&!drink.visible
  const betting=items[slot]===trading.tablet
  if(betting)tabletHand.position.copy(trading.tap.position)
  const gripY=betting?-.044:slot===4?.137:slot===2?-.013:slot===7?-.014:0
  palm.position.set(betting?.134:slot===0?.077:.014,gripY,.038)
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
     sampleWeapon(a.id,weaponTime(a),pose)
     pivot.position.x+=pose[0]*x/.21
     pivot.position.y+=pose[1]
     pivot.position.z+=pose[2]
     pivot.quaternion.fromArray(pose,3).normalize()
     if(betting)pivot.position.z-=Math.max(0,.26/camera.aspect-.39)
     break
    }
    case 'guitar':break
    case 'revo':
     move(.022,-.077,-.155,lift)
     pivot.rotation.x=.12+1.6*lift
     break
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
  if(strings.visible){
   strings.position.set(x*.68,-.236+.008*Math.sin(stride)*sway,-.51)
   pivot.position.copy(guitar.stroke()).multiplyScalar(.68).applyQuaternion(strings.quaternion).add(strings.position)
  }
  wrist.set(betting?.134:slot===0?.066:.014,gripY,.035).applyQuaternion(pivot.quaternion)
  cuff.position.copy(pivot.position).add(wrist)
  cuff.quaternion.setFromUnitVectors(up,elbow.set(x+(slot===4?.36:.12),-.33,-.05).sub(cuff.position).normalize())
  leftCuff.visible=betting
  if(betting){
   wrist.set(-.066,-.087,.049).add(tabletHand.position).applyQuaternion(pivot.quaternion)
   leftCuff.position.copy(pivot.position).add(wrist)
   leftCuff.quaternion.setFromUnitVectors(up,elbow.set(-x-.12,-.33,-.05).sub(leftCuff.position).normalize())
  }
  for(const {hand,sleeve,side} of gloves){
   hand.visible=sleeve.visible=revo.active
   if(!revo.active)continue
   const jab=revo.punch(a,side)
   hand.position.set(side*x*(.78-.57*jab),-.108+.052*jab,-.30-.32*jab)
   hand.rotation.set(1.38+.23*jab,side*.26,side*.18)
   sleeve.position.copy(hand.position)
   elbow.set(side*(x+.11),-.30,-.04).sub(hand.position)
   sleeve.scale.y=elbow.length()/.35
   sleeve.quaternion.setFromUnitVectors(up,elbow.normalize())
  }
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
