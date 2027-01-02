// North and east sides of Shevchenko Square. Vertical measures estimated
// from the photographed facade ratios, in metres relative to each pad.
const squareStairs=[]
function squareLanding(x,z){
 for(const {e,base,centre,width,d,rise,n} of squareStairs){
  const t=(x-e.x)*e.dx+(z-e.z)*e.dz
  const b=(x-e.x)*e.dz-(z-e.z)*e.dx
  if(Math.abs(t-centre)<width/2&&b>=0&&b<=d)
   return base+rise*Math.min(n,1+Math.floor((d-b)/.32))
 }
 return null
}
function squareSteps(e,centre,width,d,n,rise){
 squareStairs.push({e,centre,width,d,n,rise,base:pad})
 for(let i=0;i<n;i++){
  const depth=d-i*.32
  e.boxAt(centre,depth/2,(i+1)*rise-.39,width,.78,depth,'#867f76')
  e.boxAt(centre,depth-.044,(i+1)*rise,.032+width,.026,.13,'#c7c0ad')
 }
}
function cultureHall(edges,h){
 const e=edges.reduce((a,b)=>a.l>b.l?a:b)
 Object.assign(cityKit,cultureSite)
 for(const name of Object.keys(cultureSite))facadePart(name,e.x,0,e.z,e.A)
 squareStairs.push({e,centre:15.15,width:12,d:4.14,n:5,rise:.175,base:pad})
 const arc=new Path2D(),corners=[]
 for(let j=0;j<=7;j++){
  const angle=Math.PI*j/7
  const p=e.at(e.l/2-5.62*Math.cos(angle),-29.25-5.62*Math.sin(angle))
  arc.lineTo(...p);corners.push(p)
 }
 arc.closePath();indexWall(arc,corners)
 const [sx,sz]=e.at(15.15,3.68)
 letters('БІЛОЦЕРКІВМАЗ',9.76,.49,'#24533c',sx,4.45,sz,e.A+Math.PI)
 // Original abstract colour study of the painted end wall.
 const canvas=document.createElement('canvas');canvas.width=384;canvas.height=720
 const ctx=canvas.getContext('2d')
 ctx.fillStyle='#efece3';ctx.fillRect(0,0,384,720)
 ctx.fillStyle='#60a4b4';ctx.beginPath();ctx.arc(271,189,268,0,Math.PI*2);ctx.fill()
 const colors=['#722f3a','#df7050','#e7c7a6','#38475b','#266372','#963d46','#403748']
 for(let i=0;i<74;i++){
  const t=i*.38,x=230+Math.sin(t)*71+63*Math.cos(i*13),y=108+i*6.93
  ctx.save();ctx.translate(x,y);ctx.rotate(t)
  ctx.fillStyle=colors[(i*3)%7];ctx.beginPath();ctx.moveTo(-62,-54);ctx.lineTo(41,-29);ctx.lineTo(77,13);ctx.lineTo(-42,45);ctx.fill();ctx.restore()
 }
 const map=new T.CanvasTexture(canvas);map.colorSpace=T.SRGBColorSpace
 const mural=new T.Mesh(new T.PlaneGeometry(8.42,h-.91),new T.MeshStandardMaterial({map,roughness:.93}))
 const [x,z]=e.at(4.21,.25)
 mural.position.set(x,pad+h/2+.46,z);mural.rotation.y=e.A+Math.PI;mural.receiveShadow=true;world.add(mural)

}
function lepsza(id,points){
 const hotel=id===98662989,kit=hotel?lepszaKit:serviceYardKit
 const [x,z]=points[hotel?3:1],[u,v]=points[2]
 const l=Math.hypot(u-x,v-z),dx=(u-x)/l,dz=(v-z)/l,A=-Math.atan2(dz,dx)
 const f=parkFrame(x,z,A)
 Object.assign(cityKit,kit)
 for(const name of Object.keys(kit)){
  if(!hotel&&name!=='serviceYardHouse')cityAdditions.push([name,x,0,z,A,1,1,true])
  else facadePart(name,x,0,z,A)
 }
 if(!hotel){
  f.solid(17.99,-3.55,4.72,.19)
  f.solid(20.25,-11.55,.35,16)
  f.solid(7.815,-4.2,15.63,.19)
  for(const t of [0,15.63])f.solid(t,-2.1,.19,4.2)
  return
 }
 const e={x,z,dx,dz,at:(t,b)=>f.at(t,-b)},centre=l/2
 for(const s of [-1,1])f.solid(centre+s*2.35,-2.37,.11,2.77)
 const [X,Z]=e.at(centre,2.12)
 letters('Lepsza Садиба',4.04,.74,'#633d29',X,4.52,Z,A+Math.PI)
 displayedBusinesses.push(['Lepsza Садиба',X,Z])
 squareStairs.push({e,centre,width:5.14,d:3.75,n:6,rise:.16,base:pad})
}

// Dynastia BC, Sholom-Aleikhema 1. Street and courtyard photographs from
// the DIM.RIA construction log. Heights are estimates, not survey elevations.
function dynastia(points){
 dynastiaCourt()
 const [x,z]=points[5],[u,v]=points[6],a=Math.atan2(z-v,u-x),q=Math.hypot(u-x,v-z)*10/16
 letters('DYNASTIA',6.43,.97,'#403937',x+Math.cos(a)*q+Math.sin(a),4.21,z-Math.sin(a)*q+Math.cos(a),a)
}

// Street-facing bays reconstructed from the plan. The entrance axes are estimates.
function squareShops(id,edges,h){
 const dining=id===96712879,low=id===96712878
 for(const {boxAt:b,l,dx,dz} of edges){
  if(l<4)continue
  b(l/2,.11,.21,l,.42,.25,'#635951')
  b(l/2,.18,h-.15,l+.14,.29,.46,low?'#49494b':'#e6dac4')
  if(dining?dz>0:low?dz>0||dx>0:dz<0)continue
  const n=Math.max(1,Math.round(l/(dining?4.4:3.6))),w=l/n
  const trim=dining?'#f2e8d1':low?'#544940':'#443e3d'
  for(let i=0;i<n;i++){
   const t=w*(i+.5),door=i===Math.floor(n/2)
   b(t,.18,door?1.32:1.55,w-.48,door?2.64:2.18,.25,low?'#364957':'#35464e')
   for(const s of [-1,1]){
    b(t+s*(w/2-.2),.23,1.56,.32,3.12,.47,trim)
    b(t+s*(w-.48)/6,.33,1.55,.066,2.2,.09,trim)
   }
   b(t,.32,2.2,w-.42,.08,.12,trim)
   if(door){
    b(t,.35,1.12,.084,2.24,.09,trim)
    b(t,.35,.095,w-.44,.19,.12,trim)
    for(const s of [-1,1])b(t+.13*s,.433,1.08,.04,.55,.06,'#bdb8ae')
   }
   if(!door)b(t,.28,.43,w-.31,.13,.48,'#938879')
   if(dining){
    b(t,.41,3.25,w,.21,.94,trim)
    b(t,.86,3.11,w,.2,.08,'#78674c')
   }else if(door)b(t,.58,2.91,w,.16,1.32,trim)
  }
 }
}

// Four planting beds along the paved frontage. Plan from aerial imagery,
// kerb height, bushes and species estimated.
function squarePlanters(){
 const a=-Math.atan2(.74,.67),saved=pad
 for(const [x,z,h] of [[835,267,3.8],[841.4,275,4.2],[849.1,284,4.7],[856,291.5,6.6]]){
  const f=parkFrame(x,z,a)
  pad=elevation(x,z)
  const corners=[[-3,-2.5],[3,-2.5],[3,2.5],[-3,2.5]].map(([u,v])=>f.at(u,v))
  const path=new Path2D()
  corners.forEach(([u,v],i)=>i?path.lineTo(u,v):path.moveTo(u,v))
  path.closePath();indexWall(path,corners)
  batch(new T.BoxGeometry(6,.94,5),'#aea99c',x,-.18,z,a)
  batch(new T.BoxGeometry(6.08,.095,5.08),'#d0c8b7',x,.305,z,a)
  batch(new T.BoxGeometry(5.58,.08,4.58),'#5a5340',x,.345,z,a)
  for(const s of [-1,1])for(const t of [-1,0,1]){
   const [u,v]=f.at(1.76*t,s*1.21)
   bush(u,v,1.18+.16*Math.cos(z+t))
  }
  plantTree(x,z,0,h,x*.23)
 }
 pad=saved
}

// OSM node 4941602823. Static memorial on the south edge of the square.
// Estimated dimensions. Local +Z points into the square.
const poetAngle=Math.PI-.21
let poetBase
function memorialFloor(x,z){
 const dx=x-858.98,dz=z-351.84,c=Math.cos(poetAngle),s=Math.sin(poetAngle)
 const r=Math.max(Math.abs(dx*c-dz*s),Math.abs(dx*s+dz*c))
 if(r<=3.52)return poetBase+(r<=1.66?.44:r<=1.92?.31:.18)
 return null
}
function squareMemorial(){
 const saved=pad,f=parkFrame(858.98,351.84,poetAngle)
 const {box,put,solid,at}=f
 poetBase=pad=elevation(858.98,351.84)
 const granite='#734c43',edge='#533936',metal='#57554a',dark='#33342d',rim='#70674f'
 box(0,-.17,0,7.04,.66,7.04,'#89736a')
 for(let i=0;i<8;i++)for(let j=0;j<8;j++)
  box((i-3.5)*.88,.153,(j-3.5)*.88,.866,.054,.866,['#c0a497','#b79a8f','#c6ab9d'][(i*3+j*j+i*j)%3])
 box(0,.24,0,3.84,.14,3.84,edge)
 box(0,.375,0,3.32,.13,3.32,granite)
 box(0,.56,0,1.74,.24,1.64,edge)
 box(0,1.81,0,1.56,2.26,1.29,granite)
 box(0,2.98,0,1.67,.1,1.39,edge)
 solid(0,0,1.74,1.64)
 const [x,z]=at(0,.66)
 letters('ТАРАС ШЕВЧЕНКО',1.31,.24,granite,x,1.98,z,poetAngle)
 // Loft horizontal sections for the cut coat, shoulders, neck and head.
 function cast(rows,col){
  const vertices=[],n=24
  function point([y,w,d,b],i){
   const t=i*Math.PI*2/n
   return [w*Math.sin(t),y,b+d*Math.cos(t)]
  }
  for(let k=1;k<rows.length;k++)for(let i=0;i<n;i++){
   const a=point(rows[k-1],i),b=point(rows[k-1],i+1),c=point(rows[k],i),d=point(rows[k],i+1)
   vertices.push(...a,...b,...c,...c,...b,...d)
  }
  put(new T.BufferGeometry().setAttribute('position',new T.Float32BufferAttribute(vertices,3)),0,0,0,col)
 }
 cast([[3,.52,.33,0],[3.16,.65,.41,0],[3.42,1.01,.46,-.02],[3.68,.94,.46,-.03],[3.84,.73,.4,-.01],[3.99,.39,.31,0],[4.19,.25,.23,0],[4.2,0,0,0]],metal)
 cast([[3.98,.12,.17,.24],[4.04,.25,.29,.17],[4.22,.33,.36,.12],[4.43,.375,.385,.095],[4.68,.37,.38,.07],[4.84,.32,.32,.04],[4.94,.21,.23,.04],[4.99,0,0,.03]],metal)
 function relief(x,y,z,w,h,d,angle,col){
  put(new T.SphereGeometry(1,14,9).scale(w,h,d).rotateZ(angle),x,y,z,col)
 }
 for(const s of [-1,1]){
  relief(.34*s,4.42,.09,.079,.153,.102,0,metal)
  relief(.32*s,4.63,.02,.081,.21,.25,0,dark)
  relief(.158*s,4.5,.457,.148,.049,.043,.15*s,rim)
  relief(.155*s,4.435,.455,.093,.027,.02,.08*s,dark)
  relief(.14*s,4.22,.481,.174,.074,.083,-.39*s,dark)
  relief(.29*s,3.64,.346,.111,.41,.084,.56*s,dark)
  relief(.39*s,3.69,.323,.096,.233,.075,.68*s,rim)
  relief(.115*s,3.84,.39,.147,.08,.066,.26*s,dark)
 }
 relief(0,4.38,.483,.072,.162,.09,0,metal)
 relief(0,4.3,.52,.091,.068,.091,0,rim)
 relief(0,4.09,.427,.13,.068,.045,0,metal)
 pad=saved
 for(const s of [-1,1])for(let i=0;i<5;i++){
  const [u,v]=at(s*(4.28+i*.54),-2.7+.13*i)
  bush(u,v,.83+.14*Math.sin(i))
 }
}

// OSM 132562462. The aerial shows an open cross between six planting strips.
// Curb sections are level individually so their joints follow the slope.
function squareGarden(){
 const a=Math.atan2(10.4,11.6),f=parkFrame(866.17,318.51,a),saved=pad
 for(const sign of [-1,1]){
  for(const [x,z,len] of [[0,sign*5.68,5.25],[-4.88,sign*2.65,5],[4.88,sign*2.65,5]]){
   const [u,v]=f.at(x,z),p=parkFrame(u,v,a)
   p.solid(0,0,len,1.15)
   for(let j=0;j<5;j++){
    const t=(j-2)*len/5,[X,Z]=p.at(t,0)
    pad=elevation(X,Z)
    p.box(t,-.024,0,len/5,.34,1.12,'#66513b')
    for(const side of [-1,1]){
     p.box(t,.01,.55*side,len/5-.008,.41,.13,'#c4b8a7')
     const [bx,bz]=p.at(t+side*.12,side*.23)
     const height=.59+.14*Math.sin(bz*12)
     bush(bx,bz,height,1.08)
     // Clusters in the planting strips, with irregular stem heights.
     for(let k=0;k<6;k++){
      const phase=bx+2.4*k,r=.08+.039*k
      const u=t+side*.12+r*Math.cos(phase),v=side*.23+r*Math.sin(phase)
      const y=height*.87+.083*Math.cos(phase*3)
      p.put(new T.CylinderGeometry(.006,.009,.29,4),u,y-.145,v,'#526234')
      const flower=new T.IcosahedronGeometry(.048+.011*Math.sin(phase),0)
      flower.scale(1,.74,1).rotateY(phase)
      p.put(flower,u,y,v,k===2?'#ebe0be':x?'#b25260':'#92649a')
     }
    }
    if(!j||j===4)p.box(t+Math.sign(t)*(len/10-.06),.01,0,.12,.41,1.08,'#c4b8a7')
   }
  }
 }
 pad=saved
}

// 16/2. Frontage axis starts at the north corner and runs towards no. 4.
// The two rows of beds either side of the square have separate alignments.
function bankFrame(){
 return parkFrame(799.31,282.65,-Math.atan2(46.01,43.10))
}
function bankPromenade(){
 const saved=pad,f=bankFrame()
 for(const [t,length,height] of [[12.4,7.3,4.7],[22.8,7.5,7.6],[32.5,7.4,8.8],[42.6,8.4,9.1]]){
  const [x,z]=f.at(t,-5.95)
  f.solid(t,-5.95,length,5.6)
  plantTree(x,z,0,height,t*.59)
  const n=Math.ceil(length)
  for(let i=0;i<n;i++){
   const u=t+length*((i+.5)/n-.5)
   for(let j=0;j<5;j++){
    const d=-5.95+1.12*(j-2),[X,Z]=f.at(u,d)
    pad=elevation(X,Z)
    f.box(u,-.108,d,length/n+.008,.36,1.135,'#707547')
    if(!j||j===4){
     f.box(u,-.034,d+(j?1:-1)*.49,length/n-.008,.41,.15,'#bbb3a6')
     if(i%2===0)bush(X,Z,.61+.12*Math.sin(X),1.38)
    }
    if(!i||i===n-1)f.box(u+(i?1:-1)*(length/n-.15)/2,-.034,d,.15,.41,1.12,'#bbb3a6')
   }
  }
 }
 pad=saved
}

// No. 4. Two separate premises facing the square, salon on the north return.
// Shop widths, trim, steps and the unbranded grocery entrance are estimates.
function squareFour(e,h){
 const b=e.boxAt,stone='#cdbda7',black='#343637'
 b(e.l/2,.095,3.37,e.l,.19,.42,stone)
 for(const [t,w,cafe] of [[6.92,9.98,false],[15.95,8.07,true]]){
  const frame=cafe?'#504239':'#365650',accent=cafe?'#b47749':'#889e81'
  b(t,.089,1.63,w,3.23,.18,frame)
  b(t,.21,.34,w,.68,.32,'#7d756b')
  const pane=(w-2.28)/2
  for(const s of [-1,1]){
   const u=t+s*(1.02+pane/2)
   b(u,.22,1.65,pane,1.97,.16,cafe?'#364957':'#35464e')
   for(let j=0;j<=3;j++)b(u+pane*(j/3-.5),.33,1.65,.071,2.01,.095,frame)
   b(u,.33,2.23,pane,.073,.105,frame)
   b(u,.33,.62,pane+.12,.105,.36,stone)
   b(t+s*.46,.26,1.45,.84,2.28,.19,cafe?'#364957':'#35464e')
   for(const p of [.04,.92])b(t+s*p,.394,1.44,.083,2.31,.093,frame)
   b(t+s*.153,.494,1.38,.043,.48,.055,'#c7af82')
  }
  b(t,.23,2.96,w,.58,.35,frame)
  b(t,.46,3.26,w+.12,.082,.78,accent)
  b(t,.42,2.66,w,.057,.12,accent)
  squareSteps(e,t,2.68,1.66,2,.146)
  if(cafe){
   const [x,z]=e.at(t,.437)
   letters('FLAO café',3.3,.51,frame,x,2.96,z,e.A+Math.PI)
   displayedBusinesses.push(['FLAO café',x,z])
   for(const side of [-1,1]){
    const [u,v]=e.at(t+side*2.9,.55)
    batch(new T.CylinderGeometry(.13,.21,.22,12),'#433c33',u,2.52,v)
    batch(new T.SphereGeometry(.11,10,6),'#ffdf97',u,2.41,v)
   }
  }
 }
 for(const t of [5.1,14.4,28.6]){
  b(t,-2.16,h+1.18,1.08,2.21,.93,'#988478')
  b(t,-2.16,h+2.32,1.29,.13,1.13,'#635d59')
 }
}

// 18/1, north-east wing. The shop is mapped inside the block.
// Project the entrance onto the public frontage. Dimensions are estimates.
function squareBakery(e,h){
 const b=e.boxAt,mid=26.2,frame='#403733',brass='#a67b45'
 b(mid,.08,1.66,17.1,3.32,.19,frame)
 b(mid,.21,.34,17.1,.68,.39,'#65544b')
 for(const sign of [-1,1]){
  for(let i=0;i<3;i++){
   const t=mid+sign*(2.27+i*2.47)
   b(t,.24,1.62,2.38,1.94,.18,'#364957')
   b(t,.36,2.25,2.43,.067,.095,frame)
   b(t,.32,.61,2.47,.11,.44,'#c4b8a6')
   for(const side of [-1,1])b(t+side*1.19,.33,1.62,.085,2,.14,frame)
   // Shallow folded canvas shades sit below the balcony slabs.
   const [x,z]=e.at(t,.78)
   batch(new T.BoxGeometry(2.46,.065,1.1).rotateX(-.23),'#584f43',x,2.69,z,e.A)
   b(t,1.3,2.49,2.46,.16,.063,frame)
   b(t,1.34,2.44,2.44,.022,.03,brass)
  }
  b(mid+sign*.46,.25,1.46,.85,2.23,.19,'#364957')
  for(const d of [.04,.92])b(mid+sign*d,.39,1.46,.082,2.3,.1,frame)
  b(mid+sign*.14,.48,1.35,.04,.68,.066,brass)
  for(const d of [1.01,8.48])b(mid+sign*d,.28,1.66,.19,3.32,.37,frame)
 }
 squareSteps(e,mid,2.89,1.71,2,.15)
 b(mid,.24,3.02,17.09,.65,.36,frame)
 b(mid,.39,3.34,17.12,.064,.31,brass)
 const [x,z]=e.at(mid,.45)
 letters('Lviv Croissants',5.38,.565,frame,x,3.02,z,e.A+Math.PI)
 displayedBusinesses.push(['Lviv Croissants',x,z])
 for(const t of [7.6,26.8]){
  b(t,-2.36,h+1.24,1.27,2.41,.84,'#88796c')
  b(t,-2.36,h+2.49,1.46,.12,1.02,'#5d5753')
 }
}

// Rear photograph, March 2026. Coordinate origin at the re-entrant corner.
// The east extension makes the entire raised court accessible.
const dynAxis=Math.atan2(27.31,30.2)
const dynCourt=parkFrame(983.12,232.14,dynAxis)
function dynCourtHeight(x,z){
 const dx=x-983.12,dz=z-232.14,c=Math.cos(dynAxis),s=Math.sin(dynAxis)
 const t=dx*c-dz*s,d=dx*s+dz*c
 if(t<0&&t>=-1.85&&d>=10.87&&d<=14.11){
  const u=(d-10.87)/3.24,v=-t/1.85
  const [a,b]=dynRampEnds
  // Match the diagonal shared by the ramp's two top triangles.
  return dynDeck+v*(a-dynDeck)+Math.max(0,u+v-1)*(b-a)
 }
 if(t>=9.5&&t<=38.5&&d>=11.41&&d<=20.15)return dynDeck+.048
 return t>=0&&t<=40.6&&d>=0&&d<=20.7?dynDeck:null
}
let dynDeck,dynRampEnds
function dynastiaCourt(){
 const {solid}=dynCourt
 dynDeck=pad+.08
 dynRampEnds=[10.87,14.11].map(d=>elevation(...dynCourt.at(-1.85,d))+.014)
 for(const [t,d,w,l] of [[40.54,10.34,.13,20.68],[20.3,20.68,40.6,.13],[0,17.4,.13,6.56],[0,9.94,.13,1.86]])solid(t,d,w,l)
 for(const [t,d,h] of [[15,14.4,2.9],[20,15,1.5],[26,15,2.48],[30,15.3,1.17]]){
  solid(t,d,1.76,1.7)
  if(h>2){
   solid(t-1.11,d+1.01,2.4,2.58)
   solid(t-2.47,d,.99,.81)
  }else solid(t,d+1.98,.97,2.46)
 }
 for(const [a,b,z,r] of [[15,20,14.4,15],[26,30,15,15.3]])
  solid((a+b)/2,(z+r)/2,b-a-1.74,1.14+Math.abs(r-z))
}

// Crosswalks share a frame with the ground paint and frontage guards.
const dynWalks=[[12.7,8.65,false],[30.4,8.65,false],[-8.5,-7,true]]
function dynStreetDetail(signFace){
 const roads=[]
 for(const link of dynLinks)for(let i=1;i<link.length;i++){
  const [x,z]=link[i-1],[u,v]=link[i],l=Math.hypot(u-x,v-z)
  roads.push({x,z,dx:(u-x)/l,dz:(v-z)/l,l,travel:0})
 }
 const crossings=dynWalks.map(([t,d])=>dynStreet(t,d))
 roadside(roads,[...crossings,dynJunction,[942.52,236.94],[976.85,260.3]])
 const old=pad
 pad=null
 for(const [t,d,side] of dynWalks){
  const [x,z]=dynStreet(t,d)
  const a=Math.atan2(37.51,41.5)+(side?Math.PI/2:0)
  const f=parkFrame(x,z,a)
  const base=new T.PlaneGeometry(3.62,6.9,12,24).rotateX(-Math.PI/2).rotateY(a)
  const pos=base.attributes.position
  for(let i=0;i<pos.count;i++)pos.setY(i,elevation(x+pos.getX(i),z+pos.getZ(i))+.014)
  pad=0
  batch(base,'#a45249',x,0,z)
  pad=null
  for(let i=-4;i<=4;i++){
   const [u,v]=f.at(0,i*.76)
   batch(new T.PlaneGeometry(3.55,.406,12,2).rotateX(-Math.PI/2),'#f4f2dc',u,.023,v,a)
  }
  for(const s of [-1,1]){
   const [u,v]=f.at(s*2.15,s*4.05)
   batch(new T.CylinderGeometry(.038,.049,2.88,10),'#51545a',u,1.44,v)
   batch(new T.BoxGeometry(.085,.72,.72),'#164c95',u,2.57,v,a)
   signFace(u,v,a)
  }
 }
 for(const t of [2.4,4.35,6.3,8.25,10,15.4,17.4,25.4,27.4,33,35,37,39,41,43,45,47,49,51,53]){
  const [x,z]=dynStreet(t,4.65)
  const planter=[17.4,25.4,33,35,39].includes(t)
  const frame=parkFrame(x,z,Math.atan2(37.51,41.5))
  if(planter){
   frame.box(0,.29,0,.72,.58,.72,'#896349')
   frame.box(0,.585,0,.77,.07,.77,'#654738')
   frame.box(0,.63,0,.69,.038,.69,'#514439')
   for(const s of [-1,1])frame.box(0,.29,s*.37,.74,.046,.026,'#4e4540')
   bush(x,z,1.26,.91)
   frame.solid(0,0,.72,.72)
  }else{
   batch(new T.CylinderGeometry(.059,.069,.83,12),'#3c3b39',x,.414,z)
   batch(new T.CylinderGeometry(.064,.064,.057,12),'#b6aea2',x,.716,z)
   batch(new T.CylinderGeometry(.116,.127,.072,12),'#524f4a',x,.034,z)
   frame.solid(0,0,.13,.13)
  }
 }
 pad=old
}

// Shopfront axis follows the full edge across intermediate OSM points.
function squarePair(id,points){
 const big=id===96712879,kit=big?radonKit:krylaKit
 const [x,z]=points[3],[u,v]=points[big?1:2],l=Math.hypot(u-x,v-z)
 const dx=(u-x)/l,dz=(v-z)/l,A=-Math.atan2(dz,dx)
 const e={x,z,dx,dz,at:(t,b)=>[x+t*dx+b*dz,z+t*dz-b*dx]}
 Object.assign(cityKit,kit)
 for(const name of Object.keys(kit))facadePart(name,x,0,z,A)
 const f=parkFrame(x,z,A)
 for(const [centre,width,n,grade,rise] of big?[[13,4.34,3,-.17,.145],[8.61,3.32,8,-.735,.164]]:[[l/2,3.92,4,-.02,.132]]){
  squareStairs.push({e,centre,width,d:.91+n*.32,n,rise,base:pad+grade})
 }
 if(big){
  for(const t of [7.03,10.19])f.solid(t,-2.19,.1,2.32)
  f.solid(18.035,-.85,4.95,1.73)
  for(const t of [6.82,10.38])f.solid(t,-2.16,.21,.23)
  f.solid(l+3.47,1.7,6.95,.19)
 }else for(const t of [l/2-2,l/2+2])f.solid(t,-.88,.069,1.71)
 const [,name,,,color]=businesses.find(r=>r[0]===id)
 const [X,Z]=e.at(big?13:l/2,big?1.88:.26)
 displayedBusinesses.push([name,X,Z])
 letters(name,4.1,.94,color,X,3.97,Z,A+Math.PI)
 if(big){
  const [a,b]=e.at(8.61,2.38)
  letters('КАФЕ',2.92,.74,'#76654e',a,3.74,b,A+Math.PI)
 }
}
