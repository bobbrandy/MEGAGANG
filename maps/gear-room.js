const equipmentRoom=(()=>{
 // Stable ids are shared with Blender and saves. A boss unlock is permanent.
 const slots=['Голова','Шия','Плечі','Спина','Груди','Кисті','Пояс','Ноги','Ступні','Каблучка','Каблучка','Аксесуар','Аксесуар']
 const items={
  cap:[0,'Кепка стрімера','hp',6],chain:[1,'Кулон Росі','power',3],belt:[6,'Ремінь БРУМу','guard',2],
  vest:[4,'Жилет вартового','hp',14],shoes:[8,'Кеди «Рось»','power',4],pads:[2,'Наплічники','guard',4],
  gloves:[5,'Рукавиці','power',5],pack:[3,'Наплічник','hp',12],pants:[7,'Штани бігуна','guard',3],
  ringL:[9,'Каблучка хвилі','hp',7],pinR:[11,'Знак відваги','power',3],ringR:[9,'Золотий перстень','power',2],pinL:[11,'Знак варти','guard',2]
 }
 items.peak=[0,'Фуражка Максимки','power',10]
 const type=i=>i===10||i===12?i-1:i
 items.shades=[11,'Окуляри Наташі','guard',5]
 items.atlantChain=[1,'Ланцюжок Атланта','hpPercent',5]
 const maxHealth=(level,gear)=>Math.round((99+level+gear.hp)*(100+(gear.hpPercent||0))/100)
 const bonus=id=>{
  const [,,key,n]=items[id]
  return '+'+n+({hpPercent:'% макс. здоров’я',hp:' здоров’я',power:'% шкоди',guard:'% захисту'})[key]
 }
 const reward=id=>Object.hasOwn(items,id)?{name:items[id][1],bonus:bonus(id)}:null
 function restore(inventory,prior){
  const worn=Array(slots.length).fill(null)
  if(Array.isArray(prior))worn.forEach((_,i)=>{
   const id=prior[i]
   if(inventory.includes(id)&&type(i)===items[id][0]&&!worn.includes(id))worn[i]=id
  })
  return worn
 }
 function stats(h){
  const totals={hpPercent:0,hp:0,power:0,guard:0}
  for(const id of h.worn)if(id)totals[items[id][2]]+=items[id][3]
  return totals
 }
 const anchors={head,spine,handL:left.hand,handR:right.hand,legL:legs[0],legR:legs[1],footL:ankles[0],footR:ankles[1]}
 const mats={}
 const parts=gearModel.meshes.concat(clinicModel.meshes,atlantModel.meshes).filter(m=>Object.hasOwn(items,m.item)).map(({bone,item,color,xyz,tri})=>{
  const g=new T.BufferGeometry()
  g.setAttribute('position',new T.Float32BufferAttribute(xyz,3));g.setIndex(tri);g.computeVertexNormals()
  const palette=item==='atlantChain'?atlantModel:item==='shades'?clinicModel:gearModel
  const mat=mats[color]??=new T.MeshStandardMaterial({color:new T.Color(...palette.colors[color]),metalness:color==='gold' ? .45 : .06,roughness:.55})
  const part=make(anchors[bone],g,mat)
  part.name="worn/"+item
  part.visible=false
  return {part,item,bone}
 })
 // Remote runners have a reversed forward axis and a simplified skeleton.
 function dressPeer(rig,worn){
  const upper=rig.gearRoot??=group(rig.chest,0,0,0)
  upper.clear()
  upper.rotation.y=Math.PI
  const crown=group(rig.head,0,0,0)
  crown.rotation.y=Math.PI
  for(const {part,item,bone} of parts){
   if(!worn.includes(item)||!['head','spine'].includes(bone))continue
   const copy=part.clone()
   copy.visible=true
   const anchor=bone==='head'?crown:upper
   anchor.add(copy)
  }
 }
 function wear(h){
  for(const {part,item} of parts)part.visible=h.worn.includes(item)
  talents.equip(h)
  talents.cover(!!h.worn[0])
 }
 const panel=document.createElement('dialog')
 panel.id='equipmentRoom'
 panel.setAttribute('aria-label','Екіпірування та рюкзак')
 panel.innerHTML=`
 <div class="gearTitle"><div><small></small><h2>Екіпірування</h2></div><button aria-label="Закрити">×</button></div>
 <div class="kit"><div></div><div class="fitting"><canvas></canvas><input type="range" min="-180" max="180" value="0" aria-label="Повернути героя"></div><div></div></div>
 <aside><h3>Рюкзак</h3><div class="bag"></div><p></p></aside>
 <output aria-live="polite"></output>`
 document.body.append(panel)
 const get=q=>panel.querySelector(q),turn=get('input'),preview=get('canvas')
 const ctx=preview.getContext('2d')
 let h,selected=-1
 const allowed=()=>selecting&&!lobby.hidden&&lobby.classList.contains('ready')&&!document.querySelector('#entry')
 function refresh(message=''){
  const level=talents.progress(h.kills).level
  const area=homeDistricts[career.data.home]||'Гість'
  get('small').textContent=heroName+'　/　'+area+'　/　Рівень '+level
  const sides=[get('.kit>div:first-child'),get('.kit>div:last-child')]
  sides.forEach(el=>el.replaceChildren())
  for(const [i,title] of slots.entries()){
   const id=h.worn[i],b=document.createElement('button')
   b.innerHTML='<small>'+title+(i>8?' '+(i-type(i)+1):'')+'</small><strong>'+(id?items[id][1]:'—')+'</strong>'
   b.title=id?bonus(id)+' · Зняти':'Обрати слот'
   b.setAttribute('aria-pressed',selected===i)
   b.onclick=()=>{
    if(!allowed())return
    selected=i
    if(id){h.worn[i]=null;commit('Знято · '+items[id][1])}
    else refresh('Обери річ для слота «'+title+'»')
   }
   sides[i<6?0:1].append(b)
  }
  const bag=get('.bag')
  bag.replaceChildren()
  const carried=career.data.inventory.filter(id=>!h.worn.includes(id))
  get('h3').textContent='Рюкзак акаунта · '+carried.length
  if(!carried.length)bag.textContent='Усі речі вдягнено'
  for(const id of carried){
   const [slot,name]=items[id],b=document.createElement('button')
   b.dataset.item=id
   b.innerHTML='<small>'+slots[slot]+'</small><strong>'+name+'</strong><span>'+bonus(id)+'</span>'
   b.onclick=()=>{
    if(!allowed()||h.worn.includes(id))return
    const free=h.worn.findIndex((value,i)=>!value&&type(i)===slot)
    const index=type(selected)===slot?selected:free<0?slot:free
    h.worn[index]=id;selected=-1
    commit('Вдягнено · '+name)
   }
   bag.append(b)
  }
  get('aside p').textContent='Натисни на річ у рюкзаку, щоб вдягнути. Натисни на вдягнену річ, щоб зняти.'
  const gear=stats(h),{power,guard}=gear
  get('output').textContent='Здоров’я '+maxHealth(level,gear)+'　·　Шкода +'+power+'%　·　Захист '+guard+'%'+(message?'　/　'+message:'')
 }
 function commit(message){
  wear(h);career.save()
  refresh(career.saved?message:'Не вдалося зберегти')
 }
 get('.gearTitle button').onclick=()=>panel.close()
 document.querySelector('#gearOpen').onclick=()=>{
  if(!allowed())return
  h=career.data.heroes[heroIds[picker.selectedIndex]]
  selected=-1;turn.value=0;refresh();panel.showModal()
  // Keep the chest, belt and hands visible in the fitting room.
  for(const prop of [guitar.instrument,bottle,phone,brush,handCamera])prop.visible=false
 }
 panel.addEventListener('close',()=>{if(selecting&&!panel.open)battle.preview(subclass)})
 // Reuse the game's rig and lighting, including animation and the current haircut.
 function draw(stage,eye,p){
  const w=scene.width,height=scene.height
  const size=Math.min(w,height*.59)
  const scale=Math.min(1,900/height)
  const pw=Math.round(size*scale),ph=Math.round(height*scale)
  if(preview.width!==pw||preview.height!==ph){preview.width=pw;preview.height=ph}
  hero.rotation.y=Math.PI+Number(turn.value)*Math.PI/180
  eye.clearViewOffset()
  eye.aspect=w/height;eye.updateProjectionMatrix()
  eye.position.set(p.x,p.y+1.05,p.z+Math.max(7.7,3.8/eye.aspect))
  eye.lookAt(p.x,p.y+.91,p.z)
  stage.background=new T.Color(0x1e1b2b)
  stage.add(hero)
  try{
   renderer.render(stage,eye)
   ctx.drawImage(scene,(w-size)/2,0,size,height,0,0,pw,ph)
  }finally{stage.background=null;world.add(hero)}
 }
 return {reward,maxHealth,restore,stats,wear,dressPeer,draw,get open(){return panel.open}}
})()
