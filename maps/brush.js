// The shoulder turns independently of movement so Nikita can strafe.
const arm=new T.Bone()
hero.add(arm)
arm.position.set(.205,1.397,0)
function part(parent,x,y,z,w,h,d,color){
 return mesh(new T.BoxGeometry(w,h,d),color,x,y,z,parent)
}
const right=sleeve(arm)
right.elbow.rotation.x=1.48
const {brush,tip,handCamera,flash}=equipment(right.hand)
const kit=fieldBag()
const waveKinds=['alt','vape','office','dog','rocker','shawarma','grandma','dealer','addict',null]
const waveNames=['Альтушки','Вейпери','Офісні працівники','Вівчарки','Рокери','Шаурмісти','Бабусі','Дилери','Залежні','Хулігани']
function streetRig(kind,slot){
 return kind==='dog'?streetDog():hooligan(slot%5,false,kind)
}
const streetCrew=Array.from({length:10},(_,slot)=>({...streetRig(waveKinds[0],slot),slot}))
const leader={...hooligan(2,true),boss:true,slot:0,maxHp:150}
const mobs=[...streetCrew,leader]
function retireStreetBody(body){
  body.removeFromParent()
  body.traverse(o=>{
   o.geometry?.dispose()
   o.skeleton?.dispose()
   if(o.material)for(const mat of [o.material].flat())mat.dispose()
  })
}
function changeStreetWave(wave){
 const kind=waveKinds[wave.index%waveKinds.length]
 for(const old of streetCrew){
  old.guard()
  old.body.visible=false
  old.delay=0;old.relocating=false
  const slot=old.slot
  if(slot>=wave.count||old.kind===kind)continue
  // Leave old targets hidden so in-flight attacks cannot hit the next wave.
  retireStreetBody(old.body)
  const next={...streetRig(kind,slot),slot,delay:0,relocating:false}
  next.body.visible=false
  streetCrew[slot]=mobs[slot]=next
 }
}
let spawnNumber=0
function spawn(m,relocate=false){
 const p=hero.position,wave=battle.wave
 const first=battle.elapsed<.1
 const bearing=tutorial.active?(m.slot-.5)*.54:first?(m.slot-1.5)*.4:m.boss ? 0.34 : (Math.random()-.5)*(wave.count<6?3.4:6.28)
 for(let j=0;j<36;j++){
  const angle=yaw+bearing+j*2.4,r=tutorial.active?Math.max(1.8,7-j*.25):j>24?5:8+Math.random()*5
  const x=p.x+Math.sin(angle)*r,z=p.z-Math.cos(angle)*r
  if(!free(x,z)||!clearPath(p,new V(x,p.y,z)))continue
  m.guard()
  m.body.position.set(x,footHeight(x,z)+.9*m.body.scale.y,z)
  m.body.visible=true;m.flash=0;m.stuck=0;m.skin.material.color.setHex(m.base)
  if(!relocate){
   m.spawn=++spawnNumber
   m.elite=!m.boss&&battle.elapsed>=30&&Math.random()<.12
   m.hp=m.boss?m.maxHp:Math.ceil(wave.hp*(m.elite?1.8:1))
   m.xp=m.elite?3:wave.xp
  }
  m.relocating=false
  return
 }
 m.body.visible=false;m.delay=.6;m.relocating=relocate
}
const drops=Array.from({length:90},()=>Object.assign(new T.Object3D(),{color:new T.Color(),visible:false}))
const splashBatch=new T.InstancedMesh(new T.SphereGeometry(1,8,6),cloth(0xffffff),drops.length)
splashBatch.material.roughness=.26
splashBatch.instanceMatrix.setUsage(T.DynamicDrawUsage)
splashBatch.frustumCulled=false
splashBatch.count=0
world.add(splashBatch)
let cursor=0
function drop(pos,color,size,life,velocity=new T.Vector3()){
 const d=drops[cursor++%drops.length]
 d.position.copy(pos);d.color.copy(color).multiplyScalar(.89);d.scale.setScalar(size)
 d.visible=true;d.life=life;d.velocity=velocity;d.size=size
}
const shot=mesh(new T.SphereGeometry(.123,18,12),0xffffff,0,0,0)
shot.material=cloth(0xffffff)
shot.material.roughness=.21
shot.material.emissiveIntensity=.08
function clearPath(from,to){
 const n=Math.ceil(from.distanceTo(to)*2)
 for(let i=1;i<n;i++){
  const x=from.x+(to.x-from.x)*i/n,z=from.z+(to.z-from.z)*i/n
  if(insideWall(x,z))return false
 }
 return true
}
const combatFX=(()=>{
 const effects=impacts()
 const words=['ФАКТ!','ПОМИЛКА!','ДЕ ДАНІ?'].map(text=>{
  const c=document.createElement('canvas'),ctx=c.getContext('2d')
  c.width=768;c.height=160
  ctx.font='600 92px Arial';ctx.textAlign='center';ctx.lineJoin='round'
  ctx.shadowBlur=12;ctx.shadowColor='#080c0e';ctx.lineWidth=3;ctx.strokeStyle='#17212199';ctx.strokeText(text,384,116,726)
  ctx.fillStyle='#f4e5c4';ctx.fillText(text,384,116,726)
  const map=new T.CanvasTexture(c);map.colorSpace=T.SRGBColorSpace
  return map
 })
 const word=group(world,0,0,0)
 const caption=new T.Sprite(new T.SpriteMaterial({map:words[0],depthWrite:false}))
 caption.scale.set(1.65,.345,1)
 word.add(caption)
 const waves=group(word,0,0,0)
 mountWeapon(waves,'voice')
 waves.scale.set(4,2,1)
 const effectScale=[]
 const foam=new T.Color(0xc9cf78)
 const spark=new T.SpotLight(0xfff7ea,0,7,T.MathUtils.degToRad(50),.45,1.6)
 world.add(spark,spark.target)
 let vocalAge=1
 let throwAge=1,throwPhase=1
 let exposure=0,age=1,hue=0,pending=null
 function reset(){
  sfx.stop()
  guitar.wave.visible=false
  deskMode.reset()
  casting.reset()
  pastryTrap.reset()
  vocalAge=1;speech.value=0
  throwAge=throwPhase=1;thrown.visible=false
  brokenGlass.reset()
  effects.reset()
  flash.emissive.setScalar(0)
  handCamera.userData.display(0,0)
  transport.reset()
  battle.reset()
  handCamera.userData.raise=0
  recoil.time=0
  const initial=Math.ceil(battle.wave.count*onlineCity.spawnScale())
  changeStreetWave(battle.wave)
  for(const m of mobs){
   m.guard();m.body.visible=false;m.hp=m.maxHp??0;m.delay=0;m.relocating=false
   if(!m.boss&&m.slot<initial)spawn(m)
  }
  splashBatch.count=0
  for(const d of drops)d.visible=false
  for(const o of [shot,word])o.visible=false; spark.intensity=0
  pending=shot.target=word.target=null;exposure=0;age=1
 }
 function wound(m,damage){
  if((m.hp-=damage)<=1e-6){m.collapse();m.delay=tutorial.active?Infinity:3;battle.kill(m)}
 }
 function hit(m,damage,color,id){
  const q=m.body.position
  if(!m.body.visible||m.remote&&!m.canHit)return
  // The flash rewards turning to face the boss at short range.
  if(id==='camera'&&m.boss)damage*=1.5
  const dealt=Math.min(m.hp,damage)
  if(id!=='thorns')roles.leech(dealt)
  battle.damageByWeapon[id]=(battle.damageByWeapon[id]||0)+dealt
  if(!battle.demo)battle.damageAt(q,dealt,color)
  m.flash=.25
  const isPaint=color===shot.material.color
  effects.emit(q,color,isPaint)
  if(color===ice)m.skin.material.color.lerp(ice,.35)
  if(isPaint)m.stain(color)
  if(isPaint){
   const splash=q.clone().add(new V(.16*Math.sin(m.body.rotation.y),.15,.16*Math.cos(m.body.rotation.y)))
   for(let i=0;i<31;i++)drop(splash,color,.005+Math.random()**2*.023,.52,new V(Math.random()*7-3.5,Math.random()*5.4-1.7,Math.random()*7-3.5))
  }
  if(m.remote)onlineCity.hit(m,damage,id)
  else wound(m,damage)
 }
 function launch(obj,m,origin,damage,weapon){
  sfx.play(weapon)
  onlineCity.launch(weapon,origin,m.body.position,weapon==='voice'?words.indexOf(caption.material.map):weapon==='paint'?shot.material.color.getHex():0)
  obj.weapon=weapon
  obj.target=m;obj.damage=damage;obj.position.copy(origin);obj.visible=true
 }
 function fly(obj,dt,speed,color){
  if(!obj.visible)return
  const m=obj.target,q=m.body.position,delta=q.clone().sub(obj.position)
  const arrived=delta.length()<=dt*speed+.55
  const next=arrived?q:obj.position.clone().addScaledVector(delta.normalize(),dt*speed)
  if(!m.body.visible||!clearPath(obj.position,next))obj.visible=false
  else if(arrived){sfx.impact(obj.weapon,q.distanceTo(hero.position));hit(m,obj.damage,color,obj.weapon);obj.visible=false}
  else{
   if(obj===shot){
    obj.lookAt(q);obj.scale.set(.49,.54,1.68)
    for(let k=0;k<6;k++){
     const v=delta.clone().multiplyScalar(3+Math.random()*8)
     v.x+=Math.random()-.5;v.y+=Math.random()-.3;v.z+=Math.random()-.5
     drop(obj.position.clone().lerp(next,k/6),color,.008+.021*Math.random(),.13,v)
    }
   }
   obj.position.copy(next)
  }
 }
 const gold=new T.Color(0xe0c694),ice=new T.Color(0xe9f3ff)
 // Negative time is the wind-up during the existing cooldown.
 function throwPose(t=throwPhase){
  const ease=(a,b)=>T.MathUtils.smoothstep(t,a,b)
  const lift=ease(-.43,-.14),snap=ease(-.14,.026),fall=ease(.01,.21),recover=ease(.18,.5)
  const shoulder=.45+.21*lift+1.23*snap-1.42*fall-.02*recover
  const elbow=1.48+1.03*lift-2.27*snap+.32*fall+.92*recover
  arm.rotation.set(shoulder,-.74*lift+.77*snap+.46*fall-.49*recover,.12+.7*lift-.73*snap+.03*fall,'YXZ')
  right.elbow.rotation.set(elbow,0,0)
  bottle.rotation.set(-shoulder-elbow+.84*lift-1.21*snap+.37*recover,0,-.26*lift+.26*snap)
 }
 // The tip faces forward at release. The forearm continues across the body afterwards.
 function paintPose(){
  const wind=T.MathUtils.smoothstep(age,0,.137)
  const cast=T.MathUtils.smoothstep(age,.137,.239)
  const finish=T.MathUtils.smoothstep(age,.23,.356)
  const rest=T.MathUtils.smoothstep(age,.335,.61)
  const w=wind-rest,c=cast-rest,f=finish-rest
  brush.bundle.morphTargetInfluences[0]=4*(cast*(1-cast)-.38*wind*(1-wind)-.48*finish*(1-finish))
  const shoulder=.47+.42*w+.68*c-.8*f
  const bend=1.48+.65*w-1.72*c+.44*f
  arm.rotation.set(shoulder,-.51*w+.53*c+.47*f,.15+.17*w-.22*c,'YXZ')
  right.elbow.rotation.set(bend,0,0)
  brush.rotation.set(-shoulder-bend+.09+.92*w-2.27*c-.51*f,0,-.12+.31*w-.36*c)
 }
 function step(dt){
  vocalAge+=dt
  throwAge+=dt;throwPhase=throwAge
  brokenGlass.step(dt)
  effects.step(dt)
  const p=hero.position
  if(transport.locked){
   pending=null;age=1;exposure=0
   thrown.visible=shot.visible=word.visible=guitar.wave.visible=false
  }
  age+=dt
  const targets=[]
  const scale=onlineCity.spawnScale()
  // Count survivors regardless of slot. Closing in never removes a live enemy.
  const limit=Math.ceil(battle.wave.count*scale)
  let living=0
  for(const m of streetCrew)if(m.body.visible)living++
  for(const m of mobs){
   const q=m.body.position
   m.settle(dt)
   if(transport.locked)continue
   if(!m.body.visible){
    if(!scale)continue
    if(m.boss?battle.elapsed<battle.nextBoss:m.slot>=battle.wave.count||living>=limit)continue
    if((m.delay-=dt*scale)<=0){
     spawn(m,m.relocating)
     if(!m.boss&&m.body.visible)living++
    }
    continue
   }
   const dist=Math.hypot(p.x-q.x,p.z-q.z)
   if(dist>40){if(scale)spawn(m,true);continue}
   m.body.rotation.y=Math.atan2(p.x-q.x,p.z-q.z)
   const visible=dist<=23&&clearPath(p,q)
   const speed=m.boss?battle.wave.speed+.63:battle.wave.speed*(m.elite?1.18:1)*(m.kind==='dog'?1.44:streetTypes[m.kind]?.[4]??1)
   if(visible&&dist<=1.12&&battle.air<1.25&&battle.call&&battle.elapsed>=battle.blockReady){
    battle.pendingXp+=battle.wave.xp
    battle.blockReady=battle.elapsed+1.5
   }
   if(visible&&dist<=1.12&&battle.air<1.25&&!battle.call&&battle.immune<=0){
    m.strike(dist)
    recoil.time=.34
    recoil.direction.set(p.x-q.x,0,p.z-q.z).normalize()
    const reflected=battle.contact(m.boss?battle.wave.damage+7:Math.round(battle.wave.damage*(m.elite?1.3:1)))
    if(reflected){hit(m,reflected,gold,'thorns');if(!m.body.visible)continue}
   }
   const contactIn=visible?Math.max(battle.immune,(dist-1.12)/speed):Infinity
   m.flash-=dt
   let travelSpeed=0
   if(m.flash<=0)m.skin.material.color.setHex(m.elite?0xd07918:m.base)
   if(dist>1&&!battle.demo){
    const x=q.x+(p.x-q.x)*dt*speed/dist,z=q.z+(p.z-q.z)*dt*speed/dist
    if(free(x,z)){
     q.set(x,footHeight(x,z)+.9*m.body.scale.y,z);m.stuck=0;travelSpeed=speed
    }else if(scale&&(m.stuck+=dt)>2){spawn(m,true);continue}
   }
   m.walk(dt,travelSpeed>0,contactIn,dist,travelSpeed)
   if(visible)targets.push({m,dist})
  }
  if(!transport.locked)for(const m of onlineCity.targets){
   const q=m.body.position,dist=Math.hypot(p.x-q.x,p.z-q.z)
   if(m.body.visible&&dist<=23&&clearPath(p,q))targets.push({m,dist:cityRaids.some(raid=>m===raid.target)?Math.max(0,dist-2):dist})
  }
  const priority=m=>m.boss?0:1
  targets.sort((a,b)=>priority(a.m)-priority(b.m)||a.dist-b.dist)
  exposure=Math.max(0,exposure-dt)
  if(!transport.locked)roles.step(dt,targets,hit,gold)
  pastryTrap.step(dt,hit)
  deskMode.step(dt,targets,hit)
  casting.step(dt,targets,({id,target,damage})=>{
   if(id==='cheburek'){pastryTrap.place(damage);return}
   if(id==='revo'){hit(target,damage,revo.red,id);return}
   const range=arsenal.weapons[id][4]
   const eligible=targets.filter(t=>t.dist<=range&&t.m.body.visible&&casting.inArc(id,t))
   if(id==='iqos'){
    if(eligible.some(t=>t.m===target)&&clearPath(head.localToWorld(new V(0,-.067,-.116)),target.body.position))
     hit(target,damage,thinJet.material.color,id)
    return
   }
   const m=eligible.find(t=>t.m===target)?.m||eligible[0]?.m
   if(id==='camera'||id==='jug'||id==='shawarma'){
    if(id==='camera'){
     sfx.play('camera')
     exposure=.22
     spark.target.position.set(p.x-5*Math.sin(hero.rotation.y),p.y+1,p.z-5*Math.cos(hero.rotation.y))
    }
    for(const t of eligible)hit(t.m,damage,id==='camera'?ice:id==='shawarma'?rearGas.material.color:foam,id)
   }else if(!m)return
   else if(id==='guitar'){
    launch(guitar.wave,m,guitar.instrument.localToWorld(new V(0,0,-.05)),damage,id)
    guitar.wave.speed=Math.min(14,guitar.wave.position.distanceTo(m.body.position)/.19)
   }else if(id==='mud'||id==='spit'){
    const obj=id==='mud'?mudBall:spitBall
    const origin=id==='mud'?right.hand.getWorldPosition(new V()):head.localToWorld(new V(0,-.067,-.116))
    launch(obj,m,origin,damage,id)
    obj.start=origin.clone();obj.age=0;obj.duration=Math.max(.08,origin.distanceTo(m.body.position)/(id==='mud'?17:24))
   }else if(id==='beer'){
    throwAge=throwPhase=0
    throwPose(0)
    launch(thrown,m,bottle.getWorldPosition(new V()),damage,id)
    thrown.origin=thrown.position.clone()
    thrown.duration=Math.max(.24,thrown.origin.distanceTo(m.body.position)/16)
    bottle.getWorldQuaternion(thrown.quaternion)
    thrown.axis=new V().subVectors(m.body.position,thrown.origin).cross(new V(0,1,0)).normalize()
   }else if(id==='voice'){
    caption.material.map=words[Math.floor(Math.random()*words.length)]
    vocalAge=0
    launch(word,m,head.localToWorld(new V(0,-.067,-.116)),damage,id)
   }else if(id==='paint'){
    pending={m,damage};age=0
    hue=(hue+.15+Math.random()*.7)%1
    tip.material.color.setHSL(hue,.66,.42,T.SRGBColorSpace)
   }
  },id=>({guitar:guitar.wave.visible,cheburek:pastryTrap.active,voice:word.visible,paint:shot.visible||pending,beer:thrown.visible,mud:mudBall.visible,spit:spitBall.visible})[id])
  const action=casting.current,id=action?.id
  const prepare=id==='camera'&&!action.fired
  if(id==='beer'&&!action.fired)throwPhase=action.time-action.wind
  thinJet.visible=false
  trading.tablet.visible=id==='crypto'
  coffeeCup.visible=id==='coffee'
  heatStick.visible=id==='iqos'&&action.time<action.wind
  pastry.visible=id==='cheburek'&&action.time<.98
  wrapMeal.visible=id==='shawarma'&&action.time<action.wind
  rearGas.visible=id==='shawarma'&&action.time>=action.wind
  jug.visible=id==='jug'&&action.time<action.wind
  breathCloud.visible=id==='jug'&&!jug.visible
  handMud.visible=id==='mud'&&action.time>.34&&!action.fired
  speech.value=id==='iqos'?(action.time>=action.wind?.48:.12):(wrapMeal.visible||pastry.visible)?Math.max(0,Math.sin((action.time-.27)*9)):breathCloud.visible?1:(id==='spit')?Math.sin(action.time*6.6):T.MathUtils.smoothstep(vocalAge+.02,0,.1)*(1-T.MathUtils.smoothstep(vocalAge,.22,.38))*(.77+.23*Math.sin(vocalAge*41))
  for(const obj of projectiles)if(obj.visible){
   const m=obj.target,q=m.body.position,isMud=obj===mudBall
   const color=isMud?mudColor:saliva.color
   const f=Math.min(1,(obj.age+=dt)/obj.duration)
   const pos=obj.start.clone().lerp(q,f)
   pos.y+=(isMud?4:.35)*f*(1-f)*obj.duration
   if(!m.body.visible||!clearPath(obj.position,pos)){obj.visible=false;continue}
   obj.position.copy(pos)
   if(isMud){
    obj.rotation.x+=dt*14
    if(f<1&&Math.random()<dt*32)drop(pos,color,.009,.22,new V(0,-.45,0))
   }
   else {
    sampleWeapon('spit',f*.35,effectScale)
    obj.scale.fromArray(effectScale)
    obj.lookAt(q)
    if(f<1)drop(pos,color,.018,.14,new V(0,.27,0))
   }
   if(f===1){
    sfx.impact(obj.weapon,q.distanceTo(p))
    for(let i=0;i<15;i++)drop(q,color,.008+Math.random()*.034,.45,new V(Math.random()*5-2.5,Math.random()*4,Math.random()*5-2.5))
    hit(m,obj.damage,color,obj.weapon)
    obj.visible=false
   }
  }
  // Only the intensity changes during a flash.
  const burst=(exposure/.22)**3
  spark.intensity=burst*30
  flash.emissive.setScalar(burst*6)
  const aim=handCamera.userData.raise||0
  handCamera.userData.display(aim,burst)
  handCamera.userData.raise=exposure>0?1:aim+((prepare?1:0)-aim)*(1-Math.exp(-dt*(prepare?14:7)))
  const held=id||(!transport.locked&&battle.items[0]?.id)
  guitar.instrument.visible=held==='guitar'
  phone.visible=id==='phone'
  handCamera.visible=held==='camera'
  bottle.visible=held==='beer'&&(id==='beer'?!action.fired:throwAge>.5)
  brush.visible=held==='paint'
  arm.rotation.set(.12,0,.116,'XYZ')
  if(brush.visible)paintPose()
  if(pending&&!pending.m.body.visible)pending=null
  if(pending&&age>.12)drop(tip.getWorldPosition(new V()),tip.material.color,.021,.14,new V(0,.3,0))
  if(pending&&age>=.23){
   shot.material.color.copy(tip.material.color)
   launch(shot,pending.m,tip.getWorldPosition(new V()),pending.damage,'paint');pending=null
  }
  if(thrown.visible){
   const f=Math.min(1,throwAge/thrown.duration),m=thrown.target
   const dest=thrown.origin.clone().lerp(m.body.position,f)
   dest.y+=4*f*(1-f)*Math.min(2,thrown.duration*1.6)
   if(!m.body.visible||!clearPath(thrown.position,dest))thrown.visible=false
   else if(f===1){
    const point=m.body.position.clone()
    point.addScaledVector(thrown.origin.clone().sub(point).normalize(),.17)
    sfx.impact('beer',point.distanceTo(p))
    brokenGlass.burst(point)
    for(let i=0;i<24;i++)drop(point,new T.Color(i%4?0xd39b46:0xf9ecc4),.004+.013*Math.random(),.45,new V(Math.random()*5-2.5,Math.random()*4,Math.random()*5-2.5))
    hit(m,thrown.damage,new T.Color(0xe4ac48),'beer')
    thrown.visible=false
   }else{
    thrown.position.copy(dest)
    thrown.rotateOnWorldAxis(thrown.axis,-dt*13)
   }
  }

  if(word.visible){
   sampleWeapon('voice',vocalAge,effectScale)
   word.scale.fromArray(effectScale)
   word.quaternion.copy(camera.quaternion)
  }
  word.userData.age=vocalAge
  if(guitar.wave.visible){
   guitar.wave.lookAt(guitar.wave.target.body.position)
   fly(guitar.wave,dt,guitar.wave.speed,guitar.color)
  }
  fly(word,dt,16,gold);fly(shot,dt,29,shot.material.color)
  let count=0
  for(const d of drops)if(d.visible){
   d.life-=dt;d.velocity.y-=14*dt;d.position.addScaledVector(d.velocity,dt)
   const r=d.size*Math.min(1,Math.max(0,d.life*6))
   const stretch=1+Math.min(2.4,d.velocity.length()*.26)
   const width=r/Math.sqrt(stretch)
   d.scale.set(width,width,r*stretch)
   if(d.velocity.lengthSq()>.01)d.lookAt(d.position.x+d.velocity.x,d.position.y+d.velocity.y,d.position.z+d.velocity.z)
   d.visible=d.life>0&&d.position.y>elevation(d.position.x,d.position.z)
   if(!d.visible)continue
   d.updateMatrix()
   splashBatch.setMatrixAt(count,d.matrix)
   splashBatch.setColorAt(count++,d.color)
  }
  splashBatch.count=count
  if(count){
   splashBatch.instanceMatrix.needsUpdate=true
   splashBatch.instanceColor.needsUpdate=true
  }
  if(!battle.demo)battle.update(dt)
 }
 function alignFlash(){
  if(exposure>0)handCamera.localToWorld(spark.position.set(-.012,.061,-.14))
 }
 function remoteImpact(q,id,obj){
  const paint=id==='paint'
  const color=paint?obj.material.color:new T.Color(arsenal.weapons[id][5])
  effects.emit(q,color,paint)
  for(let i=0;i<14;i++){
   const angle=i*2.4
   drop(q,color,.025+.007*(i%4),.36,new V(2*Math.cos(angle),1+i%4,2*Math.sin(angle)))
  }
 }
 return {voice:word,words,remoteImpact,wound,reset,step,alignFlash,paintPose,throwPose,throwing:()=>throwPhase<.5}
})()
function resetCombat(){combatFX.reset()}
function combat(dt){combatFX.step(dt)}
