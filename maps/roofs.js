// Triangulate each pitched plane in plan view. Y points up, Z points south.
function pitchedRoof(id,h,defaultColor,edges){
 if(id===96712815||id===96712880)return // Pitched panels and seams are in the Blender models.
 const plan=roofPlans[id]
 if(!plan)return
 const [vertices,faces,slope,tone]=plan,triangles=[]
 const point=i=>{
  const [x,z,r]=vertices[i]
  return new T.Vector3(x,h+.37+r*slope,z)
 }
 const seams=new Set(),sections=new Map()
 const printTones=['#747672','#767773','#65696a','#858785','#959590','#8d9190','#979a97','#a7a9a4','#477152','#b3b6b2','#939993','#698570']
 for(const face of faces){
  const ring=face.map(i=>new T.Vector2(vertices[i][0],vertices[i][1]))
  for(const tri of T.ShapeUtils.triangulateShape(ring,[])){
   const [a,b,c]=tri.map(i=>point(face[i]))
   let dst=triangles
   if(id===223252124){
    const tint=printTones[face[0]]
    if(!sections.has(tint))sections.set(tint,[])
    dst=sections.get(tint)
   }
   dst.push(a.x,a.y,a.z,c.x,c.y,c.z,b.x,b.y,b.z)
  }
  for(let j=0;j<face.length;j++){
   const i=face[j],k=face[(j+1)%face.length]
   if(i>=k||(!vertices[i][2]&&!vertices[k][2]))continue
   const key=i+':'+k
   if(seams.has(key))continue
   seams.add(key)
   const start=point(i),end=point(k),line=end.clone().sub(start),mid=start.lerp(end,.5)
   if(line.length()<.2)continue
   const cap=new T.CylinderGeometry(.075,.075,line.length(),5)
   cap.applyQuaternion(new T.Quaternion().setFromUnitVectors(new T.Vector3(0,1,0),line.normalize()))
   batch(cap,'#514f4c',mid.x,mid.y,mid.z)
  }
 }
 if(triangles.length)sections.set(eastHomes[id]?defaultColor:tone?'#'+tone:defaultColor,triangles)
 for(const [color,positions] of sections){
  const geo=new T.BufferGeometry()
  geo.setAttribute('position',new T.Float32BufferAttribute(positions,3))
  batch(geo,color,0,0,0)
 }
 for(const edge of edges){
  edge.boxAt(edge.l/2,.12,h+.25,edge.l+.45,.2,.48,'#554f49')
  edge.boxAt(edge.l/2,.34,h+.18,edge.l+.22,.125,.14,'#73716c')
 }
}

// Ridge direction from the aerial view. End wall finish and pitches estimated.
const laneGables=new Map([
 [141244581,[0,.28]],
 [279648708,[1,.39]],[279652079,[1,.46]],
 [279652084,[0,.51]],[279652086,[1,.47]]
])
function laneRoof(id,edges,h,roof,wall,gable=laneGables.get(id)){
 const [end,slope]=gable,e=edges[end],opp=edges[end+2]
 const half=(e.l+opp.l)/4,depth=(edges[(end+1)%4].l+edges[(end+3)%4].l)/2
 const [x,z]=e.at(e.l/2,-depth/2),base=h+.35,rise=half*slope
 const triangle=new T.Shape()
 triangle.moveTo(-half,0);triangle.lineTo(half,0);triangle.lineTo(0,rise);triangle.closePath()
 const attic=new T.ExtrudeGeometry(triangle,{depth,bevelEnabled:false})
 batch(attic.translate(0,0,-depth/2),wall,x,base,z,e.A)
 const run=half+.32,len=run*Math.hypot(1,slope),angle=Math.atan(slope)
 const metal='#686560'
 for(const side of [-1,1]){
  const panel=(width,y,d,tint)=>{
   const g=new T.BoxGeometry(len,width,d).rotateZ(-side*angle)
   g.translate(side*run*.5,rise-run*slope*.5+y,0)
   batch(g,tint,x,base,z,e.A)
  }
  panel(.145,.055,depth+.56,roof)
  const [u,v]=e.at(e.l/2+side*run,-depth/2)
  batch(new T.BoxGeometry(.15,.16,depth+.65),metal,u,base-.17,v,e.A)
 }
 batch(new T.BoxGeometry(.21,.16,depth+.64),metal,x,base+rise+.12,z,e.A)
 for(const a of [e,opp]){
  const m=a.l/2
  a.boxAt(m,.02,base+.02,a.l+.34,.15,.21,'#eee4d0')
  a.boxAt(m,.085,base+.74,.74,.72,.19,'#ded8c4')
  for(let i=0;i<5;i++)a.boxAt(m,.19,base+.53+i*.105,.57,.068,.07,'#494c4b')
 }
}

// Roseva 18. Six regular levels and a mansard, based on the February 2022
// construction photo. The rear wing and dormer spacing are estimates.
function rivieraWalk(){
 const x=173.99,z=268.245
   g.save();g.scale(3,3)
   const walk=new Path2D('M'+x+','+z+' L175.79,268.25 175.79,278.85')
   paint(walk,null,'#92877c',3.18)
   paint(walk,null,'#b9b1a3',2.92)
   g.restore()
}
