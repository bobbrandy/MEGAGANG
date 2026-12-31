// Confirmed footprints, POI uses and floor counts are tracked separately in review/buildings.csv.
// Colours, joinery and roof pitches here are visual estimates.
function squareWest(id,main,h){
 const {l,boxAt:box,at,A}=main
 const ivory='#f3ead4',graphite='#3c464a',metal='#5a615b'
 if(id===107843310){
  const center=l/2
  for(const s of [-1,1]){
   const t=center+s*4.05
   box(t,.25,h/2,.67,h,.47,ivory)
   box(t,.32,h-.5,.9,.42,.59,ivory)
   box(t,.33,.51,.95,1.02,.64,'#98897c')
   box(center+s*2.7,.6,1.48,.37,2.96,1.22,ivory)
   const [X,Z]=at(center+s*2.65,2.37)
   batch(new T.CylinderGeometry(.115,.145,3.05,12),graphite,X,1.55,Z)
  }
  for(const y of [3.16,9,9.34])box(center,.24,y,l,.19,.56,ivory)
  box(center,1.35,3.12,6.34,.24,2.99,graphite)
  box(center,.27,1.55,5.2,3.1,.42,'#26313a')
  for(let i=-2;i<=2;i++){
   box(center+i,.51,1.71,.935,2.52,.08,'#506676')
   box(center+i,.57,2.47,.96,.055,.06,'#cbbc94')
  }
  for(let i=0;i<3;i++)box(center,1.4-i*.22,.07+i*.13,6.4-i*.2,.14,3.6-i*.5,'#ada699')
  const [X,Z]=at(center,.68)
  letters('ГОТЕЛЬ   КИЇВ',7.4,.91,'#694033',X,8.94,Z,A+Math.PI)
  displayedBusinesses.push(['Київ',X,Z])
  for(let i=0;i<2;i++){
   const j=i?l-5:5
   box(j,.78,6.35,4.35,.17,1.5,ivory)
   box(j,1.5,7.23,4.35,.078,.073,graphite)
   for(let b=-2;b<=2;b+=.23)box(j+b,1.5,6.79,.035,.87,.035,graphite)
  }
 }

}

// Kurbasa 4. Roof silhouette follows the long street wing. Window and
// entrance spacing are reconstructed independently of the courtyard block.
function printFront(edges,levels,roof){
 const h=levels.at(-1),trim='#e7dcc2',iron='#3e514d',stone='#776f63'
 pitchedRoof(108639477,h,roof,edges)
 const street=edges[0]
 for(const t of [9,30,42,49,66]){
  const [x,z]=street.at(t,3.8)
  if(free(x,z))plantTree(x,z,1,5.1+.7*Math.cos(t),t)
 }
 for(const [i,e] of edges.entries()){
  const {l,boxAt:b}=e,n=i%2?4:19,w=l/n
  b(l/2,.095,.35,l,.7,.21,stone)
  b(l/2,.12,levels[1],l,.16,.31,trim)
  b(l/2,.2,h-.07,l+.24,.28,.48,trim)
  for(let j=0;j<n;j++){
   const t=(j+.5)*w,entry=i===0&&(j===4||j===14)
   if(i===2&&j>=8)continue
   if(entry){
    b(t,.13,1.42,2.52,2.84,.29,iron)
    for(const s of [-1,1]){
     b(t+s*1.41,.2,1.5,.32,3,.46,trim)
     b(t+s*.588,.31,1.34,1.12,2.52,.13,'#5d7168')
     boulevardPane(b,t+s*.588,.34,1.69,.86,1.41,iron,1)
     b(t+s*.126,.55,1.13,.052,.44,.08,trim)
    }
    b(t,.8,2.92,3.54,.14,1.75,iron)
    b(t,.77,.053,3.27,.13,1.66,stone)
    if(j===4){
     const [x,z]=e.at(t+1.68,.37)
     letters('4',.36,.32,'#264860',x,2.23,z,e.A+Math.PI)
    }
   }else boulevardPane(b,t,.035,1.79,w*.57,1.78,trim,3)
   boulevardPane(b,t,.035,levels[1]+1.54,w*.55,1.69,trim,3)
   if(j%5===0||entry){
    b(j*w+.15,.135,h/2,.3,h,.3,trim)
    const [x,z]=e.at(j*w+.21,.38)
    batch(new T.CylinderGeometry(.062,.075,h,8),iron,x,h/2,z)
   }
  }
 }
}

// Commercial building on Kurbasa. The flat roof and forecourt follow
// aerial imagery. Floor count and fenestration remain estimates.
function kurbasaThree(edges,levels){
 const h=levels.at(-1),stone='#7c766c',cap='#565854',frame='#e3ded0',metal='#435357'
 for(const [index,e] of edges.entries()){
  const {boxAt:b,l}=e,street=index===3,side=index===2
  const n=street?7:side?6:5,w=l/n
  b(l/2,.095,.35,l,.7,.21,stone)
  b(l/2,.14,levels[1]-.14,l,.29,.39,stone)
  b(l/2,-.08,h+.36,l+.07,.75,.32,'#a19484')
  b(l/2,-.08,h+.78,l+.18,.12,.43,cap)
  for(const t of [.29,l-.29]){
   b(t,.105,h/2,.58,h,.24,frame)
   const [x,z]=e.at(t,.3)
   batch(new T.CylinderGeometry(.065,.085,h,8),cap,x,h/2,z)
  }
  for(let i=0;i<n;i++){
   const t=(i+.5)*w
   if((street&&i===3)||(side&&i===2)){
    b(t,.11,1.52,2.77,3.04,.26,metal)
    for(const s of [-1,1]){
     b(t+s*.61,.26,1.48,1.18,2.8,.12,metal)
     boulevardPane(b,t+s*.61,.28,1.74,.94,1.81,metal,1)
     b(t+s*.61,.35,.48,.94,.46,.085,stone)
     b(t+s*.137,.56,1.19,.058,.64,.097,frame)
    }
    b(t,.88,3.11,street?6.6:3.55,.18,1.93,metal)
    b(t,.71,.055,w,.15,1.55,stone)
    if(street){
     const [x,z]=e.at(t+1.62,.39)
     letters('3',.42,.39,'#244761',x,2.34,z,e.A+Math.PI)
    }
   }else if(street){
    b(t,.06,1.84,w*.86,2.52,.14,metal)
    boulevardPane(b,t,.13,1.59,w*.69,1.77,metal,3)
    b(t,.18,2.74,w*.79,.35,.13,'#536562')
   }else boulevardPane(b,t,.05,2,w*.61,1.75,metal,3)
   for(let j=1;j<levels.length-1;j++){
    const y=levels[j]+1.56
    boulevardPane(b,t,.06,y,w*(street?.73:.58),1.74,frame,3)
    b(t,.22,y-.98,w*.8,.103,.38,stone)
   }
  }
  if(street||side)for(let i=1;i<n;i++)b(i*w,.14,h/2,.24,h,.31,frame)
 }
 const {boxAt:b}=edges[3]
 for(const [t,d,w,l] of [[5,5,1.1,2.7],[18,8,1.6,2.3],[13,16,3.2,3.8],[7,19,1.3,2.2]]){
  b(t,-d,h+.78,w,.9,l,stone)
  b(t,-d,h+1.26,w+.21,.13,l+.21,cap)
 }
 for(const [x,z] of [[679,174],[685,178],[694,189],[691,203],[697,197],[702,186]]){
  if(free(x,z))plantTree(x,z,1,6.6+1.7*Math.sin(x),z)
 }
}

// OSM node 4235209159 projected onto the square-facing wall.
// Joinery and lettering are a reconstruction, not a current tenant survey.
function tradeCafe(e){
 const {boxAt:b,l,A}=e,w=l/15,m=w*12.5
 const enamel='#344341',brass='#ba945e',stone='#897f72',glass='#364957'
 b(m,.13,1.52,3*w,3.04,.28,enamel)
 for(const side of [-1,1]){
  const t=m+w*side
  b(t,.27,1.43,w-.36,1.89,.16,glass)
  for(const d of [-1,1])b(t+d*.57,.39,1.43,.052,1.96,.082,enamel)
  b(t,.4,2.01,w-.31,.05,.11,enamel)
  b(t,.41,.42,w-.19,.105,.36,brass)
  b(m+side*.51,.32,1.34,.92,2.19,.15,glass)
  b(m+side*.13,.5,1.16,.048,.61,.09,brass)
  for(const u of [1.08,w*1.5-.12])b(m+u*side,.36,1.39,.16,2.73,.27,'#605043')
  b(m+side*1.35,.49,2.01,.13,.43,.15,'#f3d9a1')
 }
 b(m,.72,.034,3.2,.19,1.56,stone)
 b(m,.39,2.8,w*3+.07,.66,.45,enamel)
 b(m,.52,3.14,w*3+.21,.09,.79,brass)
 const [x,z]=e.at(m,.64)
 letters('КВАРТИРА 36',4.38,.49,'#354440',x,2.8,z,A+Math.PI)
 displayedBusinesses.push(['Квартира 36',x,z])
 g.save();g.scale(3,3)
 for(const [t,span,length] of [[m,w*3+1,7.1],[l/2,2.85,7.1]]){
  g.beginPath()
  for(const [u,d] of [[-1,0],[1,0],[1,length],[-1,length]])g.lineTo(...e.at(t+u*span/2,d))
  g.closePath();g.fillStyle='#b9b1a3';g.fill()
 }
 g.restore()
}

// Courtyard island and paths behind 2/1. Edging and planting are estimated.
function tradeCourt(){
 const x=708.6,z=181.5,r=2.58,saved=pad
 const ring=new Path2D()
 ring.arc(x,z,r,0,Math.PI*2)
 indexWall(ring,[[x,z]],r)
 pad=elevation(x,z)
 batch(new T.CylinderGeometry(r,r+.08,.62,32),'#afa48e',x,-.15,z)
 batch(new T.CylinderGeometry(r-.19,r-.19,.06,32),'#594e41',x,.16,z)
 for(let i=0;i<10;i++){
  const a=i*Math.PI/5
  bush(x+1.6*Math.cos(a),z+1.6*Math.sin(a),.62+.23*Math.cos(3*a),1.46)
 }
 plantTree(x,z,0,6.8,.72)
 pad=saved
}

// Dacha, OSM 1058002879. Light sheet roof and a recessed centre aisle
// between two short seating areas. Furniture dimensions are estimates.
function dachaTerrace(e,h){
 const {boxAt:b,l,A}=e,m=l/2,wood='#654937',green='#364f45',cream='#e1d9bf'
 const f=parkFrame(...e.at(m,0),A)
 b(m,.08,1.66,l,3.32,.19,green)
 for(let i=0;i<15;i++)b((i+.5)*l/15,-10.65,h+.395,.046,.09,21.43,'#969b99')
 b(m,1.35,3.36,l+.18,.18,2.88,cream)
 b(m,2.76,3.27,l+.23,.32,.15,green)
 b(m,.25,.034,l,.16,.63,wood)
 for(const s of [-1,1]){
  b(m+s*.54,.24,1.45,.97,2.56,.14,'#364957')
  b(m+s*.14,.38,1.25,.04,.6,.072,'#c7a263')
  for(let j=0;j<4;j++){
   const t=m+s*(1.9+j*1.57)
   b(t,.21,1.61,1.47,2.32,.13,'#364957')
   b(t,.31,2.3,1.5,.056,.075,wood)
   b(t,.3,.43,1.53,.1,.23,cream)
  }
  b(m+s*4.43,1.53,-.075,5.97,.29,2.43,wood)
  f.solid(s*4.43,-1.53,5.97,2.43)
  for(const u of [1.53,4.43,7.33]){
   b(m+s*u,2.61,1.66,.135,3.31,.135,wood)
   b(m+s*u,1.7,3.01,.22,.29,.22,'#f8deb4')
  }
  for(const u of [2.98,5.88]){
   const t=m+s*u
   b(t,1.44,.85,1.02,.087,.83,'#b5865c')
   b(t,1.44,.46,.115,.76,.12,green)
   for(const a of [-1,1]){
    b(t+a*.79,1.44,.49,.5,.083,.56,wood)
    b(t+a*1.03,1.44,.76,.061,.55,.56,wood)
    for(const k of [-1,1])b(t+a*.79,1.44+k*.21,.26,.38,.42,.048,green)
   }
   b(t,2.52,.38,2.51,.59,.36,wood)
   for(let j=-2;j<=2;j++)bush(...e.at(t+j*.45,2.52),.92+.08*Math.sin(j),.61)
  }
 }
 const [x,z]=e.at(m,2.88)
 letters('Дача',3.08,.64,green,x,3.27,z,A+Math.PI)
 displayedBusinesses.push(['Дача',x,z])
 g.save();g.scale(3,3)
 g.beginPath();g.moveTo(...e.at(m,0));g.lineTo(...e.at(m,5))
 g.strokeStyle='#b9b1a3';g.lineWidth=2.7;g.stroke();g.restore()
}

const hotelYardDoors=[]
function hotelOutbuilding(id,edges,h){
 const [face,roof,door,width]=hotelSheds[id-1058005747]
 for(const e of edges){
  const b=e.boxAt,m=e.l/2
  b(m,.08,.23,e.l,.46,.17,'#787269')
  b(m,.12,h+.18,e.l+.22,.36,.33,roof)
  b(m,.14,h+.39,e.l+.32,.1,.38,'#52595b')
  if(e!==edges[face])continue
  hotelYardDoors.push({id,e})
  const height=width>2?2.45:2.17
  b(m,.1,height/2,width+.22,height+.17,.24,'#46423c')
  b(m,.26,height/2,width,height,.12,door)
  const n=Math.ceil(width/.31)
  for(let j=1;j<n;j++)b(m+width*(j/n-.5),.33,height/2,.031,height,.043,'#434746')
  b(m+width*.29,.39,1.1,.063,.24,.14,'#b3afa5')
  b(m,.41,height+.17,width+.52,.115,.89,roof)
  const [x,z]=e.at(e.l-.28,.26)
  batch(new T.CylinderGeometry(.054,.066,h+.15,7),'#747674',x,h*.5+.12,z)
 }
}

// Street elevations from Commons photographs of Torhova 5 and 6.
// t increases towards the viewer's left. Rear elevations are inferred.
function northSquarePair(id,edges,levels,roof){
 const five=id===146485666,front=edges[five?1:6],h=levels.at(-1)
 const white='#f3eee1',dark='#343334',blue='#3679ac',iron='#414347'
 pitchedRoof(id,h,roof,edges)
 for(const e of edges){
  const {boxAt:b,l}=e
  b(l/2,.095,.35,l,.71,.24,five?'#494850':'#908778')
  b(l/2,.17,h-.13,l+.15,.23,.39,white)
  if(e===front||l<4)continue
  const n=Math.floor(l/3.5)
  for(let j=0;j<n;j++){
   const t=l*(j+.5)/n
   boulevardPane(b,t,.035,five?2.1:2.79,1.52,1.92,five?white:dark,2)
   if(five)boulevardPane(b,t,.035,6.37,1.5,2.1,white,2)
  }
 }
 const {l,boxAt:b,at,A}=front,m=l/2
 function disc(t,y,r,d,color){
  const [x,z]=at(t,d)
  batch(new T.CylinderGeometry(r,r,.12,16).rotateX(Math.PI/2),color,x,y,z,A)
 }
 function paving(t,w,depth){
  g.save();g.scale(3,3);g.beginPath()
  for(const [s,d] of [[-1,0],[1,0],[1,depth],[-1,depth]])g.lineTo(...at(t+s*w/2,d))
  g.closePath();g.fillStyle='#b9b1a3';g.fill();g.restore()
 }
 paving(m,l,5.6)
 if(!five){
  const door=m+1.12
  for(let j=0;j<57;j++){
   const t=(j+.5)*l/57
   b(t,.14,4.85,.19,.57,.28,white)
   disc(t,4.57,.097,.215,white)
  }
  for(const t of [.22,door-2.03,door+2.03,l-.24])b(t,.13,2.68,.37,4.14,.32,white)
  for(const t of [2.41,5.42,8.43,door+3.46,door+5.57,door+7.68,door+9.79]){
   const w=t<door?1.44:1.55
   b(t,.065,1.27,w+.47,.81,.16,'#ba935c')
   b(t,.17,1.27,w+.18,.61,.12,white)
   boulevardPane(b,t,.08,2.98,w,2.06,dark,2)
   for(let j=-3;j<=3;j++)b(t+j*.18,.34,2.84,.023,1.55,.048,iron)
   b(t,.34,2.78,w,.044,.08,iron)
  }
  b(door,.105,2.06,3.54,3.14,.24,white)
  b(door,.25,1.59,1.55,2.57,.18,'#25272a')
  b(door+.48,.4,1.53,.042,.28,.11,white)
  b(door,.28,3.19,1.25,.44,.12,'#364c78')
  for(let j=0;j<3;j++)b(door,.45+j*.39,.125-j*.062,2.15+j*.17,.32,.49,'#777475')
  for(let j=-6;j<=6;j++){
   const t=j*.29
   const [x,z]=at(door+t,1)
   batch(new T.BoxGeometry(.31,.075,1.8).rotateZ(-.25*t),iron,x,4.04-.125*t*t,z,A)
  }
  for(const s of [-1,1])b(door+s*1.78,.9,3.57,.065,.09,1.69,iron)
  return
 }
 const left=m+2.45
 b(m,.13,7.99,l,.18,.37,white)
 for(let j=0;j<49;j++){
  const t=(j+.5)*l/49
  b(t,.17,8.39,.23,.46,.31,white)
  disc(t,8.16,.11,.24,white)
 }
 for(const t of [.32,m-2.48,left,l-.32]){
  const centre=t>1&&t<l-1,w=centre?2.27:.59
  b(t,.15,4.79,w,8.45,.35,white)
  b(t,.24,9.12,w+.17,.86,.46,white)
  for(const s of [-1,1])disc(t+s*w*.33,9.52,.23,.46,white)
  if(centre){
   b(t,.36,8.23,.86,1.49,.18,blue)
   disc(t,7.56,.42,.4,blue)
   boulevardPane(b,t,.44,6.05,1.29,2.32,white,2)
  }
 }
 for(const t of [1.73,3.63,5.53,m,l-5.53,l-3.63,l-1.73]){
  const w=t===m?1.71:1.38
  b(t,.095,6.04,w+.54,2.77,.23,white)
  boulevardPane(b,t,.23,6.1,w,2.04,white,2)
  b(t,.32,4.68,w+.25,.13,.31,white)
 }
 // White relief below the three-window groups and between the attic piers.
 for(const t of [3.63,l-3.63]){
  b(t,.24,4.59,5.75,.16,.41,white)
  for(const d of [-2.4,-1.7,-.52,.52,1.7,2.4])b(t+d,.24,4.4,.15,.32,.28,white)
 }
 for(const s of [-1,1]){
  b(m+s*2.48,.46,8.94,2.34,.14,.24,white)
  b(m+s*2.48,.46,7.23,2.38,.13,.24,white)
  b(m+s*2.48,.39,4.06,2.43,.2,.3,white)
 }
 for(let j=-7;j<=7;j++)b(m+j*.196,.19,9.12,.038,.72,.05,iron)
 for(const y of [8.83,9.45])b(m,.19,y,3.05,.062,.07,iron)
 const balcony=3.63
 b(balcony,.76,4.41,3.62,.16,1.56,iron)
 for(let j=-9;j<=9;j++)b(balcony+j*.187,1.47,4.9,.034,.95,.044,iron)
 for(const y of [4.57,5.37])b(balcony,1.47,y,3.55,.061,.071,iron)
 for(const t of [l-1.83,l-5.54]){
  b(t,.24,1.93,1.72,2.72,.39,white)
  for(const s of [-1,1]){
   b(t+s*.38,.48,1.94,.72,2.46,.13,blue)
   for(const y of [1.03,2.85])b(t+s*.38,.57,y,.68,.091,.069,'#2c638b')
  }
 }
 for(const t of [l-3.68,left,5.22]){
  b(t,.39,1.71,1.83,3.28,.21,white)
  b(t,.53,1.55,1.47,2.97,.14,'#32343c')
  b(t+.46,.67,1.48,.06,.27,.11,white)
  b(t,.77,.042,1.91,.17,1.76,'#716960')
 }
 for(const t of [1.33,3.19,7.48,9.39,11.22])boulevardPane(b,t,.24,1.79,1.66,2.38,white,2)
 for(const t of [1.13,10.85,13.16]){
  b(t,.51,4.21,.89,.53,.42,'#cdc7bb')
  disc(t+.14,4.21,.19,.74,'#696a68')
 }
 for(const t of [l-3.68,left]){
  b(t,.62,1.55,.038,2.96,.06,iron)
  b(t,.64,2.51,1.46,.06,.062,iron)
 }
 b(l-4.81,.42,2.35,.41,.61,.12,'#705a42')
 b(6.34,.4,3.39,11.61,.64,.34,'#9b4944')
 b(left,.73,3.47,2.48,.18,1.45,iron)
}

// 1/7 Bohdana Khmelnytskoho. The main elevation faces the square.
const cornerSevenSteps=[]
function cornerSevenFloor(x,z){
 for(const {e,t,w,n,y} of cornerSevenSteps){
  const u=(x-e.x)*e.dx+(z-e.z)*e.dz-t,d=(x-e.x)*e.dz-(z-e.z)*e.dx
  if(Math.abs(u)<w/2&&d>0&&d<1+n*.32)
   return Math.max(elevation(x,z),y-Math.max(0,Math.floor((d-1)/.32)+1)*.15)
 }
}
function squareCornerSeven(edges,levels,roof){
 const cream='#fff7e6',stone='#92877a',iron='#363335',dark='#464744',h=levels[2]
 const front=edges[5],{boxAt:b,l,A,at}=front,m=l/2
 pitchedRoof(223250925,h,roof,edges)
 function stairs(e,t,width,n){
  const top=.61
  cornerSevenSteps.push({e,t,w:width,n,y:pad+top})
  e.boxAt(t,.5,top-.69,width,1.38,1.04,dark)
  for(let j=1;j<=n;j++)e.boxAt(t,1+(j-.5)*.32,top-.15*j-.54,width,1.08,.32,iron)
 }
 for(const [i,e] of edges.entries()){
  const w=e.l,g=e.boxAt
  g(w/2,.095,.13,w,.96,.23,dark)
  g(w/2,.135,4.4,w,.22,.38,cream)
  if(i!==5)g(w/2,.21,h-.1,w+.19,.28,.52,cream)
  else for(const s of [-1,1])g(w/2+s*7.8,.21,h-.1,8.35,.28,.52,cream)
  if(i===5||w<4)continue
  const n=Math.max(1,Math.floor(w/3.5))
  for(let j=0;j<n;j++){
   const t=(j+.5)*w/n
   boulevardPane(g,t,.04,6.42,1.48,2.1,cream,2)
   if(i===4&&j===n-2){
    g(t,.23,2,1.73,2.95,.49,dark)
    g(t,.77,3.54,2.46,.17,1.63,'#476252')
    stairs(e,t,2.26,6)
   }else boulevardPane(g,t,.045,2.29,1.63,2.19,cream,2)
  }
 }
 for(const t of [.29,4.45,m-3.68,m+3.68,l-4.45,l-.29]){
  b(t,.21,4.93,.58,8.48,.5,cream)
  for(let j=0;j<15;j++)b(t,.51,.85+j*.51,.6,.053,.08,'#d7cdb9')
  b(t,.31,9.23,.81,.32,.72,stone)
 }
 for(let j=0;j<53;j++)if(Math.abs(j-26)>7)b((j+.5)*l/53,.3,8.65,.21,.53,.42,cream)
 for(const s of [-1,1]){
  const t=m+s*9.51
  const [x,z]=at(t,.16)
  const shape=new T.Shape()
  shape.moveTo(-.99,4.69);shape.lineTo(.99,4.69);shape.lineTo(.99,6.63)
  shape.absarc(0,6.63,.99,0,Math.PI,false);shape.closePath()
  batch(new T.ExtrudeGeometry(shape,{depth:.13,bevelEnabled:false}),'#49606b',x,0,z,A)
  batch(new T.TorusGeometry(1.09,.125,7,28,Math.PI),cream,x,6.63,z,A)
  for(const d of [-1,1])b(t+d*1.08,.225,5.67,.21,2.02,.37,cream)
  b(t,.34,6.12,.08,2.92,.1,cream)
  b(t,.34,6.61,2.04,.095,.11,cream)
  for(const u of [5.12,6.89])boulevardPane(b,m+s*u,.1,6.36,1.24,2.15,cream,2)
  for(const u of [1.71,5.2,6.98])boulevardPane(b,m+s*u,.09,2.29,1.38,2.42,iron,2)
  b(t,.18,2,1.88,2.84,.39,dark)
  for(const d of [-1,1])b(t+d*.42,.4,2.21,.74,1.98,.12,'#364957')
  stairs(front,t,2.55,s===1?3:6)
 }
 for(const u of [-2,0,2]){
  boulevardPane(b,m+u,.14,5.99,1.51,2.73,cream,2)
  b(m+u,.22,8.5,2.05,1.83,.56,cream)
  boulevardPane(b,m+u,.53,8.5,1.27,1.49,cream,2)
 }
 for(const [t,w] of [[m-9.51,3.19],[m,6.39],[m+9.51,3.19]]){
  b(t,.83,4.53,w,.16,1.77,iron)
  for(const y of [4.69,5.54])b(t,1.64,y,w,.061,.061,iron)
  for(let j=-w/2;j<=w/2;j+=.148)b(t+j,1.64,5.11,.032,.88,.041,iron)
  for(const d of [-1,1])b(t+d*w/2,.87,5.54,.065,.06,1.58,iron)
 }
 for(let j=-12;j<=12;j++){
  const t=j*.293
  b(m+t,.23,9.72+.35*Math.cos(t*.87),.31,.32,.64,cream)
 }
 b(m,.2,2.01,2.11,3.02,.42,'#373638')
 b(m,.45,2.24,1.65,2.18,.12,'#364957')
 b(m,.54,2.22,.065,2.25,.12,cream)
 stairs(front,m,3.12,4)
 b(m-6.02,1.06,3.77,6.6,.18,2.21,'#397557')
 b(m+9.51,.39,3.87,3.44,.68,.38,'#a89168')
}

// Torhova 4/27. Four stairwells inferred on the courtyard side.
const tradeFlatDoors=[]
function tradeFlats(edges,levels){
 const rear=edges[4],h=levels.at(-1),w=(rear.l+edges[3].l)/4
 const b=rear.boxAt,stone='#847e73',white='#e1ddd2',metal='#475354'
 for(const e of edges)e.boxAt(e.l/2,-.08,h+.37,e.l+.13,.45,.32,stone)
 for(let i=0;i<4;i++){
  const t=(i+.5)*w-edges[3].l
  tradeFlatDoors.push(rear.at(t,0))
  for(const s of [-1,1]){
   b(t+s*1.22,.72,.54,.055,.91,.057,metal)
   b(t+s*1.22,.63,1.02,.067,.067,1.28,metal)
   b(t+s*1.22,.24,2.49,.14,.28,.18,'#f3d9a1')
  }
  b(t,.11,1.31,1.85,2.61,.26,stone)
  b(t,.28,1.23,1.49,2.32,.19,metal)
  b(t-.39,.4,1.29,.055,.57,.11,white)
  b(t+.93,.27,1.52,.17,.28,.13,'#363637')
  b(t,.87,2.75,3.21,.2,1.94,stone)
  b(t,.65,.025,2.78,.24,1.41,stone)
  const [x,z]=rear.at(t,.42)
  letters(String(i+1),.43,.31,'#334b57',x,2.39,z,rear.A+Math.PI)
  for(let j=0;j<5;j++){
   const y=levels[j]+1.62
   if(j)boulevardPane(b,t,.035,y-.26,1.54,1.86,white,2)
   for(const s of [-1,1])for(const offset of [3.23,6.81]){
    boulevardPane(b,t+offset*s,.032,y,offset<4?1.67:2.11,1.52,white,offset<4?2:3)
   }
  }
  b(t,-5,h+.81,2.13,1.13,1.39,stone)
  b(t,-5,h+1.41,2.47,.15,1.64,metal)
 }
 g.save();g.scale(3,3);g.beginPath()
 for(const [t,d] of [[-7,0],[-7,6],[rear.l,6],[rear.l,0]])g.lineTo(...rear.at(t,d))
 g.closePath();g.fillStyle='#ada798';g.fill();g.restore()
}

// Torhova 17 and 18. Roof colours, stacks and the planted rear strip
// inferred from the aerial view. Rear entrance position is estimated.
const tradeEastDoors=[]
function tradeEastRoofs(id,edges,h){
 const front=edges[2],rear=edges[0]
 const small=id===223292447,cap='#5e6060',brick='#9c7860'
 for(const e of [front,rear]){
  const b=e.boxAt
  b(e.l/2,.27,h+.08,e.l+.22,.15,.36,cap)
  for(const t of small?[e.l-.31]:[.19,e.l-.21]){
   const [x,z]=e.at(t,.53)
   batch(new T.CylinderGeometry(.065,.081,h+.05,8),cap,x,h/2,z)
  }
  for(const t of small?(e===rear?[6.64]:[]):[8.75,29.3]){
   b(t,-3.92,h+1.79,1.08,3.04,.71,brick)
   b(t,-3.92,h+3.33,1.22,.14,.88,cap)
   b(t,-3.92,h+3.48,.78,.17,.48,'#444443')
  }
 }
 const face=front.boxAt
 face(front.l/2,.165,h-.32,front.l+.13,.14,.42,'#e1ddd2')
 for(const t of [.43,front.l-.43]){
  for(let i=0;i<Math.floor((h-.62)/.51);i++)
   face(t,.15,.45+i*.51,i%2?.72:.87,.46,.37,'#e1ddd2')
 }
 if(small){
  for(const s of [-1,1]){
   face(front.l/2+s*1.28,.21,1.42,.27,2.84,.49,'#d8d0bc')
   face(front.l/2+s*1.28,.38,2.17,.16,.32,.16,'#f3d9a1')
  }
  face(front.l/2,.28,2.82,3.07,.21,.65,'#d8d0bc')
  tradeEastDoors.push([front,front.l/2])
  return
 }
 for(let j=0;j<front.bays.n;j++){
  const t=(j+.5)*front.bays.step
  face(t,.2,h-.75,2.35,.13,.43,'#e1ddd2')
  face(t,.18,h-.91,1.98,.19,.32,'#b3aa99')
 }
 const w=rear.bays.step,t=(Math.floor(rear.bays.n/2)+.5)*w,b=rear.boxAt
 b(t,.13,1.33,1.81,2.67,.28,'#dad0ba')
 b(t,.29,1.26,1.45,2.47,.15,'#405955')
 b(t,.41,1.85,.94,.71,.12,'#364957')
 b(t+.49,.46,1.18,.052,.28,.13,'#c7c3ba')
 b(t,.76,2.76,2.74,.16,1.66,cap)
 b(t,.76,.02,2.51,.19,1.68,'#837d76')
 tradeEastDoors.push([rear,t])
 const shop=(889-front.x)*front.dx+(21-front.z)*front.dz
 tradeEastDoors.push([front,shop])
 g.save();g.scale(3,3)
 for(const [e,a,c,d] of [[front,0,front.l,4.7],[rear,t-1.6,t+1.6,3.54],[rear,0,rear.l,1.7]]){
  g.beginPath()
  for(const [u,v] of [[a,0],[c,0],[c,d],[a,d]])g.lineTo(...e.at(u,v))
  g.closePath();g.fillStyle='#b8ad99';g.fill()
 }
 g.beginPath()
 for(const [u,v] of [[t,2.4],[-2,2.4],[-2,-14],[4,-14]])g.lineTo(...rear.at(u,v))
 g.lineWidth=2.06;g.strokeStyle='#b8ad99';g.stroke()
 g.restore()
}
function tradeEastGarden(){
 const saved=pad
 pad=null
 for(const [x,z,h] of [[873,4,8.4],[877,9,10],[881,5,7.6],[886,4,9],[896,4,10.6],
  [902,9,8.6],[907,14,7.3],[917,22,10.2],[921,30,8.8],[925,36,9.3],[919,44,7.6]]){
  if(!free(x,z))continue
  plantTree(x,z,x%2,h,z*.86)
  for(const a of [x,x+2.3,x+4.4]){
   const u=x+1.67*Math.cos(a),v=z+1.67*Math.sin(a)
   if(free(u,v))bush(u,v,1.16+.38*Math.cos(3*a),2.02)
  }
 }
 pad=saved
}

// The addresses are documented. Exact shop widths and positions remain estimates.
function squareShopBay(id,edge,j){
 return (id===96713005&&edge===2&&j>=2&&j<=4)||
        (id===108642983&&edge===6&&j>=1&&j<=3)
}
function squareShop(id,e){
 const books=id===96713005,w=e.bays.step,t=(books?3.5:2.5)*w,b=e.boxAt
 const paint=books?'#963638':'#344341',frame='#373630',gold='#ba945e'
 const name=books?'КНИГАРНЯ Є':'GRAND COFFEE'
 b(t,.105,1.52,w*3-.09,3.04,.24,frame)
 b(t,.29,2.77,w*3-.04,.59,.22,paint)
 b(t,.51,3.11,w*3+.07,.11,.99,frame)
 const [x,z]=e.at(t,.43)
 letters(name,books?5.4:4.7,.53,paint,x,2.77,z,e.A+Math.PI)
 displayedBusinesses.push([name,x,z])
 for(const s of [-1,1]){
  const m=t+s*w
  b(t+s*.49,.28,1.26,.91,2.32,.11,'#354c5a')
  b(t+s*.13,.39,1.12,.054,.51,.08,gold)
  b(t+s*1.04,.32,1.26,.13,2.5,.15,paint)
  b(m,.25,1.39,w-.24,2.03,.095,'#415765')
  b(m,.36,.33,w-.11,.14,.48,'#d8d0bc')
  b(m,.35,2.01,w-.17,.048,.12,frame)
  if(books){
   for(const y of [.5,1.2]){
    b(m,.38,y,w-.24,.066,.24,frame)
    for(let i=0;i<8;i++){
     const h=.29+.06*((i+(s+1)*2+Math.round(y*10))%4)
     b(m+(i-3.5)*(w-.32)/8,.36,y+.033+h/2,(w-.32)/8-.049,h,.067,
      [gold,paint,'#d8d0bc','#344341','#526776'][(i+(s+1)+Math.round(y*10))%5])
    }
   }
  }else{
   for(let j=-1;j<=1;j++){
    b(m+j*.81,.38,1.82,.028,.48,.028,frame)
    b(m+j*.81,.38,1.57,.23,.15,.15,'#f3d9a1')
   }
  }
  b(m,.49,1.36,.063,2.16,.077,frame)
 }
 b(t,.75,.062,2.74,.17,1.52,'#847e75')
 g.save();g.scale(3,3);g.beginPath()
 for(const [a,d] of [[-1,0],[1,0],[1,7.1],[-1,7.1]])g.lineTo(...e.at(t+a*1.64,d))
 g.closePath();g.fillStyle='#b9b1a3';g.fill();g.restore()
}
