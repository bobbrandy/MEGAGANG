// The cast owns both the takeover and protection. Pauses freeze its clock.
const revo=(()=>{
 const can=group(right.hand,0,0,0)
 const metal=new T.MeshStandardMaterial({color:0xcdd4da,metalness:.48,roughness:.27})
 const ink=cloth(0x191521)
 const shell=new T.BufferGeometry()
 shell.setAttribute('position',new T.Float32BufferAttribute(revoShell.points,3))
 shell.setIndex(revoShell.faces)
 shell.computeVertexNormals()
 make(can,shell,metal)
 const wrap=instrumentMap(1024,768,g=>{
  g.fillStyle='#cc1023';g.fillRect(0,0,1024,768)
  for(const x of [256,768]){
   g.save();g.translate(x,230);g.rotate(-.16)
   g.fillStyle='#191523'
   g.beginPath();g.moveTo(-235,-520);g.lineTo(84,-140);g.lineTo(236,-195)
   g.lineTo(115,80);g.lineTo(247,510);g.lineTo(-205,110);g.closePath();g.fill()
   g.textAlign='center';g.fillStyle='#fff5de';g.font='italic 900 142px Arial'
   g.fillText('REVO',0,35,310)
   g.font='bold 34px Arial';g.fillText('Е Н Е Р Г І Я',0,100)
   g.fillStyle='#ffc142';g.fillRect(-120,126,240,7);g.restore()
  }
 })
 make(can,new T.CylinderGeometry(.0331,.0331,.143,48,1,true,Math.PI/2+.26),cloth(0xffffff,wrap))
 oval(can,ink,0,.083,-.012,.011,.0007,.008)
 make(can,new T.TorusGeometry(.006,.002,6,20),metal,0,.084,.004).rotation.x=Math.PI/2
 grip(can,0,-.03,0,.033)
 const fists=[fist(left.elbow,flesh,-1,true),fist(right.elbow,flesh,1,true)]
 const tinted=new WeakMap(),original=new Map()
 const red=new T.Color(0xff2914)
 function tint(material){
  if(!material.color)return material
  if(!tinted.has(material)){
   const hot=material.clone()
   hot.color.setHex(0xff3322)
   if(hot.emissive)hot.emissive.setHex(0x790900)
   tinted.set(material,hot)
  }
  return tinted.get(material)
 }
 function reset(){
  can.visible=false
  for(const hand of fists)hand.visible=false
  for(const [mesh,material] of original)mesh.material=material
  original.clear()
 }
 reset()
 function fighting(a){return a?.id==='revo'&&a.time>=a.wind&&a.time<a.duration}
 // Never prefer a distant boss to a closer opponent. Recheck after each knockout.
 function nearest(){
  const p=hero.position
  let best=null,range=arsenal.weapons.revo[4]
  for(const m of mobs.concat(onlineCity.targets)){
   if(!m.body.visible||m.hp<=0)continue
   const q=m.body.position,d=Math.hypot(q.x-p.x,q.z-p.z)
   if(d<=range&&clearPath(p,q)){range=d;best=m}
  }
  return best
 }
 function chase(dt){
  const m=nearest()
  if(!m)return 0
  const p=hero.position,q=m.body.position
  const angle=Math.atan2(q.x-p.x,p.z-q.z)-yaw
  const turn=Math.atan2(Math.sin(angle),Math.cos(angle))
  yaw+=T.MathUtils.clamp(turn,-12*dt,12*dt)
  pitch+=(.08-pitch)*(1-Math.exp(-dt*10))
  if(Math.abs(turn)>12*dt+.45)return 0
  return Math.min(7.5*dt,Math.max(0,Math.hypot(q.x-p.x,q.z-p.z)-.84))
 }
 const interval=.32,contact=.135
 function step(a,release){
  if(!fighting(a))return
  const m=nearest()
  if(!m){a.time=a.duration;return}
  const p=hero.position,q=m.body.position
  const dx=q.x-p.x,dz=q.z-p.z,d=Math.hypot(dx,dz)
  const facing=dx*Math.sin(yaw)-dz*Math.cos(yaw)
  const close=d<=1.28&&battle.air<1.25&&(battle.demo||facing>=.7*d)
  if(a.start===undefined&&close)a.start=a.time
  if(a.start===undefined)return
  const age=a.time-a.start
  if(!a.connected&&age>=contact){
   a.connected=true
   if(close){
    a.target=m
    release(a)
    sfx.play('punch',.76,a.pulses%2 ? 1.12 : .91)
   }
  }
  if(age>=interval){
   a.pulses++;a.connected=false
   a.start=close?a.start+interval:undefined
  }
 }
 function punch(a,side){
  if(a.start===undefined||side!==(a.pulses%2?-1:1))return 0
  const age=a.time-a.start
  return T.MathUtils.smoothstep(age,0,contact)-T.MathUtils.smoothstep(age,contact,interval)
 }
 function pose(a){
  const rage=fighting(a)
  can.visible=!rage
  for(const part of right.hand.userData.relaxed)part.visible=false
  if(!rage){
   const lift=weaponMotion(a).lift
   head.rotation.x+=.26*lift
   const rot=new T.Quaternion().setFromAxisAngle(new V(1,0,0),.12+1.6*lift)
   const mouth=new V(0,-.067,-.116).applyQuaternion(head.quaternion).add(head.position)
   const origin=new V(.2,.34,-.35).lerp(mouth.sub(new V(0,.083,-.012).applyQuaternion(rot)),lift)
   reachWrist(arm,right,1,new V(.027,-.03,.021).applyQuaternion(rot).add(origin))
   can.quaternion.copy(arm.quaternion).multiply(right.elbow.quaternion).invert().multiply(rot)
   right.hand.worldToLocal(can.position.copy(spine.localToWorld(origin)))
   return
  }
  for(const part of left.hand.userData.relaxed)part.visible=false
  for(const hand of fists)hand.visible=true
  if(!original.size)turnRoot.traverseVisible(mesh=>{
   if(!mesh.isMesh||!mesh.material)return
   const mat=mesh.material
   original.set(mesh,mat)
   mesh.material=Array.isArray(mat)?mat.map(tint):tint(mat)
  })
  const swing=punch(a,1)-punch(a,-1)
  spine.rotation.y+=.36*swing
  spine.rotation.x-=.12+.1*Math.abs(swing)
  head.rotation.y-=.32*swing
  for(const side of [-1,1]){
   const t=punch(a,side)
   reachWrist(side===1?arm:idleArm,side===1?right:left,side,
    new V(side*(.164-.105*t),.59-.105*t,-.245-.322*t))
  }
 }
 return {can,reset,step,pose,chase,punch,red,get active(){return fighting(casting.current)}}
})()
