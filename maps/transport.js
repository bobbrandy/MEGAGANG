// Street centre lines share vertices at junctions. Subdivide long edges for stops.
function transportRoads(){
 const nodes=new Map()
 function node(x,z){
  const key=x+','+z
  if(!nodes.has(key))nodes.set(key,{x,z,links:new Set()})
  return nodes.get(key)
 }
 for(const [kind,path] of data){
  if(kind!==4&&kind!==5)continue
  let a
  for(const pair of path.slice(1).split(' ')){
   const [x,z]=pair.split(',').map(Number),b=node(x,z)
   if(a){
    const n=Math.ceil(Math.hypot(x-a.x,z-a.z)/4)
    let prev=a
    for(let i=1;i<=n;i++){
     const next=i===n?b:node(a.x+(x-a.x)*i/n,a.z+(z-a.z)*i/n)
     if(free(prev.x,prev.z)&&free(next.x,next.z)&&free((prev.x+next.x)/2,(prev.z+next.z)/2)){
      prev.links.add(next);next.links.add(prev)
     }
     prev=next
    }
   }
   a=b
  }
 }
 return [...nodes.values()].filter(n=>n.links.size)
}

// City routes are voluntary. Only a passenger's ride suspends combat.
const transport=(()=>{
 let roads
 return {
  reset(){minibus.reset()},
  step(dt){minibus.step(dt)},
  get roads(){return roads??=transportRoads()},
  get locked(){return minibus.riding},
  get riding(){return minibus.riding}
 }
})()
