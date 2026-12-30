let avenue=null
let pad=null,padIndex=0
function elevation(x,z){
 return rosBridge.walk(x,z,terrainHeight(x,z))
}
function terrainHeight(x,z){
 if(avenue&&(x<0||x>1000||z<0||z>1000))return avenue.height(x,z)
 const u=Math.min(499.999,Math.max(0,x*.5)),v=Math.min(499.999,Math.max(0,z*.5))
 const i=Math.floor(u)+501*Math.floor(v),a=u%1,b=v%1
 return (a+b<=1?relief[i]*(1-a-b)+relief[i+1]*a+relief[i+501]*b:
  relief[i+502]*(a+b-1)+relief[i+1]*(1-b)+relief[i+501]*(1-a))*.01
}
function terrainGeometry(){
 const geo=new T.PlaneGeometry(1000,1000,500,500)
 const pos=geo.attributes.position
 // Rasterize the union before lowering the riverbed, including seams between OSM ways.
 const mask=document.createElement('canvas'),ctx=mask.getContext('2d')
 mask.width=mask.height=501
 ctx.translate(.5,.5);ctx.scale(.5,.5);ctx.lineWidth=2.4
 for(const outline of water){ctx.fill(outline);ctx.stroke(outline)}
 const pixels=ctx.getImageData(0,0,501,501).data
 for(let i=0;i<pos.count;i++){
  const x=(i%501)*2,z=Math.floor(i/501)*2
  const ground=rosBridge.ground(x,z,relief[i]*.01)
  const hill=georgeGrade(x,z,organApproach.grade(x,z,palace.terrace(x,z,ground)))
  let y=rosBridge.approach(x,z,hill)
  if(x>224&&x<249&&z>622&&z<651){
   const t=.817*(240.89-x)+.577*(z-634.73),d=.577*(x-240.89)+.817*(z-634.73)
   const weight=(1-T.MathUtils.smoothstep(Math.abs(d),5,10))*(1-T.MathUtils.smoothstep(t,4,12))
   if(t>0)y+=(-3.2-.027*t-y)*weight
  }
  // The two porches on the east wall of No.19 share its 1.4 m datum.
  if(x>=325&&x<354&&z>228&&z<272){
   const along=Math.max(235-z,z-256,0)
   const w=(1-T.MathUtils.smoothstep(341,354,x))*(1-T.MathUtils.smoothstep(0,z<235?7:16,along))
   y+=(1.4-.119*Math.max(0,x-330)-y)*w
  }
  // Blend the pitch back to the existing hill before reaching the hall.
  if(x>255&&x<326&&z>554&&z<625){
   const t=.817*(x-267.53)-.577*(z-592.69),d=.577*(x-267.53)+.817*(z-592.69)
   const gap=Math.max(-t,t-41,-d,d-24+.19*t)
   const weight=1-T.MathUtils.smoothstep(gap,0,t<0?6:11)
   y+=(-1.78+.012*t-y)*weight
  }
  // Carry the 0.43 m factory pad beneath the south walk. Blend downhill
  // outside the paving instead of cutting through the door landing.
  if(x>=956&&x<=1000&&z>=730&&z<=780){
   const along=.866*(x-967.52)+.5*(z-737.65)
   const out=.866*(z-737.65)-.5*(x-967.52)
   const weight=T.MathUtils.smoothstep(along,-8,3)*(1-T.MathUtils.smoothstep(out,6,21))
   if(out>=-3)y+=(.43-.015*Math.max(0,out)-y)*weight
  }
  relief[i]=pixels[i*4+3]>64?Math.min(-1210,Math.round(y*100)):Math.round(y*100)
  pos.setZ(i,relief[i]*.01)
 }
 geo.computeVertexNormals()
 return geo
}

// Scenery only. Continue the eastern edge under off-map parts of OSM houses.
// Match the actual 2 m terrain vertices along the seam, without changing free().
function eastBackdrop(){
 eastStreet()
 const geo=new T.PlaneGeometry(210,1000,1,500)
 geo.rotateX(-Math.PI/2);geo.translate(1105,0,500)
 const {position:p,uv}=geo.attributes
 for(let i=0;i<p.count;i++){
  const z=p.getZ(i)
  p.setY(i,relief[Math.round(z/2)*501+500]*.01)
  uv.setXY(i,p.getX(i)*.24,-z*.24)
 }
 geo.computeVertexNormals()
 const mesh=new T.Mesh(geo,new T.MeshStandardMaterial({map:surfaces.turf,normalMap:surfaces.grassN,color:0xc9d2ab,roughness:.98}))
 mesh.receiveShadow=true
 world.add(mesh)
 for(let i=0;i<32;i++){
  const z=181+i*7.7,x=1027+11*Math.sin(i*1.94)
  if(z>199&&z<232)continue
  plantTree(x,z,i%2,7+3*Math.cos(i*.72),i*2.83)
 }
}

// Scenery only, outside the playable square. © OpenStreetMap contributors, ODbL.
// Ways 98663058, 98663060, 98662987, 98663062. Rooflines and openings estimated.
function eastStreet(){
 const saved=pad
 const blocks=[
  [5,[[1049,154],[1087,193],[1097,184],[1059,144]]],
  [4,[[1072,57],[1063,65],[1061,62],[1049,73],[1051,76],[1042,84],[1029,70],[1059,43]]],
  [2,[[1096,7],[1071,30],[1095,56],[1120,33]]],
  [5,[[1142,59],[1101,96],[1092,86],[1132,49]]]
 ]
 for(const [n,path] of blocks){
  const shape=new T.Shape(path.map(([x,z])=>new T.Vector2(x,-z)))
  const h=n*3.1
  pad=terrainHeight(1000,path.reduce((s,p)=>s+p[1],0)/path.length)
  for(const [y,d,col] of [[-4,h+4,n===4?'#bfa185':'#c6bca9'],[h,.55,'#65615e']])
   batch(new T.ExtrudeGeometry(shape,{depth:d,bevelEnabled:false}).rotateX(-Math.PI/2),col,0,y,0)
  path.forEach(([x,z],i)=>{
   const [u,v]=path[(i+1)%path.length],dx=u-x,dz=v-z,m=Math.floor(Math.hypot(dx,dz)/3.3)
   for(let j=0;j<m;j++)for(let k=0;k<n;k++){
    const t=(j+.5)/m
    batch(new T.BoxGeometry(1.65,1.56,.16),(j+k)%4?'#49525a':'#797873',x+dx*t,k*3.1+1.6,z+dz*t,-Math.atan2(dz,dx))
   }
  })
 }
 pad=0
 // Match the two-metre elevation samples along the boundary.
 for(const [x,z,u,v,w] of [[1000,69,1072,0,12],[1000,122,1035,90,4],[1000,148,1048,103,4],[1008,61,1069,124,5],[1082,126,1168,219,5]]){
  const vertices=[],width=w*.5*Math.hypot(u-x,v-z)/Math.abs(z-v)
  const point=(a,b)=>[Math.max(1000,a),terrainHeight(1000,b)+.045,b]
  for(let b=Math.min(z,v);b<Math.max(z,v);){
   const c=Math.min((Math.floor(b/2)+1)*2,Math.max(z,v))
   const a=x+(b-z)*(u-x)/(v-z),d=x+(c-z)*(u-x)/(v-z)
   vertices.push(...point(a-width,b),...point(d-width,c),...point(a+width,b),...point(a+width,b),...point(d-width,c),...point(d+width,c))
   b=c
  }
  batch(new T.BufferGeometry().setAttribute('position',new T.Float32BufferAttribute(vertices,3)),'#686664',0,0,0)
 }
 pad=saved
}

// Castle Hill approach. Local d is positive from the gate towards the square.
// OSM 154285698, 154285695, 498237789 and the centre of fence 500495994.
const organApproach=(()=>{
 const axis=2.269,a=axis-.05,c=Math.cos(a),s=Math.sin(a)
 const x=345.8+1.1*Math.cos(axis)+32.5*Math.sin(axis)
 const z=698.2-1.1*Math.sin(axis)+32.5*Math.cos(axis)
 const at=(t,d)=>[x+t*c+d*s,z-t*s+d*c]
 const local=(X,Z)=>[(X-x)*c-(Z-z)*s,(X-x)*s+(Z-z)*c]
 const top=6.9,landing=5.94,bottom=4.74
 function grade(X,Z,y){
  if(X<351||X>406||Z<640||Z>701)return y
  const [t,d]=local(X,Z)
  if(d< -7||d>26||Math.abs(t)>(d<7?23:16))return y
  const ease=(v)=>{v=Math.max(0,Math.min(1,v));return v*v*(3-2*v)}
  const blend=ease((7+d)/4)*ease((26-d)/5)*ease((15+7*(1-ease((d-2)/6))-Math.abs(t))/5)
  // Recess the mesh under each flight so it cannot cut through a tread.
  const h=top-(top-landing)*ease((d+2)/5)-(landing-bottom)*ease((d-12.5)/4.3)
  return y+(h-y)*blend
 }
 function floor(X,Z,y){
  if(X<351||X>406||Z<640||Z>701)return y
  const [t,d]=local(X,Z)
  if(d>=-2.8&&d<4.6&&Math.abs(t)<=3.55)
   return Math.max(y,top+.025-.16*Math.max(0,Math.floor(d*6/4.6)))
  if(d>=12&&d<18.7&&Math.abs(t-.34)<=7.04)
   return Math.max(y,landing+.025-.15*Math.max(0,Math.floor((d-14.6)*8/4.1)))
  return y
 }
 return {at,local,x,z,a,top,landing,bottom,grade,floor}
})()


// The mapped terrace at Castle Hill is narrower than a GLO-30 sample.
// Keep the bridge abutment and road outside the raised portion.
function georgeGrade(x,z,y){
 if(x<225||x>319||z<644||z>738)return y
 const c=Math.cos(-.816),s=Math.sin(-.816)
 const t=(x-279.69)*c-(z-687.35)*s,d=(x-279.69)*s+(z-687.35)*c
 const ease=u=>{u=Math.max(0,Math.min(1,u));return u*u*(3-2*u)}
 const near=ease((d+12)/12)*ease((t+30)/8)*ease((46-d)/12)
 const width=10.4-4.1*ease((d-21)/12)
 const clearance=Math.abs(rosBridge.across(x,z))
 const blend=near*ease((width+10-t)/10)*ease((clearance-7)/9)
 const terrace=2.06-.009*Math.max(0,d-11)
 // Interpolate the mapped diagonal walk over the full ascent.
 const along=(t+.3)*.657+(d-16.7)*.754
 const across=(t+.3)*.754-(d-16.7)*.657
 const lateral=across<0?ease((across+14)/11):ease((20-t)/5)
 const ramp=lateral*ease((along+4)/4)*ease((32-along)/5)*ease((clearance-6.2)/2.4)*ease((d-10.5)/6)
 const level=y+Math.max(0,terrace-y)*blend
 const target=2.01+(rosBridge.grade(rosBridge.length)-2.01)*Math.max(0,Math.min(1,along/26.65))
 return level+(target-level)*ramp
}
