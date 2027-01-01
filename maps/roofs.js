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
function rivieraFront(points,edges,levels){
 const top=levels.at(-1),stone='#e1ddd2',white='#eee5cd',frame='#373630'
 const roof='#474548',panel='#486568',base='#747679'
 const ring=points.slice(0,-1).map(([x,z])=>new T.Vector2(x,-z))
 const cap=new T.ExtrudeGeometry(new T.Shape(ring),{depth:3.15,bevelEnabled:false})
 cap.rotateX(-Math.PI/2)
 const p=cap.attributes.position
 for(let i=0;i<p.count;i++){
  if(p.getY(i)<1)continue
  p.setX(i,160+(p.getX(i)-160)*.85)
  p.setZ(i,270+(p.getZ(i)-270)*.85)
 }
 cap.computeVertexNormals()
 batch(cap,roof,0,top+.32,0)
 for(const [side,e] of edges.entries()){
  const {boxAt:b,l}=e,n=Math.max(3,Math.round(l/3.45)),w=l/n
  b(l/2,.12,.32,l+.05,.64,.34,base)
  b(l/2,.16,top+.24,l+.35,.28,.58,frame)
  for(let j=0;j<n;j++){
   const t=(j+.5)*w
   const tower=l>14&&(j===1||j===n-2)
   const balcony=(side===4||side===5)&&j>=n/2-1&&j<n/2+1
   const wide=tower||balcony
   for(let floor=0;floor<levels.length-1;floor++){
    const y=levels[floor],dy=levels[floor+1]-y
    const d=wide?.41:.1,glass='#607880'
    const width=w*(wide?.83:.61),height=dy-(wide?.53:1.04)
    b(t,d,y+dy/2,w-.012,dy-.05,2*d+.04,floor===0?base:tower?panel:stone)
    b(t,2*d+.055,y+dy/2,width+.15,height+.14,.12,frame)
    const panes=wide?3:2
    for(let i=0;i<panes;i++)
     b(t+width*((i+.5)/panes-.5),2*d+.136,y+dy/2,width/panes-.072,height,.06,glass)
    b(t,2*d+.18,y+dy*.69,width,.059,.054,frame)
    b(t,2*d+.11,y+(dy-height)/2-.08,width+.22,.083,.32,white)
    if(balcony&&floor){
     b(t,1.05,y+.065,w,.15,2.1,white)
     b(t,1.99,y+1.12,w,.064,.088,frame)
     const end=j===Math.ceil(n/2-1)?-1:1
     const edge=t+end*(w/2-.045)
     b(edge,1.43,y+1.12,.074,.064,1.16,frame)
     for(let i=0;i<5;i++)b(edge,.99+.24*i,y+.62,.036,.98,.036,frame)
     for(let i=0;i<10;i++)b(t+w*((i+.5)/10-.5),1.99,y+.62,.034,.98,.036,frame)
    }
   }
   if(j===0||j===n-1||j%2===0)continue
   b(t,-.85,top+1.43,1.92,2.21,2.33,roof)
   b(t,.36,top+1.4,1.69,1.79,.16,white)
   for(const s of [-1,1])b(t+s*.39,.47,top+1.4,.72,1.58,.08,'#607880')
   b(t,-.74,top+2.58,2.12,.15,2.73,frame)
  }
  for(const y of levels.slice(1))b(l/2,.45,y,l+.15,.18,1.04,white)
  for(const t of [.22,l-.22])b(t,.22,top/2,.42,top,.57,white)
  if(side===5){
   const t=l/2
   b(t,.98,1.45,3.8,2.9,.27,frame)
   for(const s of [-1,1]){
    b(t+s*.64,1.16,1.4,1.18,2.56,.14,'#607880')
    b(t+s*.12,1.3,1.29,.048,.73,.081,stone)
   }
   b(t,1.58,3.02,4.59,.18,3.27,frame)
   for(const s of [-1,1]){
    b(t+s*1.72,1.15,1.45,.32,2.9,.52,stone)
    b(t+s*1.72,1.44,2.22,.13,.51,.1,'#f3d9a1')
   }
   b(t,1.48,.06,4.32,.16,3.02,base)
   // Connect the entrance to the mapped end of the drive without crossing the lawn.
   const [x,z]=e.at(t,2.1)
   g.save();g.scale(3,3)
   const walk=new Path2D('M'+x+','+z+' L175.79,268.25 175.79,278.85')
   paint(walk,null,'#92877c',3.18)
   paint(walk,null,'#b9b1a3',2.92)
   g.restore()
  }
 }
}
