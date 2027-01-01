// Park entrances are open at ground level. Only their posts obstruct movement.
const northOpenings=new Set([98858199,1058019869,1058017111,490708061,491969485])
function parkFrame(x,z,a){
 const c=Math.cos(a),s=Math.sin(a)
 function at(t,d){return [x+c*t+s*d,z-s*t+c*d]}
 function put(g,t,y,d,col){
  const [X,Z]=at(t,d)
  batch(g,col,X,y,Z,a)
 }
 function box(t,y,d,w,h,b,col){put(new T.BoxGeometry(w,h,b),t,y,d,col)}
 function solid(t,d,w,b){
  const p=new Path2D(),corners=[]
  for(const [u,v] of [[-1,-1],[1,-1],[1,1],[-1,1]]){
   const point=at(t+u*w/2,d+v*b/2)
   p.lineTo(...point);corners.push(point)
  }
  p.closePath();indexWall(p,corners)
 }
 return {put,box,solid,at}
}
function parkGate(){
 const {put,box,solid}=parkFrame(532.7,295.36,-.861)
 const stone='#bdb2a2',band='#cc9169',light='#e5dcc9'
 for(const t of [-7.93,-2.8,2.8,7.93]){
  box(t,1.48,0,1.09,3.98,1.64,stone)
  box(t,.37,0,1.66,1.05,2.04,'#928476')
  solid(t,0,1.66,2.04)
  for(const [h,w,d,col] of [[.91,1.54,.21,light],[1.13,1.29,.17,band],[3.16,1.27,.14,band],[3.38,1.49,.23,light]]){
   box(t,h,0,w,d,w+.56,col)
  }
  for(let j=0;j<7;j++)box(t,1.37+.245*j,0,1.11,.037,1.67,'#a29785')
 }
 for(const t of [-5.365,0,5.365]){
  const r=t?2.02:2.255
  function arch(inner,outer,depth,col){
   const shape=new T.Shape()
   shape.absarc(0,0,outer,0,Math.PI,false)
   shape.absarc(0,0,inner,Math.PI,0,true)
   shape.closePath()
   put(new T.ExtrudeGeometry(shape,{depth,bevelEnabled:false,curveSegments:26}),t,3.48,-depth/2,col)
  }
  arch(r,r+.55,1.56,stone)
  arch(r+.03,r+.14,1.67,band)
  arch(r+.49,r+.63,1.78,light)
  for(let j=1;j<16;j++){
   const angle=j*Math.PI/16
   put(new T.BoxGeometry(.37,.036,1.592).rotateZ(angle),t+(r+.315)*Math.cos(angle),3.48+(r+.315)*Math.sin(angle),0,'#98897c')
  }
  box(t,3.48+r+.32,0,.37,.78,1.81,band)
 }
}
function parkCanopy(){
 const x=490.78,z=272.1
 const steel='#455a54'
 for(let i=0;i<16;i++){
  const a=i*Math.PI/8,{put,box,solid}=parkFrame(x,z,a)
  put(new T.CylinderGeometry(1.42,10.82,2.12,5,1,true,-Math.PI/16,Math.PI/8),0,4.42,0,i%2?'#e4d7b8':'#89999c')
  // The mesh batch is front-sided. Reverse winding for the canvas lining.
  put(new T.CylinderGeometry(1.42,10.82,2.12,5,1,true,-Math.PI/16,Math.PI/8).scale(-1,1,1),0,4.38,0,i%2?'#ded2b6':'#abb9b7')
  put(new T.BoxGeometry(.09,.13,9.61).rotateX(.222),0,4.27,6.08,steel)
  if(i%2){
   box(0,3.75,7,.035,.61,.035,steel)
   put(new T.SphereGeometry(.16,10,6),0,3.4,7,'#fff0c1')
  }
  box(0,3.32,10.53,4.23,.26,.23,steel)
  if(i%2===0&&i!==6){
   put(new T.CylinderGeometry(.102,.133,4.13,10),0,1.38,9.81,steel)
   solid(0,9.81,.26,.26)

  }
 }
 batch(new T.CylinderGeometry(1.47,1.47,.16,32),steel,x,5.41,z)
 batch(new T.CylinderGeometry(.69,1.54,.87,16),steel,x,5.77,z)
 batch(new T.CylinderGeometry(.24,.36,5.65,14),steel,x,2.72,z)
 parkFrame(x,z,0).solid(0,0,.74,.74)
}
function parkPavilion(){
 const {put,box,solid}=parkFrame(475.4,288.85,-.076)
 const iron='#604a41',red='#934847'
 // Reconstructed track. Keep the two central bays passable on both sides.
 box(0,-.045,0,24.24,.15,12.12,'#51575b')
 for(let i=-5;i<=5;i++)box(i*2,.032,0,.022,.006,11.86,'#343c40')
 for(let i=-11;i<=11;i++)box(i,3.54,0,.018,.024,11.8,'#443a35')
 for(let i=-5;i<=5;i++)box(0,3.55,i,23.8,.018,.018,'#443a35')
 function rail(t,d,w,b){
  box(t,.19,d,w,.36,b,'#303134')
  box(t,.39,d,w,.06,b,'#e1ac53')
  solid(t,d,w,b)
 }
 for(const side of [-1,1]){
  rail(side*11.85,0,.36,11.86)
  for(const end of [-1,1])rail(end*6.66,side*5.82,10.06,.36)
  for(let i=-12;i<=12;i++){
   box(i,4.07,side*6.84,.96,.29,.05,i%2?'#b74436':'#eec576')
   put(new T.SphereGeometry(.077,6,4),i,4.07,side*6.89,'#fff0c1')
  }
 }
 for(const side of [-1,1]){
  put(new T.BoxGeometry(26.38,.22,7.14).rotateX(side*.23),0,4.82,side*3.43,red)
  box(0,4.04,side*6.66,26.34,.4,.32,iron)
  for(const t of [-12.15,-8.1,-4.05,-1.69,1.69,4.05,8.1,12.15]){
   box(t,1.83,6.17*side,.22,4.32,.22,iron);solid(t,6.17*side,.25,.25)
   if(Math.abs(t)>2){
    box(t,1.61,side*6.22,.31,.98,.31,'#dfba6d')
   }
  }
  box(side*12.18,1.43,0,.17,2.94,12.37,'#a58975')
  solid(side*12.18,0,.21,12.45)
 }
 for(let j=-3;j<=3;j++){
  box(j*4.05,3.86,0,.18,.16,12.53,iron)
  box(j*4.05,3.66,0,.25,.08,4.61,'#fff0c1')
 }
}

// Kur­basa 8, six-storey section. Remaining wings use the same height provisionally.
function centralParkFront(edges,heights){
 const top=heights.at(-1),rail='#333a3e',slab='#e6e2d9',panel='#d7bc9a'
 // November 2026 construction view. The lift core positions are approximate.
 for(const [x,z] of [[516,191],[536,213],[549,237]]){
  const a=-.827
  batch(new T.BoxGeometry(7.2,3.55,5.6),slab,x,top+1.94,z,a)
  batch(new T.BoxGeometry(7.53,.17,5.93),rail,x,top+3.78,z,a)
  for(const s of [-1,1])batch(new T.BoxGeometry(1.63,.88,5.68),rail,x+s*1.41,top+2.42,z+s*1.53,a)
 }
 for(const [edge,{l,boxAt:box}] of edges.entries()){
  if(l<3)continue
  const n=Math.max(1,Math.round(l/4.32)),bay=l/n
  box(l/2,.095,top+.34,l+.15,.81,.39,slab)
  box(l/2,.13,top+.8,l+.24,.14,.53,rail)
  for(let i=0;i<n;i++){
   const t=bay*(i+.5),entry=i===Math.floor(n/2)&&l>20
   box(t,.14,1.88,bay-.11,3.7,.32,rail)
   for(let j=-1;j<=1;j++){
    box(t+j*bay*.31,.33,1.82,bay*.294,3.36,.09,entry?'#354552':'#526572')
   }
   box(t,.39,2.95,bay,.063,.075,rail)
   box(t-bay/2,.46,1.99,.51,3.98,.97,slab)
   if(entry){
    box(t,1.21,3.29,bay+.4,.19,2.54,rail)
    for(const dir of [-1,1])box(t+dir*.15,.48,1.21,.048,.61,.09,'#c6af8a')
   }
   for(let j=1;j<heights.length-1;j++){
    const y=heights[j],balcony=l>11&&((i+edge)%5===0||(i+edge)%5===4)
    const w=bay*(balcony?.75:.62),h=balcony?2.36:1.93
    const base=balcony?.18:.61
    box(t,.09,y+1.5,bay-.02,2.98,.22,(i+edge)%5===2?panel:slab)
    box(t,.25,y+base+h/2,w+.17,h+.18,.17,rail)
    for(const side of [-1,1]){
     box(t+side*w*.25,.36,y+base+h/2,w*.47,h,.07,(i+j)%3?'#4b5e69':'#697984')
    }
    box(t,.417,y+base+h*.74,w,.064,.067,rail)
    box(t,.348,y+base-.055,w+.28,.085,.38,slab)
    if(!balcony)continue
    box(t,.93,y,bay+.015,.31,2.08,slab)
    for(const level of [.19,1.18])box(t,1.87,y+level,bay,.063,.073,rail)
    const bars=Math.ceil(bay/.185)
    for(let b=0;b<bars;b++)box(t-bay/2+b*bay/bars,1.87,y+.68,.032,1,.04,rail)
    const side=(i+edge)%5===0?1:-1
    box(t+side*(bay/2-.08),1.02,y+.65,.12,1.17,1.78,slab)
    if(j===heights.length-2)box(t,.81,top,bay,.22,1.91,slab)
   }
  }
  box(l/2,.52,3.9,l+.15,.29,1.24,slab)
  box(l/2,.31,.16,l,.32,.72,'#696761')
  if(l>12)for(const t of [.22,l-.22]){
   box(t,.33,top/2+2,.16,top-4,.18,'#8e8c82')
   for(let j=2;j<heights.length-1;j++)box(t,.34,heights[j],.21,.09,.22,rail)
  }
 }
}
function parkKiosks(id,edges,h){
 if(id===132563008)return pathPavilion(edges,h)
 const cafe=id===1058017110
 for(const {l,boxAt:box} of edges){
  box(l/2,.19,h-.15,l+.47,.34,.86,'#55483f')
  if(l<3.2)continue
  const n=Math.max(1,Math.floor(l/3.3)),w=l/n
  for(let j=0;j<n;j++){
   const t=(j+.5)*w
   if(cafe){
    const entrance=(l>20&&j===3)||(l>7.3&&l<7.5&&j===0)
    const wood='#604536',trim='#bc9565'
    box(t,.16,1.57,w-.08,2.95,.28,wood)
    for(const side of [-1,1]){
     const u=t+side*w*.24
     box(u,.314,2.61,w*.45,.45,.05,'#65797a')
     box(u,.318,entrance?1.24:1.55,w*.45,entrance?2.12:1.52,.055,'#3e555a')
     box(u,.351,2.35,w*.47,.065,.055,trim)
     if(entrance)box(t+side*.12,.391,1.06,.044,.48,.085,trim)
     else for(let k=0;k<4;k++)box(u,.33,.2+k*.148,w*.46,.113,.07,'#936947')
    }
    if(!entrance)box(t,.42,.76,w-.04,.087,.5,trim)
    continue
   }
   if(j%3===0){
    box(t,.12,1.15,1.48,2.31,.27,'#655447')
    box(t+.52,.29,1.13,.052,.25,.07,'#c4b391')
   }else{
    box(t,.15,1.63,w-.21,2.56,.31,'#4e473c')
    for(const s of [-1,1])box(t+s*w*.23,.34,1.64,w*.43,2.38,.085,'#495f64')
    box(t,.47,.42,w-.13,.15,.41,'#877968')
   }
  }
 }
}

// Yard geometry follows the two OSM leisure outlines. Equipment is estimated.
function mudrohoYard(){
 // Mudryi 10. Paved shop thresholds and estimated links to the existing sidewalk.
 g.save()
 g.setTransform(3,0,0,3,0,0)
 g.translate(651.71,441.39)
 g.rotate(Math.atan2(-35.81,39.4))
 g.fillStyle='#a69f95'
 g.fillRect(.1,-4.4,53,4.4)
 for(const t of [9,20.2,43.5]){
  g.fillStyle='#928e85'
  g.fillRect(t-1.71,-13.1,3.42,9)
  g.fillStyle='#b5afa4'
  g.fillRect(t-1.54,-13.1,3.08,9)
 }
 g.fillStyle='#7d7972'
 g.fillRect(.1,-4.52,53,.13)
 g.fillStyle='#b7afa2'
 g.fillRect(5.2,-4.68,7.6,4.62)
 g.restore()
 const pitch=parkFrame(655.53,266.07,-.8),chalk='#e7e1ce',steel='#466660'
 for(const side of [-1,1]){
  const t=side*12.2
  for(const s of [-1,1]){
   pitch.box(t,.94,s*1.52,.092,2.18,.092,chalk)
   pitch.box(t+side*.43,.08,s*1.52,.93,.1,.095,steel)
   pitch.solid(t+side*.43,s*1.52,.93,.1)
  }
  pitch.box(t,1.98,0,.098,.098,3.14,chalk)
  pitch.box(t+side*.86,.14,0,.095,.09,3.1,steel)
  pitch.solid(t+side*.86,0,.1,3.1)
  for(let i=-9;i<=9;i++)pitch.put(new T.BoxGeometry(.016,2.04,.016).rotateZ(side*.437),t+side*.43,1.07,i*.16,'#a4a599')
  for(let i=1;i<12;i++)pitch.box(t+side*.86*i/12,1.98-1.84*i/12,0,.017,.017,3.04,'#a4a599')
  for(let j=-3;j<=3;j++)pitch.box(13.16*side,1.81,j*2.65,.094,4.05,.094,steel)
  pitch.solid(side*13.16,0,.1,15.95)
  for(const y of [.23,1.88,3.79])pitch.box(13.16*side,y,0,.074,.073,15.98,steel)
  for(let j=-43;j<=43;j++)pitch.box(side*13.16,1.98,j*.183,.015,3.57,.015,'#778581')
  for(let j=1;j<18;j++)pitch.box(side*13.16,.22+j*.197,0,.015,.015,15.89,'#778581')
 }
 const f=parkFrame(636.05,251,.755)
 const red='#aa5039',wood='#b5824e',blue='#396584'
 for(const u of [-7,6]){
  for(let j=-1;j<=1;j++){
   f.box(u,.46,5.4+j*.16,2.28,.074,.138,wood)
   f.box(u,.82+j*.17,5.7,2.28,.13,.073,wood)
  }
  for(const s of [-1,1])f.box(u+s*.85,.35,5.46,.096,.93,.33,steel)
  f.solid(u,5.4,2.22,.55)
 }
 for(const s of [-1,1]){
  for(const k of [-1,1]){
   f.put(new T.CylinderGeometry(.056,.056,3.04,8).rotateX(k*.31),-5+s*2.3,1.26,-1+k*.45,blue)
   f.solid(-5+s*2.3,-1+k*.9,.12,.12)
  }
  const u=-5+s*1.06
  f.box(u,.54,-1,.78,.096,.38,red)
  for(const k of [-1,1])f.box(u+k*.34,1.59,-1,.031,2.1,.031,steel)
  f.solid(u,-1,.78,.38)
 }
 f.box(-5,2.65,-1,4.94,.13,.14,blue)
 for(const i of [-1,1])for(const j of [-1,1])f.box(3+i*.72,1.43,-1+j*.72,.115,3.07,.115,wood)
 f.box(3,1.43,-1,1.62,.16,1.62,wood)
 f.put(new T.ConeGeometry(1.46,.83,4).rotateY(Math.PI/4),3,3.28,-1,red)
 for(const s of [-1,1]){
  f.box(3,2.01,-1+s*.71,1.42,.78,.083,blue)
  f.put(new T.BoxGeometry(3.21,.21,.08).rotateZ(-.46),5.14,.91,-1+s*.46,red)
 }
 f.put(new T.BoxGeometry(3.21,.083,.9).rotateZ(-.46),5.14,.79,-1,'#a2acac')
 for(let j=0;j<5;j++)f.box(2.17-j*.17,1.28-j*.28,-1,.27,.11,1.09,wood)
 f.solid(4,-1,5.46,1.48)
}

// Dance floor. The enclosed rooms occupy the outer crescent only.
function paintDanceFloor(){
 g.save()
 g.translate(326.34,387.18)
 // Cast terrazzo segments. The joints follow the spokes of the star.
 g.strokeStyle='#756f64';g.lineWidth=.085
 const ring=(r,i)=>[r*Math.cos(i*Math.PI/12),r*Math.sin(i*Math.PI/12)]
 for(let i=0;i<24;i++){
  const radii=j=>[0,3.8,6.6,j%2?7.8:10.1,12.4,14.2,17]
  const a=radii(i),b=radii(i+1)
  for(let k=0;k<6;k++){
   g.beginPath();g.moveTo(...ring(a[k],i));g.lineTo(...ring(a[k+1],i))
   g.lineTo(...ring(b[k+1],i+1));g.lineTo(...ring(b[k],i+1));g.closePath()
   g.fillStyle=['#b27870','#ccc2b7','#94b6ae','#c48175','#a6c1b4','#bfb6ad'][k]
   g.fill();g.stroke()
  }
 }
 g.restore()
}
function danceMural(){
 const canvas=document.createElement('canvas')
 canvas.width=1536;canvas.height=256
 const ctx=canvas.getContext('2d')
 const sky=ctx.createLinearGradient(0,0,0,256)
 for(const [u,c] of [[0,'#527da0'],[.52,'#b6d2d3'],[.55,'#debb60'],[1,'#708552']])sky.addColorStop(u,c)
 ctx.fillStyle=sky;ctx.fillRect(0,0,1536,256)
 function oval(x,y,w,h,r,c){
  ctx.fillStyle=c;ctx.beginPath();ctx.ellipse(x,y,w,h,r,0,Math.PI*2);ctx.fill()
 }
 for(let i=0;i<120;i++)oval((i*479)%1536,36+29*Math.sin(i),48,12,.04,'#ffffff14')
 for(let i=0;i<850;i++)oval(i*421%1536,165+85*Math.abs(Math.sin(i*37)),2,16,.25*Math.sin(i),i%2?'#ecce7288':'#536e4255')
 // Field, orchard and two different figures at the ends of the mural.
 for(let i=0;i<65;i++)oval(360+i*13,110+16*Math.sin(.28*i),24,19,.25,'#36618b80')
 for(let i=0;i<5;i++)oval(456+i*19,110-i*5,65-i*4,7,-.44,'#e6b246aa')
 for(let i=0;i<72;i++){
  const x=570+(i*383)%628,y=153+(i*157)%92
  oval(x,y+21,2.4,23,.09,'#43613c')
  oval(x-6,y+9,8,3,.8,'#659444')
  oval(x,y,7,9,0,i%3?'#e6ad27':'#c17833')
  oval(x,y,4.7,6,0,'#714229')
 }
 for(let i=0;i<8;i++){
  const x=655+i*39,y=62+21*Math.sin(i)
  for(const s of [-1,1])oval(x+s*9,y,12,2.7,-s*.49,'#f8f1de')
 }
 for(const x of [235,1310]){
  oval(x,118,132,113,0,'#305470aa')
  ctx.save();ctx.translate(x,126)
  if(x>500)ctx.rotate(.55)
  for(const s of [-1,1]){
   oval(s*36,-11,22,55,s*.86,'#334751')
   oval(s*36,-12,18,53,s*.86,'#d7ded6')
  }
  for(let i=0;i<15;i++)for(const s of [-1,1]){
   const a=-s*(.42+i*.055),y=-64+5*i
   oval(s*(57+i*2),y,13,57-i*1.6,a,'#253944')
   oval(s*(55+i*2),y-2,11,53-i*1.6,a,i%2?'#eaebda':'#becfd7')
  }
  oval(0,29,25,48,.03,'#e9eadb')
  if(x<500){
   oval(0,3,10,42,-.19,'#222c34');oval(-7,-41,12,14,0,'#242b32')
   oval(-7,-51,9,6,.17,'#ac3121');oval(-24,-38,17,3,-.17,'#c68646')
   oval(-11,-43,2,2,0,'#f9d56d')
   for(const s of [-1,1])oval(s*9,85,2.6,25,.07,'#303944')
  }else{
   oval(0,-62,31,31,0,'#99c5d6');oval(0,-62,15,15,0,'#efd281')
   oval(0,-62,9,9,0,'#fff2ca');oval(-5,-16,11,14,0,'#ebc5a5')
   oval(12,56,28,47,-.27,'#669477')
   for(const s of [-1,1])oval(s*17,-28,5,28,s*.45,'#f4e3bf')
  }
  ctx.restore()
 }
 for(let i=0;i<4400;i++)oval(i*837.71%1536,i*79.317%256,1.3,1,.5,'#35261318')
 const tex=new T.CanvasTexture(canvas);tex.colorSpace=T.SRGBColorSpace
 return new T.MeshLambertMaterial({map:tex,side:T.DoubleSide})
}
function danceCourt(){
 const x=326.34,z=387.18,start=1.73,end=3.18,n=24,step=(end-start)/n
 const at=(a,r)=>[x+r*Math.cos(a),z+r*Math.sin(a)]
 const gray='#767872',cream='#d8d1bc',dark='#4f5250'
 const mural=danceMural(),verts=[],uv=[]
 for(let i=0;i<n;i++){
  const a=start+i*step,b=a+step,mid=a+step*.5
  const p=parkFrame(x,z,Math.PI/2-mid)
  function band(r,w,y,h,c){
   p.box(0,y,r,2*(r+w*.5)*Math.tan(step*.5)+.013,h,w,c)
  }
  band(23.4,13.2,-.33,2.92,'#948c7e')
  band(19.2,4.87,1.13,.14,'#897566')
  band(25.71,8.45,3.35,4.65,cream)
  band(25.71,8.74,5.75,.25,gray)
  // The roof falls towards the mural. Rafters, ribs and braces follow its pitch.
  const height=r=>6.13-(r-18.99)*.132
  function beam(r,y,w,h,d,pitch,c){
   const part=new T.BoxGeometry(w,h,d)
   part.rotateX(pitch);p.put(part,0,y,r,c)
  }
  beam(18.99,6.13,1.36,.087,5.96,.131,'#767a78')
  band(16.05,.1,6.51,.17,gray)
  for(let k=0;k<10;k++){
   const r=16.29+k*.56
   band(r,.052,height(r)-.066,.064,'#494c4b')
  }
  if(i%2===0){
   beam(18.99,5.99,.084,.13,5.9,.131,dark)
   p.box(0,5.22,21.21,.084,.94,.075,dark)
   beam(20.76,5.19,.065,.07,1.24,.75,dark)
  }
  if([1,9,13,22].includes(i)){
   p.put(new T.CylinderGeometry(.056,.067,5.23,8),0,3.77,17.1,'#e0dfd6')
   p.box(0,1.4,17.1,.19,.44,.19,gray)
   beam(17.64,5.86,.073,.071,1.31,-.57,dark)
  }
  band(16.79,.09,1.06,.1,'#c7c0ad')
  if(i<4||i>19){
   band(16.79,.075,.51,1.01,'#8e6554')
   for(let j=0;j<7;j++){
    const t=j%2?.23:-.23
    p.box(t,.11+j*.133,16.745,.41,.113,.065,j%3?'#965f4a':'#b38770')
   }
  }else if(i%2===0)p.box(0,.54,16.79,.023,1.03,.047,'#6e6861')
  if(i===21){
   for(let k=0;k<5;k++){
    const y=1.22+k*.155
    for(const t of [-.54,0,.54])p.box(t,y+.055,19,.1,.115,1,'#75614b')
    for(let j=0;j<6;j++)p.box(0,y+.13,18.55+j*.18,1.25,.04,.13,'#ad9577')
   }
  }
  if(i%3===1){
   p.box(0,3.15,30,1.52,1.78,.13,dark)
   p.box(0,3.15,30.09,.078,1.78,.08,cream)
   p.box(0,2.23,30.12,1.84,.12,.31,gray)
  }
  if(i===2||i===20)p.box(0,1.29,30,1.62,2.58,.23,'#595849')
  const corners=[at(a,16.74),at(a,30.13),at(b,30.13),at(b,16.74)]
  const path=new Path2D()
  for(const pt of corners)path.lineTo(...pt)
  path.closePath();indexWall(path,corners)
  for(const [j,k] of [[0,0],[1,0],[1,1],[0,0],[1,1],[0,1]]){
   const [u,v]=at(a+j*step,21.39)
   verts.push(u,pad+1.23+k*4.32,v);uv.push((i+j)/n,k)
  }
 }
 const geo=new T.BufferGeometry()
 geo.setAttribute('position',new T.Float32BufferAttribute(verts,3))
 geo.setAttribute('uv',new T.Float32BufferAttribute(uv,2))
 geo.computeVertexNormals()
 const wall=new T.Mesh(geo,mural);wall.receiveShadow=true;world.add(wall)
 // Leave wide openings to the north and the east.
 for(let i=0;i<56;i++){
  const a=i*Math.PI/28
  if(a<.24||a>6.04||a>1.63&&a<3.22||Math.abs(a-4.71)<.23)continue
  const f=parkFrame(x,z,Math.PI/2-a)
  f.box(0,.1,17,1.94,.52,.27,gray)
  for(const y of [.42,1.98])f.box(0,y,17,1.94,.062,.063,dark)
  for(let j=-5;j<=5;j++)f.box(j*.17,1.18,17,.039,1.83,.042,dark)
  f.box(-.95,1.1,17,.115,2.27,.12,gray)
  f.solid(0,17,1.94,.27)
 }
}

// Roof sections visible through trees. Entrances assumed on the path side.
function pathPavilion(edges,h){
 const frame=parkFrame(527.35,377.52,-Math.atan2(16.3,-2.3))
 const timber='#6b5142',trim='#e1d3b6'
 for(const [t,length,rise,color] of [[-5.8,5.63,1.04,'#737d80'],[5.8,5.63,1.04,'#828787'],[0,7.44,1.65,'#667579']]){
  const y=h+(t?.38:.66)
  frame.box(t,y-.16,0,length,.32,7.51,t?timber:trim)
  const g=new T.CylinderGeometry(.02,1,rise,4,1,false,Math.PI/4).scale(length/Math.SQRT2,1,7.51/Math.SQRT2)
  frame.put(g,t,y+rise/2,0,color)
 }
 for(const [i,e] of edges.entries()){
  const b=e.boxAt
  b(e.l/2,.08,.23,e.l,.46,.23,'#837767')
  b(e.l/2,.09,h-.03,e.l+.22,.22,.33,timber)
  if(i===2)continue
  const n=i===0?5:2,span=e.l/n
  for(let k=0;k<n;k++){
   const t=(k+.5)*span,door=i===0&&(k===0||k===4)
   const w=door?1.38:span-.37,y=door?1.29:1.75,height=door?2.54:1.79
   b(t,.13,y,w+.2,height+.2,.19,timber)
   b(t,.26,y,w,height,.09,'#607880')
   b(t,.33,2.19,w,.072,.07,trim)
   if(door){
    b(t,.35,.47,w,.84,.12,timber)
    b(t+.48,.43,1.19,.052,.39,.07,trim)
    b(t,.55,2.85,2.15,.13,1.18,timber)
    g.save();g.scale(3,3)
    const [x,z]=e.at(t,.1)
    paint(new Path2D('M'+x+','+z+' L'+e.at(t,7.8).join(',')),null,'#b3a896',2.1)
    g.restore()
   }else{
    for(const s of [-1,1])b(t+s*w/6,.33,y,.061,height,.061,trim)
    b(t,.31,.79,w+.3,.1,.48,trim)
   }
  }
 }
}

// Western park edge. The two roof finishes follow the aerial view.
// Openings, uses and heights are estimates pending street photography.
const parkYardDoors=[]
function parkYardDoor(e,t,w,tint){
 const b=e.boxAt
 b(t,.08,1.39,w+.2,2.78,.19,'#393c3b')
 for(const s of [-1,1]){
  const u=t+s*w*.25
  b(u,.19,1.34,w*.5-.045,2.64,.085,tint)
  b(t+s*.097,.29,1.1,.046,.33,.083,'#2c3131')
  for(const y of [.33,2.29])b(t+s*(w/2-.13),.245,y,.24,.064,.055,'#494949')
  if(w>2.2)for(let k=-3;k<=3;k++)b(u+k*w*.056,.236,1.35,.03,2.57,.026,'#616764')
 }
 b(t,.45,2.88,w+.52,.115,1.03,'#535352')
 parkYardDoors.push({e,t})
}
function parkTwinRoof(edges,h,roof){
 laneRoof(1070812859,edges,h,roof,'#d4ad8e',[0,.277])
 const trim='#ede2cf'
 for(const [i,e] of edges.entries()){
  if(i===2)continue
  const {boxAt:b,l}=e
  b(l/2,.08,.28,l,.56,.2,'#73675d')
  b(l/2,.11,h-.21,l,.21,.37,trim)
  for(const t of [.21,l-.21])b(t,.12,h/2,.4,h,.24,trim)
  for(let j=0;j<5;j++){
   const t=l*(j+.5)/5
   if((i===1&&j===2)||(i===0&&j===1))parkYardDoor(e,t,1.86,'#67594b')
   else boulevardPane(b,t,.02,i===3?2.16:1.75,2.08,i===3?.92:1.87,'#62554a',3,'#607880')
  }
 }
 const e=edges[2],m=e.l/2,d=14.85,w=e.l-.54
 e.boxAt(m,d/2,.76,w,4.72,d,'#c8c0af')
 e.boxAt(m,d/2,.31,w+.1,.62,d+.1,'#716960')
 e.boxAt(m,d/2,3.14,w+.42,.21,d+.48,'#676760')
 e.boxAt(m,d/2,3.29,w+.46,.12,d+.52,'#a6a59c')
 for(let j=0;j<18;j++)e.boxAt(m+(j-8.5)*w/18,d/2,3.37,.042,.054,d+.51,'#858983')
 parkFrame(...e.at(m,d/2),e.A).solid(0,0,w,d)
 for(const i of [1,3]){
  const side=edges[i],sign=i===1?1:-1
  const offset=i===1?side.l:0
  const at=(t,n)=>side.at(offset+sign*t,n-.27)
  const boxAt=(t,n,...args)=>side.boxAt(offset+sign*t,n-.27,...args)
  for(let j=0;j<4;j++){
   const t=(j+.5)*d/4
   if(i===3&&j===2)parkYardDoor({at,boxAt},t,2.85,'#777c74')
   else boulevardPane(boxAt,t,0,2.12,2.28,.92,'#ccc7bb',3,'#607880')
   boxAt(j*d/4+.13,.066,1.55,.23,3.1,.17,'#aba392')
  }
 }
 for(const t of [2.4,6.45,10.48,14.53])boulevardPane(e.boxAt,t,d,2.16,2.04,.92,'#c6c3b6',3,'#607880')
}
function parkServiceCourt(edges,h,roof){
 pitchedRoof(284496272,h,roof,edges)
 for(const [i,e] of edges.entries()){
  const {boxAt:b,l}=e
  b(l/2,.08,.27,l,.54,.2,'#696461')
  b(l/2,.11,h-.12,l,.18,.28,'#bdb5a8')
  const count=Math.round(l/4.15)
  for(let j=0;j<count;j++){
   const t=(j+.5)*l/count
   if(i===1||i===2)parkYardDoor(e,t,3.02,j%3===0?'#696961':'#586c68')
   else if(i!==4||j%2)boulevardPane(b,t,.01,2.28,1.92,.76,'#cbc6b6',3,'#607880')
   b(j*l/count+.12,.08,1.74,.23,3.48,.21,'#b8ab9a')
  }
 }
 g.save();g.scale(3,3)
 paint(new Path2D('M204.7,378 L216.29,374.57 225.69,406.68 214.4,409.5 207,394 200,382Z'),'#a69e92')
 g.restore()
}

// Estimated pedestrian connection to the mapped diagonal park walk.
const roseParkWalk=[[234,347],[236,353],[234,362],[229,369],[235,389],[244,397],[259,396],[273,388],[281,380],[293.19,381.97]]
function roseParkEdge(){
 g.save();g.scale(3,3);g.lineCap='round';g.lineJoin='round'
 const walk=new Path2D()
 for(const [x,z] of roseParkWalk)walk.lineTo(x,z)
 paint(walk,null,'#998e79',2.45)
 paint(walk,null,'#b4a994',1.96)
 paint(new Path2D('M255,379 273,373 277,380 257,387Z'),'#b0a698')
 paint(new Path2D('M239.6,368.1 238.5,364 234,362'),null,'#b5ab98',2.7)
 paint(new Path2D('M264,383 267,391.5'),null,'#baae9b',2.02)
 g.restore()
 for(const [x,z,h] of [[244,391,7],[250,389,10],[256,388,8],[261,390,7],[269,385,6],[272,397,9],[265,400,11],[258,405,8],[278,389,10],[284,386,7],[249,358,7]]){
  if(!free(x,z)||treeSites.some(([u,v])=>Math.hypot(u-x,v-z)<3.8))continue
  plantTree(x,z,x%2,h,z*.32)
  bush(x-.93,z+1,.96,2)
  bush(x+.69,z+.87,1.31,1.8)
 }
}

// OSM memorial node 1550030101. The round path and approaches are mapped.
// Temporary stone marker; its silhouette and engraving need ground photos.
const orbitPark={x:271.25,z:417.9,r:2.79}
function orbitGarden(){
 const {x,z,r}=orbitPark
 const saved=pad
 pad=elevation(x,z)
 const a=-.28,{box,at,put}=parkFrame(x,z,a)
 const granite='#504d49',slate='#343739',cap='#8e887c'
 put(new T.CylinderGeometry(1.14,1.19,.44,32),0,-.095,0,granite)
 put(new T.CylinderGeometry(1.02,1.04,.105,32),0,.17,0,cap)
 box(0,.32,0,1.53,.21,.97,slate)
 box(0,.91,0,1.33,1.01,.57,granite)
 box(0,1.47,0,1.37,.11,.62,slate)
 box(0,.95,.294,1.19,.69,.038,slate)
 const [u,v]=at(0,.32)
 letters('ГЕРОЯМ КОСМОСУ',1.09,.135,slate,u,.87,v,a)
 for(const side of [-1,1])for(const y of [.66,1.24])
  put(new T.CylinderGeometry(.019,.019,.02,8).rotateX(Math.PI/2),side*.54,y,.32,'#af9b72')
 const path=new Path2D()
 path.arc(x,z,1.18,0,Math.PI*2);indexWall(path,[[x,z]],1.18)
 pad=saved
 g.save();g.scale(3,3)
 for(const [rad,col] of [[r+1.12,'#8e8477'],[r+1,'#c7b9a2'],[r+.61,'#b4a996'],[r-.62,'#ccc0ab'],[1.68,'#716956']]){
  g.fillStyle=col;g.beginPath();g.arc(x,z,rad,0,Math.PI*2);g.fill()
 }
 g.restore()
 for(let j=0;j<20;j++){
  const t=j*Math.PI/10,px=x+1.51*Math.sin(t),pz=z+1.51*Math.cos(t)
  batch(new T.BoxGeometry(.47,.185,.19),'#afa593',px,.008,pz,t)
 }
 // Rows on either side of the diagonal path, and along the eastern fork.
 const rows=[
  [[258,413],[262,410],[266,408],[270,405],[274,402],[278,399],[282,395]],
  [[262,417],[266,414],[269,411],[273,407],[277,403],[281,399]],
  [[277,414],[281,410],[285,406],[289,402]],
  [[282,412],[287,411],[292,410],[297,409]],
  [[276,422],[281,421],[286,420],[291,419],[296,418]]
 ]
 for(const [i,row] of rows.entries())for(const [j,[X,Z]] of row.entries()){
  if(!free(X,Z)||treeSites.some(([u,v])=>Math.hypot(u-X,v-Z)<2.7))continue
  plantTree(X,Z,(i+j)%3===1?2:0,3.8+.83*Math.sin(X*Z),X*.37)
  bush(X+.23,Z-.18,.49,1.17)
 }
}
