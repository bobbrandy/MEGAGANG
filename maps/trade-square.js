// Torhova Square 3. Local positive depth faces the square.
const kyivAngle=-Math.atan2(37.11,36)
let kyivDatum
function kyivSteps(x,z){
 const c=Math.cos(kyivAngle),s=Math.sin(kyivAngle)
 const t=(x-670.61)*c-(z-106.565)*s,d=-(x-670.61)*s-(z-106.565)*c
 if(d<0||d>2.865||Math.abs(t)>6.475)return null
 for(let j=2;j>=0;j--)if(d<=2.865-.31*j&&Math.abs(t)<=6.475-.09*j)return kyivDatum+.13*(j+1)
 return null
}
function kyivFront(){
 kyivDatum=pad
 const f=parkFrame(670.61,106.565,kyivAngle)
 Object.assign(cityKit,kyivHotelSite)
 for(const name of Object.keys(kyivHotelSite))facadePart(name,670.61,0,106.565,kyivAngle)
 for(const s of [-1,1]){
  for(const t of [2.04,5.78])f.solid(s*t,-1.43,.88,.95)
  for(const t of [8.5,21.5])f.solid(s*t,-1.31,.76,.76)
 }
 for(const s of [-1,0,1]){
  const [x,z]=f.at(s*4.22,s?-2.33:-2.42)
  letters(s?'ГОТЕЛЬ':'КИЇВ',s?3.72:4.22,s?.76:1.04,'#398754',x,s?8.29:8.48,z,kyivAngle+Math.PI)
 }
 const along=parkFrame(688.61,125.12,-Math.atan2(19,-19.7))
 along.solid(14.5,-2.22,21,.4)
 for(const t of [4,25])along.solid(t,-1.24,.38,2.18)
 const [sx,sz]=f.at(22.36,-.4)
 letters('ТЕАТР ПАЛАС',5.73,.63,'#4d7337',sx,3.96,sz,kyivAngle+Math.PI)
 displayedBusinesses.push(['Театр Палас',sx,sz])
 displayedBusinesses.push(['Київ',...f.at(0,-2.5)])
}

// Street wing, independent of the rear factory building.
const k4Angle=-Math.atan2(51.41,-55.21)
const k4Frame=parkFrame(663.91,149.72,k4Angle)
let k4Base
function kurbasaFourSteps(x,z){
 const t=(x-663.91)*Math.cos(k4Angle)-(z-149.72)*Math.sin(k4Angle)
 const d=-(x-663.91)*Math.sin(k4Angle)-(z-149.72)*Math.cos(k4Angle)
 if(d<0||d>3.44||Math.abs(t-57.3)>1.98)return null
 for(let j=4;j>=0;j--)if(d<=3.1-.33*j)return k4Base+.15*(j+1)
 return k4Base
}
function printFront(){
 k4Base=pad
 Object.assign(cityKit,kurbasaFourKit)
 for(const name of Object.keys(kurbasaFourKit))facadePart(name,663.91,0,149.72,k4Angle)
 for(const t of [55.21,59.39])k4Frame.solid(t,-1.46,.22,2.92)
 for(const t of [9,30,42,49,66]){
  const [x,z]=k4Frame.at(Math.hypot(55.21,51.41)-t,t===9?-3: -3.8)
  if(free(x,z))plantTree(x,z,1,5.1+.7*Math.cos(t),t)
 }
}

// Lesia Kurbasa 3. Four occupied floors below the technical level.
const k3Angle=-Math.atan2(-17.4,18.5)
const k3Frame=parkFrame(667.06,185.03,k3Angle)
let k3Base
function kurbasaThreeSteps(x,z){
 const c=Math.cos(k3Angle),s=Math.sin(k3Angle)
 const t=(x-667.06)*c-(z-185.03)*s
 const d=-(x-667.06)*s-(z-185.03)*c
 if(d<0||d>3.48||Math.abs(t)>4.71)return null
 for(let j=5;j>=0;j--)if(d<=3.48-.34*j&&Math.abs(t)<=4.71-.04*j)return k3Base+.148*(j+1)
 return null
}
function kurbasaThree(){
 k3Base=pad
 Object.assign(cityKit,kurbasaThreeKit)
 for(const name of Object.keys(kurbasaThreeKit))facadePart(name,667.06,0,185.03,k3Angle)
 for(const s of [-1,1]){
  k3Frame.solid(4.34*s,-2,.09,2.7)
  for(let j=0;j<6;j++){
   const t=s*(5.68+j*1.16)
   k3Frame.solid(t,-1.17,1.02,1.21)
   bush(...k3Frame.at(t,-1.17),1.31+.075*Math.cos(j),.98)
  }
 }
 const [x,z]=k3Frame.at(3.21,-.53)
 letters('3',.51,.44,'#244761',x,4.87,z,k3Angle+Math.PI)
 for(const [t,name,bg] of [[-9.48,'ФОТО','#864443'],[-6.12,'ДВЕРІ','#823a36'],[3.44,'ЖАЛЮЗІ','#935152'],[7.34,'ВХІДНІ ДВЕРІ','#325879']]){
  const [u,v]=k3Frame.at(t,-.63)
  letters(name,2.14,.49,bg,u,5.04,v,k3Angle+Math.PI)
 }
 const [u,v]=k3Frame.at(-11.39,-.72)
 letters('БРОНЕДВЕРІ',2.11,.61,'#954b48',u,1.72,v,k3Angle+Math.PI)
 for(const [x,z] of [[679,174],[685,178],[694,189],[691,203],[697,197],[702,186]]){
  if(free(x,z))plantTree(x,z,1,6.6+1.7*Math.sin(x),z)
 }
}

// OSM node 4235209159 projected onto the square-facing wall.
// Joinery and lettering are a reconstruction, not a current tenant survey.
function squareTwoFront(){
 const a=-Math.atan2(36.91,35.8),w=Math.hypot(35.8,36.91)/15
 const f=parkFrame(723.71,164.375,a),m=-5*w
 Object.assign(cityKit,squareTwoSite)
 for(const name of Object.keys(squareTwoSite))facadePart(name,723.71,0,164.375,a)
 for(const side of [-1,1]){
  f.solid(m+side*6,-2,.43,4.36)
  f.solid(m+side*3.86,-4,4.27,.46)
  f.solid(m+side*3.8,-2,1.44,.95)
 }
 f.solid(-24.4,-2.75,2.52,.19)
 for(const t of [-24.93,-23.76])f.solid(t,-1.77,.52,.52)
 g.save();g.scale(3,3)
 for(const [t,span,name] of [[m,13.2,'Квартира 36'],[0,2.85,''],[4*w,10.3,'GRAND COFFEE']]){
  if(name){
   const [x,z]=f.at(t,-.55)
   letters(name.toUpperCase(),4.58,.44,'#374a42',x,3.49,z,a+Math.PI)
   displayedBusinesses.push([name,x,z])
  }
  g.beginPath()
  for(const [u,d] of [[-1,0],[1,0],[1,7.1],[-1,7.1]])g.lineTo(...f.at(t+u*span/2,-d))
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
const dachaAngle=-Math.atan2(10.81,10.4)
const dachaFrame=parkFrame(647.21,82.705,dachaAngle)
let dachaDeck
function dachaHeight(x,z){
 const c=Math.cos(dachaAngle),s=Math.sin(dachaAngle)
 const t=(x-647.21)*c-(z-82.705)*s
 const d=-(x-647.21)*s-(z-82.705)*c
 return Math.abs(t)<7.49&&d>=0&&d<=2.445?dachaDeck:null
}
function dachaTerrace(){
 dachaDeck=pad+.077
 Object.assign(cityKit,dachaKit)
 for(const name of Object.keys(dachaKit))facadePart(name,647.21,0,82.705,dachaAngle)
 const f=dachaFrame
 for(const s of [-1,1]){
  f.solid(s*4.33,-2.31,6.23,.16)
  f.solid(s*7.36,-1.15,.135,2.3)
  for(const t of [3.39,6.05]){
   f.solid(s*t,-1.76,.92,.61)
   for(const a of [-1,1])f.solid(s*t+a*.767,-1.76,.5,.49)
  }
 }
 for(const t of [-4.7,3.8]){
  const [u,v]=f.at(t,-5.08)
  plantTree(u,v,0,t<0?6.6:6.18,t)
 }
 const [x,z]=f.at(0,-2.85)
 letters('Дача',3.04,.55,'#395336',x,3.21,z,dachaAngle+Math.PI)
 displayedBusinesses.push(['Дача',x,z])
 g.save();g.scale(3,3)
 g.beginPath();g.moveTo(...f.at(0,0));g.lineTo(...f.at(0,-5))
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
// Torhova 6. The facade has a single visible level. Keep the survey discrepancy.
const squareSixAngle=-Math.atan2(16.5,-18.1)
const squareSixFrame=parkFrame(668.46,15.34,squareSixAngle)
let squareSixBase
function squareSixFloor(x,z){
 const c=Math.cos(squareSixAngle),s=Math.sin(squareSixAngle)
 const t=(x-668.46)*c-(z-15.34)*s-1.12
 const d=-(x-668.46)*s-(z-15.34)*c
 if(d<0||d>1.64||Math.abs(t)>1.23)return null
 for(let j=2;j>=0;j--)if(d<=1.64-j*.34&&Math.abs(t)<=1.23-j*.07)return squareSixBase+.13*(j+1)
 return null
}
function northSquareSix(){
 squareSixBase=pad
 Object.assign(cityKit,squareSixKit)
 for(const name of Object.keys(squareSixKit))facadePart(name,668.46,0,15.34,squareSixAngle)
 squareSixFrame.solid(-.73,-4.97,.45,.45)
 const [x,z]=squareSixFrame.at(-6.19,-4.87)
 plantTree(x,z,0,6.43,2.13)
 g.save();g.scale(3,3);g.beginPath()
 for(const [t,d] of [[-12.25,0],[12.25,0],[12.25,5.6],[-12.25,5.6]])g.lineTo(...squareSixFrame.at(t,-d))
 g.closePath();g.fillStyle='#b9b1a3';g.fill();g.restore()
}

// Torhova Square 5. The gate is open in the game to preserve courtyard access.
const torhovaFiveAngle=-Math.atan2(14.61,-15)
const torhovaFiveFrame=parkFrame(644.41,37.995,torhovaFiveAngle)
function squareFiveFront(){
 const f=torhovaFiveFrame
 Object.assign(cityKit,squareFiveKit)
 for(const name of Object.keys(squareFiveKit))facadePart(name,644.41,0,37.995,torhovaFiveAngle)
 for(const s of [-1,1]){
  const t=-15.55+s*2.86
  f.solid(t,.34,.67,.78)
  f.solid(t+s*1.29,.34,1.95,.45)
  f.solid(t-s*.31,1.62,.07,2.56)
 }
 for(const [t,h] of [[-8.01,6.1],[.18,0],[5.25,6.3]]){
  const [x,z]=f.at(t,-4.24)
  if(h)plantTree(x,z,0,h,t)
  f.solid(t,-4.24,.42,.42)
  bush(x+.31,z+.19,.57,.79)
 }
 for(const [t,w] of [[-8.05,3.35],[-5.22,1.64],[-1.22,4.22]]){
  const [x,z]=f.at(t,-.69)
  letters('НЕПТУН',w,.45,'#a45154',x,3.47,z,torhovaFiveAngle+Math.PI)
 }
 const [x,z]=f.at(-15.55,-.03)
 letters('РИБАЛЬСЬКЕ ПОДВІР’Я',4.04,.46,'#383433',x,3.98,z,torhovaFiveAngle+Math.PI)
 g.save();g.scale(3,3);g.beginPath()
 for(const [t,d] of [[-10.47,0],[10.47,0],[10.47,5.6],[-10.47,5.6]])g.lineTo(...f.at(t,-d))
 g.closePath();g.fillStyle='#b9b1a3';g.fill();g.restore()
 g.save();g.scale(3,3);g.beginPath()
 for(const [t,d] of [[-17.91,5],[-13.19,5],[-13.19,-17],[-17.91,-17]])g.lineTo(...f.at(t,-d))
 g.closePath();g.fillStyle='#998f82';g.fill();g.restore()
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
const torhovaFourAngle=-Math.atan2(49.21,47.61)
const torhovaFourFrame=parkFrame(615.005,49.995,torhovaFourAngle)
function tradeFlats(){
 const step=Math.hypot(49.21,47.61)/8
 Object.assign(cityKit,squareFourKit)
 for(const name of Object.keys(squareFourKit))facadePart(name,615.005,0,49.995,torhovaFourAngle)
 for(const t of [-28,-22,-12,-6,0,6,9,16,19,25,31])torhovaFourFrame.solid(t,-5.43,.225,.225)
 for(const t of [8.96,12.36])torhovaFourFrame.solid(t,-2.29,.105,.105)
 torhovaFourFrame.solid(4.72,-1.92,1.48,.91)
 const rear=parkFrame(628.91,84.21,torhovaFourAngle+Math.PI)
 for(let i=0;i<4;i++){
  const t=(2*i+1)*step
  tradeFlatDoors.push(rear.at(t,0))
  const [x,z]=rear.at(t,-.5)
  letters(String(i+1),.43,.31,'#334b57',x,2.38,z,torhovaFourAngle)
 }
 g.save();g.scale(3,3);g.beginPath()
 for(const [t,d] of [[0,0],[0,6],[8*step,6],[8*step,0]])g.lineTo(...rear.at(t,-d))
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

// 1/13. The archival panorama shows four storeys. Store widths are approximate.
let squareOneDatum
function squareOneFront(){
 squareOneDatum=pad
 const a=-Math.atan2(37.71,35.5),w=Math.hypot(35.5,37.71)/13
 const f=parkFrame(780.46,226.685,a)
 Object.assign(cityKit,squareOneSite)
 for(const name of Object.keys(squareOneSite))facadePart(name,780.46,0,226.685,a)
 const side=parkFrame(798.21,245.54,-Math.atan2(14.01,-15))
 side.solid(2.28,-.56,2.24,.64)
 side.solid(4,-4.52,7.2,.085)
 side.solid(15.25,-4.52,8.1,.085)
 g.save();g.scale(3,3)
 for(const [t,name,color] of [[-3*w,'КНИГАРНЯ Є','#943431'],[0,'',''],[3*w,"Мар'яна",'#56483e']]){
  if(name){
   const [x,z]=f.at(t,-.69)
   letters(name,5.15,.52,color,x,3.71,z,a+Math.PI)
   displayedBusinesses.push([name,x,z])
  }
  g.beginPath()
  for(const [u,d] of [[-1,0],[1,0],[1,7.1],[-1,7.1]])g.lineTo(...f.at(t+u*(name?2.12:1.55),-d))
  g.closePath();g.fillStyle='#b9b1a3';g.fill()
 }
 g.restore()
}

const k5Angle=-Math.atan2(-37.51,42.01)
const k5Frame=parkFrame(607.7,237.44,k5Angle)
const k5Mid=Math.hypot(42.01,37.51)/2
let k5Base
function kurbasaFiveSteps(x,z){
 const t=(x-607.7)*Math.cos(k5Angle)-(z-237.44)*Math.sin(k5Angle)
 const d=-(x-607.7)*Math.sin(k5Angle)-(z-237.44)*Math.cos(k5Angle)
 if(d<0||d>3.12||Math.abs(t-k5Mid)>3.3)return null
 for(let j=3;j>=0;j--)if(d<=3.12-.34*j)return k5Base+.15*(j+1)
 return null
}
function kurbasaFive(){
 k5Base=pad
 Object.assign(cityKit,kurbasaFiveKit)
 for(const name of Object.keys(kurbasaFiveKit))facadePart(name,607.7,0,237.44,k5Angle)
 for(const s of [-1,1]){
  k5Frame.solid(k5Mid+s*3.26,-1.8,.11,2.66)
  for(const off of [7.1,13.9])k5Frame.solid(k5Mid+s*off,-1,4.52,1.35)
 }
 for(const t of [9.6,37.9,51.4]){
  const [x,z]=k5Frame.at(t,t===9.6?-7.04:-7.7)
  if(free(x,z))plantTree(x,z,1,6.8+.83*Math.sin(t),t)
 }
 const [x,z]=k5Frame.at(k5Mid*29/17,-.55)
 letters('Моцарт',3.31,.53,'#4e3830',x,3.87,z,k5Angle+Math.PI)
 displayedBusinesses.push(['Моцарт',x,z])
}

const k7Pitch=Math.hypot(35,39.31)/16
const k7Entries=[[614.9,303.06,-Math.atan2(-39.31,-35),[4,6,13].map(j=>k7Pitch*(j+.5)),3,.14,1.96,.255,1.43],
 [579.9,263.75,-Math.atan2(-16.71,18.9),[Math.hypot(18.9,16.71)/2],3,.14,2.35,.32,1.49]]
let k7Base
function kurbasaSevenSteps(x,z){
 for(const [u,v,a,doors,n,h,l,b,w] of k7Entries){
  const t=(x-u)*Math.cos(a)-(z-v)*Math.sin(a)
  const d=-(x-u)*Math.sin(a)-(z-v)*Math.cos(a)
  if(d<0||d>l||!doors.some(q=>Math.abs(t-q)<=w))continue
  for(let j=n-1;j>=0;j--)if(d<=l-b*j)return k7Base+h*(j+1)
 }
 return null
}
function kurbasaSeven(){
 k7Base=pad
 Object.assign(cityKit,kurbasaSevenKit)
 for(const name of Object.keys(kurbasaSevenKit))facadePart(name,614.9,0,303.06,k7Entries[0][2])
 for(const [u,v,a,doors,n,h,l,b,w] of k7Entries){
  const f=parkFrame(u,v,a)
  for(const t of doors)for(const s of [-1,1])f.solid(t+s*w,doors.length===3?-1.305:-.81,.16,doors.length===3?1.17:1.64)
  if(doors.length===3){
   f.solid(doors[0],-.32,2.56,.64)
   for(const t of [5,28,37,51]){
    const [x,z]=f.at(t,-5.24)
    if(free(x,z))plantTree(x,z,1,7.4+.85*Math.sin(t),t)
   }
   const [x,z]=f.at(doors[0],-2.46)
   letters('ВЗУТТЯ',2.22,.32,'#365286',x,3.64,z,a+Math.PI)
  }else for(const t of [1.32,22.94]){
   const [x,z]=f.at(t,-.46)
   letters('7/1',.62,.27,'#24538c',x,4.88,z,a+Math.PI)
  }
 }
}

const kaAngle=-Math.atan2(-4.8,5.4)
const kaFrame=parkFrame(600.6,240.44,kaAngle)
let kaBase
function kurbasaAnnex(){
 kaBase=pad
 Object.assign(cityKit,kurbasaAnnexKit)
 for(const name of Object.keys(kurbasaAnnexKit))facadePart(name,600.6,0,240.44,kaAngle)
 kaFrame.solid(-.29,4.72,.065,8.52)
 kaFrame.solid(1.24,.08,1.61,.16)
}
function annexStep(x,z){
 const t=(x-600.6)*Math.cos(kaAngle)-(z-240.44)*Math.sin(kaAngle)
 const d=-(x-600.6)*Math.sin(kaAngle)-(z-240.44)*Math.cos(kaAngle)
 if(d<0||d>1.3||Math.abs(t-1.24)>.815)return null
 return kaBase+(d<=.98?.28:.14)
}

const k6Entries=[[605,204.53,-Math.atan2(20.41,-21.3),[6.3,23.96]],
 [583.7,224.94,-Math.atan2(-19.41,-18.7),[12.15,19.65]]]
let k6Base
function kurbasaSixSteps(x,z){
 for(const [u,v,a,doors] of k6Entries){
  const t=(x-u)*Math.cos(a)-(z-v)*Math.sin(a)
  const d=-(x-u)*Math.sin(a)-(z-v)*Math.cos(a)
  if(d<0||d>2.19||!doors.some(q=>Math.abs(t-q)<=1.06))continue
  for(let j=3;j>=0;j--)if(d<=2.19-.32*j)return k6Base+.121*(j+1)
 }
 return null
}
function kurbasaSix(){
 k6Base=pad
 Object.assign(cityKit,kurbasaSixKit)
 for(const name of Object.keys(kurbasaSixKit))facadePart(name,605,0,204.53,k6Entries[0][2])
 for(const [u,v,a,doors] of k6Entries){
  const f=parkFrame(u,v,a)
  for(const t of doors){
   for(const s of [-1,1])f.solid(t+s*1.13,-.54,.14,1.08)
   pavedEntrances.push([...f.at(t,-1.82),Math.cos(a),-Math.sin(a),1.29])
  }
  if(u===605){
   const [x,z]=f.at(5.04,-.35)
   letters('6',.4,.31,'#25558a',x,2.75,z,a+Math.PI)
  }else{
   f.solid(16.72,-2.54,.31,.31)
   const [x,z]=f.at(10.73,-.22)
   letters('Віденська Кава',1.26,.52,'#273832',x,2.37,z,a+Math.PI)
   displayedBusinesses.push(['Віденська Кава',x,z])
  }
 }
}
