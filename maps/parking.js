// The ground texture carries all paint. Rubber stops share one mesh per tile.
function parkingLevel(x,z,a){
 const h=terrainHeight(x,z),dx=.86*Math.cos(a),dz=-.86*Math.sin(a)
 return Math.max(Math.abs(terrainHeight(x+dx,z+dz)-h),Math.abs(terrainHeight(x-dx,z-dz)-h))<.075
}
function parkingMarkers(){
 const markers=[]
 for(const [id,,bays,stops] of parkingLots)if(stops){
  for(const [x,z,a] of bays)if(parkingLevel(x,z,a))markers.push([id,'wheelStop',x,z,a])
 }
 return markers
}
function indexParking(each,at,path){
 for(const [,q,bays] of parkingLots){
  const area=path(q,true),lines=new Path2D()
  for(const [x,z,a] of bays){
   const c=Math.cos(a),s=Math.sin(a)
   const point=(u,v)=>[x+c*u+s*v,z-s*u+c*v]
   lines.moveTo(...point(-1.28,4.41))
   lines.lineTo(...point(-1.28,-.62))
   lines.lineTo(...point(1.28,-.62))
   lines.lineTo(...point(1.28,4.41))
  }
  each(q,cell=>(cell.parking??=[]).push([area,lines]),1)
 }
 for(const [,,x,z,a] of parkingMarkers()){
  const cell=at(x,z)
  if(cell)(cell.wheels??=[]).push([x,z,a])
 }
}
function drawParking(ctx,cell){
 if(!cell.parking)return
 ctx.save()
 ctx.fillStyle='#565656'
 ctx.strokeStyle='#ff5959'
 ctx.lineWidth=.21
 for(const [area,lines] of cell.parking){
  ctx.fill(area)
  ctx.stroke(lines)
 }
 ctx.restore()
}
