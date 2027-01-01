// Reconstruct roof surfaces in the streamed tile. Vertex colours use the
// existing opaque batch, so extra ridges do not create per-house draw calls.
function neighbourhoodRoof(plan,pts,level,cap,wall,quad,shape=plan[0],steepness=.53){
 const skeleton=plan[5]
 const at=(p,h=0)=>[p.x,level+h,p.y]
 const triangle=(a,b,c,tone)=>quad(a,b,c,c,tone)
 if(skeleton){
  const [nodes,faces]=skeleton
  const slope=Math.min(steepness,4.2/Math.max(.1,...nodes.map(v=>v[2])))
  const vertices=nodes.map(([x,z,d])=>[x,level+d*slope,z])
  for(const f of faces){
   const outline=f.map(i=>new T.Vector2(nodes[i][0],nodes[i][1]))
   for(const [a,b,c] of T.ShapeUtils.triangulateShape(outline,[]))
    triangle(vertices[f[a]],vertices[f[b]],vertices[f[c]],cap)
  }
  return
 }
 if(pts.length!==4||shape.startsWith('flat')){
  for(const [a,b,c] of T.ShapeUtils.triangulateShape(pts,[]))triangle(at(pts[a]),at(pts[b]),at(pts[c]),cap)
  return
 }
 const span=i=>pts[i].distanceTo(pts[(i+1)%4])
 const start=span(0)+span(2)>span(1)+span(3)?1:0
 const [a,b,c,d]=Array.from({length:4},(_,j)=>pts[(start+j)%4])
 const left=a.clone().lerp(b,.5),right=c.clone().lerp(d,.5)
 const half=(a.distanceTo(b)+c.distanceTo(d))*.25
 const height=Math.min(4.2,steepness*half),length=left.distanceTo(right)
 const inset=shape==='gabled'?0:Math.min(.5,half/Math.max(.1,length))*(shape==='half-hipped'?.45:1)
 const r=at(left.clone().lerp(right,inset),height),s=at(right.clone().lerp(left,inset),height)
 quad(at(b),at(c),s,r,cap);quad(at(d),at(a),r,s,cap)
 for(const [u,v,peak] of [[a,b,r],[c,d,s]]){
  if(shape==='half-hipped'){
   const mid=u.clone().lerp(v,.5),p=at(u.clone().lerp(mid,.55),height*.55),q=at(v.clone().lerp(mid,.55),height*.55)
   quad(at(u),at(v),q,p,wall);triangle(p,q,peak,cap)
   // Continue both side slopes up to the clipped hip, without gaps at the gable.
   triangle(at(u),p,peak,cap);triangle(at(v),peak,q,cap)
  }else triangle(at(u),at(v),peak,shape==='gabled'?wall:cap)
 }
}

// Sample both triangles in exactly the order used by the tile and Blender export.
// A stack needs support at all four corners, including on concave roofs.
function roofSupport(x,z,angle){
 const c=Math.cos(angle)*.23,s=Math.sin(angle)*.23
 const samples=[[x,z,-Infinity]]
 for(const i of [-1,1])for(const j of [-1,1])
  samples.push([x+i*c+j*s,z-i*s+j*c,-Infinity])
 function face(a,b,d){
  const u=b[0]-a[0],v=b[2]-a[2],p=d[0]-a[0],q=d[2]-a[2],det=u*q-v*p
  if(Math.abs(det)<1e-8)return
  for(const sample of samples){
   const dx=sample[0]-a[0],dz=sample[1]-a[2]
   const m=(dx*q-dz*p)/det,n=(dz*u-dx*v)/det
   if(m>=-1e-7&&n>=-1e-7&&m+n<=1.0000001)
    sample[2]=Math.max(sample[2],a[1]+m*(b[1]-a[1])+n*(d[1]-a[1]))
  }
 }
 return {face,level(){
  const heights=samples.map(p=>p[2]),top=Math.max(...heights)
  return top-Math.min(...heights)<1.1?top:null
 }}
}
