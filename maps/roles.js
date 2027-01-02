// Profile keys are stable across renames. Only these six are playable.
const roles=(()=>{
 const list={
  yarik:['Бидло','Дамагер','+10% шкоди за кожного ворога в радіусі 8 м, до +60%.',1,1],
  guitarist:['Дрищ','Асасин','За кожен втрачений відсоток здоров’я отримує +1% шкоди.',.82,1],
  bogdan:['Пухляш','Танк','Кожен рівень забігу дає +8 ЗД до максимуму. Відновлює 2 ЗД щосекунди.',1.32,1],
  nikita:['Спортсмен','Міньйони','Після перемоги є 15% шансу викликати братка на 15 с. До трьох братків, по 5 шкоди за удар.',1.1,1],
  bogdanchik:['Малий','Школьнік','Носить лише дві зброї, але б’є на 30% частіше.',.91,.89],
  evgeniy:['Мамка','Сапорт · Шипи','Союзникам до 10 м дає +15% швидкості й 10% вампіризму. Повертає 30% отриманої шкоди.',1.03,1]
 }
 function shape(model,id){
  const [,,,w,h]=list[id]||[null,null,null,1,1]
  model.scale.set(w,h,w)
 }
 const active=()=>!selecting&&!battle.demo&&!tutorial.active
 const is=id=>active()&&battle.heroId===id
 function boost(){
  if(is('guitarist'))return Math.floor(100*(battle.maxHp-battle.hp)/battle.maxHp)
  if(!is('yarik'))return 0
  let count=0
  for(const m of [...mobs,...onlineCity.targets]){
   if(!m.body.visible||m.remote&&!m.canHit)continue
   const q=m.body.position,p=hero.position
   if(Math.hypot(q.x-p.x,q.z-p.z)<=8)count++
  }
  return Math.min(60,count*10)
 }
 function supported(){
  if(!active()||!career.data.home)return false
  const p=hero.position
  return onlineCity.peers.some(a=>heroIds[a.hero]==='evgeniy'&&a.home===career.data.home&&!a.paused&&a.life>0&&Math.hypot(p.x-a.x,p.z-a.z)<=10)
 }
 const fabric=new T.MeshStandardMaterial({vertexColors:true,flatShading:true,roughness:.92})
 function mesh(key,kit=0){
  const [positions,colors,indices]=littleBroMesh[key]
  const g=new T.BufferGeometry(),palette=new Map()
  g.setAttribute('position',new T.Float32BufferAttribute(positions,3))
  const rgb=colors.flatMap(code=>{
   if(!palette.has(code)){
    const hex=code===littleBroMesh.kits[0]?littleBroMesh.kits[kit]:code
    palette.set(code,new T.Color('#'+hex).toArray())
   }
   return palette.get(code)
  })
  g.setAttribute('color',new T.Float32BufferAttribute(rgb,3))
  g.setIndex(indices)
  return new T.Mesh(g,fabric)
 }
 const [facePositions,faceUV]=littleBroMesh.face
 const faceGeometry=new T.BufferGeometry()
 faceGeometry.setAttribute('position',new T.Float32BufferAttribute(facePositions,3))
 faceGeometry.setAttribute('uv',new T.Float32BufferAttribute(faceUV,2))
 faceGeometry.computeVertexNormals()
 const faceMap=photo(rolePhotos.bogdanchik.face)
 const faceMaterial=new T.MeshStandardMaterial({map:faceMap,emissiveMap:faceMap,emissive:0xffffff,emissiveIntensity:.46,roughness:1})
 function brother(kit){
  const body=mesh('body',kit)
  body.add(new T.Mesh(faceGeometry,faceMaterial))
  for(const [key,[height,frames]] of Object.entries(littleBroMesh.motion)){
   const limb=mesh(key,kit)
   limb.position.y=height
   limb.frames=frames
   limb.punch=key==='arm1'
   body.add(limb)
  }
  return body
 }
 const bow=mesh('bow')
 head.add(bow)
 const brothers=[]
 let regen=0,drain=0
 function reset(){
  regen=drain=0
  for(const b of brothers)b.visible=false
 }
 function summon(){
  if(!is('nikita')||Math.random()>=.15)return
  let b=brothers.find(o=>!o.visible)
  if(!b){
   if(brothers.length>=3)return
   b=brother(brothers.length)
   world.add(b);brothers.push(b)
  }
  b.visible=true;b.position.copy(hero.position);b.life=15;b.wait=0;b.stride=0
  districtRun.say('Браток у справі!')
 }
 function step(dt,targets,hit,color){
  if(is('bogdan')&&battle.hp>0&&(regen+=dt)>=1){
   regen-=1;battle.hp=Math.min(battle.maxHp,battle.hp+2)
  }
  for(const [i,b] of brothers.entries()){
   if(!b.visible)continue
   if((b.life-=dt)<=0){b.visible=false;continue}
   b.wait-=dt
   const p=b.position,h=hero.position
   const t=targets.find(({m,dist})=>!m.remote&&m.body.visible&&dist<12)?.m
   const q=t?t.body.position:h
   const x=q.x-p.x+(t?0:Math.cos(i*2)*1.2),z=q.z-p.z+(t?0:Math.sin(i*2)*1.2)
   const d=Math.hypot(x,z)
   let running=false
   if(d>.01)b.rotation.y=Math.atan2(-x,-z)
   if(d>15)p.copy(h)
   else if(d>(t ? .7 : .1)){
    const v=Math.min(1,dt*6/d)
    if(free(p.x+x*v,p.z+z*v)){p.x+=x*v;p.z+=z*v;running=true}
    p.y=footHeight(p.x,p.z)
   }
   if(t&&d<1&&b.wait<=0&&clearPath(p,q)){
    b.wait=1;hit(t,5,color,'bro')
   }
   b.stride=running?(b.stride+dt*44)%16:0
   for(const limb of b.children){
    if(!limb.frames)continue
    let frame=Math.floor(b.stride)
    // Blender frame 24 is contact. Wind up only when another hit is in range.
    if(limb.punch){
     if(b.wait>5/6)frame=24+Math.floor((1-b.wait)*24)
     else if(t&&d<1&&b.wait>0&&b.wait<1/6)frame=24-Math.ceil(b.wait*24)
    }
    const [angle,z]=limb.frames[frame]
    limb.rotation.x=angle
    limb.position.z=z
   }
  }
 }
 function leech(amount){
  if(!supported()||battle.hp<=0||battle.hp>=battle.maxHp)return
  drain+=amount*.1
  const gain=Math.floor(drain)
  drain-=gain;battle.hp=Math.min(battle.maxHp,battle.hp+gain)
 }
 return {bow,list,shape,is,boost,supported,reset,summon,step,leech}
})()
