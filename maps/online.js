// The accounts server also hosts the city. File and static builds remain playable.
const onlineCity=(()=>{
 const enabled=!!document.querySelector('meta[name="megagang-accounts"],meta[name="megagang-world"]')
 const badge=document.getElementById('online')
 const actors=new Map(),pool=new Map()
 let key=null,ack=0,generation=0,timer,controller,safe=false
 let defeat=0,score=0
 let peers=[],targets=[],outbox=[],inbox=[]
 const active=()=>!selecting&&!battle.demo&&!tutorial.active&&battle.hp>0&&!battle.won
 const paused=()=>runMenu.open||expanded||battle.paused||transport.locked||document.hidden
 const distance=p=>Math.hypot(p.x-hero.position.x,p.z-hero.position.z)
 function status(n){
  const text=n==null?'Офлайн':'Онлайн · '+n
  if(badge.textContent!==text)badge.textContent=text
  badge.classList.toggle('live',n!=null)
 }
 function makeRunner(){
  const rig=hooligan(0)
  rig.head.clear()
  const canvas=document.createElement('canvas')
  canvas.width=384;canvas.height=72
  const map=new T.CanvasTexture(canvas)
  map.colorSpace=T.SRGBColorSpace
  const tag=new T.Sprite(new T.SpriteMaterial({map,depthWrite:false}))
  tag.position.y=1.19;tag.scale.set(2.1,.394,1);rig.body.add(tag)
  rig.label=p=>{
   const life=Math.ceil(p.life*100)
   const label=picker.options[p.hero].text+' #'+p.id+(p.paused?' · Ⅱ':p.safe?' · ◇':'')
   const stamp=label+':'+life
   if(rig.stamp===stamp)return
   rig.stamp=stamp
   const ctx=canvas.getContext('2d')
   ctx.clearRect(0,0,384,72)
   ctx.fillStyle='#160f17df';ctx.fillRect(0,0,384,72)
   ctx.fillStyle='#fff';ctx.font='bold 30px system-ui';ctx.textAlign='center'
   ctx.fillText(label,192,42,368)
   ctx.fillStyle=p.paused||p.safe?'#aabbd1':'#ff503b';ctx.fillRect(0,62,3.84*life,10)
   map.needsUpdate=true
  }
  rig.dress=p=>{
   const parts=p.hero===2?runnerFaces.bogdan(p.style):p.hero===1?
    [head.children.find(o=>o.material===portrait),locks,...(p.style===1?[glasses]:[])]:
    runnerFaces.friend(p.hero===0?4:p.hero===4?3:p.style)
   rig.head.clear()
   for(const source of parts){
    const part=source.clone()
    part.visible=true;part.rotation.y+=Math.PI
    rig.head.add(part)
   }
   rig.jacket.color.setHex([0xe5ddd4,0x356479,0x793537,0x41465e,0x26282a][p.hero])
   lightActor(rig.body)
  }
  return rig
 }
 function acquire(slot){
  const spare=pool.get(slot)?.pop()
  if(spare)return spare
  if(slot===-1)return makeRunner()
  const m=mobs[slot]
  return m.kind==='dog'?streetDog():hooligan(m.i,!!m.boss,m.kind)
 }
 function release(id,a){
  actors.delete(id)
  a.canHit=false
  a.body.visible=false
  a.body.removeFromParent()
  if(!pool.has(a.slot))pool.set(a.slot,[])
  pool.get(a.slot).push(a.rig)
  // Projectiles can outlive a snapshot. Never let them follow a reused rig.
  a.body={visible:false,position:a.body.position.clone()}
 }
 function clear(){
  for(const [id,a] of actors)release(id,a)
  targets=[];peers=[]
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
    const rig=acquire(slot)
    rig.guard()
    if(runner)rig.dress(p)
    const body=rig.body
    world.add(body);body.visible=true
    a={rig,body,slot,id,remote:true,spawn:p.spawn,skin:rig.skin,stain:rig.stain,
     boss:!!mobs[slot]?.boss,goal:new V(),flash:0}
    actors.set(uid,a)
   }
   a.goal.set(p.x,p.y+(runner?.9:0),p.z)
   a.angle=p.angle+(runner?Math.PI:0)
   if(!a.ready||a.body.position.distanceToSquared(a.goal)>36){
    a.body.position.copy(a.goal);a.body.rotation.y=a.angle;a.ready=true
   }
   a.hp=runner?p.life*100:p.hp
   a.elite=p.elite
   if(runner)a.rig.label(p)
   a.canHit=!runner||!(p.paused||p.safe||safe)
   if(a.canHit)targets.push(a)
  }
  if(expanded)renderNav()
 }
 function step(dt){
  if(!active()||paused())return
  defeat=0
  for(const event of inbox){
   if(event.defeated){
    districtRun.say('PvP · '+(++score)+' · Здолано гравця #'+event.defeated)
    continue
   }
   if(event.slot===-1){
    const hp=battle.hp
    if(hp>0)battle.contact(event.damage)
    if(battle.hp<hp){
     districtRun.say('PvP · Атака гравця #'+event.from)
     if(!battle.hp&&!battle.revives)defeat=event.seq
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
  for(const a of actors.values()){
   const {rig,body,goal}=a,alpha=1-Math.exp(-dt*17)
   const speed=Math.min(7,body.position.distanceTo(goal)*alpha/Math.max(.001,dt))
   body.position.lerp(goal,alpha)
   const turn=a.angle-body.rotation.y
   body.rotation.y+=Math.atan2(Math.sin(turn),Math.cos(turn))*alpha
   if(a.flash>0&&(a.flash-=dt)<=0&&a.slot!==-1)rig.skin.material.color.setHex(a.elite?0xd07918:rig.base)
   rig.walk(dt,speed>.15,Infinity,5,speed)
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
   if(m.body.visible&&m.hp>0&&distance(m.body.position)<64)
    wave.push({...pose(m.body),slot,spawn:m.spawn,hp:m.hp,elite:m.elite})
  })
  return {key,ack,runner:{...pose(hero),hero:picker.selectedIndex,style:subclass,
   life:Math.min(1,battle.hp/battle.maxHp),paused:paused()},mobs:wave,hits:outbox.splice(0)}
 }
 const url='api/world',headers={'Content-Type':'application/json'}
 function leave(){
  if(!enabled)return
  generation++;clearTimeout(timer);controller?.abort()
  if(key)fetch(url,{method:'POST',headers,body:JSON.stringify({key,leave:true,defeat:battle.hp?0:defeat}),keepalive:true}).catch(()=>{})
  key=null;ack=0;safe=false;defeat=score=0;outbox=[];inbox=[];clear()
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
   if(response.status===410){key=null;ack=0;inbox=[]}
   if(!response.ok)throw Error('World unavailable')
   const data=await response.json()
   if(version!==generation)return
   status(data.online)
   if(playing){
    const joining=!key
    key=data.key;safe=data.safe
    if(!active()){restart();return}
    if(joining&&battle.elapsed<2&&data.peers.some(p=>distance(p)<1)){
     const pos=hero.position
     for(let i=0;i<24;i++){
      const angle=data.id*2.4+i*2.4,r=1.8+i*.18
      const x=pos.x+Math.sin(angle)*r,z=pos.z+Math.cos(angle)*r
      if(!free(x,z)||!clearPath(pos,new V(x,pos.y,z))||data.peers.some(p=>Math.hypot(p.x-x,p.z-z)<1.4))continue
      pos.set(x,footHeight(x,z),z);break
     }
    }
    for(const event of data.hits)if(event.seq>ack){inbox.push(event);ack=event.seq}
    sync(data.peers)
   }
  }catch(error){
   if(version===generation){status(null);clear();delay=1200;console.warn('Онлайн',error)}
  }finally{
   clearTimeout(cancel)
   if(version===generation)timer=setTimeout(exchange,delay)
  }
 }
 addEventListener('pagehide',leave)
 addEventListener('pageshow',e=>{if(e.persisted)restart()})
 return {step,hit,restart,get targets(){return targets},get peers(){return peers}}
})()
