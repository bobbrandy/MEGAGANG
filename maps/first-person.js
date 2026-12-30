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
  model.position.set(0,0,0)
  model.rotation.set(0,0,0)
  return model
 })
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
 const destination=new V()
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
  drink.visible=revo.can.visible
  pivot.visible=cuff.visible=!revo.active
  knuckles.visible=slot<0&&!drink.visible
  palm.position.x=slot===0?.077:.014
  stride+=speed*dt*2.7
  sway+=(speed/6.8-sway)*(1-Math.exp(-dt*12))
  const x=Math.min(.21,.158*camera.aspect)
  pivot.position.set(x+.013*sway*Math.sin(stride),-.158+.009*sway*Math.cos(2*stride)+.003*Math.sin(t*.003),-.425)
  pivot.rotation.set(-.13,-.12,slot===1?.21:.07)
  const a=casting.current
  if(slot===0){
   const raise=handCamera.userData.raise||0,kick=flash.emissive.r/6
   pivot.position.lerp(destination.set(0,-.074,-.295),raise)
   pivot.position.z+=.027*kick
   pivot.rotation.set(.12*kick,-.12*(1-raise),.07*(1-raise))
  }
  if(slot===1)bristles.morphTargetInfluences[0]=brush.bundle.morphTargetInfluences[0]
  if(a){
   const {ease,lift,snap}=weaponMotion(a)
   const move=(dx,y,z,amount)=>pivot.position.lerp(destination.set(dx,y,z),amount)
   switch(a.id){
    case 'paint':{
     const wind=ease(0,.137)-ease(.137,.239)
     const sweep=ease(.137,.356)-ease(.356,.59)
     move(x+.032,-.09,-.34,wind)
     move(-.075,-.13,-.54,sweep)
     pivot.rotation.set(-.13+.84*wind-1.17*sweep,-.12+.6*sweep,.21-.66*wind+.9*sweep)
     break
    }
    case 'beer':
    case 'mud':{
     if(a.id==='mud')pivot.position.y-=.24*(ease(0,.34)-ease(.43,.7))
     const wind=ease(a.id==='mud'?.45:0,a.wind-.135)-ease(a.wind-.135,a.wind)
     const cast=ease(a.wind-.135,a.wind)-ease(a.wind+.06,a.duration)
     move(x+.025,-.054,-.32,wind)
     move(.026,-.074,-.64,cast)
     pivot.rotation.set(-.13+.87*wind-.86*cast,.32*cast,-.45*wind+.31*cast)
     break
    }
    case 'phone':
     move(x*.88,.013,-.254,lift)
     pivot.rotation.set(-.24+.32*lift,1.35-.89*lift,-.21*lift)
     break
    case 'jug':
     move(.04,-.09,-.26,lift)
     pivot.rotation.x=.15+1.94*lift
     break
    case 'revo':
     move(.022,-.077,-.155,lift)
     pivot.rotation.x=.12+1.6*lift
     break
    case 'coffee':
     move(.018,-.073,-.127,lift)
     pivot.rotation.x=.1+1.35*lift
     break
    case 'iqos':
     move(.024,-.085,-.146,lift)
     pivot.rotation.x=.22+1.08*lift
     break
    case 'shawarma':
     move(.028,-.147,-.157,lift)
     pivot.rotation.x=.14+1.01*lift+.13*(ease(.38,.47)-ease(.47,.59))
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
  wrist.set(slot===0?.066:.014,0,.035).applyQuaternion(pivot.quaternion)
  cuff.position.copy(pivot.position).add(wrist)
  cuff.quaternion.setFromUnitVectors(up,elbow.set(x+.12,-.33,-.05).sub(cuff.position).normalize())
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
