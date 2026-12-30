// Wind-up and total occupation of the character, in simulation seconds.
// Projectile flight is independent once the projectile leaves the hand.
const actionTimes={
 voice:[.13,.46],paint:[0,.59],camera:[.31,.65],beer:[.43,.94],
 phone:[0,0],coffee:[.68,.94],iqos:[.96,2.16],cheburek:[1.2,1.52],shawarma:[1.02,2.52],mud:[.86,1.22],spit:[.19,.47],jug:[1.1,4.1]
}
const casting=(()=>{
 let active=null,next=0
 function reset(){
  active=null;next=0
  coffeeCup.visible=thinJet.visible=heatStick.visible=false
  pastry.visible=false
  wrapMeal.visible=rearGas.visible=jug.visible=handMud.visible=false
  if(!rearSound.paused)rearSound.pause()
  breathCloud.visible=false
  for(const s of projectiles)s.visible=false
 }
 function step(dt,targets,release,busy){
  if(transport.locked){
   reset();battle.call=0;return
  }
  if(active&&active.time+1e-8>=active.duration)active=null
  const items=battle.items
  if(!active){
   for(let j=0;j<items.length;j++){
    const i=(next+j)%items.length,w=items[i],id=w.id
    if(w.time>1e-7||busy(id))continue
    const [,,base,,range]=arsenal.weapons[id]
    const target=targets.find(t=>t.dist<=range&&t.m.body.visible&&inArc(id,t))
    if(id==='coffee'){
     if(!battle.running||battle.coffee>0)continue
    }else if(!target)continue
    const [wind,duration]=actionTimes[id]
    active={id,time:0,wind,duration:id==='phone'?callDuration(w.rank):duration,
     target:target?.m,rank:w.rank,damage:battle.power(base,w.rank)*(1+runRules.boost()/100),pulses:0}
    next=(i+1)%items.length
    w.time=battle.cooldown(id)
    if(id==='coffee')sfx.play('drink',.7,1.3,.25)
    if(id==='phone')sfx.play('phone')
    if(id==='jug')sfx.play('drink',.85,.9)
    if(id==='shawarma'||id==='cheburek')sfx.play('bite',1,1,.28)
    if(id==='mud')sfx.play('scoop',.8,1,.36)
    if(id!=='phone'&&id!=='coffee')attacks++
    break
   }
  }
  for(const w of items)if(active?.id!=='jug'||w.id==='jug')w.time=Math.max(0,w.time-dt*(1+.09*districtRun.stat("tempo")))
  battle.call=0
  if(!active)return
  const a=active
  a.time=Math.min(a.duration,a.time+dt)
  if(a.id==='coffee'){
   if(!a.fired&&a.time+1e-8>=a.wind){
    a.fired=true;battle.coffee=coffeeDuration(a.rank)+.5
   }
  }else if(a.id==='phone'){
   battle.call=a.duration-a.time+dt
   battle.immune=Math.max(battle.immune,battle.call)
  }else if(a.id==='iqos'){
   if(!a.target.body.visible){active=null;return}
   while(a.pulses<6&&a.time+1e-8>=a.wind+.15+a.pulses*.2){
    release(a,targets);a.pulses++
   }
  }else if(a.id==='shawarma'){
   while(a.pulses<5&&a.time+1e-8>=a.wind+a.pulses*.3){
    if(!a.pulses)playRearGas()
    release(a,targets);a.pulses++
   }
  }else if(a.id==='jug'){
   // Twelve quarter-second pulses even when the frame rate varies.
   while(a.pulses<12&&a.time+1e-8>=a.wind+a.pulses*.25){
    if(a.pulses%4===0)sfx.play('belch',.7,.94-.04*(a.pulses/4))
    release(a,targets);a.pulses++
   }
  }else if(!a.fired&&a.time+1e-8>=a.wind){
   a.fired=true
   release(a,targets)
  }
 }
 function inArc(id,{m,dist}){
  if(id!=='iqos'&&id!=='jug'&&id!=='camera'&&id!=='shawarma')return true
  const q=m.body.position,p=hero.position,y=hero.rotation.y
  if(id==='iqos')return (p.x-q.x)*Math.sin(y)+(p.z-q.z)*Math.cos(y)>=0
  if(id==='shawarma')return (q.x-p.x)*Math.sin(y)+(q.z-p.z)*Math.cos(y)>=dist*.5
  return (p.x-q.x)*Math.sin(y)+(p.z-q.z)*Math.cos(y)>=dist*Math.cos((id==='jug'?42:50)*Math.PI/180)
 }
 return {reset,step,inArc,get current(){return active},get drinking(){return active?.id==='jug'}}
})()

const coffeeCup=group(right.hand,0,0,0)
{
 const sleeve=cloth(0xb22c22),rim=cloth(0xffefd5)
 make(coffeeCup,new T.CylinderGeometry(.044,.032,.118,32),sleeve)
 make(coffeeCup,new T.CylinderGeometry(.046,.046,.006,32),rim,0,.06,0)
 make(coffeeCup,new T.CylinderGeometry(.042,.042,.002,32),cloth(0x875338),0,.064,0)
 const c=document.createElement('canvas');c.width=256;c.height=100
 const ctx=c.getContext('2d')
 ctx.fillStyle='#b22c22';ctx.fillRect(0,0,256,100)
 ctx.font='italic 900 60px Arial';ctx.textAlign='center';ctx.fillStyle='#ffecb8'
 ctx.fillText('3 в 1',128,70)
 const map=new T.CanvasTexture(c);map.colorSpace=T.SRGBColorSpace
 const label=cloth(0xffffff,map)
 for(let i=0;i<3;i++)make(coffeeCup,new T.CylinderGeometry(.045,.04,.046,32,1,true,i*2*Math.PI/3,2*Math.PI/3),label,0,.026,0)
 grip(coffeeCup,.006,-.018,0,.04)
}
// Both views use the same pickup, hold and return phases.
function weaponMotion(a){
 const ease=(x,y)=>T.MathUtils.smoothstep(a.time,x,y)
 const hold=(up,down,end)=>ease(0,up)-ease(down,end)
 let lift=0
 switch(a.id){
  case 'coffee':lift=hold(.3,.68,.94);break
  case 'iqos':lift=hold(.29,.68,.96);break
  case 'cheburek':
  case 'shawarma':lift=hold(.35,.63,.98);break
  case 'jug':lift=hold(.4,.85,1.1);break
  case 'phone':lift=hold(.28,a.duration-.3,a.duration);break
  case 'voice':lift=hold(.13,.25,.46);break
 }
 const snap=ease(a.wind-.065,a.wind+.04)-ease(a.wind+.04,a.duration)
 return {ease,lift,snap}
}
function sipPose(lift){
 head.rotation.x+=.23*lift
 const rot=new T.Quaternion().setFromAxisAngle(new V(1,0,0),.1+1.35*lift)
 const mouth=new V(0,-.067,-.116).applyQuaternion(head.quaternion).add(head.position)
 const origin=new V(.16,.33,-.36).lerp(mouth.sub(new V(0,.064,-.034).applyQuaternion(rot)),lift)
 reachWrist(arm,right,1,new V(.027,-.018,.021).applyQuaternion(rot).add(origin))
 coffeeCup.quaternion.copy(arm.quaternion).multiply(right.elbow.quaternion).invert().multiply(rot)
 right.hand.worldToLocal(coffeeCup.position.copy(spine.localToWorld(origin)))
}
const coffeeDuration=rank=>3+.25*(rank-1)
const heatStick=group(right.hand,0,0,0)
{
 const tube=(r,y,h,c)=>make(heatStick,new T.CylinderGeometry(r,r,h,18),cloth(c),0,y,0)
 tube(.013,0,.115,0x263244)
 tube(.0135,.05,.024,0xb6ced4)
 tube(.007,.081,.038,0xfff1d7)
 tube(.0135,-.043,.005,0x72d9ec).material.emissive.setHex(0x398798)
 grip(heatStick,.006,-.005,0,.014)
}
const thinJet=new T.InstancedMesh(new T.IcosahedronGeometry(1,1),
 new T.MeshBasicMaterial({color:0xe0f3ff,transparent:true,opacity:.23,depthWrite:false}),108)
thinJet.frustumCulled=false;world.add(thinJet)
function steamPose(a,ease,lift){
 const target=a.target.body.position
 const local=hero.worldToLocal(target.clone())
 head.rotation.y+=T.MathUtils.clamp(Math.atan2(-local.x,-local.z),-1.08,1.08)*ease(.35,.91)
 head.rotation.x-=.1*lift
 if(heatStick.visible){
  const mouth=new V(0,-.067,-.116).applyQuaternion(head.quaternion).add(head.position)
  const rot=head.quaternion.clone().multiply(new T.Quaternion().setFromAxisAngle(new V(1,0,0),.22+1.08*lift))
  const origin=new V(.16,.33,-.36).lerp(mouth.sub(new V(0,.1,0).applyQuaternion(rot)),lift)
  reachWrist(arm,right,1,new V(.022,-.005,.018).applyQuaternion(rot).add(origin))
  heatStick.quaternion.copy(arm.quaternion).multiply(right.elbow.quaternion).invert().multiply(rot)
  right.hand.worldToLocal(heatStick.position.copy(spine.localToWorld(origin)))
 }
 if(a.time<a.wind||!a.target.body.visible)return
 const from=head.localToWorld(new V(0,-.067,-.116))
 const dest=target.clone()
 if(Math.hypot(local.x,local.z)>arsenal.weapons.iqos[4]||local.z>0||!clearPath(from,dest))return
 thinJet.visible=true
 const age=a.time-a.wind,dist=from.distanceTo(dest)
 const fade=Math.min(1,(a.duration-a.time)*6)
 const node=cloudNode
 for(let i=0;i<thinJet.count;i++){
  const t=(i/thinJet.count+age*1.35)%1
  const curl=t*(1-t)*.24
  node.position.lerpVectors(from,dest,t)
  node.position.x+=curl*Math.sin(t*23-age*9)
  node.position.z+=curl*Math.cos(t*19-age*10)
  node.position.y+=curl*(1+Math.sin(t*17-age*8))
  node.lookAt(dest)
  const r=(.016+.056*t)*(.93+.15*Math.sin(i*12+age*7))
  const scale=t<=age*7?fade:0
  node.scale.set(r,r,Math.max(r,dist*.013)).multiplyScalar(scale)
  node.updateMatrix();thinJet.setMatrixAt(i,node.matrix)
 }
 thinJet.instanceMatrix.needsUpdate=true
}
const wrapMeal=group(right.hand,0,0,0)
{
 const bread=cloth(0xe5b572),paper=cloth(0xf0eee4),stripe=cloth(0xaf4230)
 make(wrapMeal,new T.CylinderGeometry(.051,.042,.232,24),bread)
 make(wrapMeal,new T.CylinderGeometry(.05,.044,.143,24),paper,0,-.05,0)
 for(const y of [-.088,-.078,.011])make(wrapMeal,new T.CylinderGeometry(.051,.051,.007,24),stripe,0,y,0)
 const grill=cloth(0x9a5829)
 for(let i=0;i<6;i++)make(wrapMeal,new T.TorusGeometry(.049,.0025,6,16,1.3),grill,0,.048+i*.011,0).rotation.set(Math.PI/2,.27,i*1.9)
 const filling=[0x86a73d,0xc9472a,0x88502a,0xffe6ae].map(c=>cloth(c))
 for(let i=0;i<22;i++){
  const r=.038*Math.sqrt(i/22),a=i*2.4
  const piece=make(wrapMeal,new T.BoxGeometry(.016,.017,.024),filling[i%4],r*Math.sin(a),.117+.006*Math.cos(i),r*Math.cos(a))
  piece.rotation.set(a,.4*i,a*.3)
 }
 grip(wrapMeal,.006,-.025,0,.048)
}
const pastry=group(right.hand,0,0,0)
{
 const crust=cloth(0xe49a36),toast=cloth(0xb56321)
 // Half-moon pastry, crimped edge and fried blisters.
 const shape=new T.Shape()
 shape.absarc(-.046,.01,.111,-Math.PI/2,Math.PI/2,false)
 shape.closePath()
 make(pastry,new T.ExtrudeGeometry(shape,{depth:.026,bevelSize:.006,bevelThickness:.006,bevelSegments:3}),crust,0,0,-.013)
 oval(pastry,crust,-.001,.01,0,.052,.09,.033)
 for(let i=0;i<24;i++){
  const a=Math.PI*(i/23-.5)
  oval(pastry,toast,-.046+.108*Math.cos(a),.01+.108*Math.sin(a),0,.009,.009,.021)
 }
 for(let i=0;i<18;i++){
  const r=Math.sqrt((i+.5)/18),a=i*2.4
  for(const side of [-1,1])oval(pastry,i%3?crust:toast,.044*r*Math.cos(a),.01+.084*r*Math.sin(a),side*Math.max(.019,.032*Math.sqrt(1-r*r)),.008,.009,.005)
 }
 grip(pastry,0,-.025,0,.033)
}
const pastryTrap=(()=>{
 const pile=group(world,0,0,0),brown=cloth(0x753815)
 const points=[]
 for(let i=0;i<=80;i++){
  const t=i/80,r=.205*(1-t),angle=16*t
  points.push(new V(r*Math.cos(angle),.085+.315*t,r*Math.sin(angle)))
 }
 make(pile,new T.TubeGeometry(new T.CatmullRomCurve3(points),80,.096,10,false),brown)
 oval(pile,brown,0,.077,0,.28,.092,.28)
 const ring=make(pile,new T.RingGeometry(.36,.395,48),new T.MeshBasicMaterial({color:0xffb632,side:T.DoubleSide}),0,.024,0)
 ring.rotation.x=-Math.PI/2
 let age,damage
 function reset(){pile.visible=false}
 function place(amount){
  const p=hero.position,yaw=hero.rotation.y
  const x=p.x+.52*Math.sin(yaw),z=p.z+.52*Math.cos(yaw)
  const q=pile.position
  q.set(x,0,z)
  if(!free(x,z)||!clearPath(p,q))q.copy(p)
  q.y=footHeight(q.x,q.z)
  age=0;damage=amount;pile.visible=true
  pile.scale.setScalar(1)
  sfx.play('splash',.5,.75)
 }
 function step(dt,hit){
  if(!pile.visible)return
  age+=dt
  const pulse=.5+.5*Math.sin(10*age+6*age*age)
  pile.scale.y=1+.22*pulse
  ring.scale.setScalar(1+.22*pulse)
  ring.material.color.setHex(age>1.5?0xff4924:0xffb632)
  if(age+1e-8<2)return
  reset()
  const origin=pile.position.clone()
  origin.y+=.23
  const radius=arsenal.weapons.cheburek[4]
  for(const m of mobs){
   const q=m.body.position
   if(m.body.visible&&Math.hypot(q.x-origin.x,q.z-origin.z)<=radius&&clearPath(origin,q))
    hit(m,damage,brown.color,'cheburek')
  }
  for(let i=0;i<72;i++){
   const a=i*2.4,v=2+Math.random()*5
   drop(origin,brown.color,.034+Math.random()*.086,.85,new V(v*Math.sin(a),2+Math.random()*4,v*Math.cos(a)))
  }
  const volume=1/(1+.08*origin.distanceTo(hero.position))
  sfx.play('splash',volume,.54)
  sfx.play('splash',volume,.89,.075)
 }
 reset()
 return {place,step,reset,get active(){return pile.visible}}
})()
const rearGas=new T.InstancedMesh(new T.IcosahedronGeometry(1,1),
 new T.MeshBasicMaterial({color:0xb8bd49,transparent:true,opacity:.22,depthWrite:false}),80)
rearGas.frustumCulled=false;world.add(rearGas)
function eatPose(a,ease,lift){
 const chew=ease(.38,.47)-ease(.47,.59)
 head.rotation.x-=.21*lift+.085*chew
 const snack=a.id==='cheburek'
 const meal=snack?pastry:wrapMeal
 const push=ease(.85,1.13)-(snack?ease(1.2,1.52):ease(2.12,2.52))
 if(snack){
  pelvis.position.y-=.24*push
  for(const ankle of ankles)plantFoot(ankle,.24*push)
 }
 spine.rotation.x-=.29*push
 spine.rotation.z+=.075*push*Math.sin((a.time-a.wind)*Math.PI*2/.3)
 idleArm.rotation.z-=.46*push
 if(meal.visible){
  const rot=new T.Quaternion().setFromAxisAngle(new V(1,0,0),.18+.86*lift)
  const mouth=new V(0,-.067,-.116).applyQuaternion(head.quaternion).add(head.position)
  const origin=new V(.16,.29,-.32).lerp(mouth.sub(new V(0,.124,0).applyQuaternion(rot)),lift)
  reachWrist(arm,right,1,new V(.022,-.025,.018).applyQuaternion(rot).add(origin))
  meal.quaternion.copy(arm.quaternion).multiply(right.elbow.quaternion).invert().multiply(rot)
  right.hand.worldToLocal(meal.position.copy(spine.localToWorld(origin)))
 }
 if(!rearGas.visible)return
 const p=hero.position.clone(),yaw=hero.rotation.y
 p.y+=.88
 const age=a.time-a.wind
 for(let i=0;i<rearGas.count;i++){
  const t=(i/rearGas.count+age*1.6)%1,d=.18+t*4.6
  const angle=yaw+.96*Math.sin(i*9.38)
  cloudNode.position.set(p.x+d*Math.sin(angle),p.y+t*(.64*Math.cos(i*7.9)-.18),p.z+d*Math.cos(angle))
  const size=(.07+t*.55)*(1-t**6)*Math.min(1,(a.duration-a.time)*4)
  cloudNode.scale.setScalar(t<age*2.8&&clearPath(p,cloudNode.position)?size:0)
  cloudNode.updateMatrix();rearGas.setMatrixAt(i,cloudNode.matrix)
 }
 rearGas.instanceMatrix.needsUpdate=true
}
const jug=group(right.hand,0,0,0)
const jugProfile=[[0,-.183],[.059,-.183],[.069,-.168],[.069,-.14],[.066,-.135],[.069,-.13],[.069,.052],[.066,.061],[.069,.068],[.063,.093],[.047,.118],[.019,.143],[.016,.158],[.019,.162],[.019,.17],[.012,.17],[.012,.155]]
make(jug,new T.LatheGeometry(jugProfile.map(([x,y])=>new T.Vector2(x,y)),48),amberGlass)
{
 const c=document.createElement('canvas'),g=c.getContext('2d')
 c.width=768;c.height=240
 g.fillStyle='#bc8b3a';g.fillRect(0,0,768,240)
 g.fillStyle='#23352e';g.fillRect(0,9,768,222)
 g.textAlign='center';g.fillStyle='#ffde9a'
 for(const x of [0,384,768]){
  g.font='bold 92px Georgia';g.fillText('1715',x,124)
  g.font='bold 50px Arial';g.fillText('3 Л',x,194)
 }
 const map=new T.CanvasTexture(c);map.colorSpace=T.SRGBColorSpace
 make(jug,new T.CylinderGeometry(.07,.07,.131,48,1,true),cloth(0xffffff,map),0,-.045,0)
 grip(jug,.004,.137,0,.026)
}
const handMud=group(right.hand,0,0,0)
const earth=cloth(0x573729)
for(let i=0;i<11;i++)oval(handMud,earth,.039*Math.sin(4*i),.024*Math.sin(i),.03*Math.cos(i*4),.038,.033,.039)
const mudBall=handMud.clone()
grip(handMud,0,0,0,.035)
const spitBall=group(world,0,0,0)
const saliva=cloth(0xbdebd8)
saliva.roughness=.08
oval(spitBall,saliva,0,0,0,.051,.05,.106)
for(let i=1;i<=5;i++)oval(spitBall,saliva,.022*Math.sin(i),.009*i,-.063*i,.022/i,.026/i,.052/i)
world.add(mudBall)
const projectiles=[mudBall,spitBall]
const breathCloud=new T.InstancedMesh(new T.IcosahedronGeometry(1,1),
 new T.MeshBasicMaterial({color:0xc2cb73,transparent:true,opacity:.16,depthWrite:false}),96)
breathCloud.frustumCulled=false;world.add(breathCloud)
casting.reset()

const cloudNode=new T.Object3D()
function actionPose(){
 const a=casting.current
 if(!a)return
 const {ease,lift,snap}=weaponMotion(a)
 if(a.id==='coffee')sipPose(lift)
 else if(a.id==='iqos')steamPose(a,ease,lift)
 else if(a.id==='shawarma'||a.id==='cheburek')eatPose(a,ease,lift)
 else if(a.id==='voice'){
  spine.rotation.x-=.19*snap
  head.rotation.x+=.12*lift
  const cheek=new V(.115,-.09,-.13).applyQuaternion(head.quaternion).add(head.position)
  reachWrist(arm,right,1,new V(.25,-.16,-.18).lerp(cheek,lift))
  idleArm.rotation.z-=.36*snap
 }else if(a.id==='spit'){
  const wind=ease(0,.12)-ease(.12,.23)
  head.rotation.x+=.19*wind-.15*snap
  spine.rotation.x+=(.1*wind-.17*snap)
  spine.rotation.y+=.14*(wind-snap)
  idleArm.rotation.x-=.43*snap
  arm.rotation.z+=.3*wind
 }else if(a.id==='paint'||a.id==='beer'){
  const peak=a.id==='paint'?.23:a.wind
  const twist=ease(0,peak-.09)-2*ease(peak-.09,peak+.06)+ease(peak+.06,a.duration)
  spine.rotation.y-=.21*twist
  idleArm.rotation.x+=.45*twist
 }
 else if(a.id==='mud'){
  const bend=ease(0,.34)-ease(.43,.75)
  const snap=ease(.67,.87)-ease(.9,1.22)
  const lift=ease(.39,.7)-ease(.7,.88)
  pelvis.position.y-=.406*bend
  for(const ankle of ankles)plantFoot(ankle,.406*bend)
  spine.rotation.x-=1.29*bend
  head.rotation.x+=.38*bend
  arm.rotation.set(.36+.92*bend+.37*lift+1.39*snap,-.45*lift,.16+.49*lift)
  right.elbow.rotation.x=.21+2.05*lift
 }else if(a.id==='jug'){
  const pulse=(ease(1.1,1.23)-ease(3.88,4.1))*(.12+.05*Math.cos(8*Math.PI*(a.time-a.wind)))
  spine.rotation.x-=pulse
  head.rotation.x+=pulse*.6
  if(jug.visible){
   head.rotation.x+=.34*lift
   const mouth=new V(0,-.067,-.116).applyQuaternion(head.quaternion).add(head.position)
   const tilt=.18+1.91*lift
   const rot=new T.Quaternion().setFromAxisAngle(new V(1,0,0),tilt)
   const origin=new V(.14,.37,-.34).lerp(mouth.clone().sub(new V(0,.17,0).applyQuaternion(rot)),lift)
   reachWrist(arm,right,1,new V(.04,.119,.018).applyQuaternion(rot).add(origin))
   jug.quaternion.copy(arm.quaternion).multiply(right.elbow.quaternion).invert().multiply(rot)
   right.hand.worldToLocal(jug.position.copy(spine.localToWorld(origin)))
  }
  if(breathCloud.visible){
   const p=head.localToWorld(new V(0,-.067,-.116)),y=hero.rotation.y
   const node=cloudNode
   for(let i=0;i<96;i++){
    const t=(i/96+(a.time-a.wind)*1.75)%1
    const d=t*6,theta=y+.68*Math.sin(i*12.32+a.time*2)
    node.position.set(p.x-d*Math.sin(theta),p.y+t*(1.12*Math.cos(i*7.9)-.5),p.z-d*Math.cos(theta))
    node.scale.setScalar((.04+t*.53)*(1-t**4))
    if(!clearPath(p,node.position))node.scale.setScalar(0)
    node.updateMatrix();breathCloud.setMatrixAt(i,node.matrix)
   }
   breathCloud.instanceMatrix.needsUpdate=true
  }
 }
}
