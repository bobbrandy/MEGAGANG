// Blender geometry is relative to each grip, in units of 10 micrometres.
const weaponPhotos=new Map()
function mountWeapon(parent,id,overrides={}){
 for(const [name,[points,indices,uv]] of Object.entries(weaponModels.items[id].mesh)){
  const geometry=new T.BufferGeometry()
  geometry.setAttribute('position',new T.BufferAttribute(Float32Array.from(points,v=>v/100000),3))
  geometry.setIndex(indices)
  geometry.computeVertexNormals()
  const [color,roughness,metalness]=weaponModels.materials[name]
  const material=overrides[name]||new T.MeshStandardMaterial({color,roughness,metalness})
  if(uv){
   geometry.setAttribute('uv',new T.Float32BufferAttribute(uv,2))
   if(!weaponPhotos.has(name)){
    const map=new T.TextureLoader().load(weaponModels.photos[name])
    map.colorSpace=T.SRGBColorSpace
    map.anisotropy=4
    weaponPhotos.set(name,map)
   }
   material.map=weaponPhotos.get(name)
  }
  const mesh=make(parent,geometry,material)
  mesh.name=id+'/'+name
 }
}
function sampleWeapon(id,time,target,track='frames'){
 const keys=weaponModels.items[id][track]
 let lo=0,hi=keys.length-1
 const frame=T.MathUtils.clamp(time*weaponModels.fps,0,keys[hi][0])
 while(hi-lo>1){
  const mid=(hi+lo)>>1
  if(keys[mid][0]<=frame)lo=mid
  else hi=mid
 }
 const a=keys[lo],b=keys[hi],t=(frame-a[0])/(b[0]-a[0])
 for(let k=1;k<a.length;k++)target[k-1]=a[k]+(b[k]-a[k])*t
}
// Keep pickup and return at the same speed when phone upgrades extend a call.
function weaponTime(a){
 const t=a.time
 if(a.id!=='phone'||t<=.28)return t
 return t>a.duration-.3?3-(a.duration-t):.28+(t-.28)*2.42/(a.duration-.58)
}
const bodyAngles=new Float32Array(8)
function applyGesture(a){
 if(a.id==="revo"||a.id==="guitar")return
 const v=bodyAngles
 sampleWeapon(a.id,weaponTime(a),v,'body')
 spine.rotation.x+=v[0];spine.rotation.y+=v[1];spine.rotation.z+=v[2]
 head.rotation.x+=v[3];head.rotation.y+=v[4];head.rotation.z+=v[5]
 idleArm.rotation.x+=v[6];idleArm.rotation.z+=v[7]
}
// Equipment dimensions are in metres. The hand is the pivot for both tools.
function gearBox(parent,mat,x,y,z,w,h,d,r=.003){
 const b=Math.min(r,w*.24,h*.24,d*.24)
 const shape=new T.Shape()
 const u=w/2-b,v=h/2-b
 shape.moveTo(-u,-v);shape.lineTo(u,-v);shape.lineTo(u,v);shape.lineTo(-u,v);shape.closePath()
 const geometry=new T.ExtrudeGeometry(shape,{depth:d-2*b,bevelSize:b,bevelThickness:b,bevelSegments:3})
 geometry.translate(0,0,b-d/2)
 return make(parent,geometry,mat,x,y,z)
}
// Sweep a flattened bundle from the ferrule to an uneven wet edge.
// Adjacent loops share vertices at the paint line, including during colour changes.
function brushHair(parent,paint){
 const hair=cloth(0xc69e67),positions=[],colors=[],indices=[],uv=[]
 hair.vertexColors=paint.vertexColors=true
 hair.roughness=.91
 const count=256
 for(let j=0;j<=12;j++)for(let i=0;i<=count;i++){
  const a=i/count*Math.PI*2
  const radius=Math.pow(Math.sin(a)**12+Math.cos(a)**12,-1/12)
  const u=Math.sin(a)*radius,v=Math.cos(a)*radius
  const strand=.52*Math.sin(91*a)+.3*Math.sin(37*a)+.18*Math.cos(23*a)
  const soak=.249+.005*Math.cos(7*a)+.004*Math.sin(11*a)+.003*strand
  const end=.283-.005*u*u+.0025*Math.sin(8*a)+.003*strand
  const t=j/12,wet=j>=6
  const y=wet?soak+(end-soak)*(j-6)/6:.215+(soak-.215)*j/6
  const depth=.011+.0017*t+.00074*strand-(j===12?.012:0)
  positions.push(u*(.041+.003*t)+t*t*.002,y,v*depth+.003*t*t)
  const tone=(.86+.32*strand+.13*Math.sin(a*63))*(j===0?.46:j===6?.64:1)
  colors.push(tone,tone,tone);uv.push(i/count,t)
  const k=j*(count+1)+i
  if(j&&i)indices.push(k-count-2,k-count-1,k,k-count-2,k,k-1)
 }
 const g=new T.BufferGeometry()
 for(const [name,arr,size] of [['position',positions,3],['color',colors,3],['uv',uv,2]])g.setAttribute(name,new T.Float32BufferAttribute(arr,size))
 g.setIndex(indices);g.computeVertexNormals()
 g.addGroup(0,indices.length/2,0);g.addGroup(indices.length/2,indices.length/2,1)
 paint.side=T.DoubleSide
 // Flex increases quadratically with distance from the metal clamp.
 const bend=g.attributes.position.clone()
 for(let i=0;i<bend.count;i++){
  const t=Math.max(0,(bend.getY(i)-.219)/.064)
  bend.setXYZ(i,0,-.001*t*t,.011*t*t)
 }
 g.morphTargetsRelative=true;g.morphAttributes.position=[bend]
 parent.bundle=make(parent,g,[hair,paint])
 for(const [x,y,z] of [[-.028,.248,.012],[.012,.238,-.011],[.007,.242,.012],[.031,.252,-.012]])
 {
  const bead=oval(parent,paint,x,y,z,.002,.009,.0023)
  bead.geometry.setAttribute('color',new T.BufferAttribute(new Float32Array(bead.geometry.attributes.position.count*3).fill(1),3))
 }
}
// Printed scales and LCD markings are generated locally at instrumentation scale.
function instrumentMap(w,h,paint){
 const canvas=document.createElement('canvas')
 canvas.width=w;canvas.height=h
 const g=canvas.getContext('2d')
 g.textAlign='center';g.textBaseline='middle'
 paint(g)
 const t=new T.CanvasTexture(canvas)
 t.colorSpace=T.SRGBColorSpace;t.anisotropy=4
 return t
}
function cameraDisplay(camera){
 const states=['AF-C','FOCUS','SAVE'].map((state,index)=>instrumentMap(480,304,g=>{
  const accent=['#a2c2d5','#82dea5','#ffbd6c'][index]
  g.fillStyle='#11191f';g.fillRect(0,0,480,304)
  g.fillStyle='#27353d';g.fillRect(0,0,480,52);g.fillRect(0,247,480,57)
  g.fillStyle=accent;g.font='bold 30px monospace';g.fillText('M',31,27)
  g.fillText(state,124,27)
  g.fillRect(395,16,56,22);g.fillRect(454,22,6,10)
  g.fillStyle='#16242c';g.fillRect(398,19,50,16)
  g.fillStyle=accent;g.fillRect(401,22,35,10)
  g.fillStyle='#ecf2ee';g.font='bold 53px monospace'
  g.fillText('1/250',102,101);g.fillText('F2.8',264,101);g.fillText('400',408,101)
  g.fillStyle=accent;g.font='22px monospace'
  for(const [x,name] of [[102,'S'],[264,'A'],[408,'ISO']])g.fillText(name,x,146)
  for(let i=-15;i<=15;i++){
   const h=i%5?7:16;g.fillRect(239+i*12,207-h,2,h)
  }
  g.fillRect(235,211,10,14)
  g.fillText('−',35,201);g.fillText('+',445,201)
  g.fillText('RAW    WB AUTO    35 mm    [184]',240,275)
 }))
 const display=new T.MeshBasicMaterial({map:states[0]})
 make(camera,new T.PlaneGeometry(.091,.058),display,-.016,0,.037)
 const led=new T.MeshBasicMaterial({color:0x344348})
 oval(camera,led,.066,-.032,.032,.002,.002,.001)
 return (focus,burst)=>{
  display.map=states[burst>.001?2:focus>.52?1:0]
  display.color.setScalar(.52-.48*burst)
  led.color.setHex(burst>.001?0xff7822:focus>.52?0x67f896:0x344348)
 }
}
function lensFace(optics){
 const map=instrumentMap(512,512,g=>{
  g.translate(256,256)
  g.fillStyle='#17171a';g.fillRect(-256,-256,512,512)
  for(const r of [251,246,198,193,183,176,168,157,150,142]){
   g.strokeStyle='#514d46';g.lineWidth=2;g.beginPath();g.arc(0,0,r,0,Math.PI*2);g.stroke()
  }
  const label='MEGA    •    35mm    1:2.8    •    ASPH    •    Ø72    •    '
  g.font='bold 23px monospace';g.fillStyle='#e7e0cc'
  for(const char of label){g.fillText(char,0,-220);g.rotate(Math.PI*2/label.length)}
  for(let i=0;i<9;i++){
   g.rotate(Math.PI*2/9);g.fillStyle='#393a3b';g.strokeStyle='#080b10'
   g.beginPath();g.moveTo(-82,-114);g.lineTo(82,-114);g.lineTo(10,-63);g.lineTo(-96,-63);g.closePath();g.fill();g.stroke()
  }
 })
 const face=make(optics,new T.CircleGeometry(.045,64),cloth(0xffffff,map),0,0,-.131)
 face.rotation.y=Math.PI
 const glass=new T.MeshStandardMaterial({color:0x0d1722,roughness:.08,transparent:true,opacity:.32,depthWrite:false})
 glazing(glass)
 oval(optics,glass,0,0,-.131,.031,.031,.006)
}
function equipment(hand){
 const rubber=cloth(0x212324),dark=cloth(0x393c3b),steel=cloth(0xb3ada1),brass=cloth(0xc39553)
 steel.metalness=.46;steel.roughness=.28
 brass.metalness=.38
 const brush=group(hand,0,-.013,0)
 mountWeapon(brush,'paint')
 const paint=cloth(0x82332b);paint.roughness=.24
 const tip=group(brush,0,.287,0);tip.material=paint
 brushHair(brush,paint)
 const camera=group(hand,-.057,.006,0)
 mountWeapon(camera,'camera')
 const flash=cloth(0xe4e0cd)
 gearBox(camera,flash,-.012,.061,-.029,.046,.012,.005)
 for(const x of [-.058,.044]){
  make(camera,new T.CylinderGeometry(.016,.016,.009,24),rubber,x,.056,0)
  make(camera,new T.CylinderGeometry(.015,.015,.001,48),steel,x,.0605,0)
  const dial=instrumentMap(256,256,g=>{
   g.fillStyle='#222328';g.fillRect(0,0,256,256);g.translate(128,128)
   g.font='bold 29px sans-serif'
   const scale=x<0?'MASP1234':'0123−321'
   for(let i=0;i<40;i++){
    g.fillStyle=i?'#efeee7':'#ffc954'
    if(i%5===0)g.fillText(scale[i/5],0,-79)
    g.fillRect(-2,-124,4,12);g.rotate(Math.PI/20)
   }
  })
  make(camera,new T.CircleGeometry(.0147,48),cloth(0xffffff,dial),x,.0612,0).rotation.x=-Math.PI/2
 }
 make(camera,new T.CylinderGeometry(.009,.009,.006,20),steel,.062,.05,-.037)
 const optics=group(camera,-.012,-.004,0)
 function ring(z,r,h,mat){
  make(optics,new T.CylinderGeometry(r,r,h,48),mat,0,0,-z).rotation.x=Math.PI/2
 }
 ring(.075,.043,.1,rubber)
 ring(.038,.044,.007,steel)
 ring(.048,.044,.003,brass)
 for(let j=0;j<13;j++)ring(.057+j*.004,.044,.002,dark)
 ring(.122,.046,.016,dark)
 lensFace(optics)
 gearBox(camera,rubber,-.016,0,.033,.1,.068,.006)
 camera.userData.display=cameraDisplay(camera)
 gearBox(camera,rubber,-.012,.055,.033,.046,.029,.017,.004)
 gearBox(camera,steel,-.012,.055,.042,.032,.019,.002)
 const finder=cloth(0x121825);glazing(finder)
 gearBox(camera,finder,-.012,.055,.044,.027,.016,.002)
 for(const x of [-.023,-.001])gearBox(camera,steel,x,.072,.003,.004,.002,.02)
 for(const y of [.028,.016]){
  oval(camera,rubber,.051,y,.033,.006,.005,.003)
  oval(camera,steel,.051,y,.036,.003,.002,.001)
 }
 make(camera,new T.TorusGeometry(.011,.0023,6,32),dark,.051,-.006,.034)
 oval(camera,steel,.051,-.006,.034,.005,.005,.002)
 for(const s of [-1,1]){
  gearBox(camera,steel,.079*s,.033,0,.006,.009,.012)
  make(camera,new T.TorusGeometry(.006,.0014,6,20),steel,.083*s,.03,0).rotation.x=.37
 }
 const cradle=group(camera,-.012,-.005,-.083)
 cradle.rotation.z=1.02
 oval(cradle,flesh,-.053,-.007,.012,.019,.042,.034)
 handAnatomy(cradle,flesh,-1,false,.044)
 grip(camera,.065,-.002,-.032,.029)
 grip(brush,0,0,0,.018)
 return {brush,tip,handCamera:camera,flash}
}

// Shoulder webbing follows the coat from the chest over the shoulder to the hip.
// The flap wraps around the top seam. Paint wear and stitches in its unrolled UVs.
function satchelHide(){
 const c=document.createElement('canvas');c.width=c.height=512
 const g=c.getContext('2d'),img=g.createImageData(512,512)
 let state=43
 const random=()=>((state=Math.imul(state,1664525)+1013904223>>>0)/4294967296)
 for(let y=0;y<512;y++)for(let x=0;x<512;x++){
  const edge=Math.min(x,511-x,y,511-y)
  const grain=(random()-.5)*34+6*Math.cos(.14*x+.11*y+3*Math.sin(.08*y))
  const rub=Math.exp(-edge/13)*(.45+random())*49
  const shade=17*Math.sin(x*.024+y*.016)+9*Math.sin(x*.047-y*.023)+rub+grain
  img.data.set([117+shade,71+shade*.85,39+shade*.62,255],4*(512*y+x))
 }
 g.putImageData(img,0,0)
 for(let i=0;i<470;i++){
  const x=random()*512,y=random()*512
  g.strokeStyle=i%2?'#f4c59344':'#2e160c4a'
  g.beginPath();g.moveTo(x,y);g.lineTo(x+random()*15,y+random()*9-3);g.stroke()
 }
 for(const x of [98,414]){
  const shade=g.createLinearGradient(x-50,0,x+50,0)
  shade.addColorStop(0,'#160d0400');shade.addColorStop(.5,'#160d04cc');shade.addColorStop(1,'#160d0400')
  g.fillStyle=shade;g.fillRect(x-50,0,100,111)
 }
 g.strokeStyle='#321e15';g.lineWidth=7;g.strokeRect(12,12,488,488)
 g.strokeStyle='#e2bc82';g.lineWidth=3;g.setLineDash([6,5]);g.strokeRect(12,12,488,488)
 const map=new T.CanvasTexture(c);map.colorSpace=T.SRGBColorSpace;map.anisotropy=8
 const mat=cloth(0xffffff,map);mat.roughness=.61;mat.side=T.DoubleSide
 return mat
}
function fieldBag(){
 const strap=fabric(0x543b28),leather=satchelHide(),canvas=fabric(0x58533c)
 const buckle=new T.MeshStandardMaterial({color:0xc19654,metalness:.57,roughness:.36})
 const trim=fabric(0x372315)
 const belt=shoulderStrap([
  [-.136,.974,-.094],[-.056,1.14,-.128],[.038,1.29,-.149],[.103,1.412,-.126],[.117,1.459,-.097],
  [.124,1.494,0],[.12,1.452,.103],[.03,1.29,.146],[-.074,1.11,.124],[-.14,1.012,.123]
 ],strap.clone())
 const bag=group(hero,-.109,.961,.156)
 gearBox(bag,canvas,0,-.009,0,.239,.159,.103,.024)
 const curve=new T.CatmullRomCurve3([[.014,.061],[.053,.066],[.08,.055],[.09,.027],[.09,-.032],[.074,-.057],[.042,-.061]].map(([y,z])=>new V(0,y,z)))
 function surface(u,t){
  const p=curve.getPointAt(t)
  p.x=.126*u
  p.y-=(1-u*u)*(.042*Math.exp(-t*10)+.005)
  p.z+=.003*Math.cos(8*u+4*t)-.011*u**6
  return p
 }
 const flap=new T.PlaneGeometry(1,1,32,28)
 for(let j=0;j<=28;j++)for(let i=0;i<=32;i++)flap.attributes.position.setXYZ(j*33+i,...surface(i/16-1,1-j/28).toArray())
 flap.computeVertexNormals();make(bag,flap,leather)
 function welt(points,r,mat){
  make(bag,new T.TubeGeometry(new T.CatmullRomCurve3(points),points.length*2,r,6),mat)
 }
 welt(Array.from({length:25},(_,i)=>surface(i/12-1,0)),.0026,trim)
 gearBox(bag,trim,0,.027,.069,.049,.022,.005)
 gearBox(bag,buckle,0,.027,.072,.041,.013,.003)
 for(const s of [-1,1]){
  const x=s*.077
  // Folded gusset and strap anchor on the narrow side.
  gearBox(bag,strap,s*.117,-.011,0,.013,.126,.069,.005)
  gearBox(bag,canvas,s*.122,-.012,0,.012,.116,.056,.005)
  gearBox(bag,trim,s*.129,.015,0,.005,.061,.024)
  oval(bag,buckle,s*.132,-.003,0,.003,.004,.004)
  const ring=make(bag,new T.TorusGeometry(.016,.0024,6,16),buckle,s*.131,.046,0)
  ring.rotation.y=Math.PI/2
  welt(Array.from({length:21},(_,i)=>surface(s,i/20)),.0024,trim)
  gearBox(bag,strap,x,-.011,.071,.027,.133,.009)
  gearBox(bag,trim,x,-.048,.078,.034,.011,.008)
  for(const d of [-1,1]){
   gearBox(bag,buckle,x+d*.017,-.022,.08,.005,.033,.006)
   gearBox(bag,buckle,x,-.022+d*.014,.08,.036,.005,.006)
   oval(bag,buckle,x,.032+d*.012,.077,.004,.004,.002)
  }
  gearBox(bag,buckle,x,-.028,.084,.004,.02,.004)
  oval(bag,trim,x,-.063,.076,.002,.002,.001)
 }
 return {bag,belt}
}
// A bent grip replaces the relaxed fingers while a tool is equipped.
function grip(parent,x,y,z,width){
 const palm=group(parent,x,y,z)
 oval(palm,flesh,.013,0,.026,.026,.044,.024)
 handAnatomy(palm,flesh,1,false,width)
}
function shoulderStrap(points,mat){
 const curve=new T.CatmullRomCurve3(points.map(p=>new V(...p)))
 const pos=[],uv=[],idx=[],colors=[]
 const ribs=[[-1,.32],[-.91,1.8],[-.81,.5],[0,1.2],[.81,.5],[.91,1.8],[1,.32]]
 const width=ribs.length
 for(let i=0;i<=64;i++){
  const p=curve.getPointAt(i/64),t=curve.getTangentAt(i/64)
  const across=new V(1,0,0).addScaledVector(t,-t.x).normalize()
  const normal=across.clone().cross(t)
  for(let j=0;j<width;j++){
   const [s,tone]=ribs[j],k=i*width+j
   pos.push(...p.clone().addScaledVector(across,s*.019).addScaledVector(normal,.002*(1-s*s)).toArray())
   colors.push(tone,tone,tone)
   uv.push((s+1)/2,i/64)
   if(i&&j)idx.push(k-width-1,k-width,k-1,k-1,k-width,k)
  }
 }
 mat.vertexColors=true
 const geo=new T.BufferGeometry()
 geo.setAttribute('color',new T.Float32BufferAttribute(colors,3))
 geo.setAttribute('position',new T.Float32BufferAttribute(pos,3))
 geo.setAttribute('uv',new T.Float32BufferAttribute(uv,2))
 geo.setIndex(idx);geo.computeVertexNormals();mat.side=T.DoubleSide
 return make(hero,geo,mat)
}

// Pooled surface marks and short-lived airborne dust. Neither participates in collisions.
function impacts(){
 function stamp(dust){
  const c=document.createElement('canvas');c.width=c.height=256
  const g=c.getContext('2d')
  for(let i=0;i<(dust?280:110);i++){
   const a=Math.random()*6.28,r=110*Math.random()**2
   g.fillStyle=dust?'#ffffff10':'white'
   g.beginPath();g.ellipse(128+r*Math.cos(a),128+r*Math.sin(a),dust?15:2+18*(1-r/110)**4,1+Math.random()*(dust?14:7),a,0,7);g.fill()
  }
  return new T.CanvasTexture(c)
 }
 const smoke=stamp(true),paint=stamp(false)
 const pool=Array.from({length:16},()=>{
  const dust=new T.Sprite(new T.SpriteMaterial({map:smoke,transparent:true,depthWrite:false}))
  const mark=new T.Mesh(new T.PlaneGeometry(1,1),new T.MeshLambertMaterial({map:paint,transparent:true,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-2}))
  mark.rotation.x=-Math.PI/2;mark.receiveShadow=true
  world.add(dust,mark);dust.visible=mark.visible=false
  return {dust,mark}
 })
 let cursor=0
 return {
  reset(){for(const v of pool)v.dust.visible=v.mark.visible=false},
  emit(q,color,isPaint){
   const v=pool[cursor++%pool.length],{dust,mark}=v
   v.t=0;dust.visible=true;dust.position.copy(q);dust.position.y+=.36
   dust.material.color.set(0xc8b89d);dust.material.rotation=Math.random()*6
   mark.visible=isPaint
   if(!isPaint)return
   dust.material.color.copy(color)
   mark.material.color.copy(color)
   mark.position.set(q.x,footHeight(q.x,q.z)+.014,q.z)
   const slope=(x,z)=>(footHeight(q.x+x,q.z+z)-footHeight(q.x-x,q.z-z))/.6
   mark.quaternion.setFromUnitVectors(new V(0,0,1),new V(-slope(.3,0),1,-slope(0,.3)).normalize())
   mark.rotateZ(Math.random()*6)
  },
  step(dt){
   for(const v of pool){
    const {dust,mark}=v
    v.t+=dt
    if(dust.visible){
     dust.position.y+=dt*.47;dust.scale.setScalar(.23+v.t*1.6)
     dust.material.opacity=.46*Math.max(0,1-v.t/.45);dust.visible=v.t<.45
    }
    if(mark.visible){
     mark.scale.setScalar(Math.min(.95,v.t*5))
     mark.material.opacity=Math.min(.83,Math.max(0,6-v.t));mark.visible=v.t<6
    }
   }
  }
 }
}
