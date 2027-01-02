// One point at level one, then one per level. Each kill is worth 10 XP.
const talents=(()=>{
 const paths=['Борідка','Чубчик','Волосся']
 const colors=['#48e2cf','#ff8058','#cd96ff']
 const costs=[1,4,4,16,51]
 const nodes=[
  ['Впевненість','heart'],
  ['Витримка','shield'],
  ['Подих','cross'],
  ['Спокій','shield'],
  ['Незламність','crown'],
  ['Натиск','blade'],
  ['Швидкі руки','bolt'],
  ['У яблучко','target'],
  ['Ривок','bolt'],
  ['Берсерк','crown'],
  ['Перший підписник','star'],
  ['Донати','star'],
  ['Чат','cross'],
  ['Рейд','bolt'],
  ['Мільйонник','crown']
 ]
 function progress(kills){
  let level=1
  while(level<228){
   const need=10+2*(level-1)**2
   if(kills<need)return {level,xp:kills*10,goal:need*10}
   kills-=need;level++
  }
  return {level}
 }
 const spent=ids=>ids.reduce((sum,id)=>sum+costs[id%5],0)
 function available(ids,id){
  const root=id-id%5
  return [true,ids.includes(root),ids.includes(root),ids.includes(root+1)||ids.includes(root+2),ids.includes(root+3)][id%5]
 }
 function validate(value,kills){
  const ids=[]
  if(Array.isArray(value))nodes.forEach((_,id)=>{
   if(value.includes(id)&&available(ids,id))ids.push(id)
  })
  return spent(ids)<=progress(kills).level?ids:[]
 }
 const hair=new T.Group()
 head.add(hair)
 // The same face sources are used in the mirror and on remote players.
 function sources(id,i){
  if(id==='bogdan')return runnerFaces.bogdan(i)
  if(id==='nikita')return [head.children.find(o=>o.material===portrait),locks,...(i===1?[glasses]:[])]
  return runnerFaces.friend(id,i)
 }
 const haircut=ids=>ids.some(n=>n>=10)
 function base(id,i,ids,hat,shades){
  const parts=sources(id,i).filter(o=>!(runnerFaces.hair.has(o)&&(hat||haircut(ids)||(ids.some(n=>n>=5)&&runnerFaces.hats.includes(o))))&&!(o===glasses&&shades))
  if(id==='evgeniy'&&!hat)parts.push(roles.bow)
  return parts
 }
 function equip(h){
  const id=heroIds[picker.selectedIndex]
  const slot=heroStyle()
  const visible=base(id,slot,h.talents,h.worn[0],h.worn.includes('shades'))
  roles.bow.visible=visible.includes(roles.bow)
  for(const part of sources(id,slot))if(runnerFaces.hair.has(part)||part===glasses)part.visible=visible.includes(part)
  style(hair,h.talents,id)
 }
 const lengths=ids=>paths.map((_,i)=>ids.filter(n=>Math.floor(n/5)===i).length)
 let covered=false
 function cover(value){covered=value;for(const child of hair.children)child.visible=!covered||child.userData.zone===0}
 const material=new T.MeshStandardMaterial({vertexColors:true,roughness:.82,side:T.DoubleSide})
 const cache=new Map()
 const bytes=data=>Uint8Array.from(atob(data),c=>c.charCodeAt(0)).buffer
 function style(parent,ids,id){
  const profile=id==='yarik'?yarikHair:heroHair[id]
  parent.clear()
  lengths(ids).forEach((level,i)=>{
   if(!level)return
   const key=id+":"+i+":"+level
   if(!cache.has(key)){
    const zone=profile.zones[i]
    const positions=Float32Array.from(new Int16Array(bytes(zone.poses[level-1])),n=>n/50000)
    const colors=new Float32Array(positions.length)
    const verticesPerLock=positions.length/3/zone.colors.length
    zone.colors.forEach((tone,j)=>{
     const color=new T.Color('#'+profile.tones[tone])
     for(let k=0;k<verticesPerLock;k++)color.toArray(colors,3*(verticesPerLock*j+k))
    })
    const geo=new T.BufferGeometry()
    geo.setAttribute('position',new T.BufferAttribute(positions,3))
    geo.setAttribute('color',new T.BufferAttribute(colors,3))
    geo.setIndex(new T.BufferAttribute(new Uint16Array(bytes(zone.indices)),1))
    geo.computeVertexNormals()
    cache.set(key,geo)
   }
   const part=new T.Mesh(cache.get(key),material)
   part.userData.zone=i
   part.visible=parent!==hair||!covered||i===0
   parent.add(part)
  })
 }
 return {paths,colors,costs,nodes,progress,spent,available,validate,lengths,cover,style,equip,base}
})()
