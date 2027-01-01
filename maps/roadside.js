const litterSites=[]
// Lay masonry only along exposed road edges. Sample the finished map so that
// joining streets and pedestrian approaches remain clear.
function roadside(roads,crossings){
 const {data:mask}=g.getImageData(0,0,map.width,map.height)
 const red=(x,z)=>mask[4*(Math.floor(z*3)*map.width+Math.floor(x*3))]
 const buckets=new Map()
 function bucket(color){
  if(!buckets.has(color))buckets.set(color,[])
  return buckets.get(color)
 }
 const kerbs=['#928d80','#999489','#89867f','#a29e94'].map(bucket)
 const white=bucket('#d1cdbc')
 const covers=[]
 const nearCrossing=(x,z)=>crossings.some(([u,v])=>(x-u)**2+(z-v)**2<4.4**2)
 for(const {x,z,dx,dz,l,travel} of roads){
  const n=Math.ceil(l/1.26),length=l/n
  if(length<.1)continue
  for(let i=0;i<n;i++){
   const X=x+(i+.5)*length*dx,Z=z+(i+.5)*length*dz
   if(X<5||X>995||Z<5||Z>995||nearCrossing(X,Z))continue
   const limit=length*.5-.007
   // Horizontal distance along road, lateral offset, height above ground.
   function point(t,b,h){
    const u=X+t*dx-b*dz,v=Z+t*dz+b*dx
    return [u,elevation(u,v)+h,v]
   }
   function quad(out,a,b,c,d){out.push(...a,...b,...c,...a,...c,...d)}
   function slab(out,start,end,lo,hi,h){
    quad(out,point(start,lo,h),point(start,hi,h),point(end,hi,h),point(end,lo,h))
   }
   for(const side of [-1,1]){
    const sample=b=>red(X-dz*b*side,Z+dx*b*side)
    if(sample(2.94)>131||sample(4.05)<147)continue
    const base=3.56*side,out=kerbs[(i+Math.floor(x+z)+side+4)&3]
    const [vertices,faces]=cityKit.kerb
    for(const index of Object.values(faces)[0]){
     const j=index*3
     out.push(...point(vertices[j]*2*limit,base+vertices[j+2],vertices[j+1]))
    }
    if((i+Math.floor(x)+side)%19===0&&length>.8){
     const drain=side*3.21
     cityPart('grate',X-dz*drain,.008,Z+dx*drain,-Math.atan2(dz,dx),1,1,true)
    }
   }
   // Worn longitudinal paint, with breaks at junctions.
   if(red(X,Z)<147){
    const from=travel+i*length
    if(from%43<length){
     const offset=Math.floor(from/43)%2?2.16:-1.85
     const u=X-dz*offset,v=Z+dx*offset
     if(red(u,v)<131&&free(u,v)&&!covers.some(([a,b])=>(a-u)**2+(b-v)**2<14**2)){
      inspectionCover(u,v,-Math.atan2(dz,dx))
      covers.push([u,v])
     }
    }
    const stripeStart=Math.floor((from+5)/8)*8
    const lo=Math.max(0,stripeStart-from),hi=Math.min(length,stripeStart+3-from)
    if(hi-lo>.035)slab(white,lo-length/2,hi-length/2,-.062,.062,.015)
   }
  }
 }
 for(const [color,points] of buckets){
  if(!points.length)continue
  const target=cityBuffer(color,points.length)
  target.array.set(points,target.length-points.length)
 }
}

// Pavement wear and road signs share the same centre lines as the driving simulation.
function laneWear(){
 const c=document.createElement('canvas'),ctx=c.getContext('2d')
 c.width=c.height=3072
 ctx.fillStyle='#ff0000';ctx.fillRect(0,0,c.width,c.height)
 ctx.scale(3.072,3.072);ctx.lineJoin='round';ctx.lineCap='round'
 const main=new Path2D()
 main.addPath(dynLanePath)
 for(const [kind,d,,bridge] of data)if(kind===5&&!bridge&&d!==miniailaPath)main.addPath(new Path2D(d))
 for(const [width,tone] of [[7.35,134],[6.68,223],[5.62,186],[4.61,228],[3.1,194],[1.97,230]]){
  ctx.strokeStyle='rgb('+[tone,0,0].join(',')+')'
  ctx.lineWidth=width;ctx.stroke(main)
 }
 const lane=new Path2D(miniailaPath)
 for(const [width,tone] of [[4.83,155],[3.82,225],[2.5,184],[1.41,220]]){
  ctx.strokeStyle='rgb('+[tone,0,0].join(',')+')'
  ctx.lineWidth=width;ctx.stroke(lane)
 }
 // Red stores the wheel tracks. Add green resurfacing masks and a blue
 // gutter strip without changing the existing stripe wear calculation.
 ctx.globalCompositeOperation='lighter'
 ctx.strokeStyle='#0000ff';ctx.lineWidth=7.1;ctx.stroke(main)
 ctx.globalCompositeOperation='darken'
 // Preserve both red and green when clearing the centre of the blue channel.
 ctx.strokeStyle='#ffff00';ctx.lineWidth=6.15;ctx.stroke(main)
 ctx.globalCompositeOperation='lighter'
 let seed=38127
 const rnd=()=> (seed=seed*16807%2147483647)/2147483647
 for(const [kind,d,,bridge] of data)if(kind===5&&!bridge){
  const pts=d.slice(1).split(' ').map(pair=>pair.split(',').map(Number))
  let gap=5+rnd()*18
  for(let i=1;i<pts.length;i++){
   const [x,z]=pts[i-1],[u,v]=pts[i],len=Math.hypot(u-x,v-z)
   ctx.save();ctx.translate(x,z);ctx.rotate(Math.atan2(v-z,u-x))
   for(;gap<len;gap+=12+rnd()*26){
    const trench=rnd()<.24,w=trench?.73+rnd()*.6:1.38+rnd()*3.7
    const h=trench?6.6:.84+rnd()*1.23
    const lateral=trench?0:(rnd()<.5?1:-1)*1.61
    ctx.save();ctx.translate(gap,lateral);ctx.rotate((rnd()-.5)*.24)
    ctx.fillStyle='#00ff00';ctx.fillRect(-w/2,-h/2,w,h)
    if(!trench&&rnd()<.42)ctx.fillRect(-w*.26,h*.22,w*.47,h*.62)
    ctx.restore()
   }
   gap-=len;ctx.restore()
  }
 }
 // Southwest market forecourt, in the same frame as the street-level gallery.
 // Worn repairs and runoff by the downpipes share the street material mask.
 ctx.save();ctx.translate(776,56);ctx.rotate(Math.PI/4)
 ctx.fillStyle='#0000ff'
 ctx.fillRect(-34.2,34.06,68.4,.51)
 ctx.fillRect(-40.6,49.03,81.2,.46)
 for(const x of [-33.77,-15.22,15.22,33.77]){
  ctx.beginPath();ctx.ellipse(x,34.76,.49,1.08,.14,0,Math.PI*2);ctx.fill()
 }
 ctx.fillStyle='#00ff00'
 for(const [x,z,w,h,a] of [[-36,40,2.1,1.2,.1],[-32,44,4.2,1.6,-.05],[-28,45,1.8,.85,.05],
   [-23,37,2.6,.96,-.09],[-21,42,.88,3.8,.02],[-16,46,3.4,1.35,.04],[-10,40,2.4,1.75,-.1],
   [9,45,1.4,.95,.18],[16,39,2.65,1.18,.06],[21,39.4,4.35,1.5,.04],[25,44,1.43,.93,-.2],[32,37,.9,3.6,.01]]){
  ctx.save();ctx.translate(x,z);ctx.rotate(a)
  ctx.fillRect(-w/2,-h/2,w,h);ctx.fillRect(-w*.26,h*.4,w*.42,.36)
  ctx.restore()
 }
 ctx.restore()
 const tex=new T.CanvasTexture(c);tex.anisotropy=4
 return tex
}
function pedestrianSigns(){
 const c=document.createElement('canvas'),ctx=c.getContext('2d')
 c.width=c.height=256
 ctx.fillStyle='#1f5192';ctx.fillRect(0,0,256,256)
 ctx.strokeStyle='#e7e5d7';ctx.lineWidth=8;ctx.strokeRect(4,4,248,248)
 ctx.fillStyle='#faf8eb'
 ctx.fill(new Path2D('M128 21 L239 224 H17 Z'))
 ctx.fillStyle=ctx.strokeStyle='#192025'
 ctx.beginPath();ctx.arc(136,91,12,0,Math.PI*2);ctx.fill()
 ctx.lineWidth=14;ctx.lineCap='round';ctx.lineJoin='round'
 ctx.stroke(new Path2D('M132 111 L119 152 L89 192 M119 152 L148 167 L155 193 M130 115 L109 134 L91 137 M135 115 L157 132 L159 149'))
 for(let i=0;i<5;i++)ctx.fillRect(48+i*34,204,23,11)
 const map=new T.CanvasTexture(c);map.colorSpace=T.SRGBColorSpace;map.anisotropy=4
 const signs=new T.InstancedMesh(new T.PlaneGeometry(.714,.714),new T.MeshLambertMaterial({map}),512)
 signs.count=0;signs.receiveShadow=true;world.add(signs)
 const matrix=new T.Matrix4()
 return (x,z,angle)=>{
  for(const s of [-1,1]){
   const turn=angle+s*Math.PI/2
   matrix.makeRotationY(turn)
   matrix.setPosition(x+.046*Math.sin(turn),elevation(x,z)+2.57,z+.046*Math.cos(turn))
   signs.setMatrixAt(signs.count++,matrix)
  }
 }
}

// Metres in a local frame with +Z pointing from the pole toward the carriageway.
function streetLighting(){
 const iron='#354249',steel='#747875',black='#232625'
 const sites=[]
 function pole(x,z,dx,dz,previous){
  const y=elevation(x,z),angle=-Math.atan2(dz,dx)
  if(sites.some(p=>(p.x-x)**2+(p.z-z)**2<16))return null
  const site={x,y,z,dx,dz}
  sites.push(site)
  function put(g,t,h,b,color){
   const u=x+dx*t-dz*b,v=z+dz*t+dx*b
   batch(g,color,u,y+h-elevation(u,v),v,angle)
  }
  function box(t,h,b,w,H,d,color){put(new T.BoxGeometry(w,H,d),t,h,b,color)}
  function shaft(lo,hi,r,R,color){
   put(new T.CylinderGeometry(R,r,hi-lo,10),0,(lo+hi)*.5,0,color)
  }
  shaft(-.09,.11,.214,.195,'#857e73')
  shaft(.11,.18,.163,.163,iron)
  shaft(.18,.79,.142,.118,iron)
  shaft(.79,.85,.138,.138,steel)
  shaft(.85,6.42,.098,.054,steel)
  for(const h of [1.01,4.96,5.51,6.27])shaft(h-.035,h+.035,h<2?.107:.076,h<2?.107:.076,iron)
  box(0,.499,.124,.125,.36,.038,black)
  box(0,.499,.148,.11,.324,.018,steel)
  box(0,.591,.16,.042,.024,.016,iron)
  // Braced rising arm, followed by the sealed lamp and its diffuser.
  function brace(h,b,H,B,r){
   const geo=new T.CylinderGeometry(r,r,Math.hypot(H-h,B-b),7)
   geo.rotateX(Math.atan2(B-b,H-h))
   put(geo,0,(h+H)/2,(b+B)/2,iron)
  }
  brace(5.52,0,6.57,1.22,.034)
  brace(6.26,0,6.66,1.54,.054)
  brace(6.66,1.54,6.66,1.88,.047)
  box(0,6.65,2.1,.38,.133,.82,iron)
  box(0,6.56,2.18,.323,.064,.589,'#ecdfba')
  box(0,6.74,2.08,.29,.054,.61,steel)
  if(!previous||dx*previous.dx+dz*previous.dz<.93)return site
  const span=Math.hypot(previous.x-x,previous.z-z)
  if(span<15||span>39)return site
  const path=[]
  for(let k=0;k<=12;k++){
   const t=k/12,u=x+(previous.x-x)*t,v=z+(previous.z-z)*t
   const level=y+(previous.y-y)*t+4.96-2.7*t*(1-t)
   if(!free(u,v)||level-elevation(u,v)<3.85)return site
   path.push(new T.Vector3(u-x,level-y,v-z))
  }
  batch(new T.TubeGeometry(new T.CatmullRomCurve3(path),12,.018,4),black,x,0,z)
  return site
 }
 pole.sites=sites
 return pole
}

// Recessed cast-iron covers with alternating ribs. Conform to the terrain
// at each vertex so rims remain flush on sloped sections.
function inspectionCover(x,z,turn){
 const ring='#494a46',groove='#232625',lid='#565853'
 const y=elevation(x,z)
 function place(g,col){
  g.rotateY(turn)
  const p=g.attributes.position
  for(let i=0;i<p.count;i++)p.setY(i,p.getY(i)+elevation(x+p.getX(i),z+p.getZ(i))-y)
  batch(g,col,x,0,z)
 }
 for(const [r,h,c] of [[.451,.009,ring],[.413,.013,groove],[.388,.017,lid],[.353,.021,ring]])
  place(new T.CircleGeometry(r,36).rotateX(-Math.PI/2).translate(0,h,0),c)
 for(let i=-3;i<=3;i++)for(let j=-3;j<=3;j++){
  if(i*i+j*j>11)continue
  const g=new T.BoxGeometry(.061,.007,.016).rotateY((i+j)%2?.785:-.785)
  place(g.translate(.09*i,.024,.09*j),lid)
 }
 for(const d of [-1,1])place(new T.BoxGeometry(.073,.008,.031).translate(0,.026,.307*d),groove)
}

// Keep an uninterrupted strip of paving on the building side of each tree.
function avenuePlanting(roads,crossings,posts){
 const pixels=g.getImageData(0,0,map.width,map.height).data
 function paved(x,z){
  const k=4*(Math.floor(z*3)*map.width+Math.floor(x*3))
  return pixels[k]>145&&pixels[k+1]-pixels[k]<7&&pixels[k+2]<=pixels[k+1]
 }
 for(const {x,z,dx,dz,l,travel} of roads){
  for(let t=10+Math.ceil((travel-10)/22)*22-travel;t<l;t+=22){
   const side=Math.floor((travel+t)/22)%2?1:-1
   const u=x+t*dx+side*dz*4.86,v=z+t*dz-side*dx*4.86
   // Keep the 2011 square entrance clear of procedural tree grates.
   if(Math.hypot(u-830,v-223)<10)continue
   if(u<9||v<9||u>991||v>991||!free(u,v))continue
   if(posts.some(p=>(p.x-u)**2+(p.z-v)**2<6**2))continue
   if(crossings.some(([a,b])=>(a-u)**2+(b-v)**2<10**2))continue
   if(treeSites.some(([a,b])=>(a-u)**2+(b-v)**2<9**2))continue
   if(![-1,0,1].every(d=>[-.84,.85,2.4].every(r=>{
    const a=u+d*dx+side*dz*r,b=v+d*dz-side*dx*r
    return paved(a,b)&&free(a,b)&&Math.abs(elevation(a,b)-elevation(u,v))<.14
   })))continue
   plantTree(u,v,0,6.35+1.35*Math.sin(7*u+v),v*2.7)
   const angle=-Math.atan2(dz,dx),base=elevation(u,v)
   function ring(r,R,h,c){
    const geo=new T.RingGeometry(r,R,36).rotateX(-Math.PI/2),p=geo.attributes.position
    for(let i=0;i<p.count;i++)p.setY(i,h+elevation(u+p.getX(i),v+p.getZ(i))-base)
    batch(geo,c,u,0,v)
   }
   ring(0,.68,.013,'#41362a')
   ring(.305,.69,.018,'#232625')
   for(const r of [.32,.45,.57,.67])ring(r,r+.024,.023,'#565853')
   for(let i=0;i<36;i++){
    const a=angle+i*Math.PI/18
    const geo=new T.PlaneGeometry(.027,.356).rotateX(-Math.PI/2).rotateY(a)
    const X=u+.5*Math.sin(a),Z=v+.5*Math.cos(a),p=geo.attributes.position
    for(let j=0;j<p.count;j++)p.setY(j,.022+elevation(X+p.getX(j),Z+p.getZ(j))-elevation(X,Z))
    batch(geo,'#494a46',X,0,Z)
   }
  }
 }
}

// Furniture occupies the strip next to the kerb, facing the pedestrian side.
function streetFurniture(roads,crossings,posts){
 const pixels=g.getImageData(0,0,map.width,map.height).data,sites=[]
 function pavement(x,z){
  if(x<4||x>996||z<4||z>996)return false
  const i=4*(Math.floor(z*3)*map.width+Math.floor(x*3))
  return pixels[i]>145&&pixels[i+1]-pixels[i]<7&&pixels[i+2]<=pixels[i+1]&&free(x,z)
 }
 function clear(x,z,r){
  return !posts.some(p=>(p.x-x)**2+(p.z-z)**2<r*r)
   &&!treeSites.some(([a,b])=>(x-a)**2+(z-b)**2<(r+.6)**2)
   &&!displayedBusinesses.some(([,a,b])=>(x-a)**2+(z-b)**2<(r+1.9)**2)
 }
 const iron='#343939',metal='#676963'
 function seat(x,z,dx,dz){
  const A=-Math.atan2(dz,dx),level=elevation(x,z)
  function put(geo,t,y,b,color){
   const u=x+t*dx-b*dz,v=z+t*dz+b*dx
   batch(geo,color,u,y+level-elevation(u,v),v,A)
  }
  function bar(t,y,b,w,h,d,c,tilt=0){
   put(new T.BoxGeometry(w,h,d).rotateX(tilt),t,y,b,c)
  }
  const slats=['#805331','#93633c','#754d33','#905e37']
  for(const s of [-1,1]){
   const t=.715*s
   bar(t,.399,0,.065,.076,.57,iron)
   bar(t,.64,-.286,.054,.61,.051,iron,-.18)
   for(const k of [-1,1]){
    bar(t,.177,k*.195,.058,.47,.057,iron,k*.14)
    bar(t,.026,k*.221,.115,.049,.142,metal)
    bar(t,.538,k*.178,.035,.23,.036,iron)
   }
   bar(t,.651,0,.064,.045,.432,iron)
  }
  bar(0,.237,0,1.48,.047,.058,iron)
  for(let i=0;i<5;i++)bar(0,.451,-.211+i*.106,1.88,.044,.094,slats[i%4])
  for(let i=0;i<3;i++){
   const h=.63+i*.124,b=-.253-i*.022
   bar(0,h,b,1.88,.111,.044,slats[3-i],-.18)
   for(const s of [-1,1])put(new T.CylinderGeometry(.013,.013,.012,6).rotateX(Math.PI/2),s*.715,h,b+.024,metal)
  }
  const t=1.42
  litterSites.push([x+t*dx,z+t*dz])
 }
 for(const {x,z,dx,dz,l,travel} of roads){
  for(let t=18+Math.ceil((travel-18)/31)*31-travel;t<l;t+=31){
   for(const s of [-1,1]){
    const a=dx*s,b=dz*s,X=x+dx*t-b*4.44,Z=z+dz*t+a*4.44
    if(!pavement(X,Z)||!clear(X,Z,2.1)||crossings.some(([u,v])=>Math.hypot(u-X,v-Z)<7))continue
    // Keep the full approach to the cafe door clear of the bench and bin.
    if(Math.hypot(X-511.1,Z-287.3)<5.4)continue
    if(sites.some(([u,v])=>(u-X)**2+(v-Z)**2<24**2))continue
    const base=elevation(X,Z)
    if(![-1.07,0,.97,1.75].every(i=>[-.39,.42,1.3,2.19].every(j=>{
     const u=X+i*a-j*b,v=Z+i*b+j*a
     return pavement(u,v)&&Math.abs(elevation(u,v)-base)<(j<1?.052:.17)
    })))continue
    sites.push([X,Z]);seat(X,Z,a,b);break
   }
  }
 }
 return (x,z,dx,dz)=>{
  for(const s of [-1,1])for(const dir of [-1,1]){
   for(const t of [2.78,4.52]){
    const u=x+s*dz*4.09+dir*t*dx,v=z-s*dx*4.09+dir*t*dz
    if(!pavement(u,v)||!clear(u,v,.62)||sites.some(([a,b])=>Math.hypot(u-a,v-b)<1.86))continue
    if(!pavement(u+s*dz*1.35,v-s*dx*1.35))continue
    for(const [h,r,H,col] of [[.056,.109,.112,metal],[.44,.073,.758,iron],[.69,.075,.069,'#c7c6ae'],[.809,.081,.043,metal]])
     batch(new T.CylinderGeometry(r,r,H,10),col,u,h,v)
   }
  }
 }
}

// Local X is the direction of traffic, Z points toward the right kerb.
function parkedBody(estate,near=true){
 const panes=[]
 const xyz=[],rgb=[],coat=[]
 function vertex(p,c){
  xyz.push(...p);coat.push(c===null?1:0)
  const tone=new T.Color(c??0xffffff)
  rgb.push(tone.r,tone.g,tone.b)
 }
 function quad(a,b,c,d,col){for(const v of [a,b,c,a,c,d])vertex(v,col)}
 function windowQuad(a,b,c,d,side){
  if(!near)return quad(a,b,c,d,glass)
  for(const v of side>0?[a,b,c,a,c,d]:[a,c,b,a,d,c])panes.push(...v)
 }
 function part(geo,x,y,z,c){
  const pos=(geo.index?geo.toNonIndexed():geo).attributes.position
  for(let i=0;i<pos.count;i++)vertex([x+pos.getX(i),y+pos.getY(i),z+pos.getZ(i)],c)
 }
 const box=(x,y,z,w,h,d,c)=>part(new T.BoxGeometry(w,h,d),x,y,z,c)
 const trim=0x202428,glass=0x344653,metal=0xa4a59e,tyre=0x1c1c1d
 // Sections across boot, shoulder, bonnet and bumper.
 const sections=[[-2.15,.72,.74],[-2.07,.812,.91],[-1.79,.854,.96],[-1.33,.87,.96],
  [-.57,.859,.928],[.41,.859,.89],[1.16,.863,.854],[1.78,.837,.79],[2.06,.77,.703],[2.13,.685,.57]]
 function section([x,w,y],s){
  return [[x,.196,s*w*.86],[x,.29,s*w*.97],[x,.412,s*w],[x,y-.11,s*w],[x,y-.042,s*w*.962],[x,y,s*w*.85],[x,y+.025,0]]
 }
 for(const s of [-1,1]){
  for(let j=1;j<sections.length;j++){
   const a=section(sections[j-1],s),b=section(sections[j],s)
   for(let i=1;i<a.length;i++)quad(a[i-1],b[i-1],b[i],a[i],i===1?trim:null)
  }
  const end=section(s<0?sections[0]:sections.at(-1),1)
  for(let i=1;i<end.length;i++){
   const a=end[i-1],b=end[i]
   quad(a,b,[b[0],b[1],-b[2]],[a[0],a[1],-a[2]],i===1?trim:null)
  }
  // Wheel wells, sidewalls, rims and inset spokes.
  for(const x of [-1.374,1.363]){
   function wheel(z,r,d,col){part(new T.CylinderGeometry(r,r,d,24).rotateX(Math.PI/2),x,.316,s*z,col)}
   if(!near){
    part(new T.CylinderGeometry(.318,.318,.142,10).rotateX(Math.PI/2),x,.316,s*.822,tyre)
    part(new T.CircleGeometry(.187,10).rotateY(s<0?Math.PI:0),x,.316,s*.898,metal)
    continue
   }
   wheel(.855,.354,.044,0x101213);wheel(.822,.313,.165,tyre)
   wheel(.908,.212,.017,metal);wheel(.919,.185,.012,0x373a38)
   for(let i=0;i<7;i++){
    const a=6.283*i/7
    part(new T.BoxGeometry(.158,.036,.018).rotateZ(a),x+.111*Math.cos(a),.316+.111*Math.sin(a),s*.929,metal)
   }
   wheel(.942,.057,.023,0x797d7d)
   part(new T.TorusGeometry(.354,.019,4,22,Math.PI),x,.316,s*.879,null)
  }
  box(0,.29,s*.844,1.99,.069,.056,trim)
  if(near)for(const x of [-.9,-.03])box(x,.754,s*.867,.159,.033,.036,metal)
  if(near)for(const x of [-1,-.19,.863])box(x,.616,s*.864,.009,.537,.009,trim)
  box(.684,.932,s*.857,.093,.052,.23,trim)
  box(.68,.977,s*.988,.154,.095,.173,null)
  box(.601,.977,s*.988,.012,.073,.135,glass)
  // Headlamp lenses and rear clusters wrap onto the fenders.
  // Wrap the reflector and its rubber gasket around the nose.
  function lens(lo,hi,inset,col){
   const face=(u,t)=>[2.151-.056*t-.018*u+inset,.528+.144*t+.031*u,s*(.314+.41*u)]
   quad(face(0,lo),face(1,lo),face(1,hi),face(0,hi),col)
   const tip=t=>[1.883-.051*t,.594+.111*t,s*(.838-.043*t)]
   quad(face(1,lo),tip(lo),tip(hi),face(1,hi),0xc48131)
  }
  lens(0,1,0,trim)
  lens(.086,.924,.006,0xa0aaa9)
  if(near){
   for(const f of [.28,.71]){
    part(new T.CircleGeometry(.052,14).rotateY(Math.PI/2).rotateZ(.37),2.134-.018*f,.598+.031*f,s*(.314+.41*f),0xe5e2c9)
   }
   lens(.144,.24,.011,0xe5e2c9)
  }
  box(-2.123,.705,s*.523,.107,.136,.399,0x8c1d1b)
  box(-2.18,.693,s*.519,.014,.028,.305,0xda8b63)
  box(-2.161,.336,s*.59,.032,.054,.21,trim)
 }
 box(2.135,.454,0,.032,.212,1.13,trim)
 if(near)for(let j=0;j<4;j++)box(2.155,.39+j*.048,0,.018,.009,1.08,0x717271)
 for(const x of [-2.164,2.179]){
  box(x,.465,0,.024,.126,.52,0xdad7c7)
 }
 if(near)for(const s of [-1,1]){
  part(new T.BoxGeometry(.019,.024,.605).rotateY(-.1),.967,.947,s*.348,trim)
  part(new T.BoxGeometry(.021,.017,.336).rotateY(-.28),1.013,.909,s*.348-.075,trim)
 }
 const roof=estate?1.493:1.425
 const profile=[[estate?-1.98:-1.71,.939,.786],[estate?-1.63:-.965,roof-.054,.661],[-.62,roof,.652],[.226,roof-.026,.657],[1.023,.863,.79]]
 for(const s of [-1,1]){
  for(let j=1;j<profile.length;j++){
   const [x,y,w]=profile[j-1],[u,v,r]=profile[j]
   const pane=[[x,y,s*w],[u,v,s*r],[u,v+.031,0],[x,y+.031,0]]
   if(j===1||j===4)windowQuad(...pane,s)
   else quad(...pane,null)
   const base=t=>.897-.03*t
   windowQuad([x,base(x),s*.798],[u,base(u),s*.798],[u,v,s*r],[x,y,s*w],s)
   quad([x,y,s*(w+.012)],[u,v,s*(r+.012)],[u,v-.049,s*(r+.032)],[x,y-.049,s*(w+.032)],null)
   quad([x,base(x),s*.808],[u,base(u),s*.808],[u,base(u)+.045,s*.808],[x,base(x)+.045,s*.808],trim)
  }
  for(const [a,b,y,c] of [[profile[0][0],profile[1][0],roof-.06,null],[-.29,-.32,roof-.023,trim],[.974,.21,roof-.032,null]]){
   const z=s*.813,t=s*.676,r=.048
   quad([a-r,.897-.03*a,z],[a+r,.897-.03*a,z],[b+r,y,t],[b-r,y,t],c)
  }
  quad([1.045,.863,s*.805],[.987,.871,s*.749],[.193,roof-.024,s*.617],[.23,roof-.013,s*.671],null)
  if(estate){box(-.711,roof+.041,s*.53,1.58,.045,.045,trim);for(const t of [-1.4,-.14])box(t,roof-.015,s*.53,.134,.093,.052,trim)}
 }
 if(near){
  // Dark parcel shelf, two rows of seats, mirror and left-hand steering.
  box(-.41,.954,0,2.29,.033,1.496,0x191c1e)
  box(.62,.943,0,.365,.096,1.41,0x242729)
  box(.261,roof-.084,0,.04,.113,.029,trim)
  box(.296,roof-.135,0,.045,.069,.226,trim)
  part(new T.TorusGeometry(.164,.019,6,24).rotateY(Math.PI/2).rotateZ(.42),.34,1.035,-.376,trim)
  box(.34,1.051,-.376,.051,.056,.298,trim)
  for(const s of [-1,1])for(const x of [-.16,-1.03]){
   const back=x<-.5
   const level=back?1.162:1.234
   part(new T.BoxGeometry(.131,.264,.478).rotateZ(.155),x,1.018,s*.369,0x36383a)
   for(const d of [-1,1])box(x-.022,level-.081,s*.369+d*.081,.014,.113,.014,metal)
   part(new T.SphereGeometry(1,10,6).scale(.083,.098,.161),x-.022,level,s*.369,0x424347)
  }
 }
 const geo=new T.BufferGeometry()
 for(const [name,data,size] of [['position',xyz,3],['color',rgb,3],['painted',coat,1]])geo.setAttribute(name,new T.Float32BufferAttribute(data,size))
 geo.computeVertexNormals()
 if(near){
  const windowGeo=new T.BufferGeometry()
  windowGeo.setAttribute('position',new T.Float32BufferAttribute(panes,3))
  windowGeo.computeVertexNormals()
  geo.userData.panes=windowGeo
 }
 return geo
}

function parkingDetails(tiles){
 const sheet=document.createElement('canvas'),g=sheet.getContext('2d')
 sheet.width=512;sheet.height=2048
 g.textAlign='center'
 for(let i=0;i<16;i++){
  const y=i*128
  g.fillStyle='#242524';g.fillRect(0,y,512,128)
  g.fillStyle='#dfded1';g.fillRect(6,y+6,500,116)
  g.fillStyle='#28488c';g.fillRect(7,y+6,52,116)
  g.fillStyle='#e3c04b';g.fillRect(15,y+34,36,13)
  g.fillStyle='#fff';g.font='bold 27px Arial';g.fillText('UA',33,y+91)
  g.fillStyle='#1f2626';g.font='bold 88px Arial';g.fillText('MG '+(1204+i*517)+' BC',281,y+96,418)
 }
 const plates=[],uv=[],ground=[],shadeUV=[]
 const rotation=new T.Euler(),pt=new T.Vector3()
 for(const {items} of tiles.values())for(const [x,y,z,angle,pitch,roll] of items){
  rotation.set(roll,angle,pitch,'YXZ')
  const row=Math.floor(x*43+z*13)%16
  const corners=[[0,0],[1,0],[1,1],[0,0],[1,1],[0,1]]
  for(const s of [-1,1])for(const [u,v] of corners){
    pt.set(s>0?2.197:-2.182,.465+(v-.5)*.124,(.5-u)*s*.52).applyEuler(rotation)
    plates.push(pt.x+x,pt.y+y+.005,pt.z+z);uv.push(u,1-(row+1-v)/16)
   }
  for(const [u,v] of corners){
   pt.set((u-.5)*5.35,0,(.5-v)*2.65).applyEuler(rotation)
   ground.push(x+pt.x,y+pt.y+.024,z+pt.z);shadeUV.push(u,v)
  }
 }
 function strip(pos,coords,canvas,alpha){
  const geo=new T.BufferGeometry()
  geo.setAttribute('position',new T.Float32BufferAttribute(pos,3))
  geo.setAttribute('uv',new T.Float32BufferAttribute(coords,2))
  geo.computeVertexNormals()
  const map=new T.CanvasTexture(canvas);map.colorSpace=T.SRGBColorSpace;map.anisotropy=4
  const mesh=new T.Mesh(geo,alpha?new T.MeshBasicMaterial({map,transparent:true,depthWrite:false}):new T.MeshLambertMaterial({map}))
  mesh.receiveShadow=!alpha;world.add(mesh)
 }
 strip(plates,uv,sheet,false)
 const shadow=document.createElement('canvas'),ctx=shadow.getContext('2d')
 shadow.width=256;shadow.height=128
 ctx.filter='blur(9px)';ctx.fillStyle='#080a0cba';ctx.fillRect(31,26,194,76)
 strip(ground,shadeUV,shadow,true)
}
function kerbParking(roads,crossings){
 const bits=g.getImageData(0,0,map.width,map.height).data
 const red=(x,z)=>bits[4*(Math.floor(z*3)*map.width+Math.floor(x*3))]
 const parked=[],tiles=new Map(),junctions=[]
 // Include minor roads used by transport, even where no crossing is painted.
 for(const [k,path,,bridge] of data)if((k===4||k===5)&&!bridge){
  const pts=path.slice(1).split(' ').map(pair=>pair.split(',').map(Number))
  for(let n=1;n<pts.length;n++){
   const [x,z]=pts[n-1],[u,v]=pts[n],l=Math.hypot(u-x,v-z)
   if(l>.05)junctions.push([x,z,(u-x)/l,(v-z)/l,l])
  }
 }
 for(const {x,z,dx,dz,l,travel} of roads){
  for(let t=9+Math.ceil((travel-9)/19)*19-travel;t<l;t+=19){
   const s=Math.floor((travel+t)/19)%2?1:-1,a=dx*s,b=dz*s
   const X=x+t*dx-2.405*b,Z=z+t*dz+2.405*a
   if(X<9||Z<9||X>991||Z>991||!free(X,Z))continue
   if(crossings.some(([u,v])=>Math.hypot(X-u,Z-v)<9)||parked.some(([u,v])=>Math.hypot(X-u,Z-v)<12))continue
   if(junctions.some(([u,v,f,h,len])=>{
    if(Math.abs(f*a+h*b)>.97)return false
    const across=(u-X)*b-(v-Z)*a,along=(u-X)*a+(v-Z)*b
    const du=f*b-h*a,dv=f*a+h*b
    const t=Math.max(0,Math.min(len,-across/du))
    return Math.abs(across+t*du)<4.4&&Math.abs(along+t*dv)<6.8
   }))continue
   const y=elevation(X,Z)
   const point=(i,j)=>[X+i*a-j*b,Z+i*b+j*a]
   if(![-4,-2,0,2,4].every(i=>{
    const [u,v]=point(i,1.66)
    return red(u,v)>145&&[-.94,.83].every(j=>{
     const [p,q]=point(i,j)
     return red(p,q)<144&&free(p,q)&&Math.abs(elevation(p,q)-y)<.21
    })
   }))continue
   const footprint=[point(-2.09,-.824),point(2.09,-.824),point(2.09,.824),point(-2.09,.824)]
   const path=new Path2D()
   footprint.forEach(([u,v],k)=>k?path.lineTo(u,v):path.moveTo(u,v));path.closePath()
   indexWall(path,footprint)
   const type=(Math.floor(X+Z)%3===0)?1:0
   const key=type
   if(!tiles.has(key))tiles.set(key,{type,items:[]})
   const pitch=Math.atan((elevation(...point(1.37,0))-elevation(...point(-1.37,0)))/2.74)
   const roll=Math.atan((elevation(...point(0,-.8))-elevation(...point(0,.8)))/1.6)
   tiles.get(key).items.push([X,y,Z,-Math.atan2(b,a),pitch,roll])
   parked.push([X,Z])
  }
 }
 parkingDetails(tiles)
 const bodies=[parkedBody(false),parkedBody(true)]
 const distant=[parkedBody(false,false),parkedBody(true,false)]
 const windowMat=new T.MeshStandardMaterial({color:0x263542,transparent:true,opacity:.46,roughness:.17,depthWrite:false})
 windowMat.onBeforeCompile=s=>{
  s.uniforms.carSky={value:sky.material.map}
  s.uniforms.roofField={value:roofField}
  s.fragmentShader=streetReflection+'uniform sampler2D carSky;\n'+s.fragmentShader.replace('#include <opaque_fragment>',`
   vec3 eye=normalize(vViewPosition);
   vec3 ray=inverseTransformDirection(reflect(-eye,normal),viewMatrix);
   vec3 p=cameraPosition-inverseTransformDirection(eye,viewMatrix)*length(vViewPosition);
   vec3 skyLight=texture2D(carSky,vec2(atan(ray.z,ray.x)/6.283185+.245,asin(clamp(ray.y,-1.,1.))/3.141593+.5)).rgb;
   float f=pow(1.-clamp(dot(eye,normal),0.,1.),3.);
   outgoingLight+=streetView(skyLight,p,ray)*(.28+.52*f);
   diffuseColor.a+=.46*f;
   #include <opaque_fragment>`)
 }
 const colors=[0x495b6b,0x762d2d,0xc0c1ba,0x32373c,0x707b7f,0x323b4d,0xb0a38b]
 const mat=new T.MeshStandardMaterial({vertexColors:true,metalness:.29,roughness:.36,side:T.DoubleSide})
 mat.onBeforeCompile=s=>{
  s.vertexShader='attribute float painted;\n'+s.vertexShader.replace('#include <color_vertex>',`vColor.rgb=color*mix(vec3(1.),instanceColor,painted);`)
  s.uniforms.carSky={value:sky.material.map}
  s.fragmentShader='uniform sampler2D carSky;\n'+s.fragmentShader.replace('#include <opaque_fragment>',`
   vec3 r=inverseTransformDirection(reflect(-normalize(vViewPosition),normal),viewMatrix);
   vec3 reflected=texture2D(carSky,vec2(atan(r.z,r.x)/6.283185+.245,asin(clamp(r.y,-1.,1.))/3.141593+.5),2.).rgb;
   float pane=1.-smoothstep(.002,.012,distance(diffuseColor.rgb,vec3(.03434,.06125,.09306)));
   float gloss=.038+.23*pane+.26*pow(1.-abs(dot(normal,normalize(vViewPosition))),3.);
   outgoingLight+=reflected*gloss*smoothstep(-.21,.16,r.y)*smoothstep(.012,.036,diffuseColor.g);
   #include <opaque_fragment>`)
 }
 const obj=new T.Object3D()
 for(const {type,items} of tiles.values()){
  const m=new T.InstancedMesh(bodies[type],mat,items.length)
  const windows=new T.InstancedMesh(bodies[type].userData.panes,windowMat,items.length)
  const far=new T.InstancedMesh(distant[type],mat,items.length)
  windows.frustumCulled=far.frustumCulled=false
  windows.instanceMatrix=m.instanceMatrix
  far.setColorAt(0,new T.Color())
  far.receiveShadow=true
  world.add(windows,far)
  items.forEach(([x,y,z,angle,pitch,roll],i)=>{
   obj.position.set(x,y+.005,z);obj.rotation.set(roll,angle,pitch,'YXZ');obj.updateMatrix()
   m.setMatrixAt(i,obj.matrix);m.setColorAt(i,new T.Color(colors[Math.floor(x*33+z)%colors.length]))
  })
  // Keep nearby off-screen casters, but submit only visible distant cars.
  const matrices=m.instanceMatrix.array.slice(),tints=m.instanceColor.array.slice()
  const bounds=items.map(([x,y,z])=>new T.Sphere(new T.Vector3(x,y+.75,z),2.6))
  m.frustumCulled=false
  groundBatches.push((view,eye,limit)=>{
   let count=0,farCount=0
   bounds.forEach((sphere,i)=>{
    const d=sphere.center.distanceToSquared(eye)
    if(d>45**2&&(d>(limit+3)**2||!view.intersectsSphere(sphere)))return
    if(d>45**2){
     far.instanceMatrix.array.set(matrices.subarray(i*16,i*16+16),farCount*16)
     far.instanceColor.array.set(tints.subarray(i*3,i*3+3),farCount*3)
     farCount++;return
    }
    m.instanceMatrix.array.set(matrices.subarray(i*16,i*16+16),count*16)
    m.instanceColor.array.set(tints.subarray(i*3,i*3+3),count*3)
    count++
   })
   far.count=farCount;far.instanceMatrix.needsUpdate=far.instanceColor.needsUpdate=true
   windows.count=m.count=count;m.instanceMatrix.needsUpdate=m.instanceColor.needsUpdate=true
  })
  m.castShadow=m.receiveShadow=true;world.add(m)
 }
}
// OSM 284266510. Local distances along the straight part, starting at its northern bend.
function miniailaPoint(t,side){
 const l=Math.hypot(59.2,81.42)
 return [15.08+(59.2*t+81.42*side)/l,71.1+(81.42*t-59.2*side)/l]
}
const miniailaPoles=[]
const miniailaTrees=[[9,-1,7.3],[17,-1,6.1],[33,-1,8.2],[50,-1,7.1],[56,-1,5.3],
 [72,-1,8.4],[83,-1,6.6],[18,1,5.7],[42,1,6.3],[76,1,5.75],[87,1,5.98]]
function miniailaLighting(sites){
 const angle=-Math.atan2(81.42,59.2)
 Object.assign(cityKit,minLightingKit)
 for(const [t,s,h] of miniailaTrees){
  const [x,z]=miniailaPoint(t,s*2.99)
  if(free(x,z))plantTree(x,z,t%2,h,t*.67)
 }
 let previous
 for(const t of [4,34,65,91]){
  const [x,z]=miniailaPoint(t,2.99),y=elevation(x,z)
  miniailaPoles.push([x,z])
  sites.push({x,y,z,dx:Math.cos(angle),dz:-Math.sin(angle)})
  cityPart('miniailaPole',x,y,z,angle+Math.PI)
  if(previous)for(const side of [-.67,.67]){
   const path=[]
   for(let j=0;j<=12;j++){
    const f=j/12,[u,v]=miniailaPoint(previous.t+(t-previous.t)*f,2.99+side)
    const h=(previous.y-y)*(1-f)+8.08-.003*(t-previous.t)**2*f*(1-f)
    path.push(new T.Vector3(u-x,h,v-z))
   }
   batch(new T.TubeGeometry(new T.CatmullRomCurve3(path),12,.018,4),'#282a29',x,0,z)
  }
  previous={t,y}
 }
}
