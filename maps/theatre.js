// Club Lane. Positive depth faces the street.
const hallAngle=-Math.atan2(-62.82,-61.1)
const hallFrame=parkFrame(535.6,173.23,hallAngle)
let theatreGround=(x,z,ground)=>ground
function theatre(){
 const base=pad
 Object.assign(cityKit,saksahanskyKit)
 for(const name of Object.keys(saksahanskyKit))facadePart(name,535.6,0,173.23,hallAngle)
 const f=hallFrame
 f.solid(42,-2.14,5.52,4.28)
 for(const s of [-1,1])f.solid(42+s*3.94,-4.27,2.18,.076)
 for(const d of [.136,1.878])f.solid(31.5,-d,11,.067)
 for(const t of [14.2,21.6,56.6,70.2])f.solid(t,-1.46,2.47,.62)
 for(const t of [9.44,18.3,53.42,65.53,79.18])f.solid(t,-1.36,1.71,1)
 for(const t of [12,31,51,73])f.solid(t,-3.15,.2,.2)
 for(const t of [32.7,52.4]){
  f.solid(t,-2.48,1.01,.22)
  letters(t===32.7?'АФІША':'РЕПЕРТУАР',.85,.22,'#28374a',...hallLabel(t,2.69,1.84))
 }
 function hallLabel(t,d,y){
  const [x,z]=f.at(t,-d)
  return [x,y,z,hallAngle+Math.PI]
 }
 const name='ТЕАТР ім. П. К. САКСАГАНСЬКОГО'
 letters(name,5.65,.43,'#704434',...hallLabel(42,4.44,6.04))
 displayedBusinesses.push([name,...f.at(42,-4.45)])
 const cs=Math.cos(hallAngle),sn=Math.sin(hallAngle)
 theatreGround=(x,z,ground)=>{
  const t=(x-535.6)*cs-(z-173.23)*sn,d=-(x-535.6)*sn-(z-173.23)*cs
  if(d<0||d>4.31)return ground
  if(t>=26&&t<37&&d>=.095&&d<=1.93)return Math.max(ground,base+1.09*(t-26)/11)
  const q=Math.abs(t-42)
  if(q<=5)return base+1.09
  if(q<7.38&&d>=1.94&&d<=4.3)return base+.934-.156*Math.floor((q-5)/.34)
  return ground
 }
}
