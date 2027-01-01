// One point at level one, then one per level. Each kill is worth 10 XP.
const talents=(()=>{
 const paths=['Харизма','Агресія','Популярність']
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
 runnerFaces.friend('yarik',0)[0].add(hair)
 function style(parent,ids){
  for(const child of parent.children){child.geometry.dispose();child.material.dispose()}
  parent.clear()
  if(!ids.length)return
  const [sweep,crest,dye]=paths.map((_,i)=>ids.filter(n=>Math.floor(n/5)===i).length)
  const scalp=rings.filter(([y])=>y>=.072).map(([y,w,d,z])=>[y,w+.003,d+.003,z])
  sections(parent,scalp,new T.MeshStandardMaterial({color:dye?0x422139:0x301914}),null,
   (y,u,v,z)=>z+.01*Math.max(0,v)*(1-T.MathUtils.smoothstep(y,.072,.089)))
  // Tapered locks in head space. Each row follows the curvature of the skull.
  const positions=[],tints=[],indices=[]
  for(let row=0;row<8;row++)for(let j=-13;j<=13;j++){
   const k=j/13,z=(row-3.7)*.023
   const x=.088*k*Math.sqrt(1-(z/.119)**2)
   const y=.137*Math.sqrt(Math.max(.05,1-(x/.114)**2-(z/.132)**2))
   const ridge=Math.exp(-k*k*9)*(crest*.014+(crest ? .023 : 0))
   const h=.032+.007*Math.cos(j*7+row*2)+ridge+sweep*.006
   const base=positions.length/3
   const tone=new T.Color(0x40241e).multiplyScalar(.65+.38*Math.cos(j*5+row))
   const tip=new T.Color(dye?[0,0x9656dc,0xc357fd,0xff51be,0xff66e5,0x55ffef][dye]:crest>sweep?0xd34521:0xb6773f)
   for(let a=0;a<=7;a++){
    const t=a/7,r=.012*(1-t*t)+.0001
    const c=tone.clone().lerp(tip,t*t*(dye?1:.62))
    for(let b=0;b<6;b++){
     const angle=b*Math.PI/3
     positions.push(x+.008*k*t+(sweep*.005+.013*(sweep>0))*t*t+r*Math.cos(angle)*.64,
      y-.02+h*Math.sin(t*2.15),z+.04*t*t+.004*Math.sin(j)*t+r*Math.sin(angle))
     tints.push(c.r,c.g,c.b)
     if(a){const q=base+a*6+b,v=base+a*6+(b+1)%6;indices.push(q-6,q,v,v,v-6,q-6)}
    }
   }
  }
  const geo=new T.BufferGeometry()
  geo.setAttribute('position',new T.Float32BufferAttribute(positions,3))
  geo.setAttribute('color',new T.Float32BufferAttribute(tints,3))
  geo.setIndex(indices);geo.computeVertexNormals()
  parent.add(new T.Mesh(geo,new T.MeshStandardMaterial({vertexColors:true,roughness:.72,side:T.DoubleSide})))
 }
 return {paths,colors,costs,nodes,progress,spent,available,validate,style,equip:ids=>style(hair,ids)}
})()
