// Repeated storefront and residential bays. One texture and one draw call for the district.
const sheet=document.createElement('canvas'),ink2=sheet.getContext('2d')
sheet.width=sheet.height=2304
let state=317
function randomTown(){state=(state*16807)%2147483647;return state/2147483647}
function rect(x,y,w,h,c){ink2.fillStyle=c;ink2.fillRect(x,y,w,h)}
function glass(x,y,w,h){
 let grad=ink2.createLinearGradient(x,y,x+w*.25,y+h)
 grad.addColorStop(0,'#1c303f');grad.addColorStop(.6,'#71909c');grad.addColorStop(1,'#243444')
 rect(x,y,w,h,grad)
 for(let i=0;i<15;i++){
  const tall=h*(.12+randomTown()*.41)
  rect(x+i*w/15,y+h-tall,w/15+1,tall,'#14233580')
 }
 rect(x,y,w,8,'#12212a78');rect(x,y,6,h,'#12212a67')
}
const shops=['КАВ’ЯРНЯ','КНИГИ','АТЕЛЬЄ','КВІТИ','СТУДІЯ','ПЕКАРНЯ','ОПТИКА','МАРКЕТ']
const accents=['#69332d','#174446','#444257','#77344d','#263750','#9c532c','#224b6a','#365746']
// Extra rows share a single draw call. Each window has its own reveal shadow.
function framedWindow(i){
 const type=Math.floor((i-16)/4),variant=i%4
 const frame=['#efe6d6','#f4f3ea','#dddacc','#4c5051','#efe3c9'][type]
 const [cols,rows]=[[2,2],[3,1],[2,1],[5,4],[2,3]][type]
 rect(80,51,352,372,'#392b234f')
 rect(87,58,338,354,'#504a43')
 rect(93,64,326,342,frame)
 const x=107,y=79,w=298,h=311
 const grad=ink2.createLinearGradient(0,y,0,y+h)
 grad.addColorStop(0,['#35434d','#485354','#5a6971','#36424a'][variant])
 grad.addColorStop(.63,['#84959d','#56686f','#82919a','#61747e'][variant])
 grad.addColorStop(1,'#283738')
 rect(x,y,w,h,grad)
 if(type!==3){
  if(variant===0||variant===2){
   for(let j=0;j<20;j++){
    const width=variant===0?55:89
    rect(x+width*j/20,y,width/20+.5,h,j%2?'#eee0ca95':'#c3b9ab88')
    rect(x+w-width*(j+1)/20,y,width/20+.5,h,j%2?'#eee0ca95':'#c3b9ab88')
   }
  }else if(variant===1){
   for(let j=0;j<14;j++)rect(x,y+j*13,w,11,'#e1d9cbba')
  }
 }else{
  for(let j=0;j<5;j++)rect(x+j*w/5,y,w/5,h,j%2?'#82939654':'#b3bfa335')
 }
 for(let j=1;j<cols;j++)rect(x+j*w/cols-5,y,10,h,frame)
 for(let j=1;j<rows;j++)rect(x,y+(type===0?.28:j/rows)*h-5,w,10,frame)
 rect(x,y,w,19,'#10151d56');rect(x,y,12,h,'#10151d56')
 rect(78,400,356,12,frame);rect(78,412,356,10,'#291d1444')
}
for(let i=0;i<36;i++){
 ink2.save();ink2.scale(.75,.75);ink2.translate(i%6*512,Math.floor(i/6)*512)
 if(i>=16){framedWindow(i);ink2.restore();continue}
 if(i<8){
  const c=['#eae2d4','#65544c','#e7e6df','#394957'][i%4]
  rect(94,71,336,353,'#271b1240');rect(94,59,324,349,'#333439')
  rect(99,64,314,340,c);glass(112,77,288,310)
  if(i%3===0)for(let k=0;k<8;k++)rect(113,78+k*13,286,9,'#f3e5cbad')
  if(i%3===1){rect(113,79,64,308,'#e6d9b795');rect(358,79,40,308,'#e6d9b795')}
  rect(249,72,13,323,c);rect(109,166,294,12,c)
  rect(78,400,356,16,'#e3dace');rect(78,416,356,7,'#8e887e')
 }else{
  const c=accents[i-8]
  rect(5,76,502,436,'#242932')
  glass(16,111,294,346);glass(324,111,172,392)
  rect(15,393,296,7,'#d7c6a9');rect(345,304,6,83,'#ffdea8')
  for(let j=0;j<3;j++){
   rect(32+j*99,115,2,52,'#1e2133');rect(23+j*99,164,22,10,'#ffdf96')
   rect(35+j*89,350,48,42,'#ab865c')
  }
  rect(0,8,512,94,c);rect(0,100,512,8,'#251d1a')
  ink2.font='bold 54px Arial';ink2.textAlign='center';ink2.fillStyle='#ffedce'
  rect(0,8,512,94,"#484949")
 }
 ink2.restore()
}
const panels=[],coords=[]
function bay(x,z,u,v,lo,hi,tile){
 const a=tile%6/6+.0007,b=1-Math.floor(tile/6)/6-.0007
 for(const [t,h] of [[0,0],[1,0],[1,1],[0,0],[1,1],[0,1]]){
  panels.push(x+(u-x)*t,pad+lo+(hi-lo)*h,z+(v-z)*t)
  coords.push(a+(1-t)*(1/6-.0014),b-(1-h)*(1/6-.0014))
 }
}
// One instanced profile per muntin layout. All measurements match the 512px
// facade atlas, so shutters, curtains and frame shadows remain registered.
const facadeSpans=new Map(),windowProfiles=new Map()
function registerCasement(px,pz,angle,width,lo,height,tile){
 const family=tile<8?0:1+Math.floor((tile-16)/4)
 if(!windowProfiles.has(family))windowProfiles.set(family,[])
 const tint=family?['','#e2d9c8','#e4e3db','#d4d1c6','#4c5051','#ded4bc'][family]:
  ['#ddd6ca','#65544c','#e7e6df','#394957'][tile%4]
 windowProfiles.get(family).push({px,pz,angle,width,y:pad+lo,height,tint})
}
const condenserFaces=[]
function finishCondensers(){
 if(!condenserFaces.length)return
 const c=document.createElement('canvas'),g=c.getContext('2d')
 c.width=384;c.height=240
 g.fillStyle='#cecfc2';g.fillRect(0,0,384,240)
 const circle=(r,color,w)=>{
  g.beginPath();g.arc(0,0,r,0,Math.PI*2)
  if(w){g.lineWidth=w;g.strokeStyle=color;g.stroke()}
  else{g.fillStyle=color;g.fill()}
 }
 g.save();g.translate(129,120)
 circle(107,'#989688');circle(101,'#242723')
 for(let j=0;j<4;j++){
  g.rotate(Math.PI/2);g.fillStyle='#595d58';g.beginPath();g.moveTo(0,0)
  g.bezierCurveTo(-15,-45,-6,-93,13,-95);g.bezierCurveTo(45,-91,64,-68,55,-50)
  g.lineTo(0,0);g.fill()
 }
 for(let r=23;r<=101;r+=8)circle(r,'#b4b6aa',2.6)
 for(let j=0;j<6;j++){g.rotate(Math.PI/3);g.fillStyle='#bec0b4';g.fillRect(-2,0,4,103)}
 circle(21,'#858878');circle(17,'#d3d4c8');g.restore()
 g.fillStyle='#8c8f83';g.fillRect(256,0,3,240)
 for(let i=0;i<11;i++)g.fillRect(283,139+i*6,76,3)
 g.fillStyle='#637f94';g.fillRect(284,26,74,20)
 g.fillStyle='#fcf5e1';g.fillRect(290,31,42,4)
 for(const x of [10,374])for(const y of [10,230]){g.fillStyle='#67675d';g.fillRect(x-2,y-2,5,5)}
 const map=new T.CanvasTexture(c);map.colorSpace=T.SRGBColorSpace;map.anisotropy=4
 const m=new T.InstancedMesh(new T.PlaneGeometry(.76,.49),new T.MeshLambertMaterial({map}),condenserFaces.length)
 const obj=new T.Object3D()
 condenserFaces.forEach(([x,y,z,a],i)=>{
  obj.position.set(x,y,z);obj.rotation.y=a+Math.PI;obj.updateMatrix();m.setMatrixAt(i,obj.matrix)
 })
 m.receiveShadow=true;world.add(m);groundBatch(m,24,1)()
}
function finishCasements(){
 finishCondensers()
 for(const [family,items] of windowProfiles){
  const pos=[],tones=[]
  function rail(x,y,w,h,depth,tone){
   const b=new T.BoxGeometry(w/512,h/512,depth).toNonIndexed()
   b.translate(.5-x/512,1-y/512,-depth/2)
   pos.push(...b.attributes.position.array)
   for(let i=0;i<36;i++)tones.push(tone,tone,tone)
   b.dispose()
  }
  const [cols,rows]=[[2,2],[2,2],[3,1],[2,1],[5,4],[2,3]][family]
  const w=family?298:288,h=family?311:310,y=family?79:77
  for(const d of [-1,1]){
   rail(256+d*(w/2+6),y+h/2,13,h+26,.078,.91)
   rail(256,y+h/2+d*(h/2+6),w,13,.078,.98)
   rail(256+d*(w/2+14),y+h/2,4,h+30,.046,.33)
  }
  for(let i=1;i<cols;i++)rail(256+w*(i/cols-.5),y+h/2,10,h,.052,.96)
  for(let i=1;i<rows;i++)rail(256,y+h*(family<2?.29:i/rows),w,10,.057,.96)
  const geo=new T.BufferGeometry()
  geo.setAttribute('position',new T.Float32BufferAttribute(pos,3))
  geo.setAttribute('color',new T.Float32BufferAttribute(tones,3))
  geo.computeVertexNormals()
  const mesh=new T.InstancedMesh(geo,new T.MeshStandardMaterial({roughness:.72,vertexColors:true}),items.length)
  const obj=new T.Object3D()
  items.forEach(({px,pz,angle,width,y,height,tint},i)=>{
   obj.position.set(px,y,pz);obj.rotation.y=angle;obj.scale.set(width,height,1)
   obj.updateMatrix();mesh.setMatrixAt(i,obj.matrix);mesh.setColorAt(i,new T.Color(tint))
  })
  mesh.receiveShadow=true
  world.add(mesh)
  groundBatch(mesh,24,7)()
 }
 windowProfiles.clear()
}
function cityWall(points,h,id,heights,kind){
 const spans=new Map();facadeSpans.set(id,spans)
 // details() places the common stairwell on the first longest wall.
 let entrance=-1,longest=4
 if(id!==107843246&&kind==='apartments'&&!mudrohoBlocks.has(id)&&!precinctRoofs.has(id)&&!frontages.has(id)){
  for(let i=1;i<points.length;i++){
   const length=Math.hypot(points[i][0]-points[i-1][0],points[i][1]-points[i-1][1])
   if(length>longest){entrance=i;longest=length}
  }
 }
 const house=kind==='house'||kind==='detached'
 const institution=['university','college','public'].includes(kind)
 const factory=kind==='industrial'||id===223252124
 const dorm=kind==='dormitory'
 const family=factory?28:institution?32:dorm?24:house?16:kind==='apartments'?20:0
 const spacing=factory?5.8:institution?3.75:dorm?3.35:house?3.65:3.2+(id%7)*.18
 const area=points.slice(1).reduce((sum,[x,z],i)=>sum+points[i][0]*z-points[i][1]*x,0)
 const side=area>0?1:-1,store=frontages.has(id)&&![108637774,95850098].includes(id),style=Math.floor(randomTown()*4)
 for(let i=1;i<points.length;i++){
  let [x,z]=points[i-1],[u,v]=points[i]
  let length=Math.hypot(u-x,v-z)
  if(length<1.6||id===491969493&&i<=14||id===132151376&&(length>50||x===450.3&&z===536.81))continue
  if(side<0){[x,u]=[u,x];[z,v]=[v,z]}
  const dx=(u-x)/length,dz=(v-z)/length,A=-Math.atan2(dz,dx)
  const n=Math.max(1,Math.round(length/spacing)),step=length/n
  spans.set(i,{step,n})
  if(id===108637779||id===108639481||id===96712957||id===284493416||id===132224303||id===129649728){
   // Keep the seeded shop and window sequence stable for later buildings.
   randomTown()
   for(let k=0;k<n*(id===108637779?4:heights.length-1);k++)randomTown()
   continue
  }
  if(id===284275895||id===284255048||id===284135116||id===284135121||id===284139288||id===284139289||id===288204930||id===287906999||id===288204933||id===288204932||id===288154265||id===223287531||id===107843246||id===107843310||id===108642983||id===96713005||id===108639479||id===223289438){
   // Advance the original shop and window sequence, excluding retail glass.
   randomTown()
   const originalFloors=id===284275895?2:id===288204930?2:id===288204933?1:id===223289438||id===96713005?2:heights.length-1
   for(let j=0;j<n;j++){
    const retail=store&&length>3.1&&businesses.some(b=>b[0]===id&&Math.hypot(x+dx*(j+.5)*step-b[2],z+dz*(j+.5)*step-b[3])<10)
    const cafe=id===108642983&&i===6&&j>=11&&j<=13
    for(let k=retail&&!cafe?1:0;k<originalFloors;k++)randomTown()
   }
   continue
  }
  function trim(y,w,d,c){batch(new T.BoxGeometry(length+.06,w,d),c,(x+u)/2,y,(z+v)/2,A)}
  trim(.19,.38,.22,'#706762');trim(h-.12,.23,.55,'#e2d6c1')
  if(heights.length>2)trim(heights[1]+.03,.14,.34,'#e2d6c1')
  if([95928875,98649661,95929666,371484184,95850098].includes(id)){
   const high=id===95850098?4.1:Math.min(7,h*.52),base=id===95850098?.25:h*.21
   const bays=Math.max(1,Math.round(length/4.5))
   for(let j=0;j<bays;j++){
    const t=(j+.5)*length/bays,r=Math.min(.91,length/bays*.32)
    const X=x+dx*t+dz*.06,Z=z+dz*t-dx*.06
    const cap=new T.Shape()
    cap.moveTo(-r,0);cap.lineTo(r,0);cap.lineTo(r,high-r);cap.absarc(0,high-r,r,0,Math.PI,false);cap.closePath()
    batch(new T.ExtrudeGeometry(cap,{depth:.13,bevelEnabled:false}),'#364451',X,base,Z,A+Math.PI)
    batch(new T.TorusGeometry(r,.116,6,20,Math.PI),'#ede1cf',X,base+high-r,Z,A)
    for(let k=-1;k<=1;k++)batch(new T.BoxGeometry(k?.155:.063,high-r,.32),k?'#ede1cf':'#98988b',X+dx*k*r,base+(high-r)/2,Z+dz*k*r,A)
    for(let k=1;k<=3;k++)batch(new T.BoxGeometry(2*r,.066,.32),'#a49e91',X,base+k*(high-r)/3,Z,A)
   }
   continue
  }
  if(length>8&&h>2.9){
   facadePart('pipe',x+dx*.32+dz*.165,.04,z+dz*.32-dx*.165,A,1,h-.21)
  }
  const shop=Math.floor(randomTown()*8)
  for(let j=0;j<n;j++){
   for(let index=0;index<heights.length-1;index++){
    const floor=heights[index],span=heights[index+1]-floor
    if(index===0&&length>18&&(id===95929867||id===141950580))continue
    if(id===95928823&&length>30&&dz>0&&index===0&&(j===3||j===n-4))continue
    const nearbyShop=store&&floor===0&&length>3.1&&businesses.some(b=>b[0]===id&&Math.hypot(x+dx*(j+.5)*step-b[2],z+dz*(j+.5)*step-b[3])<10)
    // Preserve the city-wide seeded window sequence when replacing shop bays.
    const manual=id===96712812&&index===0
    if(id===96712880&&i===3&&!index&&Math.abs((j+.5)*step-length/2)<3.55){if(!nearbyShop)randomTown();continue}
    if((manual&&i===5&&(j+.5)*step<20.1)||(id===96712880&&i===4&&!index&&(j+.5)*step>17)){if(!nearbyShop)randomTown();continue}
    const retail=nearbyShop&&(!manual||i===6)
    const w=retail?step*.97:Math.min(step,factory?5.45:house?2.16:institution?2.75:dorm?2.33:family?3.12:2.4+(id%6)*.31)
    const spanY=retail?span:Math.min(span,factory?3.54:institution?3.46:house?2.51:family?2.64:span)
    const bottom=floor+(retail?0:Math.min(.54,(span-spanY)*.63))
    const mid=(j+.5)*step,off=retail?.125:.04
    if(id===284909389||millOpening(id,i,n,j,index)||mudryiOpening(id,i,n,j,index)||(index>0&&mlynovaBalcony(id,i,n,j))||
       (id===98616297&&i===5&&!index&&Math.abs(mid-length/2)<w*.36+1.72)){
     if(!retail)randomTown()
     continue
    }
    // Ground floor cafe bays have their own frames and interior.
    if(id===108643514&&i===4&&!index&&Math.abs((j+.5)*step-length/2)<2.06){randomTown();continue}
    if(id===132151666&&i===3&&[.25,.75].some(f=>Math.abs(j-Math.floor(n*f))===(index?1:0))){
     randomTown()
     continue
    }
    if(id===132151672&&length>30&&((index&&brigadeBay(n,j))||(!index&&dz<0&&brigadeEntry(n,j)))){
     randomTown()
     continue
    }
    if(i===entrance&&!index&&Math.abs(mid-length/2)<w*.36+.97){
     randomTown() // keep all subsequent window variants stable
     continue
    }
    const px=x+dx*mid+dz*off,pz=z+dz*mid-dx*off
    if(!retail&&step>2.3){
     batch(new T.BoxGeometry(w*.69,.103,.38),'#d8d0bc',px,bottom+spanY*.21,pz,A)
     if(floor>1&&length>11&&(j*3+id+Math.round(floor))%9===1){
      batch(new T.BoxGeometry(.78,.51,.51),'#dfdfcd',px+dx*1.17+dz*.24,floor+.51,pz+dz*1.17-dx*.24,A)
      condenserFaces.push([px+dx*1.17+dz*.501,pad+floor+.51,pz+dz*1.17-dx*.501,A])
      for(const d of [.915,1.425]){
       batch(new T.BoxGeometry(.046,.048,.55),'#747875',px+dx*d+dz*.212,floor+.235,pz+dz*d-dx*.212,A)
       batch(new T.BoxGeometry(.046,.31,.06),'#747875',px+dx*d,floor+.095,pz+dz*d,A)
      }
     }
    }
    const tile=manual&&nearbyShop&&!retail?family+j%4:retail?8+(shop+Math.floor(j/3))%8:family?family+Math.floor(randomTown()*4):style+4*(randomTown()>.5?1:0)
    if((house||institution)&&step>2.3){
     const lintel=bottom+spanY*.88
     batch(new T.BoxGeometry(w*.75,.132,.32),'#ede1cf',px,lintel,pz,A)
     if(institution)batch(new T.BoxGeometry(w*.82,.092,.42),'#e0cba9',px,lintel+.1,pz,A)
    }
    if(!retail&&!institution&&!house&&!factory&&index===0&&step>2.6&&spanY>2.63)
     facadePart('hood',px,bottom+spanY*.877,pz,A,w*.733)
    if(!retail)registerCasement(px,pz,A,w,bottom+.015,spanY-.025,tile)
    bay(px-dx*w/2,pz-dz*w/2,px+dx*w/2,pz+dz*w/2,bottom+.015,bottom+spanY-.01,tile)

   }
  }
 }
}
function finishWalls(){
 finishCasements();facadeSpans.clear()
 const geo=new T.BufferGeometry()
 geo.setAttribute('position',new T.Float32BufferAttribute(panels,3))
 geo.setAttribute('uv',new T.Float32BufferAttribute(coords,2));geo.computeVertexNormals()
 const texture=new T.CanvasTexture(sheet);texture.colorSpace=T.SRGBColorSpace;texture.anisotropy=8
 const m=new T.Mesh(geo,new T.MeshLambertMaterial({side:T.DoubleSide,map:texture,alphaTest:.5}))
 m.material.userData.windowSheet=true
 m.receiveShadow=true;world.add(m)
}
function streets(){
 const roads=[],crossings=
[[539.3, 565.0], [550.2, 551.9], [555.9, 488.7], [680.8, 383.9], [667.2, -57.4], [667.7, -69.1], [655.2, -58.4], [617.1, 630.6], [626.9, 619.3], [422.8, 412.4], [917.7, 148.4], [805.2, 447.9], [679.0, 370.8], [839.1, 810.4], [904.6, 149.6], [386.2, 313.1], [-23.0, 978.4], [460.0, 572.8], [1444.2, 1403.6], [345.6, -260.1], [472.7, 500.2], [482.8, 489.0], [1887.1, 1548.3], [807.7, 250.2], [462.7, 105.2], [1117.3, -43.2], [1135.2, -44.0], [1135.2, -59.9], [726.4, 724.1], [732.8, 713.1], [1079.2, -19.6], [1042.0, 14.4], [707.6, -16.0], [98.8, 865.7], [-40.8, 987.2], [-267.1, 1449.1], [-489.8, 1260.2], [-435.5, 1307.3], [-577.3, 1183.5], [111.0, 875.5], [-29.3, 996.1], [-94.5, 1140.2], [1418.8, 1414.2], [959.7, 1013.1], [1411.4, 1424.5], [948.0, 1021.3], [746.6, 704.3], [853.9, 827.9], [772.8, 574.7], [817.0, -207.9], [834.1, -225.3], [984.5, -370.5], [325.2, 121.3], [620.6, 426.8], [581.1, 10.3], [324.2, -230.2], [1178.3, 455.7], [1145.0, 457.8], [1593.2, 1077.8], [255.7, -453.6], [268.9, -421.7], [586.1, 233.1], [365.0, 206.5], [700.0, 127.7], [568.2, 261.9], [837.4, -205.5], [776.3, -83.1], [1433.8, 269.1], [368.8, 310.5], [540.7, 620.7], [445.0, 678.9], [872.0, 202.1], [918.8, 158.1]]
 const metal='#354249',pole=streetLighting()
 for(const [k,d,,bridge] of data)if(k===5&&!bridge){
  const q=d.slice(1).split(' ').map(s=>s.split(',').map(Number))
  let gap=13,travel=0,previous=null
  for(let i=1;i<q.length;i++){
   const [x,z]=q[i-1],[u,v]=q[i],l=Math.hypot(u-x,v-z)
   if(l<.1)continue
   const dx=(u-x)/l,dz=(v-z)/l
   // The lane retains its light poles, but has no painted centreline or granite kerbs.
   if(d!==miniailaPath)roads.push({x,z,dx,dz,l,travel})
   travel+=l
   for(;gap<=l;gap+=34){
    const a=x+gap*dx+dz*4.4,b=z+gap*dz-dx*4.4
    if(a<3||a>997||b<3||b>997||!free(a,b))continue
    previous=pole(a,b,dx,dz,previous)
   }
   gap-=l
  }
 }
 roadside(roads,crossings)
 avenuePlanting(roads,crossings,pole.sites)
 const signFace=pedestrianSigns()
 dynStreetDetail(signFace)
 const guard=streetFurniture(roads,crossings,pole.sites)
 // Centre stays car-free outside scripted encounters.
 if(typeof centreParkingEnabled!=="undefined"&&centreParkingEnabled)kerbParking(roads,crossings)
 for(const [x,z] of crossings){
  let best=2.2,r
  for(const a of roads){
   const t=Math.max(0,Math.min(a.l,(x-a.x)*a.dx+(z-a.z)*a.dz))
   const dist=Math.hypot(x-a.x-t*a.dx,z-a.z-t*a.dz)
   if(dist<best){best=dist;r=a}
  }
  if(!r)continue
  const {dx,dz}=r,A=-Math.atan2(dz,dx)
  guard(x,z,dx,dz)
  for(let i=-4;i<=4;i++)batch(new T.PlaneGeometry(3,.42,10,2).rotateX(-Math.PI/2),'#f4f2dc',x+dz*i*.75,0,z-dx*i*.75,A)
  for(const sign of [-1,1]){
   const X=x+sign*(dz*4.1-dx*2),Z=z-sign*(dx*4.1+dz*2)
   batch(new T.CylinderGeometry(.04,.04,2.9,8),metal,X,1.45,Z)
   batch(new T.BoxGeometry(.085,.72,.72),'#164c95',X,2.57,Z,A)
   cityPart('base',X,elevation(X,Z),Z,A)
   if(x>460&&x<560&&z>480&&z<570){
    cityPart('signal',X,elevation(X,Z),Z,A+sign*Math.PI/2)
   }
   signFace(X,Z,A)
  }
 }
}
