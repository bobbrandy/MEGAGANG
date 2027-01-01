// North-west elevation, looking across the street towards the market.
// Distances run from the western corner towards the cinema.
const workshopAngle=Math.atan2(37.21,-39.5)*-1
const workshopAxis=parkFrame(876.92,106.01,workshopAngle)
let workshopBase
function workshopSteps(x,z){
 const dx=x-876.92,dz=z-106.01,c=Math.cos(workshopAngle),s=Math.sin(workshopAngle)
 const t=-dx*c+dz*s,d=dx*s+dz*c
 if(t>=30.85&&t<=40.57&&d>=.4&&d<=2.46){
  const n=Math.max(1,Math.min(26,Math.ceil((40.57-t)/.29)))
  return workshopBase+n*.173
 }
 if(t>=27.74&&t<=30.54&&d>=0&&d<=3.35)
  return workshopBase+.16*Math.min(6,1+Math.floor((3.35-d)/.31))
 return null
}
function workshopHouse(rings,h){
 workshopBase=pad
 const f=workshopAxis,cream='#f1ede0',dark='#494441',iron='#666966',tin='#757676'
 const length=Math.hypot(39.5,37.21)
 const b=(t,d,y,w,height,depth,col)=>f.box(-t,y,d,w,height,depth,col)
 function shop(t,d,y,w,text,color){
  const [x,z]=f.at(-t,d)
  letters(text,w,.68,color,x,y,z,workshopAngle)
  displayedBusinesses.push([text,x,z])
 }
 // Join the four slopes to the ridges around the mapped inner court.
 const outer=[5,4,3,0].map(i=>rings[0][i]),inner=[1,0,4,3].map(i=>rings[1][i])
 const ridge=outer.map(([x,z],i)=>[(x+inner[i][0])/2,(z+inner[i][1])/2])
 function roofPoint([x,z],y){return [x,h+y,z]}
 for(let i=0;i<4;i++){
  const j=(i+1)%4
  for(const row of [outer,inner]){
   const A=roofPoint(row[i],.36),B=roofPoint(row[j],.36),C=roofPoint(ridge[j],2.42),D=roofPoint(ridge[i],2.42)
   const g=new T.BufferGeometry()
   g.setAttribute('position',new T.Float32BufferAttribute([A,B,C,A,C,D,C,B,A,D,C,A].flat(),3))
   batch(g,tin,0,0,0)
  }
  for(const row of [inner,outer]){
   if(row===outer&&i===0)continue
   const [x,z]=row[i],[u,v]=row[j],l=Math.hypot(u-x,v-z)
   const g=parkFrame(x,z,-Math.atan2(v-z,u-x))
   if(row===outer&&i===2){
    const a=-Math.atan2(z-v,x-u),frame=parkFrame(u,v,a)
    Object.assign(cityKit,mudrohoSouth)
    for(const name of Object.keys(mudrohoSouth))facadePart(name,u,0,v,a)
    for(const [t,height] of [[5,5.3],[17.4,6.1],[34.9,7.6],[42,6.5]]){
     const [X,Z]=frame.at(t,4.32)
     if(!treeSites.some(([tx,tz])=>Math.hypot(X-tx,Z-tz)<3))plantTree(X,Z,1,height,t)
    }
    for(const [t,w,y,label,color] of [[6.37,9.58,4.47,'ВЗУТТЯ    СУМКИ','#963638'],[28,6.22,4.43,'КОМП’ЮТЕРИ','#ab3833'],[39.74,8.7,4.38,'Crédit Agricole','#12645f']]){
     const [X,Z]=frame.at(t,1.04)
     letters(label,w,.79,color,X,y,Z,a)
     displayedBusinesses.push([label,X,Z])
    }
    continue
   }
   if(row===outer&&i===3){
    for(const [t,d,y,w,label,color] of [[17,2.23,4.49,4.42,'ЮВЕЛІРНИЙ','#34588d'],[24,.69,4.75,4.35,'ОБРУЧКИ','#903b33']]){
     const [X,Z]=g.at(l-t,-d)
     letters(label,w,.66,color,X,y,Z,-Math.atan2(v-z,u-x)+Math.PI)
    }
    continue
   }
   const side=row===inner?1:-1
   const wall=(t,d,y,w,H,D,color)=>g.box(t,y,side*d,w,H,D,color)
   if(i!==3)wall(l/2,.08,.51,l,1.08,.22,dark)
   else for(const [t,w] of [[4.04,8.08],[(l+12.14)/2,l-12.14]])wall(t,.08,.51,w,1.08,.22,dark)
   wall(l/2,.16,h-.18,l+.32,.37,.45,cream)
   const count=Math.floor(l/3.92)
   for(let k=0;k<count;k++){
    const t=l*(k+.5)/count
    if(i!==3||t<7.1||t>13.15)boulevardPane(wall,t,.02,2.41,1.75,2.18,cream,2)
    boulevardPane(wall,t,.02,6.17,1.83,2.38,cream,2)
   }
  }
 }
 b(14.98,.051,h/2,29.96,h,.14,'#a9c9d1')
 b(length/2,.1,.51,length,1.11,.25,dark)
 b(length/2,.16,h-.09,length,.31,.52,cream)
 b(length/2,.14,h-.68,length,.094,.36,'#b1aa9e')
 for(let j=0;j<125;j++)b((j+.5)*length/125,.22,h-.43,.25,.32,.28,cream)
 for(let i=0;i<14;i++){
  const t=(i+.5)*length/14
  if(i===7||i===8)continue
  const store=i===2||i===13
  for(const y of [2.41,6.24]){
   const entry=store&&y<3
   boulevardPane(b,t,.15,entry?1.58:y,entry?2.44:1.94,entry?3.04:2.22,cream,2)
   b(t,.27,y+1.29,2.63,.24,.41,cream)
   b(t,.4,y+1.22,.34,.45,.21,'#ddd4bc')
   for(const k of [-1,1])b(t+k*1.14,.24,y+.97,.21,.65,.24,cream)
  }
  if(i<7)b(t-1.81,.18,4.42,.25,7.01,.22,cream)
  if(i%2===0)b(t,.25,.49,1.18,.44,.07,'#333733')
 }
 shop(9.69,.55,3.76,3.85,'Рідні речі','#655684')
 shop(52.32,.55,3.76,3.63,'Щастя єсть','#97365d')
 b(31,.17,4.47,6.56,6.98,.24,'#ebe5d7')
 for(const [t,y] of [[29.14,.96],[32,4.498]]){
  b(t,.34,y+1.31,1.94,2.62,.21,dark)
  b(t,.47,y+1.34,1.65,2.32,.08,'#526776')
  b(t,.55,y+1.2,.063,2.43,.08,iron)
  b(t,.55,y+2.12,1.83,.08,.08,iron)
 }
 // Brackets under the canopy and handrails beside the lower flight.
 for(const k of [-1,1]){
  const t=29.14+1.31*k
  b(t,1.06,3.73,.064,.11,1.94,iron)
  b(t,.39,3.44,.062,.61,.062,iron)
  for(const d of [1.32,2.14,3.16])b(t,d,1.41-Math.max(0,d-1.6)*.52,.053,.91,.053,iron)
  b(t,1.12,1.86,.059,.059,1.08,iron)
  f.put(new T.BoxGeometry(.061,.061,1.89).rotateX(.48),-t,1.43,2.47,iron)
  f.solid(-t,2.01,.058,2.56)
 }
 b(29.14,1.08,3.83,3.26,.15,2.05,dark)
 for(let j=0;j<6;j++){
  const d=3.35-j*.31
  b(29.14,d/2,j*.16+.08,2.8,.16,d,'#80766b')
 }
 b(32.04,1.43,4.404,2.38,.188,2.06,iron)
 for(let j=0;j<26;j++){
  const t=40.57-(j+.5)*.29,y=(j+1)*.173
  b(t,1.43,y-.036,.305,.072,2.06,iron)
  b(t+.133,1.43,y-.092,.042,.17,2.06,dark)
 }
 for(const d of [.45,2.41]){
  for(const y of [-.16,.54,1.03]){
   b(32.04,d,4.498+y,2.39,.075,.075,iron)
   f.put(new T.BoxGeometry(8.79,.075,.075).rotateZ(.538),-36.8,2.25+y,d,'#929693')
  }
  for(let j=0;j<6;j++)b(33.03+j*1.48,d,4.98-j*.88,.074,1.14,.074,iron)
  f.solid(-35.72,d,9.72,.068)
 }
 f.solid(-30.87,1.43,.08,1.99)
 b(30.87,1.43,5.02,.08,1.09,2,iron)
 shop(32.05,2.49,4.97,2.25,'добро','#e9e3da')
 for(const t of [27.5,34.38,49.94]){
  f.put(new T.CylinderGeometry(.062,.075,h,8),-t,h/2,.45,'#777979')
  for(const y of [.42,3.42,6.42])b(t,.38,y,.19,.072,.29,iron)
 }
 for(const t of [31.03,33.02,36.8])b(t,2.37,1.08, .14,t>34?2.16:6.62,.14,iron)
}
