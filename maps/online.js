// The accounts server also hosts the city. File and static builds remain playable.
const onlineCity=(()=>{
 let enabled=false
 const available=!!document.querySelector('meta[name="megagang-accounts"],meta[name="megagang-world"]')
 const badge=document.getElementById('online')
 const actors=new Map(),pool=new Map()
 let key=null,ack=0,generation=0,timer,controller,safe=false
 let defeat=0,score=0
 let peers=[],targets=[],outbox=[],inbox=[]
 const active=()=>enabled&&!selecting&&!battle.demo&&!tutorial.active&&battle.hp>0
 const paused=()=>runMenu.open||expanded||battle.paused||transport.locked||document.hidden
 const hostile=p=>rivals(career.data.home,p.home)
 const district=p=>homeDistricts[p.home]||'Гість'
 const tint=p=>p.paused||p.safe?'#aabbd1':hostile(p)?'#ff503b':p.home&&career.data.home?'#48e2af':'#9eacbf'
 const distance=p=>Math.hypot(p.x-hero.position.x,p.z-hero.position.z)
 // Looking straight at another runner used to put their hands and incoming
 // projectiles directly behind the local character. Ease into an over-shoulder view.
 let offset=0
 function shoulder(dt){
  if(transport.locked||!enabled)return offset=0
  let nearest=36
  for(const a of actors.values())if(a.slot===-1)nearest=Math.min(nearest,distance(a.goal))
  const target=1.85*(1-T.MathUtils.smoothstep(nearest,24,36))
  offset+=(target-offset)*(1-Math.exp(-dt*6))
  return offset<.001?0:offset
 }
 function status(n){
  const text=n==null?'Офлайн':'Онлайн · '+n
  if(badge.textContent!==text)badge.textContent=text
  badge.classList.toggle('live',n!=null)
 }
 // Visuals never call combat or enter the hit queue. Keep recent launches across
 // polls so a projectile that hits within one frame is still seen by observers.
 let serial=0,launches=[]
 const point=v=>v.toArray().map(round)
 function launch(id,from,to,color){
  if(!enabled||!active())return
  launches.push({seq:++serial,id,from:point(from),to:point(to),color,at:performance.now()})
  if(launches.length>8)launches.shift()
 }
 function props(){
  return {guitar:guitar.instrument,paint:brush,camera:handCamera,beer:bottle,phone,crypto:trading.tablet,revo:revo.can,
   coffee:coffeeCup,iqos:heatStick,cheburek:pastry,shawarma:wrapMeal,jug,mud:handMud}
 }
 function attack(){
  if(paused())return
  if(deskMode.seated)return {id:'desk',angle:round(turnRoot.rotation.y)}
  const a=casting.current
  // The starting weapon stays in hand between casts, just as on the local rig.
  const id=a?.id||battle.items[0]?.id
  const held=props()[id]
  if(!a&&!held?.visible)return
  const pose=[arm,right.elbow,idleArm,left.elbow].flatMap(o=>o.quaternion.toArray().map(round))
  if(held?.visible)pose.push(...point(held.position),...held.quaternion.toArray().map(round))
  const torso=[spine,head].flatMap(o=>o.quaternion.toArray().map(round))
  const aim=thinJet.visible&&a?.target?point(a.target.body.position):undefined
  return {id,pose,torso,aim,burst:id==='camera'&&a?.fired&&a.time<a.wind+.22||rearGas.visible||breathCloud.visible}
 }
 function visuals(rig){
  const gear=new Map(),flights=new Map(),rotation=new T.Quaternion()
  const joints=[rig.arms[0],rig.elbows[0],rig.arms[1],rig.elbows[1],rig.chest,rig.head]
  const smoothed=joints.map(()=>new T.Quaternion())
  let blending=false
  const wrist=group(rig.hands[0],0,0,0)
  wrist.rotation.y=Math.PI
  let seq=0,action,held,desk,beam
  function reset(){
   seq=0;action=null;blending=false
   if(held)held.visible=false
   if(desk)desk.visible=false
   if(beam)beam.visible=false
   for(const f of flights.values()){
    f.obj.removeFromParent()
    f.trail?.removeFromParent()
   }
  }
  function sync(p){
   action=p.paused?null:p.attack
   if(held)held.visible=false
   if(desk)desk.visible=false
   if(beam)beam.visible=false
   if(action?.id==='desk'){
    if(!desk){
     desk=group(rig.body,0,-.9,0)
     desk.add(deskMode.furniture.clone(),deskMode.remoteField())
     desk.children[0].scale.y=1
    }
    desk.visible=true;desk.rotation.y=Math.PI+action.angle
   }else if(action?.pose.length===23){
    const id=action.id
    if(!gear.has(id)){
     const source=props()[id]
     if(source){
      const copy=source.clone()
      if(id==='guitar'){
       const mount=group(rig.chest,0,0,0)
       mount.rotation.y=Math.PI;mount.add(copy)
      }else wrist.add(copy)
      gear.set(id,copy)
     }
    }
    held=gear.get(id)
    if(held){
     held.visible=true
     held.position.fromArray(action.pose,16)
     held.quaternion.fromArray(action.pose,19).normalize()
    }
   }
   for(const event of p.launches||[]){
    if(event.seq<=seq)continue
    seq=event.seq
    const {id,color}=event
    let f=flights.get(id)
    if(!f){
     const obj=({guitar:guitar.wave,paint:shot,beer:thrown,voice:combatFX.voice,mud:mudBall,spit:spitBall,cheburek:pastryTrap.pile})[id].clone()
     if(id==='paint')obj.material=obj.material.clone()
     if(id==='voice')obj.children[0].material=obj.children[0].material.clone()
     f={obj,from:new V(),to:new V(),tail:new V()}
     if(id!=='cheburek'&&id!=='voice'&&id!=='guitar'){
      const mat=new T.MeshBasicMaterial({transparent:true,opacity:.7,depthWrite:false})
      f.trail=new T.Mesh(new T.SphereGeometry(1,10,6),mat)
      f.trail.name='trail/'+id
     }
     flights.set(id,f)
    }
    const {obj,from,to}=f
    from.fromArray(event.from);to.fromArray(event.to)
    f.age=0;f.frames=0
    if(!action)rig.strike(1)
    if(f.trail){
     f.trail.material.color.set(id==='paint'?color:arsenal.weapons[id][5])
     f.trail.visible=false;world.add(f.trail)
    }
    f.duration=id==='cheburek'?2:Math.max(id==='beer'?.32:.27,from.distanceTo(to)/({guitar:14,paint:29,beer:16,voice:16,mud:17,spit:24})[id])
    obj.position.copy(from);obj.visible=true;obj.scale.setScalar(1)
    if(id==='paint'){obj.material.color.setHex(color);obj.material.emissive.setHex(color);obj.material.emissiveIntensity=.65;obj.scale.set(.94,.94,2.1)}
    if(id==='voice')obj.children[0].material.map=combatFX.words[color]
    obj.name='remote/'+id
    obj.lookAt(to)
    world.add(obj)
   }
  }
  function step(dt){
   if(!action?.pose)blending=false
   if(action?.pose){
    const count=action.torso?6:4
    for(let i=0;i<count;i++){
     if(i<4)rotation.fromArray(action.pose,i*4)
     else rotation.fromArray(action.torso,(i-4)*4)
     rotation.normalize()
     // Runner skeleton faces +Z, the local hero faces -Z.
     rotation.x*=-1;rotation.z*=-1
     if(blending)smoothed[i].slerp(rotation,1-Math.exp(-dt*28))
     else smoothed[i].copy(rotation)
     joints[i].quaternion.copy(smoothed[i])
    }
    blending=true
    if(action.aim||action.burst){
     if(!beam){
      beam=make(rig.body,new T.SphereGeometry(1,12,8),new T.MeshBasicMaterial({transparent:true,opacity:.46,depthWrite:false}))
     }
     const id=action.id,back=id==='shawarma',flash=id==='camera'
     const start=new V(0,back?0:.61,back?-.25:.25)
     const end=action.aim?rig.body.worldToLocal(new V().fromArray(action.aim)):new V(0,start.y,back?-5:flash?1:6)
     const r=action.aim?.065:flash?.46:1.02
     beam.castShadow=beam.receiveShadow=false
     beam.visible=true;beam.material.color.set(arsenal.weapons[id][5])
     beam.position.lerpVectors(start,end,.5)
     beam.scale.set(r,r,start.distanceTo(end)/2)
     beam.quaternion.setFromUnitVectors(new V(0,0,1),end.sub(start).normalize())
    }
   }
   if(desk?.visible){
    desk.children[1].material.uniforms.pulse.value=(performance.now()/1000)%1
    rig.waist.position.y=-.36
    for(const {hip,knee,ankle} of rig.feet){
     hip.position.y=-.36
     hip.rotation.x=-1.44;knee.rotation.x=1.44;ankle.rotation.x=0
    }
   }
   for(const [id,f] of flights){
    const {obj,from,to,duration}=f
    if(!obj.parent)continue
    // dt includes time before the network response. Even on a slow frame
    // show the release and the middle of the flight before removing it.
    f.age+=Math.min(dt,f.frames++<3?duration/4:duration)
    const t=f.age/duration
    if(t>=1){
     obj.removeFromParent();f.trail?.removeFromParent()
     combatFX.remoteImpact(to,id,obj)
     continue
    }
    const height=id==='beer'?4*Math.min(2,duration*1.6):id==='mud'?4*duration:id==='spit'?.35*duration:0
    obj.position.lerpVectors(from,to,t)
    obj.position.y+=height*t*(1-t)
    if(id==='guitar')obj.lookAt(to)
    if(id==='voice')obj.quaternion.copy(camera.quaternion)
    if(id==='beer'||id==='mud')obj.rotateX(dt*14)
    if(f.trail){
     const u=Math.max(0,t-.24)
     const tail=f.tail.lerpVectors(from,to,u)
     tail.y+=height*u*(1-u)
     const trail=f.trail
     trail.position.lerpVectors(tail,obj.position,.5)
     trail.lookAt(obj.position)
     trail.scale.set(.055,.055,tail.distanceTo(obj.position)*.5)
     trail.visible=true
    }
   }
  }
  return {sync,step,reset}
 }
 // Use all nearby runners, including those still under spawn protection.
 // The target list excludes protected players and is capped for rendering.
 function spawnScale(){
  if(!enabled||!active())return 1
  // Wait for the first snapshot before populating a shared starting point.
  if(!key&&battle.elapsed<3.5)return 0
  let nearest=30
  for(const p of peers)if(!p.paused&&hostile(p))nearest=Math.min(nearest,distance(p))
  return Math.max(0,(nearest-6)/24)
 }
 function makeRunner(){
  const rig=hooligan(0)
  rig.fx=visuals(rig)
  rig.head.clear()
  const canvas=document.createElement('canvas')
  canvas.width=384;canvas.height=72
  const map=new T.CanvasTexture(canvas)
  map.colorSpace=T.SRGBColorSpace
  const tag=new T.Sprite(new T.SpriteMaterial({map,depthWrite:false}))
  tag.position.y=1.19;tag.scale.set(2.1,.394,1);rig.body.add(tag)
  rig.label=p=>{
   const life=Math.ceil(p.life*100)
   const label=(p.nick||'Гравець #'+p.id)+' · '+district(p)+(p.paused?' · Ⅱ':p.safe?' · ◇':'')
   const stamp=label+':'+life
   if(rig.stamp===stamp)return
   rig.stamp=stamp
   const ctx=canvas.getContext('2d')
   ctx.clearRect(0,0,384,72)
   ctx.fillStyle='#160f17df';ctx.fillRect(0,0,384,72)
   ctx.fillStyle='#fff';ctx.font='bold 30px StreetOswald, system-ui';ctx.textAlign='center'
   ctx.fillText(label,192,42,368)
   ctx.fillStyle=tint(p);ctx.fillRect(0,62,3.84*life,10)
   map.needsUpdate=true
  }
  rig.dress=p=>{
   roles.shape(rig.body,heroIds[p.hero])
   const worn=p.worn||[],ids=p.cut||[]
   const hat=worn.includes('peak')||worn.includes('cap')
   const parts=talents.base(heroIds[p.hero],p.style,ids,hat,worn.includes('shades'))
   rig.head.clear()
   for(const source of parts){
    const part=source.clone()
    part.visible=true;part.rotation.y+=Math.PI
    rig.head.add(part)
   }
   const hair=group(rig.head,0,0,0)
   hair.rotation.y=Math.PI
   talents.style(hair,hat?ids.filter(n=>n<5):ids,heroIds[p.hero])
   equipmentRoom.dressPeer(rig,worn)
   rig.jacket.color.setHex([0xe5ddd4,0x356479,0x793537,0x41465e,0x26282a,0x171922,0xe3d3b9,0x15151a][p.hero])
   runnerFaces.dressSuit(rig,heroIds[p.hero])
   lightActor(rig.body)
  }
  return rig
 }
 function acquire(slot,type){
  const spare=pool.get(type)?.pop()
  if(spare)return spare
  if(slot===-1)return makeRunner()
  return mobs[slot].boss?hooligan(2,true):streetRig(waveKinds[type],slot)
 }
 function release(id,a){
  actors.delete(id)
  a.rig.fx?.reset()
  a.canHit=false
  a.body.visible=false
  a.body.removeFromParent()
  if(!pool.has(a.type))pool.set(a.type,[])
  const spare=pool.get(a.type)
  if(a.slot>=0&&spare.length>=3)retireStreetBody(a.body)
  else spare.push(a.rig)
  // Projectiles can outlive a snapshot. Never let them follow a reused rig.
  a.body={visible:false,position:a.body.position.clone()}
 }
 function clear(){
  for(const [id,a] of actors)release(id,a)
  targets=[];peers=[];offset=0;for(const raid of cityRaids)raid.sync(null)
 }
 function sync(list){
  peers=list
  // Bound GPU work in dense crowds. Everyone remains on the city map.
  const nearby=list.filter(p=>p.mobs).sort((a,b)=>distance(a)-distance(b))
  const visible=new Map()
  for(const p of nearby.slice(0,12))visible.set(p.id,{p,slot:-1,id:p.id})
  const wave=nearby.flatMap(p=>p.mobs.map(m=>({p:m,slot:m.slot,id:p.id})))
  wave.sort((a,b)=>distance(a.p)-distance(b.p))
  const counts=new Map()
  for(const item of wave){
   const {slot,id,p}=item
   if(distance(p)>48||counts.get(slot)>=3||visible.size>=30)continue
   counts.set(slot,(counts.get(slot)||0)+1)
   visible.set([id,slot,p.spawn].join('/'),item)
  }
  for(const [id,a] of actors)if(!visible.has(id))release(id,a)
  targets=[]
  for(const [uid,{p,slot,id}] of visible){
   const runner=slot===-1
   let a=actors.get(uid)
   if(!a){
    const type=runner||mobs[slot].boss?slot:(p.type??slot)
    const rig=acquire(slot,type)
    rig.guard()
    if(runner)rig.dress(p)
    const body=rig.body;
    (atb.active?atb.hall:world).add(body);body.visible=true
    a={rig,body,slot,type,id,remote:true,spawn:p.spawn,skin:rig.skin,stain:rig.stain,
     boss:!!mobs[slot]?.boss,goal:new V(),flash:0}
    actors.set(uid,a)
   }
   a.goal.set(p.x,p.y+(runner?.9:0),p.z)
   a.angle=p.angle+(runner?Math.PI:0)
   if(!a.ready||a.body.position.distanceToSquared(a.goal)>36){
    a.body.position.copy(a.goal);a.body.rotation.y=a.angle;a.ready=true
   }
   if(runner){
    if(a.hp>p.life*100)a.reactionUntil=performance.now()+300
    runnerFaces.react(heroIds[p.hero],performance.now()<a.reactionUntil,a.rig.head.children[0])
   }
   a.hp=runner?p.life*100:p.hp
   a.elite=p.elite
   if(runner){a.rig.label(p);a.rig.fx.sync(p)}
   a.canHit=!atb.active&&(!runner||(hostile(p)&&!(p.paused||p.safe||safe)))
   if(a.canHit)targets.push(a)
  }
  for(const raid of cityRaids)if(raid.target.canHit)targets.push(raid.target)
  if(expanded)renderNav()
 }
 function step(dt){
  if(!active()||paused())return
  if(atb.active)return moveActors(dt)
  for(const raid of cityRaids)raid.step(dt)
  defeat=0
  for(const event of inbox){
   if(event.raidWin){
    const item=event.reward
    const reward=equipmentRoom.reward(item)
    if(!reward)continue
    const {name,bonus}=reward
    if(event.loot){
     if(!career.data.inventory.includes(item))career.data.inventory.push(item)
     career.save()
     districtRun.say('У рюкзаку · '+name+' · '+bonus)
    }else districtRun.say(event.winner?name+' · '+(event.nick||'Гравець #'+event.winner):'Боса здолано')
    continue
   }
   if(event.stomp){
    const reflected=battle.contact(event.stomp)
    const boss=targets.find(a=>a.slot===event.slot&&a.spawn===event.spawn)
    if(reflected&&boss)outbox.unshift({id:0,slot:event.slot,spawn:event.spawn,weapon:'thorns',damage:reflected})
    continue
   }
   if(event.defeated){
    districtRun.say('PvP · '+(++score)+' · Здолано гравця '+(event.nick||'#'+event.defeated))
    continue
   }
   if(event.slot===-1){
    const hp=battle.hp
    const reflected=hp>0&&battle.contact(event.damage)
    if(reflected&&!event.reflected){
     const attacker=targets.find(a=>a.slot===-1&&a.id===event.from)
     if(attacker)hit(attacker,reflected,'thorns')
    }
    if(battle.hp<hp){
     districtRun.say('PvP · Атака гравця '+(event.nick||'#'+event.from))
     if(!battle.hp)defeat=event.seq
    }
   }else{
    const m=mobs[event.slot]
    if(m.body.visible&&m.spawn===event.spawn){
     m.flash=.25;m.skin.material.color.setHex(0xff6644)
     combatFX.wound(m,event.damage)
    }
   }
  }
  inbox=[]
  if(!battle.hp){
   battle.update(0)
   return
  }
  moveActors(dt)
 }
 function moveActors(dt){
  for(const a of actors.values()){
   const {rig,body,goal}=a,alpha=1-Math.exp(-dt*17)
   const speed=Math.min(7,body.position.distanceTo(goal)*alpha/Math.max(.001,dt))
   body.position.lerp(goal,alpha)
   const turn=a.angle-body.rotation.y
   body.rotation.y+=Math.atan2(Math.sin(turn),Math.cos(turn))*alpha
   if(a.flash>0&&(a.flash-=dt)<=0&&a.slot!==-1)rig.skin.material.color.setHex(a.elite?0xd07918:rig.base)
   rig.walk(dt,speed>.15,Infinity,5,speed)
   rig.fx?.step(dt)
  }
 }
 function hit(a,damage,weapon){
  if(a.canHit&&outbox.length<32)outbox.push({id:a.id,slot:a.slot,spawn:a.spawn,damage,weapon})
 }
 const round=n=>Math.round(n*100)/100
 function pose(obj){
  const {x,y,z}=obj.position
  return {x:round(x),y:round(y),z:round(z),angle:round(obj.rotation.y)}
 }
 function snapshot(){
  const wave=[]
  mobs.forEach((m,slot)=>{
   if(!atb.active&&m.body.visible&&m.hp>0&&distance(m.body.position)<64)
    wave.push({...pose(m.body),slot,type:m.boss?undefined:waveKinds.indexOf(m.kind),spawn:m.spawn,hp:m.hp,elite:m.elite})
  })
  // An upgrade dialog may open on the same tick as a launch. Let it finish.
  launches=launches.filter(e=>performance.now()-e.at<950)
  const profile=career.data.heroes[battle.heroId]
  return {key,ack,inventory:key?undefined:career.data.inventory,home:key?undefined:career.data.home,session:key?undefined:gameAccount.session,attack:attack(),launches,runner:{...pose(hero),hero:picker.selectedIndex,style:heroStyle(),
   worn:profile.worn.filter(Boolean),cut:profile.talents,
   maxHp:battle.maxHp,life:Math.min(1,battle.hp/battle.maxHp),atb:atb.active,paused:atb.active||paused()},mobs:wave,hits:outbox.splice(0)}
 }
 const url='api/world',headers={'Content-Type':'application/json'}
 function leave(){
  battle.godMode=false
  if(!enabled)return
  generation++;clearTimeout(timer);controller?.abort()
  if(key)fetch(url,{method:'POST',headers,body:JSON.stringify({key,leave:true,defeat:battle.hp?0:defeat}),keepalive:true}).catch(()=>{})
  key=null;ack=0;safe=false;defeat=score=0;outbox=[];inbox=[];launches=[];clear()
 }
 function setProfile(profile){
  leave()
  enabled=available&&!!profile
  if(!profile)badge.textContent='PvE'
  else if(enabled)timer=setTimeout(exchange,0)
 }
 function restart(){
  if(!enabled)return
  leave()
  timer=setTimeout(exchange,0)
 }
 async function exchange(){
  const playing=active()
  if(!playing&&key)leave()
  const version=generation
  const request=controller=new AbortController()
  const cancel=setTimeout(()=>request.abort(),3500)
  let delay=playing?90:2500
  try{
   const response=await fetch(url,{method:'POST',headers,signal:request.signal,
    body:JSON.stringify(playing?snapshot():{})})
   if(version!==generation)return
   if(playing&&(response.status===403||response.status===401)){
    const {reason}=await response.json()
    if(version!==generation)return
    if(reason==='kill'){
     restart()
     battle.hp=0
     battle.update(0)
    }else location.reload()
    return
   }
   if(response.status===410){key=null;ack=0;inbox=[]}
   if(!response.ok)throw Error('World unavailable')
   const data=await response.json()
   if(version!==generation)return
   status(data.online)
   if(playing){
    const joining=!key
    key=data.key;safe=data.safe
    battle.godMode=data.godMode===true
    if(!active()){restart();return}
    if(!atb.active&&joining&&battle.elapsed<2&&data.peers.some(p=>distance(p)<1)){
     const pos=hero.position
     for(let i=0;i<24;i++){
      const angle=data.id*2.4+i*2.4,r=1.8+i*.18
      const x=pos.x+Math.sin(angle)*r,z=pos.z+Math.cos(angle)*r
      if(!free(x,z)||!clearPath(pos,new V(x,pos.y,z))||data.peers.some(p=>Math.hypot(p.x-x,p.z-z)<1.4))continue
      pos.set(x,footHeight(x,z),z);break
     }
    }
    for(const event of data.hits)if(event.seq>ack){inbox.push(event);ack=event.seq}
    if(atb.active){sync(data.peers.filter(p=>p.atb));return}
    parkRaid.sync(data.raid,!paused())
    vegaRaid.sync(data.vega,!paused())
    marketRaid.sync(data.market,!paused())
    sync(data.peers.filter(p=>!p.atb))
   }
  }catch(error){
   if(version===generation){battle.godMode=false;status(null);clear();delay=1200;console.warn('Онлайн',error)}
  }finally{
   clearTimeout(cancel)
   if(version===generation)timer=setTimeout(exchange,delay)
  }
 }
 addEventListener('pagehide',leave)
 addEventListener('pageshow',e=>{if(e.persisted)restart()})
 function changeRoom(){clear();outbox=[];launches=[]}
 return {changeRoom,step,hit,launch,restart,setProfile,tint,district,shoulder,spawnScale,get targets(){return targets},get peers(){return peers}}
})()
