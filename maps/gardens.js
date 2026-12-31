// Estimated private gardens. A mapped fence takes precedence in residential.py.
function indexGardens(each,at,path){
 for(const [id,q,edges,shrubs,gate] of gardens){
  // The door of no. 207 is recessed into the side veranda.
  const approach=id===281028373?[...bandery207Point(3.66,2.1),...bandery207Point(3.66,5.3),...q.slice(2)]:q
  const walk=path(approach)
  each(approach,cell=>(cell.gardenPaths??=[]).push(walk),1)
  if(gate.length){
   const cell=at(gate[0],gate[1])
   if(cell)(cell.wickets??=[]).push(gate)
  }
  for(const [x,z] of shrubs){
   const cell=at(x,z)
   if(cell)(cell.gardenShrubs??=[]).push([id,x,z])
  }
  for(const [x,z,u,v] of edges){
   const cell=at((x+u)/2,(z+v)/2)
   if(cell)(cell.gardenEdges??=[]).push([id,x,z,u,v])
  }
 }
}
function gardenWalls(cell,district){
 const posts=new Set()
 const steel=['#595953','#724435','#575f5e','#325647','#80473c','#64686b','#60564e']
 const wood=['#997152','#aa7757','#684e3b','#897662']
 for(const [id,x,z,u,v] of cell.gardenEdges||[]){
  const dx=u-x,dz=v-z,len=Math.hypot(dx,dz),angle=-Math.atan2(dz,dx)
  const kind=id%11
  const mesh=kind<5?'fold':kind<8?'boards':kind===8?'hedge':kind===9?'picket':'rail'
  const H=(kind<5?1.66:kind<8?1.45:1.24)+(id%17)*.014
  const color=kind<5?steel[id%steel.length]:kind<8?wood[id%wood.length]:undefined
  const post=kind<4?'pier':'stake'
  const n=Math.max(1,Math.round(len/2.82))
  for(let j=0;j<=n;j++){
   const X=x+dx*j/n,Z=z+dz*j/n
   if(mesh!=='hedge'&&(kind<8||j===n)){
    const key=Math.round(X*10)*200000+Math.round(Z*10)
    if(!posts.has(key)){
     district.put(post,X,terrainHeight(X,Z)-.06,Z,angle,1,H+.06)
     posts.add(key)
    }
   }
   if(j===n)continue
   const a=X+dx/(2*n),b=Z+dz/(2*n)
   const bottom=terrainHeight(X,Z),top=terrainHeight(X+dx/n,Z+dz/n)
   district.put(mesh,a,(bottom+top)/2-.06,b,angle,len/(3*n),H,1,color,(top-bottom)/3)
  }
 }
 for(const [x,z,angle] of cell.wickets||[]){
  district.put('wicket',x,terrainHeight(x,z),z,angle)
 }
 for(const [id,x,z] of cell.gardenShrubs||[]){
  const size=.68+id%8*.069
  district.put('privet',x,terrainHeight(x,z),z,id%6,size,size,size)
 }
}
