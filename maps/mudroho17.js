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
 const f=workshopAxis
 function shop(t,d,y,w,text,color){
  const [x,z]=f.at(-t,d)
  letters(text,w,.68,color,x,y,z,workshopAngle)
  displayedBusinesses.push([text,x,z])
 }
 const [u,v]=rings[0][0],[x,z]=rings[0][3]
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
 const west=parkFrame(u,v,-Math.atan2(rings[0][5][1]-v,rings[0][5][0]-u))
 const length=Math.hypot(u-rings[0][5][0],v-rings[0][5][1])
 for(const [t,d,y,w,label,color] of [[17,2.23,4.49,4.42,'ЮВЕЛІРНИЙ','#34588d'],[24,.69,4.75,4.35,'ОБРУЧКИ','#903b33']]){
  const [X,Z]=west.at(length-t,-d)
  letters(label,w,.66,color,X,y,Z,-Math.atan2(rings[0][5][1]-v,rings[0][5][0]-u)+Math.PI)
 }
 // Preserve the interactive stair bounds while Blender supplies both flights.
 for(const k of [-1,1])f.solid(-(29.14+1.31*k),2.01,.058,2.56)
 for(const d of [.45,2.41])f.solid(-35.72,d,9.72,.068)
 f.solid(-30.87,1.43,.08,1.99)
 shop(9.69,.55,3.76,3.85,'Рідні речі','#655684')
 shop(52.32,.55,3.76,3.63,'Щастя єсть','#97365d')
 shop(32.05,2.49,4.97,2.25,'добро','#e9e3da')
}
