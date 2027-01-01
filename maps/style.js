// Body sections in metres. Rows specify height, half-width and depth radius.
const V=T.Vector3,legs=[],knees=[],wardrobe=[],skin=0xc18a6c
// Shared weave and shallow creases, shaded independently of the sun.
const weave=(()=>{
 const c=document.createElement('canvas');c.width=c.height=256
 const ctx=c.getContext('2d'),pixels=ctx.createImageData(256,256)
 for(let y=0;y<256;y++)for(let x=0;x<256;x++){
  const a=x*Math.PI/128,b=y*Math.PI/128
  const fold=Math.sin(9*b+2*Math.cos(a*3+b)+Math.sin(a*5))
  const value=226+8*Math.sin(a*6+b)+7*Math.cos(x*3+y)+13*fold-29*Math.pow(Math.max(0,fold),12)+Math.random()*22
  pixels.data.set([value,value,value,255],4*(256*y+x))
 }
 ctx.putImageData(pixels,0,0)
 const map=new T.CanvasTexture(c);map.colorSpace=T.SRGBColorSpace;map.anisotropy=4
 return map
})()
function fabric(color){return cloth(color,weave)}
function cloth(color,map){
 return new T.MeshStandardMaterial({color,map:map||null,roughness:.86,bumpMap:grain,bumpScale:.00028})
}
function make(parent,geo,mat,x=0,y=0,z=0){
 const m=new T.Mesh(geo,mat);parent.add(m);m.position.set(x,y,z);m.castShadow=m.receiveShadow=true;return m
}
function group(parent,x,y,z){
 const m=new T.Group();parent.add(m);m.position.set(x,y,z);return m
}
function oval(parent,mat,x,y,z,w,h,d){
 const m=make(parent,new T.SphereGeometry(1,buildingOpponent?12:28,buildingOpponent?8:18),mat,x,y,z);m.scale.set(w,h,d);return m
}
function sections(parent,rows,mat,uvFn,shape,arc=1){
 const pos=[],uv=[],idx=[],N=buildingOpponent?24:72
 rows.forEach(([y,w,d,offset=0],j)=>{
 for(let i=0;i<=N;i++){
  const a=(i/N-.5)*Math.PI*2*arc+(arc===1?0:Math.PI),u=Math.sin(a),v=Math.cos(a)
  const z=offset-v*d
  pos.push(-w*u,y,shape?shape(y,u,v,z):z)
  uv.push(...(uvFn?uvFn(y,u,v,j):[i/N,j/(rows.length-1)]))
  let k=j*(N+1)+i
  if(j&&i)idx.push(k-N-2,k-N-1,k,k-N-2,k,k-1)
 }
 })
 const geo=new T.BufferGeometry()
 geo.setAttribute('position',new T.Float32BufferAttribute(pos,3));geo.setAttribute('uv',new T.Float32BufferAttribute(uv,2));geo.setIndex(idx);geo.computeVertexNormals()
 return make(parent,geo,mat)
}
const flesh=cloth(skin),head=group(hero,0,1.666,-.018)
head.rotation.z=-.025
head.scale.set(.96,.93,.99)
head.position.y=1.65
neck(hero,flesh,1.524,0,-1)
const faceMap=photo(portraitPhoto)
const portrait=portraitSurface(faceMap,false)
const profile=[[-.125,.009,.025,-.054,20],[-.116,.038,.049,-.037,107],[-.099,.059,.069,-.021,169],[-.078,.074,.084,-.01,211],[-.055,.084,.093,-.005,250],[-.03,.095,.102,0,283],[0,.099,.107,0,309],[.04,.102,.111,.002,312],[.078,.093,.1,.002,276],[.106,.074,.081,.003,201],[.123,.047,.051,0,120],[.135,.001,.002,0,2]]
const rings=[]
for(let j=1;j<profile.length;j++)for(let k=0;k<8;k++)rings.push(profile[j].map((x,i)=>profile[j-1][i]+(x-profile[j-1][i])*k/8))
rings.push(profile.at(-1))
function faceUV(y,u,v,j){
 let x=rings[j][4]*u,b=-y*2820
 if(v<0){x*=1+v*.45;b=Math.min(b,248)}
 return [(629+x*.97+b*.235)/1520,1-(452-x*.235+b*.97)/1464]
}
sections(head,rings,portrait,faceUV,(y,u,v,z)=>{
 if(v<=0)return z
 return z-facialRelief(u*.098,y)-.021*u*u*v
})
for(const s of [-1,1])ear(head,flesh,s,.095,-.023,-1)
const glasses=group(head,0,0,0)
const lens=new T.MeshStandardMaterial({color:0x15151c,roughness:.19,metalness:.28})
{
 const wool=fabric(0x592f3a),hem=fabric(0x472532)
 const hat=group(glasses,0,0,.005)
 hat.rotation.x=-.088
 sections(hat,[[.048,.113,.123],[.073,.115,.124],[.1,.109,.116],[.122,.094,.1],[.142,.069,.076],[.153,.038,.045],[.155,.002,.003]],wool)
 sections(hat,[[.04,.111,.12],[.043,.118,.126],[.05,.118,.127],[.078,.117,.127],[.084,.115,.125],[.085,.11,.119]],hem)
 const ribs=[],tri=[]
 for(let i=0;i<148;i++){
  const a=i/148*Math.PI*2
  for(let j=0;j<=6;j++){
   const k=ribs.length/3,theta=a+.002*Math.sin(j*3+i)
   const h=.044+.0064*j
   for(const side of [-1,0,1]){
    const radius=.1188-.0014*Math.abs(side)-.00025*j
    ribs.push(radius*Math.sin(theta+.015*side),h,(radius+.009)*Math.cos(theta+.015*side))
   }
   if(j)for(const l of [k,k+1])tri.push(l-3,l-2,l,l,l-2,l+1)
  }
 }
 const ribGeo=new T.BufferGeometry()
 ribGeo.setAttribute('position',new T.Float32BufferAttribute(ribs,3))
 ribGeo.setIndex(tri);ribGeo.computeVertexNormals()
 make(hat,ribGeo,new T.MeshStandardMaterial({color:0x653444,roughness:.91,side:T.DoubleSide}))
 const metal=new T.MeshStandardMaterial({color:0x4c4136,metalness:.52,roughness:.34})
 const glass=lens.clone()
 glazing(glass)
 function wire(points,r=.0017,closed=false){
  const line=new T.CatmullRomCurve3(points.map(p=>new V(...p)),closed)
  make(glasses,new T.TubeGeometry(line,closed?48:18,r,6,closed),metal)
 }
 for(const s of [-1,1]){
  oval(glasses,glass,s*.041,.001,-.109,.038,.024,.007).rotation.y=-s*.28
  const rim=[]
  for(let k=0;k<32;k++){
   const a=k*Math.PI/16,u=.037*Math.cos(a)
   rim.push([s*(.041+u),.001+.024*Math.sin(a),-.109+.28*u])
  }
  wire(rim,.0022,true)
  wire([[s*.077,.008,-.099],[s*.093,.008,-.083],[s*.101,.006,-.04],[s*.104,.005,.002],[s*.098,-.018,.021]],.0024)
 }
 wire([[-.007,.009,-.118],[0,.012,-.12],[.007,.009,-.118]],.002)
}
const travelCloth=cloth(0xffffff,photo(wornOutfits))
travelCloth.bumpMap=travelCloth.map;travelCloth.bumpScale=.0018
const clothingCenters=[276,769,1256]
const outfits=[
 [suitPhoto,982,1246,638,201,475,1216,0x26334c,0x212531,0x262122],
 [coatPhoto,932,1490,549,114,256,477,0x343542,0x344c6b,0x504d43],
 [shirtPhoto,564,1130,350,78,267,652,0x8e99b2,0x70182e,0x99968c]
]
const torsoRows=[[.805,.197,.151],[.82,.197,.15],[.92,.17,.128],[1.02,.16,.118],[1.08,.157,.114],[1.14,.161,.12],[1.26,.178,.13],[1.35,.195,.133],[1.414,.217,.117],[1.45,.218,.108],[1.498,.075,.069]]
const garmentRows=[]
for(let i=1;i<torsoRows.length;i++){
 const a=torsoRows[i-1],b=torsoRows[i],n=Math.ceil((b[0]-a[0])/.012)
 for(let j=0;j<n;j++)garmentRows.push(a.map((x,k)=>T.MathUtils.lerp(x,b[k],j/n)))
}
garmentRows.push(torsoRows.at(-1))
// Fabric folds forward over the shirt band. The tips follow the upper spine.
function shirtCollar(parent,index){
 const mat=fabric([0x222836,0x293342,0x8192a5][index])
 mat.side=T.DoubleSide
 const piping=cloth([0x444858,0x4f5661,0xabb9c5][index])
 const row=[[1.479,.064,.063],[1.505,.059,.058],[1.513,.061,.061],[1.516,.066,.065],[1.511,.072,.069],[1.492,.084,.082],[1.472,.098,.096]]
 const band=sections(parent,row,mat,null,null,.953)
 const pos=band.geometry.attributes.position
 const hem=[]
 for(let j=0;j<row.length;j++)for(let i=0;i<=72;i++){
  const k=j*73+i,x=pos.getX(k),z=pos.getZ(k)
  const front=T.MathUtils.smoothstep(-z,.0,.057)
  const fold=T.MathUtils.smoothstep(j,3,6)
  const tip=Math.max(0,1-Math.abs(Math.abs(x)-.049)/.048)*front*fold
  const y=pos.getY(k)-front*.017-tip*.027
  pos.setXYZ(k,x,y,z-front*(.011+.012*fold)-.021*tip)
  if(j===6)hem.push(new V().fromBufferAttribute(pos,k))
 }
 band.geometry.computeVertexNormals()
 make(band,new T.TubeGeometry(new T.CatmullRomCurve3(hem),92,.0011,5),piping)
 const placket=new T.PlaneGeometry(1,1,16,12)
 const p=placket.attributes.position
 for(let k=0;k<p.count;k++){
  const t=.5-p.getY(k),x=p.getX(k)*(.041-.018*t)
  p.setXYZ(k,x,1.496-.089*t,-.076-.049*Math.min(1,t*1.86)+x*x*1.2)
 }
 placket.computeVertexNormals()
 make(band,placket,mat)
 for(const y of [1.42,1.457,1.484])oval(band,piping,0,y,y<1.44?-.128:y<1.47?-.119:-.091,.005,.005,.002)
 return band
}
function tailor(y,u,v,z){
 const cinch=Math.exp(-((y-1.024)**2)/.027)
 const shoulder=Math.exp(-((y-1.32)**2)/.006)
 const drape=.0038*Math.sin(68*y+3*u+1.4*Math.cos(5*u))+.0019*Math.sin(119*y-4*u)
 const pleat=.0027*Math.cos(18*u+11*y)*shoulder+.002*Math.sin(22*u)*(1-T.MathUtils.smoothstep(y,.84,1.04))
 return z-v*(drape*cinch+pleat)
}
for(const [src,W,H,c,r,top,bottom,color,pants,boots] of outfits){
 const tex=photo(src)
 const front=new T.MeshLambertMaterial({map:tex,emissiveMap:tex,emissive:0x393939})
 const coat=sections(hero,garmentRows,front,(y,u,v)=>{
  const t=(1.498-y)/.693
  if(v<0)return [(c-r*.72+u*r*.12)/W,1-(top+(bottom-top)*(.35+.42*t))/H]
  const inset=src===suitPhoto?.19*T.MathUtils.smoothstep(t,.77,.94):0
  return [(c+u*r*(.805-inset+.078*Math.cos(t*6))*(y>1.47?.34:1))/W,1-(top+(bottom-top)*t)/H]
 },tailor)
 const jacket=fabric(color)
 // Split the two projections at the side seams so UVs never cross atlas tiles.
 const geo=coat.geometry.toNonIndexed(),center=clothingCenters[wardrobe.length]
 coat.geometry.dispose();coat.geometry=geo
 coat.material=[front,travelCloth]
 const indices=[[],[]],pos=geo.attributes.position
 for(let j=0;j<pos.count;j+=3){
  const rear=pos.getZ(j)+pos.getZ(j+1)+pos.getZ(j+2)>0
  indices[+rear].push(j,j+1,j+2)
  if(rear)for(let k=j;k<j+3;k++){
   const x=pos.getX(k),y=pos.getY(k),t=(1.498-y)/.693
   geo.attributes.uv.setXY(k,(center+550*x)/1536,1-(26+425*t)/1024)

  }
 }
 geo.setIndex(indices.flat())
 geo.addGroup(0,indices[0].length,0)
 geo.addGroup(indices[0].length,indices[1].length,1)
 shirtCollar(coat,wardrobe.length)
 const seam=new T.CatmullRomCurve3(garmentRows.map(([y,w,d])=>new V(0,y,tailor(y,0,-1,d))))
 make(coat,new T.TubeGeometry(seam,36,.0018,5),cloth(new T.Color(color).multiplyScalar(.52)))
 wardrobe.push({coat,jacket,pants:fabric(pants),boots:Object.assign(fabric(boots),{vertexColors:true,roughness:.54})})
}
// Sweep across the toe box, instep and heel. Local forward is -Z.
function footwear(ankle,side,upper,trainer=false){
 const root=group(ankle,0,0,0)
 if(trainer)root.rotation.y=Math.PI
 const profile=[
 [-.204,0,-.024],[-.201,.024,-.009],[-.191,.046,-.002],
 [-.171,.059,.002],[-.15,.064,.005],[-.133,.066,.007],
 [-.115,.067,.013],[-.098,.066,.024],[-.081,.063,.039],
 [-.064,.061,.056],[-.047,.06,.073],[-.028,.059,.081],
 [0,.061,.086],[.032,.062,.083],[.06,.059,.078],
 [.078,.05,.074],[.089,.032,.066],[.094,0,.048]]
 const sections=24
 let pos=[],uv=[],colors=[],idx=[]
 function vertex(x,y,z,c,u=0,v=0){
  pos.push(x,y,z);uv.push(u,v);colors.push(...c)
  return pos.length/3-1
 }
 function finish(mat){
  const g=new T.BufferGeometry()
  for(const [key,data,size] of [['position',pos,3],['uv',uv,2],['color',colors,3]])
   g.setAttribute(key,new T.Float32BufferAttribute(data,size))
  g.setIndex(idx);g.computeVertexNormals()
  pos=[];uv=[];colors=[];idx=[]
  return make(root,g,mat)
 }
 const offset=z=>-side*.012*Math.max(0,(-z-.09)/.114)
 const rise=z=>.016*Math.max(0,(-z-.15)/.054)**2
 for(let j=0;j<profile.length;j++){
  const [z,w,h]=profile[j]
  for(let k=0;k<=sections;k++){
   const a=(k/sections-.5)*Math.PI
   const x=Math.sign(a)*Math.pow(Math.abs(Math.sin(a)),.75)
   const f=Math.pow(Math.cos(a),.73)
   const y=-.049+(h+.049)*f
   const seam=j===4||j===14||k===5||k===19
   const tone=(seam?.66:1)*(.64+.36*f)*(z>-.125&&z<-.041&&Math.abs(x)<.51?.55:1)
   const i=vertex(offset(z)+x*w,y,z,[tone,tone,tone],k/sections,j/17)
   if(j&&k)idx.push(i-sections-2,i-1,i,i-sections-2,i,i-sections-1)
  }
 }
 upper.vertexColors=true
 const vamp=finish(upper)
 // Rubber edge, narrow welt, heel lift and tread wrap around a closed footprint.
 const rim=[]
 for(const s of [-1,1])for(const [z,w] of s<0?profile:profile.slice().reverse())rim.push([z,w*s])
 const rubber=trainer?.29:.028
 const levels=[[-.074,.89,.013],[-.071,1,.022],[-.057,1.034,rubber],[-.053,1.04,rubber*1.35],[-.051,1.043,.014],[-.046,1.046,.119],[-.042,1.016,.052],[-.042,.91,.023]]
 const center=vertex(0,-.074,-.05,[.015,.014,.013])
 for(let j=0;j<levels.length;j++){
  const [y,scale,c]=levels[j]
  for(let k=0;k<rim.length;k++){
   const [z,x]=rim[k],wear=.84+.16*Math.sin(341*z)
   const i=vertex(offset(z)+x*scale,y+rise(z),z,[c*wear,c*.93*wear,c*.78*wear])
   const prev=k?i-1:i+rim.length-1
   if(j)idx.push(prev-rim.length,prev,i,i, i-rim.length,prev-rim.length)
   else idx.push(center,prev,i)
  }
 }
 // Round cords cross over a recessed tongue.
 for(let j=0;j<4;j++)for(const s of [-1,1]){
  const [z,w,h]=profile[7+j]
  for(let k=0;k<=8;k++){
   const t=k/8,x=(t-.5)*.995
   const y=h+s*(t-.5)*.012+.004-.009*(2*t-1)**2+s*.002
   for(let r=0;r<6;r++){
    const a=r*Math.PI/3,c=trainer?.16:.26
    const i=vertex(offset(z)+x*w,y+.0024*Math.cos(a),z+s*(t-.5)*.012+.0024*Math.sin(a),[c,c*.87,c*.69])
    const next=i-r+(r+1)%6
    if(k)idx.push(i-6,next-6,i,i,next-6,next)
   }
  }
 }
 finish(new T.MeshStandardMaterial({vertexColors:true,side:T.DoubleSide,roughness:.72}))
 return vamp
}
const ankles=[],limbs=[],shoes=[],sleeves=[]
const sole=cloth(0x171719)
for(const s of [-1,1]){
 const leg=bone(hero,s*.09,.889,0),knee=bone(leg,0,-.413,0)
 legs.push(leg);knees.push(knee)
 limbs.push(riggedLimb(leg,knee,false,s,sole))
 const ankle=group(knee,0,-.402,0)
 ankles.push(ankle)
 shoes.push(footwear(ankle,s,wardrobe[0].boots))
}
const idleArm=bone(hero,-.205,1.397,0)
function fist(elbow,mat,side,closed=false){
 const hand=group(elbow,0,-.309,0)
 const palm=sections(hand,[[-.029,.013,.031],[-.019,.022,.041],[.006,.023,.043],[.028,.024,.036],[.05,.029,.035],[.068,.032,.036]],mat)
 palm.position.x=side*.002
 handAnatomy(hand,mat,side,closed)
 hand.userData.relaxed=hand.children.slice()
 return hand
}
function sleeve(parent){
 const elbow=bone(parent,0,-.299,0)
 const side=parent===idleArm?-1:1
 sleeves.push(riggedLimb(parent,elbow,true,side,sole))
 const hand=fist(elbow,flesh,side)
 // A wrist stays attached to the forearm when the held object rotates.
 sections(hand,[[-.017,.017,.022],[.001,.024,.032],[.033,.029,.035],[.068,.032,.036]],flesh)
 return {elbow,hand}
}
const left=sleeve(idleArm)
left.elbow.rotation.x=.21
function outfit(i){
 const chosen=wardrobe[i]
 wardrobe.forEach((v,j)=>{v.collar.visible=v.coat.visible=j===i})
 glasses.visible=i===1
 kit.belt.visible=kit.bag.visible=i!==0
 const center=clothingCenters[i]
 for(const leg of limbs)dressLimb(leg,center,false,false)
 for(const sleeve of sleeves)dressLimb(sleeve,center,true,i===2)
 for(const m of shoes)m.material=chosen.boots
}
// The combat origin stays fixed. Only the skeleton moves relative to it.
let pelvis,spine,cycle=0,pace=0
// The combat heading changes immediately. Only the visible skeleton carries
// angular momentum. Always measure the signed shortest arc across +/- pi.
let turnRoot,visualYaw=null,bank=0,pivotStep=0
let satchelSwing=0,satchelVelocity=0
function resetFacing(){
 satchelSwing=satchelVelocity=0
 visualYaw=null
 bank=pivotStep=pace=cycle=0
 turnRoot.rotation.y=0
}
function steerBody(dt,moving,dx=0,dz=0){
 // Face along a wall when collision removes one component of motion.
 // The hero root still carries the instantaneous combat heading.
 const yaw=moving&&!transport.locked&&dx*dx+dz*dz>1e-10?Math.atan2(-dx,-dz):hero.rotation.y
 if(visualYaw===null||transport.locked){
  resetFacing()
  visualYaw=yaw
  turnRoot.rotation.y=Math.atan2(Math.sin(yaw-hero.rotation.y),Math.cos(yaw-hero.rotation.y))
  return
 }
 const arc=Math.atan2(Math.sin(yaw-visualYaw),Math.cos(yaw-visualYaw))
 const limit=(moving?15:10)*dt
 const step=T.MathUtils.clamp(arc*(1-Math.exp(-dt*(moving?19:14))),-limit,limit)
 visualYaw=yaw+step-arc
 const offset=visualYaw-hero.rotation.y
 turnRoot.rotation.y=Math.atan2(Math.sin(offset),Math.cos(offset))
 const rate=dt>0?step/dt:0
 bank+=(T.MathUtils.clamp(rate*.023,-.235,.235)-bank)*(1-Math.exp(-dt*17))
 pivotStep=(pivotStep+Math.abs(step)/2.25)%1
}
function dress(){
 const torso=hero.children.filter(o=>!legs.includes(o))
 pelvis=bone(hero,0,.889,0)
 spine=bone(pelvis,0,0,0)
 for(const o of torso){o.position.y-=.889;spine.add(o)}
 for(const outfit of wardrobe){
  const coat=outfit.coat
  const details=coat.children.slice()
  const body=drapeTorso(skinTorso(coat,pelvis,spine))
  // Collar follows the neck. The centre seam bends with the jacket.
  for(const detail of details){
   detail.position.y-=.889
   if(detail.geometry.type==='TubeGeometry')body.add(drapeTorso(skinTorso(detail,pelvis,spine)))
   else {spine.add(detail);outfit.collar=detail}
  }
  outfit.coat=body
 }
 kit.belt=drapeTorso(skinTorso(kit.belt,pelvis,spine))
 pelvis.add(kit.bag)
 turnRoot=group(hero,0,0,0)
 turnRoot.add(pelvis,...legs)
 hero.traverse(o=>{if(o.isMesh)o.castShadow=true})
 contact(hero,0,.24)
 for(const m of mobs)contact(m.body,-.9)
 shot.material.emissiveIntensity=.11
}
function followSun(p){
 sun.target.position.copy(p)
 sun.position.set(p.x-39,p.y+37,p.z+28)
}
// Solve a two-link leg from a planted ankle target. The two rigs face opposite Z directions.
// The planted foot sweeps twice the reach during the support part of a cycle.
function strideSupport(run){return .56-.265*run}
function strideReach(run){return .203+.123*run}
function stridePose(hip,knee,ankle,phase,amount,run,sign,drop,rest,pivotLift=0,support=strideSupport(run)){
 const swing=Math.max(0,(phase-support)/(1-support))
 const lift=Math.sin(Math.PI*swing)
 const reach=strideReach(run)
 const travel=phase<support?1-2*phase/support:-Math.cos(Math.PI*swing)-.48*run*Math.sin(2*Math.PI*swing)
 // Pivot on the ball of the foot before lift-off, then relax the ankle in flight.
 const push=amount*(.34+.23*run)*T.MathUtils.smoothstep(phase,support*.64,support)*
  (1-T.MathUtils.smoothstep(swing,0,.32))
 let forward=T.MathUtils.lerp(rest,travel*reach,amount)+.166*(1-Math.cos(push))+.074*Math.sin(push)
 // Probe the heel and ball in the visible character frame. A sharp height
 // discontinuity is a stair riser, so plant on a level tread instead of tilting.
 const owner=hip.parent
 const actor=sign===1?hero:owner
 const yaw=actor.rotation.y+(sign===1?owner.rotation.y:0)
 const s=Math.sin(yaw),c=Math.cos(yaw)
 const scale=actor.scale.y
 const lateral=(hip.position.x+.8*Math.sin(hip.rotation.z))*scale
 const x=actor.position.x+lateral*c,z=actor.position.z-lateral*s
 const ground=d=>footHeight(x-sign*s*d*scale,z-sign*c*d*scale)/scale
 const base=actor.position.y/scale-(sign===1?0:.9)
 const heel=ground(forward-.068),toe=ground(forward+.156)
 const stair=Math.abs(toe-heel)>.092
 const grade=stair?0:Math.atan2(toe-heel,.224)
 let floor=stair?ground(forward+.046):heel+.068*Math.tan(grade)
 if(stair){
  // Move an overhanging toe or heel just inside the tread.
  const shift=toe>floor+.09?-1:heel>floor+.09?1:0
  for(let n=0;shift&&n<6;n++){
   if(ground(forward+(shift<0?.156:-.068))<=floor+.09)break
   forward+=shift*.022
  }
  floor=Math.max(floor,ground(forward+.15),ground(forward-.06))
 }
 const clearance=amount*lift*(.102+run*(.22+.087*Math.cos(Math.PI*swing)))
 const rise=T.MathUtils.clamp(floor-base,-.22,.34)
 const planted=1-T.MathUtils.smoothstep(clearance,0,.24)
 const terrain=rise>0?rise*(1-.46*(1-planted)):rise*planted
 const height=(sign===1?.815:.808)+drop-pivotLift-.166*Math.sin(push)+.074*(1-Math.cos(push))-clearance-terrain
 const pitch=sign*(grade*planted-push-amount*lift*(.32+.55*run)*(1-swing))
 const landed=amount>.44&&phase<support&&ankle.userData.phase>.65
 Object.assign(ankle.userData,{hip,knee,sign,forward,height,pitch,phase,landed})
 const span=-knee.position.y-ankle.position.y-.0005
 return T.MathUtils.clamp(height-Math.sqrt(Math.max(0,span*span-forward*forward)),0,.19)*planted
}
// Lower both hip joints equally to keep the supporting leg within reach.
function plantFoot(ankle,lowerBy){
 const {hip,knee,sign,forward,pitch}=ankle.userData
 const height=ankle.userData.height-lowerBy
 hip.position.y-=lowerBy
 const upper=-knee.position.y,lower=-ankle.position.y
 const length=Math.min(upper+lower-.0001,Math.hypot(forward,height))
 const bend=Math.acos(T.MathUtils.clamp((length*length-upper*upper-lower*lower)/(2*upper*lower),-1,1))
 hip.rotation.x=sign*(Math.atan2(forward,height)+Math.atan2(lower*Math.sin(bend),upper+lower*Math.cos(bend)))
 knee.rotation.x=-sign*bend
 ankle.rotation.x=pitch-hip.rotation.x-knee.rotation.x
}
const recoil={time:0,direction:new V()}
// Both wrists are targets in the same moving chest frame. The elbow pole
// selects the downward, outward solution of the two-link arm.
function reachWrist(shoulder,forearm,side,wrist){
  const line=wrist.sub(shoulder.position)
  const a=-forearm.elbow.position.y,b=-forearm.hand.position.y,d=line.length()
  line.normalize()
  const along=(a*a-b*b+d*d)/(2*d)
  const pole=phone.visible?new V(.22,-.86,-1):new V(side*.48,-1,.18)
  pole.addScaledVector(line,-pole.dot(line)).normalize()
  const upper=line.clone().multiplyScalar(along).addScaledVector(pole,Math.sqrt(Math.max(0,a*a-along*along)))
  const lower=line.multiplyScalar(d).sub(upper)
  const x=new V().crossVectors(upper,lower).normalize(),y=upper.normalize().negate()
  shoulder.quaternion.setFromRotationMatrix(new T.Matrix4().makeBasis(x,y,new V().crossVectors(x,y)))
  forearm.elbow.rotation.set(Math.acos(T.MathUtils.clamp((d*d-a*a-b*b)/(2*a*b),-1,1)),0,0)
 }
function aimCamera(raise,breath){
 const center=new V(.044,.382+.351*raise+.003*breath,-.381+.205*raise)
 const lens=new T.Quaternion().setFromEuler(new T.Euler(-.18*(1-raise)-spine.rotation.x,-spine.rotation.y*.83,-spine.rotation.z*.86,'YXZ'))
 const reach=(shoulder,forearm,side,offset)=>reachWrist(shoulder,forearm,side,offset.applyQuaternion(lens).add(center))
 reach(arm,right,1,new V(.077,-.012,.042))
 reach(idleArm,left,-1,new V(-.055,-.068,-.066))
 handCamera.quaternion.copy(arm.quaternion).multiply(right.elbow.quaternion).invert().multiply(lens)
 handCamera.position.set(-.077,.012,-.042).applyQuaternion(handCamera.quaternion)
 head.rotation.x-=.09*raise
 head.rotation.y-=.055*raise
}
function animateStyle(t,moving,dt=0,speed=0,shopping=false){
 faceTime.value=t*.001
 if(!shopping){followSun(hero.position);updateGrass(hero.position)}
 if(selecting&&!battle.demo&&!shopping)resetFacing()
 else pace+=((moving?speed:0)-pace)*(1-Math.exp(-dt*17))
 const weight=Math.min(1,pace/3.8),sprint=T.MathUtils.smoothstep(pace,3.8,6.8)
 // At sprint speed spend less of the cycle on the ground. At low speed
 // the step is shorter, so cadence must account for the blended reach.
 const strideLength=2*strideReach(1)/strideSupport(1)+sprint*.75
 const support=2*strideReach(1)/strideLength
 cycle=(cycle+dt*pace/(strideLength*Math.max(.35,weight)))%1
 const a=cycle*Math.PI*2,wave=Math.cos(a)*weight
 const bounce=Math.cos(2*a-1.82)
 const drop=-.012-weight*(.061+.035*bounce+.02*sprint)
 const breath=Math.sin(t*.0026)
 pelvis.position.y=.889+drop+.003*breath
 const lead=T.MathUtils.clamp(-turnRoot.rotation.y,-1.1,1.1)
 const pivot=(1-weight)*T.MathUtils.smoothstep(Math.abs(bank),.018,.12)
 pelvis.position.x=.014*wave-.083*bank*weight
 pelvis.rotation.y=.048*wave
 spine.rotation.set(-.013+.006*breath-weight*(.106+.105*sprint),-.173*wave+.013*breath+.41*lead,.033*wave+bank*weight*.82,'YXZ')
 head.rotation.set(-spine.rotation.x*.8+.012*breath,-spine.rotation.y*.82+.73*lead,-.025-spine.rotation.z*.7)
 let lowerBy=0
 for(let j=0;j<2;j++){
  const leg=legs[j],side=j?1:-1
  leg.position.y=.889+drop
  leg.rotation.z=side*(.078-.056*weight)
  const footTurn=Math.max(0,side*Math.sin(pivotStep*2*Math.PI))
  leg.rotation.y=-side*(.095-.091*weight)+lead*pivot*.31*footTurn
  lowerBy=Math.max(lowerBy,stridePose(leg,knees[j],ankles[j],(cycle+.5*j)%1,weight,1,1,drop,side*.053,pivot*footTurn*.056,support))
 }
 pelvis.position.y-=lowerBy
 for(const ankle of ankles)plantFoot(ankle,lowerBy)
 left.elbow.rotation.set(0,0,0)
 right.elbow.rotation.set(0,0,0)
 for(const part of left.hand.userData.relaxed)part.visible=!handCamera.visible&&!trading.tablet.visible
 // The leading forearm folds toward the ribs while the trailing elbow opens.
 const swing=weight*Math.cos(a+.34)*(.63+.21*sprint)
 const elbowDrive=.24+weight*(.92+.19*sprint)
 const drawBack=.14+weight*(.28+.07*sprint)
 idleArm.rotation.set(-drawBack-swing,0,-.116-.038*weight+.009*breath)
 left.elbow.rotation.x=elbowDrive-.23*swing
 arm.rotation.z=.116+.03*weight
 const relaxed=!trading.tablet.visible&&!brush.visible&&!handCamera.visible&&!bottle.visible&&!phone.visible&&!jug.visible&&!handMud.visible&&!pastry.visible&&!wrapMeal.visible&&!heatStick.visible&&!coffeeCup.visible
 for(const part of right.hand.userData.relaxed)part.visible=relaxed
 if(relaxed){
  arm.rotation.x=-drawBack+swing
  right.elbow.rotation.x=elbowDrive+.23*swing
 }else right.elbow.rotation.x=1.48
 head.rotation.x+=.053*speech.value
 const posing=!selecting||battle.demo
 // Add the Blender clip before wrist IK so grips still follow the face.
 if(posing&&casting.current)applyGesture(casting.current)
 if(brush.visible&&posing)combatFX.paintPose()
 else brush.bundle.morphTargetInfluences[0]=0
 if(phone.visible){
  const lift=casting.current?.id==='phone'?weaponMotion(casting.current).lift:1
  const target=new V(.116,-.073,-.026).applyQuaternion(head.quaternion).add(head.position)
  target.lerp(new V(.23,.18,-.34),1-lift)
  reachWrist(arm,right,1,target.clone().add(new V(.024,-.044,.009).applyQuaternion(head.quaternion)))
  phone.quaternion.copy(arm.quaternion).multiply(right.elbow.quaternion).invert().multiply(head.quaternion)
  right.hand.worldToLocal(phone.position.copy(spine.localToWorld(target)))
 }else if(posing&&!handCamera.visible&&!brush.visible&&combatFX.throwing()){
  combatFX.throwPose()
 }else if(bottle.visible){
  arm.rotation.x=.45
  bottle.rotation.set(-1.93,0,0)
 }
 // Apply impact in character space without moving the collision origin.
 if(recoil.time>0&&!selecting){
  const elapsed=.34-recoil.time
  const pulse=Math.sin(Math.min(1,(elapsed+.022)/.36)*Math.PI)*Math.exp(-elapsed*5.3)
  const local=recoil.direction.clone().applyAxisAngle(new V(0,1,0),-hero.rotation.y-turnRoot.rotation.y)
  spine.rotation.x+=.43*pulse*local.z
  spine.rotation.z-=.46*pulse*local.x
  head.rotation.x+=.21*pulse*local.z
  head.rotation.z-=.19*pulse*local.x
  idleArm.rotation.z-=.37*pulse
  arm.rotation.z+=.37*pulse
  recoil.time=Math.max(0,recoil.time-dt)
 }
 if(handCamera.visible){
  aimCamera(posing?handCamera.userData.raise||0:0,breath)
  combatFX.alignFlash()
 }
 if(posing)actionPose()
 if(posing&&deskMode.active)deskMode.pose()
 const tension=.69*weight*Math.sin(a-.84)+.29*lead
 for(const {mesh,scale} of draped){
  mesh.morphTargetInfluences[0]=scale*weight*(.58+.22*sprint-.18*Math.cos(2*a-2.36))
  mesh.morphTargetInfluences[1]=scale*tension
  for(let i=0;i<2;i++)mesh.morphTargetInfluences[2+i]=T.MathUtils.smoothstep(legs[i].rotation.x,.34,1.08)
 }
 // Damped strap motion continues briefly when the runner stops.
 const target=weight*Math.cos(a-.68)*(.09+.045*sprint)-.17*bank
 for(let remaining=Math.min(dt,.1);remaining>0;remaining-=1/120){
  const step=Math.min(remaining,1/120)
  satchelVelocity+=step*(310*(target-satchelSwing)-18*satchelVelocity)
  satchelSwing+=step*satchelVelocity
 }
 kit.bag.position.x=-.109+.053*satchelSwing
 kit.bag.position.z=.159+.012*weight*(1+bounce)+.035*Math.abs(satchelSwing)
 kit.bag.rotation.set(.07+weight*.11*bounce,-.15+satchelSwing,-.109+.055*wave+.68*satchelSwing)
 looseHair.morphTargetInfluences[0]=-.28*wave+bank*1.9+.08*breath
 looseHair.morphTargetInfluences[1]=weight*(.58+.31*bounce)+.15*breath
 footWaves.update(dt)
 if(!selecting)plantPressure.step(dt)
 shot.material.emissive.copy(shot.material.color)
}
// Keep the scalp continuous from crown to nape.
const hairRows=[[-.086,.075,.061,.042],[-.074,.089,.078,.032],[-.048,.097,.091,.024],[-.016,.103,.101,.017],[.038,.106,.111,.009],[.081,.096,.104,.006],[.112,.076,.081,.003],[.132,.045,.049],[.139,.001,.001]]
const locks=sections(head,hairRows,portrait,(y,u,v)=>[.4,.7],null,.657)
const hp=locks.geometry.attributes.position
for(let k=0;k<hp.count;k++){
 const x=hp.getX(k),y=hp.getY(k),z=hp.getZ(k)
 const edge=T.MathUtils.smoothstep(.03-z,0,.08)
 const wave=Math.sin(184*x+16*y+29*z)+.61*Math.sin(347*x-21*y)
 // Close the crown over the forehead and bury its lower rim beneath the fringe.
 const cap=T.MathUtils.smoothstep(y,.071,.11)
 if(cap>0){
  const [,w,d,offset=0]=hairRows[Math.floor(k/73)]
  const a=(k%73/72-.5)*Math.PI*2*(.657+.343*cap)
  const front=T.MathUtils.smoothstep(-Math.cos(a),.28,.96)
  hp.setXYZ(k,w*Math.sin(a),y-front*.006,offset+d*Math.cos(a)+.002*front)
  continue
 }
 const tuck=T.MathUtils.smoothstep(Math.abs(k%73-36),30,36)
 hp.setXYZ(k,x*(1+.009*wave-.15*tuck),y+Math.max(0,.044-y)*edge*.78+Math.max(0,.048-y)*.022*wave-.005*tuck,z+.0016*wave+.006*tuck)
}
locks.geometry.computeVertexNormals()
// Follow the sculpted scalp rings. Narrow ribbons share the same roots but
// separate at the tips. Move only the loose ends when the head turns.
const looseHair=(()=>{
 let seed=12713
 const random=()=> (seed=seed*16807%2147483647)/2147483647
 const positions=[],indices=[],tones=[],motion=[],lift=[]
 function sample(u,v){
  const x=T.MathUtils.clamp(u*72,0,71.999),y=T.MathUtils.clamp(v,0,7.999)
  const i=Math.floor(x),j=Math.floor(y),k=i+j*73
  const p=n=>new V().fromBufferAttribute(hp,n)
  return p(k).lerp(p(k+1),x-i).lerp(p(k+73).lerp(p(k+74),x-i),y-j)
 }
 for(let i=0;i<165;i++){
  const start=.046+.908*random(),nape=i<65
  const row=nape?1.4+random()*1.8:3.1+3.46*random()
  const sweep=.039*Math.sin(10*start+row*.43)+.028*(random()-.5)
  const length=nape?row:1.75+random()*1.27
  const curl=.001+.004*random(),shade=.63+.84*random()
  for(let strand=0;strand<4;strand++){
   const spread=(random()-.5)*.021,width=strand===0?.0012:.00026+random()*.00037
   const overhang=.001+.009*random(),tone=shade*(.57+random()*.96)
   for(let j=0;j<=9;j++){
    const t=j/9,u=start+spread*t+sweep*Math.sin(t*2.15),v=row-length*t
    const p=sample(u,v)
    const n=new V(p.x,p.y*.78,p.z-.014).normalize()
    const side=new V(n.z,0,-n.x).normalize()
    p.addScaledVector(n,-.002*(1-t)+curl*Math.sin(t*2.48))
    if(nape)p.y-=overhang*t*t*t
    const w=width*(1-.98*t*t)
    for(const s of [-1,1]){
     const k=positions.length/3
     positions.push(...p.clone().addScaledVector(side,w*s).toArray())
     const c=tone*(.72+.24*s+.19*Math.sin(t*4))
     tones.push(.081*c,.056*c,.042*c)
     motion.push(.008*t*t,0,.001*t*t)
     lift.push(.002*t*t*n.x,.004*t*t,.006*t*t)
     if(j&&s===1)indices.push(k-3,k-2,k,k-3,k,k-1)
    }
   }
  }
 }
 const geo=new T.BufferGeometry()
 geo.setAttribute('position',new T.Float32BufferAttribute(positions,3))
 geo.setAttribute('color',new T.Float32BufferAttribute(tones,3))
 geo.morphTargetsRelative=true
 geo.morphAttributes.position=[motion,lift].map(data=>new T.Float32BufferAttribute(data,3))
 geo.setIndex(indices);geo.computeVertexNormals()
 const mat=new T.MeshLambertMaterial({side:T.DoubleSide,vertexColors:true})
 const hair=make(locks,geo,mat)
 hair.castShadow=false
 return hair
})()


// A small contact shadow keeps feet grounded even in the shade.
const footShade=(()=>{
 const c=document.createElement('canvas');c.width=c.height=64
 const ctx=c.getContext('2d'),g=ctx.createRadialGradient(32,32,0,32,32,32)
 g.addColorStop(0,'#0009');g.addColorStop(.52,'#0004');g.addColorStop(1,'#0000')
 ctx.fillStyle=g;ctx.fillRect(0,0,64,64)
 return new T.MeshBasicMaterial({map:new T.CanvasTexture(c),transparent:true,depthWrite:false})
})()
function contact(parent,height,opacity=.24){
 const shade=new T.Mesh(new T.PlaneGeometry(.84,.59),footShade.clone())
 shade.material.opacity=opacity
 shade.rotation.x=-Math.PI/2;shade.position.y=height+.023;parent.add(shade)
}
