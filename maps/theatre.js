// Coordinates are the surveyed footprint. Internal divisions and heights are estimates.
function theatre(p,block){
 const cream='#e7c283',wine='#842431',stone='#806554',iron='#332c2c'
 block(-1.8,2.1,stone)
 block(.3,4.62,cream)
 block(4.92,.25,'#63544d')
 // Project the lobby division onto the long west wall.
 const [x,z]=p[0], [u,v]=p.at(-2),dx=u-x,dz=v-z
 function cut(i){
  const k=((p[i][0]-x)*dx+(p[i][1]-z)*dz)/(dx*dx+dz*dz)
  return [x+k*dx,z+k*dz]
 }
 function volume(points,y,h,color){
  const shape=new T.Shape(points.map(([a,b])=>new T.Vector2(a,-b)))
  const g=new T.ExtrudeGeometry(shape,{depth:h,bevelEnabled:false})
  batch(g.rotateX(-Math.PI/2),color,0,y,0)
 }
 const hall=[...p.slice(0,10),cut(9)],stage=[...p.slice(4,8),cut(7),cut(4)]
 volume(hall,5.17,4.3,'#c7a788')
 volume(hall,9.47,.36,stone)
 volume(stage,9.83,3.8,'#aa8b73')
 volume(stage,13.63,.37,'#534946')
 function wall(a,b){
  const l=Math.hypot(b[0]-a[0],b[1]-a[1]),s=(b[0]-a[0])/l,r=(b[1]-a[1])/l,A=-Math.atan2(r,s)
  const at=(t,d)=>[a[0]+s*t+r*d,a[1]+r*t-s*d]
  function box(t,d,y,w,h,depth,c){
   const [X,Z]=at(t,d)
   batch(new T.BoxGeometry(w,h,depth),c,X,y,Z,A)
  }
  return {l,box,at,A}
 }
 for(let i=1;i<p.length;i++){
  const {l,box}=wall(p[i-1],p[i])
  box(l/2,0,.33,l,.67,.24,stone)
  box(l/2,0,4.68,l,.18,.35,'#f8e6ce')
  box(l/2,0,5.1,l,.24,.52,stone)
  if(i>=14&&i<=19)continue
  for(let t=1;t<l;t+=4.4){
   box(t,0,2.54,.34,4.23,.38,'#f1dab9')
   if(t+3.45>=l)continue
   box(t+2.2,.09,2.5,1.66,2.6,.18,wine)
   for(const k of [-1,1])box(t+2.2+k*.38,.2,2.48,.66,2.33,.07,'#464959')
   box(t+2.2,.25,3,1.54,.08,.08,wine)
   box(t+2.2,.14,1.16,1.91,.16,.51,stone)
  }
 }
 const {l,box,at,A}=wall(p.at(-3),p.at(-2)),m=l/2
 box(m,.12,2.54,l,4.65,.26,cream)
 const [fx,fz]=at(m,.41)
 facadePart('portico',fx,0,fz,A,l/6.25)
 for(const i of [-1,0,1]){
  const t=m+i*l*.304
  box(t,.27,2.13,1.51,2.94,.18,'#704430')
  for(const d of [-1,1]){
   box(t+d*.337,.39,2.14,.616,2.74,.086,'#432d27')
   for(const [y,h] of [[1.14,.59],[2.25,1.36],[3.22,.39]])
    box(t+d*.337,.441,y,.502,h,.046,y<1.5?'#744735':'#354c5a')
   box(t+d*.104,.49,1.71,.033,.41,.09,'#dab76e')
  }
  const [x,z]=at(t,.358)
  batch(new T.CircleGeometry(.65,20,0,Math.PI).scale(1,.855,1).rotateY(Math.PI),'#354c5a',x,3.788,z,A)
 }
 box(m,.98,3.74,l+.14,.19,2.16,stone)
 const [ux,uz]=at(m,1.13)
 facadePart('marquee',ux,3.61,uz,A,l/6.18)
 const [X,Z]=at(m,2.09)
 letters('ТЕАТР ім. П. К. САКСАГАНСЬКОГО',l,.405,'#60342a',X,3.86,Z,A+Math.PI)
 displayedBusinesses.push(['ТЕАТР ім. П. К. САКСАГАНСЬКОГО',...at(m,.61)])
 box(m,1.21,-.19,l,1.68,2.52,stone)
 for(let i=0;i<5;i++)box(m,2.67+i*.36,-.45-i*.12,5,1.96,.37,'#c4b4a1')
 for(const side of [-1,1]){
  const t=m+side*2.83
  box(t,1.8,1.63,.15,3.93,.15,'#744331')
  box(t,2,3.11,.35,.55,.31,'#ffdea4')
 }
 // Sloping accessible approach, with iron uprights.
 const base=pad
 const rampLength=8.5
 const end=at(-rampLength,1.36),rise=base+.65-elevation(...end)
 for(let i=0;i<48;i++){
  const t=(i+.5)*rampLength/48,y=.65-rise*t/rampLength
  box(-t,1.36,y-.7,rampLength/48+.01,1.4,1.94,'#b7a694')
  for(const d of [.42,2.29]){
   box(-t,d,y+.91,rampLength/48+.02,.08,.08,iron)
   box(-t,d,y+.45,.035,.92,.035,iron)
  }
 }
 const [a,b]=p.at(-3),cs=Math.cos(A),sn=Math.sin(A)
 theatreGround=(x,z,ground)=>{
  const t=(x-a)*cs-(z-b)*sn,d=-(x-a)*sn-(z-b)*cs
  if(t<0&&t>=-rampLength&&d>=.39&&d<=2.33)return Math.max(ground,base+.65+rise*t/rampLength)
  if(t>=0&&t<=l&&d>=0&&d<=2.49)return base+.65
  if(Math.abs(t-m)<=2.5&&d>2.49&&d<4.29)return base+.53-.12*Math.floor((d-2.49)/.36)
  return ground
 }
 // Poster cases in the recess facing the approach.
 const side=wall(p[16],p[17])
 for(let i=0;i<2;i++){
  const t=1.32+i*2.44
  side.box(t,.14,2.33,2.18,3.05,.29,iron)
  side.box(t,.31,2.33,1.99,2.88,.08,[wine,'#28374a','#78573c','#30474a'][i])
  const [x,z]=side.at(t,.37)
  letters(['АФІША','РЕПЕРТУАР'][i],1.87,.42,iron,x,3.44,z,side.A+Math.PI)
  for(let j=0;j<5;j++){
   side.box(t,.38,2.93-j*.39,1.58-.18*(j%3),.06,.02,'#dfcdb1')
   side.box(t,.38,2.82-j*.39,1.02,.035,.02,'#b39c87')
  }
 }
}
let theatreGround=(x,z,ground)=>ground
