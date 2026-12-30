// Shevchenko park. Locations from OSM. Ride height and period from the reopening report.
// The steelwork, colours, car count and orientation are visual reconstructions.
function carousel(){
 const x=529.66,z=458.39,gold='#e9b644',white='#ffedc3'
 const palette=['#d34b60','#22928c','#7063ac','#dc9c31']
 function disk(y,r,h,color){batch(new T.CylinderGeometry(r,r,h,40),color,x,y,z)}
 disk(.04,5.51,.48,'#635852');disk(.38,5.15,.22,gold);disk(.52,5.11,.12,'#ad6245')
 disk(2,1.14,3.8,'#2f8d8c');disk(3.84,5.3,.48,white)
 disk(3.58,5.36,.1,gold);disk(4.09,5.37,.1,gold)
 disk(5.43,.092,1.42,gold)
 batch(new T.SphereGeometry(.26,12,8),gold,x,6.11,z)
 for(let i=0;i<20;i++){
  const a=i*Math.PI/10,c=Math.cos(a),s=Math.sin(a)
  let ponyScale=1
  function put(g,t,y,r,col){
   if(ponyScale!==1){
    g.scale(ponyScale,ponyScale,ponyScale)
    t*=ponyScale;y=seat+(y-seat)*ponyScale;r=radius+(r-radius)*ponyScale
   }
   batch(g,col,x+r*s+t*c,y,z+r*c-t*s,a)}
  function oval(t,y,r,w,h,d,col,turn=0){
   put(new T.SphereGeometry(1,10,7).scale(w,h,d).rotateZ(turn),t,y,r,col)
  }
  put(new T.CylinderGeometry(.28,5.41,1.46,4,1,true,-Math.PI/20,Math.PI/10),0,4.85,0,i%2?white:palette[i/2%4])
  oval(0,3.84,5.31,.42,.18,.12,palette[i%4])
  for(const t of [-.61,.61])oval(t,3.84,5.31,.063,.063,.073,'#fff2bd')
  const r=i%2?2.57:4.15,y=1.46+.12*(i%3),paint=palette[i%4]
  put(new T.CylinderGeometry(.046,.046,3.1,8),0,2.1,r,gold)
  const seat=y,radius=r
  ponyScale=i%2?.83:1
  // Carved profiles in the tangent plane of the platform.
  function carve(rows,col,offset=0,n=8){
   const points=[],indices=[]
   if(rows.length>=5){
    const path=new T.CatmullRomCurve3(rows.map(([x,y])=>new T.Vector3(x,y,0)))
    const radii=new T.CatmullRomCurve3(rows.map(([,,h,w=h])=>new T.Vector3(h,w,0)),false,'catmullrom',.36)
    rows=path.getPoints(2*(rows.length-1)).map(({x,y},j)=>{
     const width=radii.getPoint(j/(2*(rows.length-1)))
     return [x,y,width.x,width.y]
    })
    n=12
   }
   rows.forEach(([u,v,h,w=h],j)=>{
    const a=rows[Math.max(j-1,0)],b=rows[Math.min(j+1,rows.length-1)]
    const angle=Math.atan2(b[1]-a[1],b[0]-a[0])
    for(let k=0;k<n;k++){
     const t=k*2*Math.PI/n,d=h*Math.cos(t)
     points.push(u-d*Math.sin(angle),v+d*Math.cos(angle),w*Math.sin(t))
     const l=j*n+k,m=j*n+(k+1)%n
     if(j)indices.push(l-n,m-n,l,l,m-n,m)
    }
   })
   const g=new T.BufferGeometry()
   g.setAttribute('position',new T.Float32BufferAttribute(points,3))
   g.setIndex(indices);put(g,0,y,r+offset,col)
  }
  const coat=['#81503a','#d5c9b0','#473834','#ae7048'][i%4],leather='#483128',mane=i%4===2?'#b49a74':'#362923'
  carve([[-.57,.02,0],[-.52,.04,.16],[-.39,.04,.226,.199],[-.21,0,.203,.18],[.03,-.02,.216,.19],[.26,.008,.244,.191],[.39,.04,.178,.14],[.46,.06,0]],coat,0,12)
  carve([[.18,-.07,0],[.26,.11,.193,.153],[.32,.29,.145,.116],[.383,.454,.124,.088],[.47,.52,.094],[.54,.52,0]],coat,0,10)
  carve([[.332,.51,0],[.423,.49,.119,.1],[.526,.462,.101,.084],[.627,.387,.069],[.693,.331,.074,.065],[.76,.303,0]],coat)
  carve([[.46,.595,0],[.328,.564,.055],[.235,.437,.079],[.147,.319,.071],[.035,.188,0]],mane)
  carve([[-.414,.16,0],[-.55,.141,.064],[-.662,.017,.089],[-.717,-.16,.093],[-.85,-.26,.058],[-.91,-.235,0]],mane)
  oval(-.06,y+.112,r,.249,.145,.215,paint)
  oval(-.067,y+.212,r,.221,.067,.196,leather)
  for(const dir of [-1,1]){
   const off=dir*.111,step=dir*.114
   carve([[.416,.535,0],[.426,.586,.038],[.447,.709,0]],coat,dir*.055,6)
   oval(.526,y+.502,r+dir*.081,.019,.016,.012,'#181821')
   oval(.701,y+.351,r+dir*.057,.018,.012,.008,mane)
   carve([[.274,.041,.09],[.319,-.135,.079],[.49+step,-.244,.052],[.412+step,-.39,.033],[.422+step,-.446,.042]],coat,off)
   carve([[-.365,.08,.102],[-.32,-.132,.101],[-.505+step,-.316,.047],[-.49+step,-.5,.032],[-.46+step,-.557,.041]],coat,off)
   for(const [u,v] of [[.433,-.467],[-.449,-.58]])carve([[u+step-.012,v+.036,.039],[u+step,v,.054],[u+step+.025,v-.035,.055],[u+step+.026,v-.036,0]],mane,off)
   carve([[-.102,.213,.019],[-.074,-.07,.014],[-.086,-.145,.019]],leather,dir*.202,5)
   put(new T.TorusGeometry(.04,.009,4,8),-.084,y-.151,r+dir*.205,gold)
   carve([[.42,.58,.012],[.483,.41,.014],[.631,.343,.012],[.665,.409,.012]],leather,dir*.088,5)
   oval(.611,y+.353,r+dir*.085,.021,.021,.013,gold)
  }
  ponyScale=1
  if(i%5!==0){
   put(new T.CylinderGeometry(.031,.031,1.13,6),0,.86,5.41,white)
   for(const level of [.48,1.33])put(new T.BoxGeometry(1.7,.047,.05),0,level,5.41,white)
  }
 }
}
function parkWheel(){
 const x=548.98,z=429.05,axis=.82,level=elevation(x,z),hub=14.85,radius=12.8
 const c=Math.cos(axis),s=Math.sin(axis),steel='#d7d9d4',navy='#346084'
 const local=(u,d)=>[x+c*u+s*d,z-s*u+c*d]
 function support(g,u,y,d,col){
  const [X,Z]=local(u,d)
  batch(g,col,X,y,Z,axis)
 }
 function rod(a,b,r){
  const dir=b.clone().sub(a)
  return new T.CylinderGeometry(r,r,dir.length(),7).applyQuaternion(new T.Quaternion().setFromUnitVectors(new T.Vector3(0,1,0),dir.normalize()))
 }
 pad=level
 support(new T.BoxGeometry(14.4,1.26,8.7),0,-.17,0,'#908a81')
 const exclusion=new Path2D()
 for(const [u,d] of [[-7.2,-4.35],[7.2,-4.35],[7.2,4.35],[-7.2,4.35]])exclusion.lineTo(...local(u,d))
 exclusion.closePath();indexWall(exclusion,[[x,z]],9)
 for(const dir of [-1,1]){
  for(const k of [-1,1]){
   const a=new T.Vector3(k*6,0,dir*3.82),b=new T.Vector3(0,hub,dir*2.35)
   support(rod(a,b,.28),k*3,hub/2,dir*3.085,steel)
   support(new T.BoxGeometry(1.35,1.22,1.04),k*6,.62,dir*3.82,navy)
  }
  support(new T.BoxGeometry(7.5,.2,.22),0,5.66,dir*3.25,steel)
 }
 support(new T.CylinderGeometry(.55,.55,5.67,20).rotateX(Math.PI/2),0,hub,0,navy)
 pad=null
 // Merge the rotating rim, spokes and struts. Cabins stay upright by translation only.
 const wheel=new T.Group()
 world.add(wheel);wheel.position.set(x,level+hub,z);wheel.rotation.y=axis
 const rim=[],cars=[],count=16
 function add(g,u=0,v=0,w=0){
  const pos=(g.index?g.toNonIndexed():g).attributes.position
  for(let i=0;i<pos.count;i++)rim.push(pos.getX(i)+u,pos.getY(i)+v,pos.getZ(i)+w)
 }
 for(const side of [-1,1]){
  for(const r of [radius,radius-.94])add(new T.TorusGeometry(r,.085,6,96),0,0,1.22*side)
  for(let i=0;i<count*2;i++){
   const a=i*Math.PI/count
   const end=new T.Vector3(radius*Math.cos(a),radius*Math.sin(a),1.22*side)
   const start=new T.Vector3(0,0,side*1.72),mid=start.clone().lerp(end,.5)
   add(rod(start,end,i%2?.034:.069),mid.x,mid.y,mid.z)
   const next=new T.Vector3((radius-.94)*Math.cos(a+.09817),(radius-.94)*Math.sin(a+.09817),side*1.22)
   const m=next.clone().lerp(end,.5)
   add(rod(next,end,.044),m.x,m.y,m.z)
  }
 }
 for(let i=0;i<count;i++){
  const a=i*2*Math.PI/count
  add(new T.CylinderGeometry(.083,.083,2.8,8).rotateX(Math.PI/2),radius*Math.cos(a),radius*Math.sin(a),0)
 }
 const geometry=new T.BufferGeometry()
 geometry.setAttribute('position',new T.Float32BufferAttribute(rim,3));geometry.computeVertexNormals()
 const spin=new T.Mesh(geometry,new T.MeshStandardMaterial({color:steel,roughness:.65}))
 wheel.add(spin);spin.castShadow=true;spin.receiveShadow=true
 function seats(g,y,col){
  const inst=new T.InstancedMesh(g,new T.MeshStandardMaterial({color:col||0xffffff}),count)
  inst.castShadow=true;inst.receiveShadow=true;inst.frustumCulled=false
  if(!col)for(let i=0;i<count;i++)inst.setColorAt(i,new T.Color(['#2787bc','#de5649','#4f9767','#eba535'][i%4]))
  wheel.add(inst);cars.push([inst,y])
 }
 seats(new T.CylinderGeometry(.99,.78,.81,10),-1.11)
 seats(new T.CylinderGeometry(.6,1.06,.22,10),.095)
 seats(new T.CylinderGeometry(.99,.99,.08,10),-.66,steel)
 for(const side of [-1,1])seats(new T.BoxGeometry(.061,1.15,.075).translate(0,0,side*.89),-.42,steel)
 const mat=new T.Matrix4()
 return t=>{
  spin.rotation.z=t*(2*Math.PI/300000)
  for(let i=0;i<count;i++){
   const a=i*2*Math.PI/count+spin.rotation.z
   for(const [inst,y] of cars)inst.setMatrixAt(i,mat.makeTranslation(radius*Math.cos(a),radius*Math.sin(a)+y,0))
  }
  for(const [inst] of cars)inst.instanceMatrix.needsUpdate=true
 }
}

// Park railway OSM 491969483, closing tunnel 491969490. Gauge estimated.
const parkRailPlan=[[439.29, 325.37], [430.11, 327.29], [427.11, 328.92], [425.08, 331.44], [423.92, 334.13], [423.44, 337.21], [423.54, 340.19], [424.5, 342.79], [426.24, 345.21], [428.17, 346.84], [430.68, 348.48], [433.29, 349.43], [435.9, 349.53], [467.18, 344.05], [469.89, 342.79], [471.62, 340.87], [473.46, 338.56], [474.72, 335.58], [475.01, 332.4], [474.72, 329.41], [473.17, 326.42], [471.72, 324.5], [467.96, 322.57], [463.32, 322.0], [451.64, 323.44]]
const railCentre=[]
function parkRailway(){
 const spline=new T.CatmullRomCurve3(parkRailPlan.map(([x,z])=>new T.Vector3(x,0,z)),true)
 const count=Math.ceil(spline.getLength()/.61),rails=[[],[]]
 const path=new Path2D()
 const saved=pad
 pad=null
 for(let j=0;j<count;j++){
  const {x,z}=spline.getPointAt(j/count),v=spline.getTangentAt(j/count)
  const angle=-Math.atan2(v.z,v.x)
  const {at,box}=parkFrame(x,z,angle)
  railCentre.push([x,z]);path.lineTo(x,z)
  box(0,.026,0,.148,.085,1.15,j%3?'#5c4c40':'#796755')
  for(let i=0;i<2;i++){
   const [u,w]=at(0,i?.35:-.35)
   rails[i].push(new T.Vector3(u,elevation(u,w)+.106,w))
  }
 }
 path.closePath()
 g.save();g.scale(3,3);paint(path,null,'#8f8980',1.72);g.restore()
 pad=0
 for(const rail of rails)batch(new T.TubeGeometry(new T.CatmullRomCurve3(rail,true),count,.042,6,true),'#575655',0,0,0)
 pad=saved
 const {solid,box,put}=parkFrame(445.465,324.405,.155)
 const green='#385b53',trim='#e1d1a5'
 for(const s of [-1,1]){
  box(0,.84,s*1.17,12.5,2.52,.17,green)
  solid(0,s*1.17,12.5,.17)
  box(0,.18,s*1.17,12.57,.55,.24,'#76726b')
  box(0,2.07,s*1.17,12.6,.16,.28,trim)
 }
 // Arched lining with open ends, extruded along the mapped centreline.
 function arch(r,inner,l,t,col){
  const shape=new T.Shape()
  shape.absarc(0,0,r,0,Math.PI,false)
  shape.absarc(0,0,inner,Math.PI,0,true)
  shape.closePath()
  const geo=new T.ExtrudeGeometry(shape,{depth:l,bevelEnabled:false,curveSegments:12})
  put(geo.translate(0,0,-l/2).rotateY(Math.PI/2),t,2.1,0,col)
 }
 arch(1.27,1.1,12.5,0,green)
 for(const t of [-6.25,-3.125,0,3.125,6.25]){
  arch(1.335,1.05,.17,t,trim)
  for(const s of [-1,1])box(t,1.02,s*1.18,.17,2.18,.26,trim)
 }
}
function railClearance(x,z){
 return x>420&&x<479&&z>318&&z<354&&railCentre.some(([u,v])=>(x-u)**2+(z-v)**2<2.56)
}
