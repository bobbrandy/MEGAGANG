// Coordinates in metres along and across OSM way 660148321.
const rosBridge={
 x:170.945,z:817.735,length:Math.hypot(96.765,84.53),
 get c(){return 96.765/this.length},get s(){return 84.53/this.length},
 along(x,z){return (x-this.x)*this.c-(z-this.z)*this.s},
 across(x,z){return (x-this.x)*this.s+(z-this.z)*this.c},
 point(t,r){return [this.x+t*this.c+r*this.s,this.z-t*this.s+r*this.c]},
 rise:2.06,springings:[23,97],
 grade(t){return -.65+t*this.rise/this.length},
 // Replace the DEM dip at the shoreline with a continuous road profile.
 approach(x,z,y){
  if(x<112||x>319||z<670||z>880)return y
  const t=this.along(x,z),r=Math.abs(this.across(x,z))
  const d=t<this.length/2?-t:t-this.length
  if(d< -7||d>42||r>17)return y
  const ease=v=>{v=Math.max(0,Math.min(1,v));return v*v*(3-2*v)}
  const w=ease((17-r)/9)*ease((42-d)/22)*ease((d+7)/4)
  const target=this.grade(t)-.012+Math.max(0,d-2)*(t<0?.046:.022)
  return y+(target-y)*w
 },
 contains(x,z){
  const t=this.along(x,z)
  return t>=0&&t<=this.length&&Math.abs(this.across(x,z))<=5.72
 },
 // Cut the DEM embankment back to two abutments. Only the roadway remains high.
 ground(x,z,y){
  if(x<140||x>300||z<700||z>850)return y
  const t=this.along(x,z),r=Math.abs(this.across(x,z))
  if(t<0||t>this.length||r>25)return y
  const blend=Math.max(0,Math.min(1,(t-1.6)/21,(this.length-t-1.6)/26,(25-r)/6))
  return y+(Math.min(y,this.grade(t)-.11,-12.1)-y)*blend
 },
 curb(t){
  return Math.min(1,Math.max(0,Math.min(t,this.length-t)/2.4))
 },
 walk(x,z,y){
  if(!this.contains(x,z))return y
  const t=this.along(x,z)
  return this.grade(t)+(Math.abs(this.across(x,z))>=3.58?.016+.144*this.curb(t):.016)
 }
}
function buildBridge(){
 const b=rosBridge,L=b.length,A=Math.atan2(b.s,b.c)
 const concrete='#a5a095',edge='#ddd8c9',rail='#f2efe1',iron='#51595c'
 const before=pad;pad=0
 function put(g,t,y,r,col,sloped=false){
  if(sloped){
   const p=g.attributes.position
   for(let j=0;j<p.count;j++)p.setY(j,p.getY(j)+p.getX(j)*b.rise/L)
  }
  const [x,z]=b.point(t,r)
  batch(g,col,x,b.grade(t)+y,z,A)
 }
 function box(t,y,r,w,h,d,col,slope=true){
  put(new T.BoxGeometry(w,h,d),t,y,r,col,slope)
 }
 box(L/2,-.53,0,L,1.05,11.44,concrete)
 const road=new T.PlaneGeometry(L,7.2).rotateX(-Math.PI/2)
 const p=road.attributes.position,uv=road.attributes.uv
 for(let j=0;j<p.count;j++){
  const t=p.getX(j)+L/2,r=p.getZ(j),[x,z]=b.point(t,r)
  p.setXYZ(j,x,b.grade(t)+.016,z);uv.setXY(j,t/5,r/5)
 }
 road.computeVertexNormals()
 const asphalt=new T.Mesh(road,new T.MeshStandardMaterial({map:surfaces.road,normalMap:surfaces.roadN,roughness:.92}))
 asphalt.receiveShadow=true;world.add(asphalt)
 for(let t=3;t<L-2;t+=8)box(t,.021,0,3,.008,.125,rail)
 // A single open-spandrel arch across the channel. The springings flank
 // the wet interval at stations 26 to 95. All vertical sections estimated.
 const [lo,hi]=b.springings,span=hi-lo
 const archY=u=>-11.21+9.68*4*u*(1-u)
 function curvedRib(r,width,depth,colour){
  const outline=new T.Shape()
  for(let i=0;i<=56;i++){
   const u=i/56
   if(!i)outline.moveTo(0,archY(0))
   else outline.lineTo(span*u,archY(u))
  }
  for(let i=56;i>=0;i--){
   const u=i/56
   outline.lineTo(span*u,archY(u)-depth*(1+.47*(2*u-1)**2))
  }
  outline.closePath()
  put(new T.ExtrudeGeometry(outline,{depth:width,bevelEnabled:false}),lo,0,r-width/2,colour,true)
 }
 for(const r of [-4.25,-1.42,1.42,4.25]){
  curvedRib(r,1.04,1.29,'#948d80')
  box(L/2,-1.15,r,L,.53,.74,'#78736a')
  if(Math.abs(r)>4)curvedRib(r+Math.sign(r)*.526,.084,.18,edge)
 }
 for(let i=0;i<=12;i++){
  const u=i/12,t=lo+span*u,y=archY(u)
  box(t,y-.46,0,.68,.86,8.6,concrete)
  box(t,-1.39,0,.87,.58,9.81,'#7f7970')
  if(Math.abs(i-6)<2)continue
  for(const r of [-4.25,-1.42,1.42,4.25]){
   box(t,(y-1.42)/2,r,.53,-y-1.21,.69,concrete,false)
   box(t,-1.9,r,.92,.44,.78,edge)
  }
 }
 for(const [t,length] of [[lo,lo],[hi,L-hi]]){
  const dir=t===lo?-1:1
  box(t,-12.55,0,3.55,3.56,10.48,'#797668',false)
  for(let i=1;i<3;i++){
   const station=t+dir*length*i/3
   box(station,-1.48,0,1.14,.91,10.38,concrete)
   for(const r of [-4.15,0,4.15]){
    box(station,-7.4,r,.85,11.86,1.03,concrete,false)
    box(station,-2.14,r,1.49,.53,1.14,edge)
   }
  }
  box(t+dir*(length-.54),-2.85,0,1.2,5.48,11.38,'#837f74',false)
 }
 for(const side of [-1,1]){
  const r=side*5.56
  for(const [w,r,h,col] of [[2.14,4.65,.16,'#aba79f'],[.23,3.64,.21,edge]]){
   for(const [start,end] of [[0,2.4],[2.4,L-2.4],[L-2.4,L]]){
    const g=new T.BoxGeometry(end-start,h,w),v=g.attributes.position
    for(let i=0;i<v.count;i++){
     const t=(start+end)/2+v.getX(i)
     v.setY(i,v.getY(i)-(h-.016)*(1-b.curb(t)))
    }
    put(g,(start+end)/2,h/2,r*side,col,true)
   }
  }
  box(L/2,-.25,r,L,.38,.55,edge)
  for(const [y,h,d] of [[.28,.24,.31],[1.23,.17,.34],[1.34,.075,.39]])box(L/2,y,r,L,h,d,rail)
  const count=40
  for(let i=0;i<=count;i++){
   const t=i*L/count
   box(t,.75,r,.38,1.19,.43,edge,false)
   box(t,1.38,r,.5,.13,.54,rail)
   if(i<count)for(let k=1;k<=7;k++){
    const u=t+k*L/(count*8)
    put(new T.CylinderGeometry(.078,.106,.8,7),u,.768,r,rail)
   }
   if(i%10===0){
    const R=side*5.11
    put(new T.CylinderGeometry(.058,.118,7.23,9),t,3.72,R,iron)
    box(t,7.27,R-side*.94,.105,.115,1.94,iron)
    box(t,7.19,R-side*1.98,.41,.19,.84,'#e5e3d6')
    const pole=new Path2D()
    pole.arc(...b.point(t,R),.115,0,Math.PI*2);indexWall(pole,[b.point(t,R)],.115)
   }
  }
  const fence=new Path2D()
  for(const [t,d] of [[0,5.43],[L,5.43],[L,5.74],[0,5.74]])fence.lineTo(...b.point(t,side*d))
  fence.closePath();indexWall(fence,[b.point(0,r),b.point(L,r)],.2)
 }
 pad=before
}
function buildRiver(){
 const clock={value:0}
 // Distance bands in map space follow the bank, deck edges and bridge piers.
 const mask=document.createElement('canvas'),ctx=mask.getContext('2d')
 mask.width=mask.height=2048
 ctx.fillStyle='#000';ctx.fillRect(0,0,2048,2048)
 ctx.scale(2.048,2.048);ctx.lineJoin='round'
 const banks=new Path2D()
 for(const [k,d] of data)if(k===0)banks.addPath(new Path2D(d))
 for(const [width,col] of [[15,'#252525'],[8,'#525252'],[4,'#888'],[2,'#bbb'],[.93,'#fff']]){
  ctx.lineWidth=width;ctx.strokeStyle='#'+col.slice(1,3)+'0000';ctx.stroke(banks)
 }
 for(const d of millDecks){
  ctx.lineWidth=d.width+.95;ctx.strokeStyle='#dd0000';ctx.beginPath()
  ctx.moveTo(d.x,d.z);ctx.lineTo(d.x+d.dx*d.l,d.z+d.dz*d.l);ctx.stroke()
 }
 // A separate channel describes the upstream collar and downstream wake.
 ctx.globalCompositeOperation='lighter'
 for(const t of rosBridge.springings){
  const [x,z]=rosBridge.point(t,0)
  ctx.save();ctx.translate(x,z);ctx.rotate(-Math.atan2(rosBridge.s,rosBridge.c))
  const wash=ctx.createLinearGradient(0,-6,0,14)
  wash.addColorStop(0,'#000');wash.addColorStop(.054,'#00be00')
  wash.addColorStop(.55,'#00fa00');wash.addColorStop(1,'#000')
  ctx.fillStyle=wash;ctx.beginPath()
  ctx.moveTo(-1.6,-6);ctx.lineTo(1.6,-6);ctx.lineTo(2.1,5)
  ctx.lineTo(3.4,14);ctx.lineTo(-3.4,14);ctx.lineTo(-2.1,5);ctx.fill()
  ctx.restore()
 }
 const bankMap=new T.CanvasTexture(mask);bankMap.flipY=false;surfaces.bankMask=bankMap
 const material=new T.MeshStandardMaterial({color:0x345753,roughness:.25,side:T.DoubleSide})
 material.onBeforeCompile=shader=>{
  shader.uniforms.seconds=clock
  shader.uniforms.clouds={value:sky.material.map}
  shader.uniforms.banks={value:bankMap}
  shader.uniforms.eddies={value:surfaces.drain}
  shader.vertexShader='varying vec3 riverPoint;\n'+shader.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\nriverPoint=(modelMatrix*vec4(position,1.)).xyz;')
  shader.fragmentShader='varying vec3 riverPoint; uniform float seconds; uniform sampler2D clouds,banks,eddies;\n'+shader.fragmentShader.replace('#include <color_fragment>',`#include <color_fragment>
   vec2 p=riverPoint.xz;
   vec2 current=vec2(.093,-.035)*seconds;
   float swirl=texture2D(eddies,p*.027-current*.032).r-.5;
   vec2 flow=p-current+vec2(swirl,-swirl)*.55;
   vec2 swell=vec2(texture2D(eddies,flow*vec2(.067,.183)).r,
                   texture2D(eddies,flow.yx*vec2(.097,.068)+current*.063).r)-.5;
   vec2 coast=texture2D(banks,p*.001).rg;
   float nearBank=coast.r;
   float wake=coast.g;
   float chop=texture2D(eddies,(p+current*.62)*vec2(.23,.64)+.11*swell).r-.5;
   vec2 gradient=swell*vec2(.168,.245)+chop*vec2(.082,-.134);
   gradient+=.009*vec2(sin(flow.x*4.52+flow.y*1.72),cos(flow.y*9.4+flow.x*2.7));
   float capillary=texture2D(eddies,p*vec2(.73,1.42)-current*.77).r-.5;
   gradient+=vec2(.049,.086)*capillary;
   gradient*=1.+wake*1.65;
   vec3 ripples=normalize(vec3(gradient.x,1.,gradient.y));
   vec3 eye=normalize(cameraPosition-riverPoint);
   float rim=pow(1.-clamp(dot(eye,ripples),0.,1.),4.);
   vec3 r=reflect(-eye,ripples);
   vec2 skyUV=vec2(atan(r.z,r.x)/6.283185+.245,asin(clamp(r.y,.015,1.))/3.141593+.5);
   vec3 reflection=texture2D(clouds,skyUV,1.).rgb;
   reflection=mix(vec3(.304,.372,.393),reflection,smoothstep(.011,.23,r.y));
   float shallows=smoothstep(.15,.91,nearBank+.49*swirl);
   diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.11,.119,.062),shallows)*(.85+.6*swirl);
   diffuseColor.rgb=mix(diffuseColor.rgb,reflection,.083+.32*rim)*(1.-.41*nearBank);
   float froth=smoothstep(.94,1.22,nearBank+chop+.42*swell.x);
   float whitecaps=smoothstep(.75,1.24,wake+chop+capillary*.86)*wake;
   diffuseColor.rgb+=vec3(.135,.153,.127)*froth+vec3(.29,.335,.329)*whitecaps;
  `).replace('#include <normal_fragment_maps>',`#include <normal_fragment_maps>
   normal=normalize(mat3(viewMatrix)*ripples);`).replace('#include <opaque_fragment>',`#include <opaque_fragment>
   // Terrain film never writes below .25. Encode a signed slope for the reflection pass.
   gl_FragColor.a=.1+clamp(gradient.y,-.085,.085);`)
 }
 for(const [k,d] of data)if(k===0){
  const contours=d.slice(1).split(' M').map(q=>q.split(' ').map(v=>{
   const [x,z]=v.split(',').map(Number);return new T.Vector2(x,-z)
  }))
  const shape=new T.Shape(contours[0])
  for(const hole of contours.slice(1))shape.holes.push(new T.Path(hole))
  const m=new T.Mesh(new T.ShapeGeometry(shape).rotateX(-Math.PI/2),material)
  m.position.y=-11.78;m.receiveShadow=true;world.add(m)
 }
 return clock
}

// Scatter small bank-side groups, keeping road approaches and the central vista open.
function riverBanks(){
 const saved=seed,bed=reedBed()
 seed=89235
 const bridge=rosBridge
 const canPlant=(x,z)=>{
  if(x<4||x>996||z<4||z>996||Math.abs(bridge.across(x,z))<12&&Math.abs(bridge.along(x,z)-64)<90)return false
  const px=g.getImageData(Math.floor(x*3),Math.floor(z*3),1,1).data
  return px[1]>px[0]&&px[1]>px[2]&&free(x,z)
 }
 for(const [k,d] of data)if(k===0){
  const ring=d.slice(1).split(' ').map(v=>v.split(',').map(Number))
  for(let i=1;i<ring.length;i++){
   const [x,z]=ring[i-1],[u,v]=ring[i],len=Math.hypot(u-x,v-z)
   if(len<.1)continue
   const c=(u-x)/len,s=(v-z)/len
   for(let q=rand()*6;q<len;q+=5+rand()*5){
    const a=x+c*q,b=z+s*q
    if(a<0||b<0||a>1000||b>1000||Math.abs(bridge.across(a,b))<9&&Math.abs(bridge.along(a,b)-64)<75)continue
    for(const dir of [-1,1]){
     const nearX=a+dir*s*2.35,nearZ=b-dir*c*2.35
     if(!canPlant(nearX,nearZ)){
      if(nearX>4&&nearX<996&&nearZ>4&&nearZ<996&&free(nearX,nearZ)){
       const pixel=g.getImageData(Math.floor(nearX*3),Math.floor(nearZ*3),1,1).data
       if(pixel[0]>194&&pixel[1]-pixel[2]>29)bed.scatter(a,b,c,s,dir,true)
      }
      continue
     }
     const offset=dir*(5+rand()*7)
     const X=a+s*offset,Z=b-c*offset
     if(canPlant(X,Z)&&rand()<.72){
      // Low scrub along the exposed rock cut below the church terrace.
      const station=bridge.along(X,Z),lateral=bridge.across(X,Z)
      if(station>92&&station<133&&lateral<0&&lateral> -44){
       const height=.65+rand()*.63
       rand();rand()
       bush(X,Z,height,2.4)
      }else addTree(X,Z)
     }
     if(rand()<.69)for(let j=0;j<3;j++){
      const r=.62+rand()*.84
      batch(new T.DodecahedronGeometry(r).scale(1.35,.76,.9),['#476230','#65783c','#475934'][j],nearX+c*j,r*.39,nearZ+s*j,q+j)
     }
     bed.scatter(a,b,c,s,dir,false)
     // Preserve the established tree and bush sequence.
     for(let j=0;j<18;j++)rand()
    }
   }
  }
 }
 // Rough stone toe and intermittent low shrubs at the river edge.
 let bankSeed=660148321
 const sample=()=>((bankSeed=Math.imul(bankSeed,1664525)+1013904223>>>0)/4294967296)
 for(let i=0;i<130;i++){
  const r=-10-sample()*35,t=100+sample()*6+1.8*Math.sin(r*.58)
  const [x,z]=bridge.point(t,r)
  const size=.21+sample()**2*.82
  const g=new T.IcosahedronGeometry(size,i%4?0:1)
  g.scale(1.46,.65+sample()*.52,.91).rotateZ(sample()-.5).rotateY(sample()*6)
  batch(g,['#776d61','#888070','#666158','#918375','#676463'][i%5],x,-size*.22,z)
 }
 for(let i=0;i<51;i++){
  const [x,z]=bridge.point(109+sample()*19,-10-sample()*31)
  bush(x,z,.25+sample()*.63,.68+sample()*.87)
 }
 bed.finish()
 seed=saved
}

// One clump contains curved, tapering leaves and occasional brown seed heads.
function reedBed(){
 const clumps=[],stones=[]
 let state=65431
 const random=()=> (state=state*16807%2147483647)/2147483647
 function blades(heads){
  const pos=[],rgb=[]
  function add(p,c){pos.push(...p);rgb.push(...c)}
  function part(geo,x,y,z,c){
   const p=(geo.index?geo.toNonIndexed():geo).attributes.position
   for(let j=0;j<p.count;j++)add([x+p.getX(j),y+p.getY(j),z+p.getZ(j)],c)
  }
  for(let i=0;i<22;i++){
   const a=i*2.4,s=Math.sin(a),c=Math.cos(a),r=.21*random(),h=.65+.62*random()
   const spread=.08+.51*random(),width=.012+random()*.018,dry=random()<.19
   const shade=.55+.65*random()
   const point=(t,k)=>{
    const d=r+spread*t*t,w=k*width*(1-t*t)
    return [s*d+c*w,h*t*(1-.59*spread*t),c*d-s*w]
   }
   for(let j=0;j<4;j++){
    const t=j/4,u=t+.25
    for(const [f,k] of [[t,-1],[u,-1],[t,1],[t,1],[u,-1],[u,1]]){
     const l=(.19+.81*f)*shade
     add(point(f,k),dry?[.39*l,.267*l,.1*l]:[.176*l,.249*l,.044*l])
    }
   }
  }
  for(let j=0;j<heads;j++){
   const x=random()*.33-.165,z=random()*.33-.165,h=1.02+.35*random()
   part(new T.CylinderGeometry(.008,.015,h,5),x,h*.5,z,[.19,.18,.057])
   part(new T.CylinderGeometry(.019,.024,.185,7),x,h-.155,z,[.105,.048,.021])
  }
  const geo=new T.BufferGeometry()
  geo.setAttribute('position',new T.Float32BufferAttribute(pos,3))
  geo.setAttribute('color',new T.Float32BufferAttribute(rgb,3))
  geo.computeVertexNormals()
  return geo
 }
 function scatter(x,z,dx,dz,side,sand){
  const count=sand?7:13
  for(let i=0;i<count;i++){
   const t=(random()-.5)*3.1,r=(random()-.46)*(sand?1.5:2.1)
   const u=x+dx*t+side*dz*r,v=z+dz*t-side*dx*r
   const y=terrainHeight(u,v)
   if(y> -10.92||y< -12.6||millHeight(u,v)!==null||insideWall(u,v))continue
   if(!sand&&i<7){
    const scale=.6+random()*.74
    clumps.push([u,y-.045,v,scale,random()*6.28,random()<.34?1:0])
   }else{
    const size=.048+random()**3*(sand?.178:.43)
    stones.push([u,y+size*.075,v,size,random()*6.28])
   }
  }
 }
 function bankStone(){
  const geo=new T.IcosahedronGeometry(1,2),p=geo.attributes.position
  for(let i=0;i<p.count;i++){
   const x=p.getX(i),y=p.getY(i),z=p.getZ(i)
   const f=.91+.105*Math.sin(5*x+z*2)*Math.cos(3*y-z)+.066*Math.cos(z*7+x)
   p.setXYZ(i,x*f+.12*y,Math.min(.63+x*.13,y*f),z*f)
  }
  geo.computeVertexNormals()
  return geo
 }
 function finish(){
  const obj=new T.Object3D()
  const ctx=surfaces.contactMap.image.getContext('2d')
  for(const [x,y,z,r] of [...stones]){
   if(r<.19)continue
   const shade=ctx.createRadialGradient(x,z,0,x,z,r*1.63)
   shade.addColorStop(0,'#000000da');shade.addColorStop(.52,'#00000075');shade.addColorStop(1,'#00000000')
   ctx.fillStyle=shade;ctx.fillRect(x-2*r,z-2*r,4*r,4*r)
   for(let j=0;j<7;j++){
    const a=6.28*random(),radius=r*(1+1.4*random())
    const u=x+Math.sin(a)*radius,v=z+Math.cos(a)*radius
    const h=terrainHeight(u,v)
    if(h< -11.9||h> -10.92||millHeight(u,v)!==null)continue
    stones.push([u,h+.006,v,.027+.085*random(),random()*6.28])
   }
  }
  surfaces.contactMap.needsUpdate=true
  for(let type=0;type<3;type++){
   const rock=type===2
   const rows=rock?stones:clumps.filter(r=>r[5]===type)
   if(!rows.length)continue
   const material=rock?new T.MeshStandardMaterial({roughness:.71}):
    new T.MeshLambertMaterial({side:T.DoubleSide,vertexColors:true})
   if(rock)material.onBeforeCompile=s=>{
    s.uniforms.granules={value:surfaces.road}
    s.uniforms.fissures={value:surfaces.drain}
    s.vertexShader='varying vec3 rockPos;\n'+s.vertexShader.replace('#include <begin_vertex>',`#include <begin_vertex>
     rockPos=(instanceMatrix*vec4(position,1.)).xyz;`)
    s.fragmentShader='varying vec3 rockPos; uniform sampler2D granules,fissures;\n'+s.fragmentShader.replace('#include <color_fragment>',`#include <color_fragment>
     vec2 st=rockPos.xz+rockPos.y*vec2(.73,.55);
     float speck=texture2D(granules,st*1.21).g;
     float vein=texture2D(fissures,st*1.39).r;
     diffuseColor.rgb*=clamp(.17+2.86*speck+.94*vein,.32,1.58);
     diffuseColor.rgb+=vec3(.078,.063,.042)*smoothstep(.68,.85,vein);
     diffuseColor.rgb*=.64+.36*smoothstep(-11.8,-11.52,rockPos.y);`)
   }
   const mesh=new T.InstancedMesh(rock?bankStone():blades(type*2),material,rows.length)
   mesh.receiveShadow=true
   if(!rock){
    breeze(mesh,false,true)
    mesh.material.customProgramCacheKey=()=>'reeds'
   }
   rows.forEach(([x,y,z,r,a],i)=>{
    obj.position.set(x,y,z);obj.rotation.set(rock?.19*Math.sin(x):0,a,rock?.24*Math.cos(z):0)
    if(rock){
     obj.scale.set(r,r*(.31+.25*random()),r*(.58+.57*random()))
     mesh.setColorAt(i,new T.Color([0x595753,0x776b5a,0x706d64,0x474846,0x928474][i%5]).multiplyScalar(y< -11.65?.54:1))
    }else obj.scale.set(r,.91*r,r)
    obj.updateMatrix();mesh.setMatrixAt(i,obj.matrix)
   })
   world.add(mesh);groundBatch(mesh,9,2)()
  }
 }
 return {scatter,finish}
}
