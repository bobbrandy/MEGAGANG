let councilBase
function councilLevel(x,z){
 const a=Math.atan2(20.4,22),c=Math.cos(a),s=Math.sin(a)
 const t=(x-862.72)*c-(z-149.92)*s,d=(x-862.72)*s+(z-149.92)*c
 if(Math.abs(t)<=4.81&&d>=0&&d<=6.28)return councilBase+.13*Math.min(5,1+Math.floor((6.28-d)/.37))
 if(t>4.81&&t<=14.05&&d>=2.51&&d<=4.11)return councilBase+.65-.019*(t-4.765)/.29
 return null
}
// The cinema's long southeast frontage consists of two collinear OSM segments.
function eastSquare(id,edges){
 const stone='#e2d9c7',dark='#434447',glass='#38515c',gold='#ba9b57'
 function frame(x,z,a){
  const c=Math.cos(a),s=Math.sin(a)
  function put(g,t,b,y,col){batch(g,col,x+c*t+s*b,y,z-s*t+c*b,a)}
  function box(t,b,y,w,h,d,col){put(new T.BoxGeometry(w,h,d),t,b,y,col)}
  function title(text,b,y,w,h,bg){
   letters(text,w,h,bg,x+s*b,y,z+c*b,a)
   displayedBusinesses.push([text,x+s*b,z+c*b])
  }
  function entry(width){
   for(let j=0;j<4;j++)box(0,1.15-j*.14,.06+j*.12,width+1,.12,3.8-j*.35,'#9f9e98')
   box(0,.13,1.78,width,2.7,.45,dark)
   const n=Math.round(width/1.1)
   for(let j=0;j<n;j++){
    const t=(j+.5-n/2)*width/n
    box(t,.38,1.87,width/n-.07,2.43,.08,glass)
    box(t,.44,2.46,width/n,.067,.06,stone)
    box(t+.36,.49,1.54,.038,.52,.082,gold)
   }
  }
  return {box,put,title,entry}
 }
 if(id===108643516){
  const {anchor:[X,Z],yaw:a,meshes,placements}=cinemaSite
  const c=Math.cos(a),s=Math.sin(a)
  const point=(t,b)=>[X+c*t+s*b,Z-s*t+c*b]
  Object.assign(cityKit,meshes)
  for(const [name,t,b,h,ground] of placements){
   const [x,z]=point(t,b)
   if(ground)cityAdditions.push([name,x,h,z,a,1,1,true])
   else facadePart(name,x,h,z,a)
  }
  for(const [d,label] of [[30,'ЛОМБАРД'],[38.5,'КАНЦТОВАРИ']]){
   const [x,z]=point(25.99,-d)
   letters(label,3.26,.71,'#a33129',x,3.72,z,a+Math.PI/2)
  }
  for(const [t,w,label] of [[-14,12,'КІНОТЕАТР'],[10.7,18,'ім. О. ДОВЖЕНКА']]){
   const [x,z]=point(t,t<0?.69:5.07)
   letters(label,w,1.23,'#334978',x,t<0?7.88:7.23,z,a)
  }
 }
 if(id===96712957){
  councilBase=pad
  const site=parkFrame(862.72,149.92,Math.atan2(20.4,22))
  site.solid(-20.915,-6.77,3.82,16.53)
  for(const x of [-24.51,-27.66,-30.81])site.solid(x,-13.98,1.19,.71)
  Object.assign(cityKit,councilSite)
  const yaw=Math.atan2(20.4,22)
  for(const name of Object.keys(councilSite)){
   if(name!=='councilSpruce')facadePart(name,862.72,0,149.92,yaw)
  }
  for(const [t,d,h,turn,scale] of councilSpruces){
   const [x,z]=site.at(t,d)
   facadePart('councilSpruce',x,h,z,yaw+turn,scale,scale)
  }
  return
 }
 if(id===287358269)calypso()
 if(id===96712970){
  hallBase=pad
  const garden=parkFrame(960.52,132.82,-Math.atan2(19.4,-20.2))
  garden.solid(14,3.72,26,.17)
  for(const t of [6,14,22])plantTree(...garden.at(t,2.4),1,6,t)
  Object.assign(cityKit,ceremonySite)
  for(const name of Object.keys(ceremonySite))facadePart(name,940.32,0,157.46,-Math.PI/2)
  const plaque=document.createElement('canvas')
  plaque.width=1024;plaque.height=192
  const ctx=plaque.getContext('2d')
  ctx.font='bold 69px Arial';ctx.fillStyle='#755326';ctx.textAlign='center'
  ctx.fillText('БУДИНОК УРОЧИСТИХ ТА',512,86,985)
  ctx.fillText('ОФІЦІЙНИХ ПОДІЙ',512,162)
  const map=new T.CanvasTexture(plaque);map.colorSpace=T.SRGBColorSpace
  const label=new T.Mesh(new T.PlaneGeometry(3.9,.76),new T.MeshBasicMaterial({map,transparent:true}))
  label.position.set(938.97,pad+5.25,157.46);label.rotation.y=-Math.PI/2;world.add(label)
  displayedBusinesses.push(['РАЦС',938.97,157.46])
  const rail=parkFrame(940.32,157.46,-Math.PI/2)
  for(const d of [-1,1])rail.solid(d*4.49,2.14,.079,3.24)
 }
}
let hallBase
function ceremonySteps(x,z){
 const depth=940.32-x
 if(depth<0||depth>3.78||Math.abs(z-157.46)>4.8)return null
 return hallBase+.15*Math.min(6,1+Math.floor((3.78-depth)/.36))
}

// Front edge of way 287358269. Coordinates of the door from the bay rhythm.
const calypsoAngle=-Math.atan2(22.71,20.1)
const calypsoFrame=parkFrame(970.27,169.875,calypsoAngle)
const calypsoOffset=7.65,frontScale=.88
let calypsoBase
function calypsoSteps(x,z){
 const dx=x-970.27,dz=z-169.875,a=calypsoAngle
 const t=(dx*Math.cos(a)-dz*Math.sin(a)-calypsoOffset)/frontScale,d=dx*Math.sin(a)+dz*Math.cos(a)
 if(d<0||d>3.32||Math.abs(t)>3.54)return null
 return calypsoBase+.155*Math.min(5,1+Math.floor((3.32-d)/.36))
}
function calypso(){
 calypsoBase=pad
 const f=parkFrame(...calypsoFrame.at(calypsoOffset,0),calypsoAngle)
 Object.assign(cityKit,calypsoSite)
 const [u,v]=f.at(0,0)
 for(const name of Object.keys(calypsoSite))facadePart(name,u,0,v,calypsoAngle)
 const [x,z]=f.at(0,1.13)
 letters('Каліпсо',1.72,.53,'#ae5727',x,6.12,z,calypsoAngle)
 displayedBusinesses.push(['Каліпсо',x,z])
 f.solid(-1.42,8.93,.32,5.54)
 f.solid(-2.67,8.93,1.06,2.01)
 f.solid(-8.51,1.68,6.64,3.46)
 registryBasin()
}
const registryPool={x:950.93,z:194.55,r:3.86}
function registryBasin(){
 const {x,z,r}=registryPool,prev=pad
 pad=elevation(x,z)
 const path=new Path2D()
 path.arc(x,z,r,0,Math.PI*2);indexWall(path,[[x,z]],r)
 batch(new T.CylinderGeometry(r-.09,r-.09,.78,56),'#847c71',x,.175,z)
 for(let row=0;row<3;row++)for(let j=0;j<52;j++){
  const a=(j+.5*row)*Math.PI/26
  batch(new T.BoxGeometry(.445,.174,.149),['#928574','#807367','#71685f','#a69783'][(j*3+row+Math.floor(j/3))%4],
   x+3.76*Math.sin(a),row*.19+.08,z+3.76*Math.cos(a),a)
 }
 const profile=[[3.86,.54],[3.86,.66],[3.49,.66],[3.49,.5]].map(([u,y])=>new T.Vector2(u,y))
 batch(new T.LatheGeometry(profile,56),'#b6ac98',x,0,z)
 batch(new T.CylinderGeometry(3.49,3.49,.03,56),'#698383',x,.578,z)
 batch(new T.CylinderGeometry(.31,.43,.35,18),'#88786a',x,.73,z)
 pad=prev
}

// The third edge faces Trade Square. The OSM footprint remains the collision hull.
function tradeEighteenFront(points){
 const [x,z]=points[2],[u,v]=points[3],a=-Math.atan2(v-z,u-x)
 // Match the four shop doors and central rear landing in trade-eighteen.py.
 const [rx,rz]=points[0],[ex,ez]=points[1]
 const rearAngle=-Math.atan2(ez-rz,ex-rx),rear=parkFrame(rx,rz,rearAngle)
 tradeEastDoors.push([{x:rx,z:rz,at:(t,d)=>rear.at(t,-d)},Math.hypot(ex-rx,ez-rz)/2])
 Object.assign(cityKit,tradeEighteen)
 for(const name of Object.keys(tradeEighteen))facadePart(name,x,0,z,a)
 const at=(t,d)=>[x+Math.cos(a)*t-Math.sin(a)*d,z-Math.sin(a)*t-Math.cos(a)*d]
 for(const t of [6.56,14.3,21.75,31.54])tradeEastDoors.push([{x,z,at},t])
 for(const t of [9.97,10.76,25.9,26.76,27.65,28.5,29.4]){
  const [u,w]=at(t,4.51)
  bush(u,w,.74+.1*Math.sin(t*7),1.03)
 }
 const t=31.52,d=2.63
 letters('18',.76,.58,'#325783',x+Math.cos(a)*t-Math.sin(a)*d,4.08,z-Math.sin(a)*t-Math.cos(a)*d,a+Math.PI)
}
