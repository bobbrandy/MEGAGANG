// Profile keys are stable across renames. Only these six are playable.
const roles=(()=>{
 const list={
  yarik:['Бидло','Дамагер','+10% шкоди за кожного ворога в радіусі 8 м, до +60%.',1,1],
  guitarist:['Дрищ','Асасин','За кожен втрачений відсоток здоров’я отримує +1% шкоди.',.82,1],
  bogdan:['Пухляш','Танк','Кожне підвищення за досвід дає +8 ЗД до максимуму. Відновлює 2 ЗД щосекунди.',1.32,1],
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
 function mesh(key){
  const [positions,colors]=littleBroMesh[key]
  const g=new T.BufferGeometry()
  g.setAttribute('position',new T.Float32BufferAttribute(positions,3))
  g.setAttribute('color',new T.Float32BufferAttribute(colors,3))
  g.computeVertexNormals()
  return new T.Mesh(g,new T.MeshStandardMaterial({vertexColors:true}))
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
   if(brothers.length)b=brothers[0].clone()
   else{
    b=mesh('bro')
   }
   world.add(b);brothers.push(b)
  }
  b.visible=true;b.position.copy(hero.position);b.life=15;b.wait=0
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
   if(d>15)p.copy(h)
   else if(d>(t ? .7 : .1)){
    b.rotation.y=Math.atan2(-x,-z)
    const v=Math.min(1,dt*6/d)
    if(free(p.x+x*v,p.z+z*v)){p.x+=x*v;p.z+=z*v}
    p.y=footHeight(p.x,p.z)
   }
   if(t&&d<1&&b.wait<=0&&clearPath(p,q)){
    b.wait=1;hit(t,5,color,'bro')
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
