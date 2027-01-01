// Winter Palace local frame. +depth points to the park, -depth to the Ros.
const palace={
 x:310.89,z:524.455,a:2.224,
 coords(x,z){
  const c=Math.cos(this.a),s=Math.sin(this.a),u=x-this.x,v=z-this.z
  return [u*c-v*s,u*s+v*c]
 },
 terrace(x,z,y){
  if(x<272||x>343||z<490||z>564)return y
  const [u,d]=this.coords(x,z)
  const blend=T.MathUtils.smoothstep(-d,0,8)*(1-T.MathUtils.smoothstep(-d,12,30))*(1-T.MathUtils.smoothstep(Math.abs(u),17,27))
  // The return beside the basement entrance stays level with the back court.
  const court=(1-T.MathUtils.smoothstep(-d,13,22))*
   (1-T.MathUtils.smoothstep(Math.abs(u),21,28))*
   T.MathUtils.smoothstep(-d+5*T.MathUtils.smoothstep(u,14,19),0,7)
  return T.MathUtils.lerp(y-2.85*blend,-3.61-.008*Math.max(0,-d-9),court)
 }
}
let palaceSteps=(x,z,y)=>y
function winterPalace(){
 const {x,z,a}=palace,base=pad,f=parkFrame(x,z,a),at=f.at
 Object.assign(cityKit,winterPalaceSite)
 cityAdditions.push(['winterGarden',x,0,z,a,1,1,true])
 f.solid(2.7,28.1,.42,.15)
 f.solid(10.7,25.7,.68,.68)
 f.solid(9.6,11.91,.64,.12)
 for(const name of ['winterWalls','winterPortico','winterStairs'])facadePart(name,x,0,z,a)
 for(const t of [-5.2,-1.74,1.74,5.2]){
  const column=new Path2D()
  column.arc(...at(t,11.87),.68,0,Math.PI*2)
  indexWall(column,[at(t,11.87)],.68)
 }
 g.save();g.scale(3,3)
 const apron=new Path2D()
 for(const [u,d] of [[-19,-8],[18,-8],[18,-2],[21.5,-2],[21.5,-14.5],[-19,-14.5]])apron.lineTo(...at(u,d))
 apron.closePath();paint(apron,'#a29a8c');g.restore()
 for(const dir of [-1,1]){
  f.solid(dir*5.58,14,2.17,1.63)
  for(let j=0;j<20;j++){
   const [u,v]=at(dir*(7.52+j*.55),12.69)
   bush(u,v,1.28+.07*Math.sin(j),1.67)
  }
  f.solid(dir*12.75,12.69,11.03,.87)
 }
 palaceSteps=(X,Z,y)=>{
  if(Math.abs(x-X)>22||Math.abs(z-Z)>22)return y
  const [t,d]=palace.coords(X,Z)
  if(Math.abs(t)>6.61||d<8.42||d>14.76)return y
  return Math.max(y,base+.73-.15*Math.max(0,1+Math.floor((d-13.24)/.38)))
 }
}

// Three-light standards in the winter photograph. Locations follow the
// mapped approach from the circular garden, not a measured lighting plan.
function palaceWalk(){
 const f=parkFrame(palace.x,palace.z,palace.a)
 const saved=pad,metal='#292c2c',brass='#a67b45'
 for(const side of [-1,1]){
  const t=6.62+side*2.35,d=31.2-side*.39
  const [x,z]=f.at(t,d)
  pad=elevation(x,z)
  const post=parkFrame(x,z,palace.a-.168)
  const shaft=(r,R,h,y,c=metal)=>post.put(new T.CylinderGeometry(r,R,h,12),0,y,0,c)
  shaft(.157,.2,.45,.18);shaft(.064,.102,2.52,1.66)
  for(const height of [.13,.43,2.49,2.77])shaft(.116,.12,.044,height,brass)
  for(const j of [-1,0,1]){
   const u=j*.56,y=j?2.91:3.26
   if(j)post.put(new T.BoxGeometry(.76,.064,.066).rotateZ(j*.55),u/2,2.65,0,metal)
   post.box(u,y-.13,0,.066,.32,.066,metal)
   post.box(u,y,0,.25,.063,.25,metal)
   post.box(u,y+.19,0,.212,.36,.212,'#f2dfb6')
   for(const a of [-1,1])for(const b of [-1,1])post.box(u+a*.113,y+.19,b*.113,.027,.39,.027,metal)
   post.put(new T.CylinderGeometry(.052,.265,.15,4).rotateY(Math.PI/4),u,y+.45,0,metal)
   post.put(new T.SphereGeometry(.044,8,5),u,y+.555,0,brass)
  }
  post.solid(0,0,.36,.36)
 }
 pad=saved
 for(const [t,d,h] of [[-12,15.2,12],[-16.4,16.3,14],[-9.2,25,11],[1.7,30,9.5],[12.2,28,8.6],[15.4,30.5,11]]){
  const [x,z]=f.at(t,d)
  if(free(x,z)&&!treeSites.some(([u,v])=>Math.hypot(u-x,v-z)<3.8))plantTree(x,z,t<0?2:1,h,d)
 }
}
