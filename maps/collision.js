// Register original paths once. Canvas still performs the exact polygon/edge test.
const wallCells=new Map(),cellSize=20,noWalls=[]
function indexWall(path,points,margin=0){
 const xs=points.map(p=>p[0]),zs=points.map(p=>p[1])
 const cell=v=>Math.floor(v/cellSize)
 // 0.6 m is the collision stroke radius. Extra padding covers custom round fixtures.
 const d=margin+.61
 const x0=cell(Math.min(...xs)-d),x1=cell(Math.max(...xs)+d)
 const z0=cell(Math.min(...zs)-d),z1=cell(Math.max(...zs)+d)
 for(let i=x0;i<=x1;i++)for(let j=z0;j<=z1;j++){
  const key=i+1024*j
  if(!wallCells.has(key))wallCells.set(key,[])
  wallCells.get(key).push(path)
 }
 walls.push(path)
}
function wallsAt(x,z){
 return wallCells.get(Math.floor(x/cellSize)+1024*Math.floor(z/cellSize))||noWalls
}
function insideWall(x,z){
 for(const path of wallsAt(x,z))if(g.isPointInPath(path,x,z))return true
 return false
}

// Sweep a padded camera through nearby wall paths. Move inward immediately;
// ease back out when the corner has cleared the lens.
let cameraReach=Infinity
function cameraClearance(origin,direction,maximum,dt){
 const previousWidth=g.lineWidth
 g.lineWidth=.36
 function blocked(d){
  const x=origin.x+d*direction.x,z=origin.z+d*direction.z
  const opening=atb.passage(x,z,.17)
  if(opening!==undefined)return !opening
  for(const path of wallsAt(x,z)){
   if(g.isPointInPath(path,x,z)||g.isPointInStroke(path,x,z))return true
  }
  return false
 }
 let safe=maximum
 for(let d=.26;d<maximum+.26;d+=.26){
  const end=Math.min(d,maximum)
  if(!blocked(end))continue
  let lo=d-.26,hi=end
  for(let i=0;i<6;i++){
   const mid=.5*(lo+hi)
   if(blocked(mid))hi=mid
   else lo=mid
  }
  safe=Math.max(.16,lo-.035)
  break
 }
 g.lineWidth=previousWidth
 if(cameraReach>=safe)cameraReach=safe
 else cameraReach+=Math.min(10*dt,(safe-cameraReach)*(1-Math.exp(-dt*9)))
 if(safe-cameraReach<.005)cameraReach=safe
 return cameraReach
}
