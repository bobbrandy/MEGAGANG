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
  const a=.7595,c=Math.cos(a),s=Math.sin(a)
  const {box}=frame(972.13,75.78,a)
  const point=(t,b)=>[972.13+c*t+s*b,75.78-s*t+c*b]
  function part(name,t,b,y){
   const [x,z]=point(t,b)
   facadePart(name,x,y,z,a)
  }
  // The auditorium runs into the right-hand half of the lobby.
  box(11,-23.8,10.06,24.2,6.94,37,'#d7c7ad')
  box(11,-23.8,13.66,24.74,.38,37.48,dark)
  box(11,-2.61,10.09,24.46,6.90,6.14,'#deccba')
  box(11,-2.61,13.64,24.9,.26,6.42,'#817872')
  for(let i=0;i<7;i++)part('cinemaLouvers',.32+i*3.56,.57,9.2)
  for(let i=0;i<25;i++)box(i-1,.48,12.54,.022,1.92,.025,'#ac9887')
  for(let i=0;i<4;i++)box(11,.48,11.8+.48*i,24.44,.023,.024,'#b29d89')
  box(0,.15,3.49,57.22,7.04,.55,'#947664')
  box(0,.51,.51,57.35,1.02,.37,'#534f4f')
  box(0,.33,6.78,57.45,1.14,.91,'#efebe4')
  // Keep the walk to the doors and the tree opening unobstructed.
  for(let i=0;i<16;i++){
   const t=-24+2.48*i
   if(Math.abs(t-5.4)<2.7||Math.abs(t-12)<2.2)continue
   const [x,z]=point(t,10.85)
   cityAdditions.push(['cinemaRail',x,0,z,a,1,1,true])
  }
  // Recessed foyer with two pairs of doors.
  box(11,.55,3.36,25,5.84,.37,'#273543')
  for(let k=0;k<18;k++){
   const t=-.9+k*1.4
   box(t,.79,4.87,1.315,2.2,.079,k%3?'#3b4e56':'#475a65')
   box(t,.85,4.88,1.38,.076,.087,'#263340')
   box(t-.69,.85,4.84,.06,2.38,.09,'#263340')
   if([5.4,16.6].some(x=>Math.abs(x-t)<1.32))continue
   box(t,.781,1.99,1.37,3.11,.104,'#d1d2cd')
   box(t,.86,2.03,1.24,2.89,.081,'#394950')
   for(const y of [1,3.08])box(t,.93,y,1.33,.053,.04,'#d6d5ca')
  }
  for(const t of [5.4,16.6])part('cinemaDoors',t,.925,.44)
  for(let j=0;j<4;j++)box(11,2.65-j*.37,.055+j*.11,26.8-j*.2,.11,4.28-j*.74,'#aea599')
  box(10.7,2.46,6.16,28.3,.99,5.47,'#ede7e5')
  for(let i=0;i<15;i++)box(-3+i*1.94,2.46,5.65,.042,.049,5.47,'#6f6963')
  for(const [t,w,label] of [[-14,12,'КІНОТЕАТР'],[10.7,18,'ім. О. ДОВЖЕНКА']]){
   const [x,z]=point(t,t<0?.69:5.07)
   letters(label,w,1.23,'#334978',x,t<0?7.88:7.23,z,a)
  }
  for(const [j,t] of [-24,-17,-10,1.2,10.9,21].entries()){
   const d=t<0?.66:1.04,w=t<0?4.7:1.82,y=t<0?3.58:2.16
   box(t,d,y,w+.2,2.81,.162,'#393839')
   box(t,d+.09,y,w,2.61,.045,['#9d573c','#597587','#82524a','#935343','#6d7277','#4c6972'][j])
   for(let k=0;k<3;k++)box(t,d+.125,y-.88-k*.104,w*(.72-k*.14),.054,.02,'#dfcfb2')
  }
 }
 if(id===96712957){
  const {box,put,title,entry}=frame(862.8,150.02,.7477)
  box(0,-6.9,6.61,30,.33,14.4,stone)
  box(0,-6.9,7.63,30,1.84,14.2,'#d8c6a6')
  facadePart('hallFront11',862.8,0,150.02,.7477)
  box(0,-6.9,9.19,30,.19,13.8,'#446078')
  box(0,1.1,1.66,6.54,2.97,.29,'#1b67ab')
  for(const t of [-2.4,-.8,.8,2.4]){
   box(t,1.27,1.69,1.46,2.46,.09,'#36586e')
   box(t,1.33,2.43,1.48,.055,.05,'#89aeb8')
  }
  box(0,1.48,3.23,7.58,.28,2.27,stone)
  for(let j=0;j<4;j++)box(0,2.6-j*.26,.055+j*.11,9-j*.35,.11,3.5-j*.35,'#b4a89e')

 }
 if(id===287358269)calypso(edges)
 if(id===96712970){
  hallBase=pad
  const {box,put:place}=frame(940.32,157.46,-Math.PI/2)
  const put=(geometry,color,t,b,y)=>place(geometry,t,b,y,color)
  const pane=b=>(t,d,y,w,h,depth,tint)=>b(t,d,y,w,h,depth,tint==='#49606b'?'#607880':tint)
  const lime='#f1ede0',render='#c4beb3',oak='#805132',plinth='#785247'
  // Two five-bay wings flanking the west-facing cut corner.
  edges.forEach(({l,boxAt:b},i)=>{
   if(i===1||i===2)return
   const wing=i===0||i===3
   b(l/2,.095,.46,l,.98,.2,plinth)
   for(const [y,h,r] of [[.98,.09,.16],[8.02,.16,.17],[8.23,.22,.31],[8.52,.15,.48]])
    b(l/2,r/2,y,l+.08,h,r,lime)
   const n=wing?5:Math.floor(l/4.4)
   if(!n)return
   const width=wing?(l-3.6)/n:l/n,offset=i===3?3.6:0
   for(let j=0;j<n;j++){
    const t=width*(j+.5)+offset,w=wing?2.82:1.75
    if(wing){
     b(t,.105,4.52,3.54,7.05,.21,lime)
     b(t,.24,4.54,3.21,6.78,.09,render)
     b(t,.31,4.51,3.23,.91,.08,'#ada79d')
     for(const d of [-1,1]){
      b(t+d*1.72,.24,4.45,.21,7,.34,lime)
      b(t+d*1.72,.27,1.14,.36,.33,.41,lime)
      for(let k=0;k<8;k++){
       const q=(k+.5)/8
       b(t+d*(.27+q*1.29),.39,4.57-.19*Math.sin(q*Math.PI),.18,.083,.08,lime)
      }
     }
     b(t,.42,4.54,.32,.46,.12,lime)
     b(t,.49,4.54,.18,.32,.06,render)
    }
    for(const y of [2.83,6.29])boulevardPane(pane(b),t,wing?.32:.015,y,w,wing?2.33:1.94,oak,wing?3:2)
   }
  })
  box(0,.1,.48,10.22,.96,.22,plinth)
  box(0,.04,4.53,4.68,7.44,.17,lime)
  boulevardPane(pane(box),0,.15,6.34,3.25,1.92,oak,4)
  for(const d of [-1,1]){
   for(const t of [3.58,3.71,3.84])box(t*d,.115,4.42,.091,6.84,.13,'#b2ada5')
   box(d*4.05,.12,8.48,2.1,1.21,.36,render)
   for(const [y,w,h,r] of [[7.92,2.95,.13,.51],[8.19,3.16,.33,.64],[8.47,3.26,.14,.82],[9.1,2.24,.11,.47]])
    box(d*3.67,r/2,y,w,h,r,lime)
   box(d*2.08,.54,2.76,.46,3.72,1.13,lime)
   box(d*2.08,.58,4.57,.58,.14,1.28,'#b4aea1')
  }
  function gable(w,y,rise,depth,off){
   const shape=new T.Shape()
   shape.moveTo(-w,y);shape.lineTo(-w,y+.91);shape.lineTo(0,y+.91+rise)
   shape.lineTo(w,y+.91);shape.lineTo(w,y);shape.closePath()
   put(new T.ExtrudeGeometry(shape,{depth,bevelEnabled:false}),render,0,off-depth,0)
   for(const d of [-1,1])put(new T.BoxGeometry(Math.hypot(w,rise)+.14,.13,depth+.19).rotateZ(-d*Math.atan(rise/w)),lime,d*w/2,off-depth/2,y+.97+rise/2)
  }
  gable(2.42,8.96,.6,1.2,.17)
  box(0,.04,8.64,4.84,1.06,.27,render)
  // Simplified raised medallion and wings on the central parapet.
  put(new T.TorusGeometry(.61,.086,6,24),lime,0,.29,9.12)
  for(const d of [-1,1])for(let j=0;j<4;j++)
   put(new T.BoxGeometry(.83-j*.07,.115,.14).rotateZ(d*.38),lime,d*.65,.31,9.31-j*.18)
  put(new T.CylinderGeometry(.31,.31,.16,18).rotateX(Math.PI/2),lime,0,.37,9.12)
  for(let j=0;j<12;j++){
   const a=j*Math.PI/6
   put(new T.BoxGeometry(.06,.17,.08).rotateZ(-a),lime,.44*Math.sin(a),.39,9.12+.44*Math.cos(a))
  }
  box(0,.2,2.52,3.32,3.32,.37,'#432d23')
  for(let j=0;j<4;j++){
   const t=(j-1.5)*.775
   box(t,.427,2.55,.75,3.13,.13,oak)
   for(const y of [1.32,1.78,2.46,3.1,3.82])box(t,.51,y,.57,y===1.32?.34:.53,.058,y===1.32?'#603b26':glass)
   if(j===1||j===2)box(Math.sign(t)*.12,.58,2.13,.043,.48,.088,gold)
  }
  put(new T.TorusGeometry(.77,.085,6,24,Math.PI),oak,0,.58,3.38)
  box(0,.6,4.67,4.78,.18,1.39,lime)
  gable(2.45,4.7,.44,1.33,1.33)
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
  for(let j=0;j<6;j++){
   const depth=3.78-j*.36
   box(0,depth/2,.075+j*.15,9.6,.15,depth,'#77777a')
   box(0,depth,.132+j*.15,9.6,.036,.058,'#b6b4ae')
  }
  const rail=parkFrame(940.32,157.46,-Math.PI/2)
  for(const d of [-1,1]){
   rail.solid(d*4.49,2.14,.079,3.24)
   for(let j=0;j<3;j++){
    const b=1.86+j*.89
    box(d*4.49,b,1.36-j*.37,.065,1.04,.065,dark)
   }
   for(const h of [1.12,1.46,1.84]){
    box(d*4.49,1.15,h,.058,.058,1.43,dark)
    put(new T.BoxGeometry(.058,.058,2.08).rotateX(.395),dark,d*4.49,2.82,h-.4)
   }
  }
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
function calypso(edges){
 calypsoBase=pad
 const f=parkFrame(...calypsoFrame.at(calypsoOffset,0),calypsoAngle)
 const box=(t,y,d,w,h,b,col)=>f.box(t*frontScale,y,d,w*frontScale,h,b,col)
 const put=(g,t,y,d,col)=>f.put(g.scale(frontScale,1,1),t*frontScale,y,d,col)
 const cream='#f6edd1',amber='#d6ac68',metal='#5d4537',glass='#607880'
 for(const [i,e] of edges.entries()){
  const b=e.boxAt,m=e.l/2
  b(m,.08,.42,e.l,.94,.18,'#b38956')
  b(m,.11,6.31,e.l+.26,.16,.43,metal)
  if(i===1)continue
  for(let t=1;t<e.l;t+=5.4){
   b(t,.075,3.35,.27,5.75,.22,amber)
   for(let j=0;j<6;j++)b(t+1.12,.13,4.76+.088*j,1.26,.051,.095,metal)
  }
  if(i===0||i===2){
   b(m,.09,1.34,1.76,2.7,.15,'#504b46')
   b(m,.44,2.86,2.14,.11,1.05,metal)
  }
 }
 for(let i=-3;i<=3;i++){
  const t=i*2.35
  box(t,2.99,.18,2.32,3.77,.16,metal)
  box(t,3.01,.285,2.19,3.6,.083,glass)
  box(t,4.13,.34,2.28,.071,.06,metal)
  if(i!==0)box(t,1.13,.28,2.35,.24,.63,cream)
 }
 for(let j=-3.5;j<=3.5;j++){
  const t=j*2.35
  box(t,3,.43,.33,3.95,.64,amber)
  box(t,4.67,.46,.48,.21,.76,cream)
  box(t,1.08,.46,.47,.29,.74,cream)
 }
 box(0,5.59,.32,16.98,1.57,1.01,cream)
 box(0,4.9,.67,17.1,.13,.48,amber)
 box(0,6.43,.44,17.19,.12,1.22,metal)
 box(0,2.31,.45,2.32,3.15,.22,metal)
 for(const s of [-1,1]){
  box(s*.547,2.32,.589,.99,2.94,.085,glass)
  box(s*.12,2.04,.68,.054,.62,.096,'#cbab65')
  box(s*1.54,4.33,.68,.34,6.99,.58,cream)
 }
 box(0,6.46,.62,3.13,2.38,.49,amber)
 for(const d of [-1,1])put(new T.BoxGeometry(1.95,.19,1.11).rotateZ(-d*.31),d*.9,7.74,.61,cream)
 put(new T.CylinderGeometry(1.13,1.13,.22,40).rotateX(Math.PI/2),0,6.32,.97,'#ae6836')
 put(new T.TorusGeometry(1.09,.064,6,40),0,6.32,1.11,'#ebc471')
 const [x,z]=f.at(0,1.13)
 letters('Каліпсо',1.8,.58,'#ae6836',x,6.32,z,calypsoAngle)
 displayedBusinesses.push(['Каліпсо',x,z])
 for(let j=0;j<5;j++){
  const d=3.32-j*.36
  box(0,j*.155+.0775,d/2,7.08,.155,d,'#ccb997')
  box(0,j*.155+.132,d,7.1,.043,.081,cream)
 }
 // Single-storey side lobby on the left of the glazed frontage.
 box(-10.92,1.94,1.68,5.04,3.92,3.46,'#e3ca95')
 put(new T.BoxGeometry(5.36,.16,3.84).rotateX(.26),-10.92,4.38,1.73,metal)
 box(-9.43,1.28,3.48,1.26,2.57,.14,metal)
 box(-9.43,1.54,3.57,1.06,1.86,.06,glass)
 f.solid(-10.92*frontScale,1.68,5.04*frontScale,3.46)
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
