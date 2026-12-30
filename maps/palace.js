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
function winterPalace(block){
 const {x,z,a}=palace,h=8.84,stone='#ada698',white='#faf4e1',cream='#fff4dc',slate='#355a59',trim='#e5dcc9'
 const base=pad
 block(-5,5,'#397978');block(0,h,white);block(h,.34,slate)
 function frame(angle){
  const c=Math.cos(angle),s=Math.sin(angle)
  const at=(u,d)=>[x+c*u+s*d,z-s*u+c*d]
  function put(g,t,y,r,col){
   const [X,Z]=at(t,r)
   batch(g,col,X,y,Z,angle)
  }
  function box(t,y,r,w,b,d,col){put(new T.BoxGeometry(w,b,d),t,y,r,col)}
  return {at,put,box}
 }
 for(let side=0;side<4;side++){
  const {box}=frame(a+side*Math.PI/2),end=side%2,w=end?17.14:36.67,d=end?18.34:8.57
  const n=end?2:11
  for(const [y,b,r] of [[.28,.44,.28],[4.58,.22,.29],[8.29,.21,.33],[8.63,.32,.61],[8.87,.16,.83]]){
   box(0,y,d,w+.38,b,r,cream)
  }
  box(0,.035,d+.13,w+.28,.12,.23,'#354847')
  if(side===0)for(const dir of [-1,1]){
   box(dir*(w/2-.48),4.47,d,.71,7.85,.42,trim)
   for(let j=0;j<8;j++)box(dir*(w/2-.48),.82+j*.48,d+.13,.93,.41,.35,cream)
  }
  if(side===2||side===1){
   const metal='#343d3a'
   const door=t=>{
    box(t,-1.69,d+.051,1.26,2.38,.13,'#232927')
    box(t,-1.71,d+.137,1.08,2.24,.058,'#474540')
    box(t+.39,-1.82,d+.201,.068,.25,.085,metal)
    box(t,-2.81,d+.23,1.28,.116,.48,stone)
   }
   if(side===1)door(5.24)
   else{
    for(let j=0;j<11;j++){
     const t=(j-5)*3.24
     if([2,5,9].includes(j)){door(t);continue}
     box(t,-1.26,d+.061,1.06,1.36,.137,metal)
     box(t,-1.26,d+.14,.91,1.24,.046,'#607880')
     box(t,-1.26,d+.18,.051,1.29,.061,metal)
     box(t,-.98,d+.18,.97,.061,.061,metal)
     box(t,-1.98,d+.19,1.14,.093,.37,trim)
    }
    for(const t of [9.06,12.31]){
     box(t,3.54,d+.33,.85,.58,.64,'#aea99c')
     for(let j=-3;j<=3;j++)box(t,3.54+.062*j,d+.664,.68,.029,.03,'#555951')
    }
   }
  }
  for(let j=0;j<n;j++){
   const t=end?(j-.5)*3.66:(j-5)*3.24
   for(let k=0;k<=1;k++){
    if(!side&&!k&&j===5)continue
    const y=[-1.23,2.38,6.53][k+1],b=k===1?1.69:2.28,r=1.13
    box(t,y,d+.046,r+.14,b+.16,.105,'#675f55')
    box(t,y,d+.106,r,b,.054,'#607880')
    for(const dir of [-1,1])box(t+dir*r/2,y,d+.15,.061,b+.09,.07,cream)
    for(const dy of [-.5,.19,.5])box(t,y+b*dy,d+.15,r,.064,.071,cream)
    box(t,y-b*.155,d+.15,.062,b*.69,.077,cream)
    for(const dir of [-1,1])box(t+dir*r/6,y+b*.345,d+.15,.034,b*.31,.06,trim)
    box(t,y-b*.5-.103,d+.155,r+.29,.115,.32,stone)
   }
  }
 }
 const {box,put,at}=frame(a)
 g.save();g.scale(3,3)
 const apron=new Path2D()
 for(const [u,d] of [[-19,-8],[18,-8],[18,-2],[21.5,-2],[21.5,-14.5],[-19,-14.5]])apron.lineTo(...at(u,d))
 apron.closePath();paint(apron,'#a29a8c');g.restore()
 // Hipped roof with a longitudinal ridge.
 const mesh=[]
 const l=18.94,w=9.16,ridge=10.14
 const lo=9.14,hi=12.4
 for(const sign of [-1,1]){
  const p=[-l,lo,sign*w],q=[l,lo,sign*w],u=[ridge,hi,0],v=[-ridge,hi,0]
  for(const tri of [[p,q,u],[p,u,v],[[sign*l,lo,w],[sign*l,lo,-w],[sign*ridge,hi,0]]])
   mesh.push(...tri.flat(),...tri.reverse().flat())
 }
 const geo=new T.BufferGeometry()
 geo.setAttribute('position',new T.Float32BufferAttribute(mesh,3))
 put(geo,0,0,0,slate)
 box(0,12.41,0,20.44,.14,.21,'#304b4b')
 for(const t of [-13,-7,7,13]){
  box(t,11,-1.7,.69,3.54,.87,trim);box(t,12.79,-1.7,.86,.19,1,slate)
 }
 box(0,2.36,8.92,1.88,3.53,.61,'#533e30')
 for(const dir of [-1,1]){
  for(let j=0;j<3;j++)box(dir*.421,1.34+.85*j,9.24,.75,.79,.09,'#735340')
  box(dir*.14,2.09,9.33,.052,.56,.11,'#cead6f')
 }
 for(const t of [-5.2,-1.74,1.74,5.2]){
  put(new T.CylinderGeometry(.445,.55,6.45,24),t,4.52,11.87,white)
  box(t,.98,11.87,1.25,.56,1.25,slate)
  for(const [y,r,b] of [[1.31,.68,.16],[1.45,.59,.16],[7.54,.53,.17],[7.75,.65,.27]]){
   put(new T.CylinderGeometry(r,r,b,24),t,y,11.87,cream)
  }
  for(const dir of [-1,1]){
   put(new T.TorusGeometry(.164,.066,6,16),t+dir*.52,7.83,12.4,cream)
   put(new T.CylinderGeometry(.18,.18,.94,14).rotateX(Math.PI/2),t+dir*.52,7.83,11.87,trim)
  }
  box(t,8.04,11.87,1.5,.18,1.37,cream)
  const column=new Path2D()
  column.arc(...at(t,11.87),.68,0,Math.PI*2);indexWall(column,[at(t,11.87)],.68)
 }
 box(0,8.57,10.6,13.07,.95,4.82,white)
 box(0,9.06,10.6,13.59,.23,5.18,cream)
 const tri=new T.Shape()
 tri.moveTo(-6.76,0);tri.lineTo(6.76,0);tri.lineTo(0,2.76);tri.closePath()
 put(new T.ExtrudeGeometry(tri,{depth:7.8,bevelEnabled:false}),0,9.15,5.19,trim)
 for(const dir of [-1,1]){
  put(new T.BoxGeometry(7.51,.21,8.17).rotateZ(-dir*.388),dir*3.43,10.62,9.21,slate)
  put(new T.BoxGeometry(7.21,.17,.42).rotateZ(-dir*.388),dir*3.34,10.34,13.03,cream)
 }
 // The lyre is present in the winter view. Earlier views show a bare tympanum.
 const brass='#d29c50',ink='#303731'
 put(new T.CylinderGeometry(.78,.78,.095,40).rotateX(Math.PI/2),0,10.22,13.05,'#87493a')
 put(new T.TorusGeometry(.74,.033,8,36),0,10.22,13.13,brass)
 for(const dir of [-1,1]){
  put(new T.BoxGeometry(.061,.62,.06).rotateZ(-dir*.28),dir*.34,10.32,13.15,brass)
  put(new T.TorusGeometry(.087,.025,5,14),dir*.43,10.57,13.15,brass)
 }
 for(let i=-2;i<=2;i++)box(.094*i,10.26,13.15,.023,.55,.04,brass)
 for(const y of [9.86,10.01,10.49])box(0,y,13.15,.73,.046,.054,brass)
 // Semicircular roof lights and radiating glazing bars.
 for(const dir of [-1,1]){
  const t=dir*9.36
  put(new T.CylinderGeometry(.79,.79,2.38,24,1,false,Math.PI/2,Math.PI).rotateX(Math.PI/2),t,9.76,6.46,slate)
  put(new T.CircleGeometry(.65,24,0,Math.PI),t,9.76,7.67,'#273b3e')
  for(const angle of [-.7,0,.7])put(new T.BoxGeometry(.047,.67,.06).rotateZ(angle),t-.33*Math.sin(angle),9.76+.33*Math.cos(angle),7.69,slate)
  box(t,9.72,7.52,1.63,.105,.52,slate)
 }
 box(0,-.52,10.83,13.21,2.5,4.82,stone)
 const f=parkFrame(x,z,a)
 for(const dir of [-1,1]){
  const t=dir*4.44
  box(dir*5.58,-.12,14,2.17,1.7,1.63,stone)
  box(dir*5.58,.74,14,2.21,.13,1.71,'#797772')
  f.solid(dir*5.58,14,2.17,1.63)
  for(let i=0;i<8;i++){
   const h=1.69-.09*i
   box(t,h-.47,13.19+.23*i,.041,.94,.041,ink)
  }
  put(new T.BoxGeometry(.075,.078,1.82).rotateX(.372),t,1.4,14,ink)
  box(dir*3.22,3.96,8.84,.17,.37,.31,ink)
  box(dir*3.22,3.96,9.03,.12,.23,.09,'#f1d191')
  for(let j=0;j<20;j++){
   const [u,v]=at(dir*(7.52+j*.55),12.69)
   bush(u,v,1.28+.07*Math.sin(j),1.67)
  }
  f.solid(dir*12.75,12.69,11.03,.87)
 }
 for(let i=0;i<4;i++)box(0,-.27-i*.15,13.43+i*.38,8.96,1.7,.38,stone)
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
