// Castle Hill. Facade frames use the two different long axes of the mapped plans.
// All vertical dimensions and the rhythms of the openings are reconstructions.
let organSteps=(x,z,y)=>y
function footHeight(x,z){
 if(x>625&&x<633&&z>435&&z<444){const y=fourLevel(x,z);if(y!==null)return y}
 if(x>715&&x<738&&z>355&&z<377){const y=dorm12Level(x,z);if(y!==null)return y}
 if(x>749&&x<778&&z>299&&z<328){const y=hotel14Level(x,z);if(y!==null)return y}
 if(x>960&&x<1020&&z>65&&z<124){const y=mudroho26Level(x,z);if(y!==null)return y}
 if(x>858&&x<878&&z>141&&z<159){const h=councilLevel(x,z);if(h!==null)return h}
 if(x>326&&x<331&&z>233&&z<255&&brigadeLanding){
  const {e,level}=brigadeLanding
  const t=(x-e.x)*e.dx+(z-e.z)*e.dz,d=(x-e.x)*e.dz-(z-e.z)*e.dx
  if(d>=0&&d<=3.15&&Math.min(Math.abs(t-4.04),Math.abs(t-18.08))<1.58)
   return Math.max(elevation(x,z),level+.116+.105*(d<=2.07?2:d<=2.61?1:0))
 }
 if(x>980&&x<1001&&z>13&&z<31){const y=choralFloor(x,z);if(y!=null)return y}
 if(x>677&&x<708&&z>-32&&z<10){const y=cornerSevenFloor(x,z);if(y!=null)return y}
 if(x>242&&x<279&&z>684&&z<711){
  const c=Math.cos(georgeAxis),s=Math.sin(georgeAxis)
  const t=(x-279.69)*c-(z-687.35)*s,d=(x-279.69)*s+(z-687.35)*c
  if(Math.abs(t)<=1.79&&d>=10.15&&d<=11.86)
   return georgeBase+.15+.137*Math.min(2,Math.floor((11.86-d)/.32))
  const radius=Math.max(Math.abs(t+14.4),Math.abs(d-25.4))
  if(radius<2.8)return statueBase+.144*(1+Math.min(2,Math.floor((2.8-radius)/.38)))
 }
 if(x>338&&x<378&&z>622&&z<665){
  const level=museumFloor(x,z)
  if(level!=null)return Math.max(level,elevation(x,z))
 }
 if(x>=983&&x<=1028&&z>204&&z<248){
  const y=dynCourtHeight(x,z)
  if(y!=null)return y
 }
 if(x>854&&x<864&&z>347&&z<357){const y=memorialFloor(x,z);if(y!==null)return y}
 if(x>894&&x<908&&z>75&&z<89){const y=workshopSteps(x,z);if(y!==null)return y}
 if(x>969&&x<979&&z>172&&z<181){const y=calypsoSteps(x,z);if(y!==null)return y}
 if(x>936&&x<941){const y=ceremonySteps(x,z);if(y!==null)return y}
 if(x>725&&x<827&&z>5&&z<107){const y=marketFloor(x,z);if(y!==null)return y}
 if(x>700&&x<734&&z>922){const deck=millHeight(x,z);if(deck!==null)return deck}
 for(const [u,v,a,w] of cathedralFronts){
  const d=(x-u)*Math.sin(a)+(z-v)*Math.cos(a)
  if(d>=0&&d<=5.9&&Math.abs((x-u)*Math.cos(a)-(z-v)*Math.sin(a))<w/2+.5)
   return cathedralBase+.16*Math.min(7,1+Math.floor((5.9-d)/.315))
 }
 const landing=squareLanding(x,z)
 if(landing!==null)return landing
 return hotelSteps(x,z,palaceSteps(x,z,campusSteps(x,z,organSteps(x,z,theatreGround(x,z,elevation(x,z))))))
}
function hillChurch(id,block,points){
 const georgian=id===371484184
 const white='#fff4dc',lime='#faf4e1',brick='#994f35',green='#436b60',gold='#d6a343'
 const dark='#24313a',grey='#797569',cap='#55605e'
 const frame=churchFrame
 block(-2,2.54,grey)
 if(georgian)return georgeChurch(block,white,lime,gold)
 block(.54,13.8,lime);block(14.34,.42,white);block(14.76,.49,green)
 const x=345.8,z=698.2,a=2.269
 const {box,put,drum,vault,cross}=frame(x,z,a)
 drum(0,17.78,0,7.77,6.17,white)
 for(let i=0;i<20;i++){
  const f=frame(x,z,i*Math.PI/10)
  f.box(0,18.72,7.73,.86,3.27,.21,dark)
  f.box(1.09,18.72,7.7,.28,4.12,.24,lime)
 }
 drum(0,20.7,0,8.22,.43,cap)
 vault(0,20.89,0,8.16,5.63,green)
 drum(0,27.23,0,1.31,1.67,white,8)
 for(let i=0;i<8;i++){
  const u=i*Math.PI/4
  frame(x,z,u).arch(0,26.49,1.24,.27,.87,dark)
 }
 drum(0,28.09,0,1.45,.17,white,8)
 put(new T.ConeGeometry(1.43,.95,8),green,0,28.64,0)
 cross(0,29.52,0,.48)
 // Front elevation in the two photographs linked in review/architecture.md.
 // Shallow bell chamber roofs, corner pilasters and through openings.
 for(const side of [-1,1]){
  const t=side*9.18
  box(t,16.36,16.16,5.84,4.0,5.9,lime)
  const opening=new T.Shape()
  opening.moveTo(-2.92,0);opening.lineTo(-1.12,0);opening.lineTo(-1.12,2.21)
  opening.absarc(0,2.21,1.12,Math.PI,0,true)
  opening.lineTo(1.12,0);opening.lineTo(2.92,0);opening.lineTo(2.92,4.21);opening.lineTo(-2.92,4.21);opening.closePath()
  for(const y of [14.54,22.45,22.74])box(t,y,16.16,6.28,.27,6.34,white)
  for(let i=0;i<4;i++){
   const f=frame(x+t*Math.cos(a)+16.16*Math.sin(a),z-t*Math.sin(a)+16.16*Math.cos(a),a+i*Math.PI/2)
   f.put(new T.ExtrudeGeometry(opening,{depth:.53,bevelEnabled:false,curveSegments:12}),lime,0,18.27,2.4)
   f.rim(0,20.48,2.98,1.21,.13,white)
   for(const u of [-2,2]){
    f.box(u,20.29,2.99,.48,4.09,.4,white)
    f.box(u,22.04,3.04,.76,.29,.58,white)
   }
  }
  put(new T.CylinderGeometry(3.21,4.24,.63,4),green,t,23.16,16.16,Math.PI/4)
  drum(t,23.88,16.16,.047,1.26,cap,8)
  if(side>0){
   drum(t,20.18,16.16,.056,3.45,dark,8)
   put(new T.CylinderGeometry(.34,.75,.93,16),'#514632',t,19.83,16.16)
   drum(t,19.36,16.16,.81,.11,'#645a47',16)
  }
  // Upper rectangular window on each side of the portico.
  const u=side*7.58
  box(u,10.06,19.4,1.63,3.08,.24,'#c4bca7')
  box(u,10.06,19.55,1.39,2.76,.11,dark)
  for(let i=-1;i<=1;i++)box(u,10.06+i*.68,19.63,1.39,.06,.08,'#141e22')
  box(u,10.06,19.64,.077,2.8,.08,'#161c21')
  box(u,8.6,19.66,1.88,.17,.48,white)
 }
 // The projecting transept and curved apse need separate exterior normals.
 const winding=Math.sign(points.slice(1).reduce((sum,[u,v],i)=>sum+points[i][0]*v-points[i][1]*u,0))
 for(let i=1;i<points.length;i++){
  const [u,v]=points[i-1],[r,s]=points[i],len=Math.hypot(u-r,v-s)
  if(len<2.26)continue
  const X=(u+r)/2,Z=(v+s)/2
  const f=frame(X,Z,Math.atan2(winding*(s-v),winding*(u-r)))
  f.box(0,1.56,0,len+.18,.36,.48,white)
  f.box(0,13.46,0,len+.24,.35,.64,white)
  f.box(0,14.18,0,len+.46,.43,.93,white)
  if((X-x)*Math.sin(a)+(Z-z)*Math.cos(a)>16.8)continue
  const n=Math.max(1,Math.floor(len/3.67))
  for(let j=0;j<n;j++){
   const t=len*((j+.5)/n-.5),w=Math.min(1.09,len/n*.27)
   f.arch(t,3.37,.02,w,5.63,dark)
   f.rim(t,9,.17,w+.09,.15,white)
   for(const side of [-1,1]){
    f.box(t+side*(w+.09),6.2,.11,.21,5.7,.3,white)
    f.box(t+side*w*.36,6.36,.22,.045,5.94,.07,'#b1aa94')
   }
   for(let j=0;j<6;j++)f.box(t,4+j,.22,2*w,.05,.08,'#b1aa94')
   f.box(t,3.26,.14,w*2+.62,.25,.56,white)
  }
  if(len>6)for(const dir of [-1,1]){
   const t=dir*(len/2-.44)
   f.box(t,7.36,.15,.68,11.87,.49,white)
   f.box(t,13.08,.22,1.03,.47,.77,white)
  }
 }
 const cs=Math.cos(a),sn=Math.sin(a),base=pad
 const approach=elevation(x+24.6*sn,z+24.6*cs)
 const risers=Math.max(1,Math.ceil((base+1.02-approach)/.18))
 const rise=(base+1.02-approach)/risers
 const run=2.14/risers
 for(let j=0;j<risers;j++){
  const y=1.02-rise*j
  box(0,y-1.14,22.46+(j+.5)*run,13.2,2.28,run+.008,grey)
 }
 box(0,-.12,20.87,13.2,2.28,3.18,grey)
 organSteps=(X,Z,ground)=>{
  const t=(X-x)*cs-(Z-z)*sn,d=(X-x)*sn+(Z-z)*cs
  if(Math.abs(t)>6.6||d<19.28||d>=24.6)return organApproach.floor(X,Z,ground)
  return Math.max(ground,base+1.02-rise*Math.max(0,Math.floor((d-22.46)/run)))
 }
 organForecourt()
 // OSM 6180835742 falls within the right leaf of the axial doorway.
 const doorT=0
 const wood='#462f23',bead='#b9b29f'
 box(doorT,2.91,19.51,2.84,3.86,.34,wood)
 for(const d of [-1,1]){
  const t=doorT+d*.61
  box(t,2.87,19.71,1.18,3.55,.09,'#634532')
  for(const y of [1.71,2.81,3.91]){
   box(t,y,19.77,.96,.94,.06,wood)
   box(t,y,19.81,.83,.8,.046,'#573b2c')
  }
  box(doorT+d*.14,2.56,19.87,.048,.42,.074,gold)
  box(doorT+d*1.52,2.97,19.63,.19,3.98,.48,white)
  put(new T.BoxGeometry(1.93,.14,1.24).rotateZ(-d*.31),green,doorT+d*.9,5.09,19.93)
 }
 box(doorT,4.87,19.76,3.66,.19,.95,white)
 const front=frame(x,z,a)
 front.arch(0,8.95,19.37,2.17,.04,dark)
 front.rim(0,8.99,19.65,2.31,.16,white)
 for(let i=-2;i<=2;i++){
  const t=i*.72,H=Math.sqrt(2.17**2-t*t)
  box(t,8.98+H*.5,19.59,.074,H,.09,'#121d20')
 }
 for(const v of [.52,1.06,1.6])box(0,8.99+v,19.59,2*Math.sqrt(2.17**2-v*v),.072,.09,'#121d20')
 box(0,8.89,19.6,4.98,.18,.62,white)
 box(0,8.03,19.38,16.99,.17,.35,bead)
 box(0,8.14,19.43,17,.14,.42,white)
 for(const t of [-5.4,-2.75,2.75,5.4]){
  for(let i=0;i<10;i++){
   const u=i*Math.PI/5
   put(new T.SphereGeometry(.14,6,5).scale(1,2.08,1),white,t+.61*Math.cos(u),12.65,22.26+.61*Math.sin(u))
  }
  const pillar=new Path2D()
  pillar.arc(x+t*cs+22.26*sn,z-t*sn+22.26*cs,.74,0,Math.PI*2)
  indexWall(pillar,[[x+t*cs+22.26*sn,z-t*sn+22.26*cs]],.74)
  put(new T.CylinderGeometry(.54,.69,11.8,24),white,t,7,22.26)
  for(const [y,r,h] of [[1.24,.91,.56],[1.68,.78,.28],[12.32,.69,.27],[12.78,.81,.62],[13.17,.98,.17]])
   drum(t,y,22.26,r,h,white)
 }
 for(let i=-10;i<=10;i++)box(i*.64,14.16,23.96,.28,.33,.32,white)
 for(const d of [-1,1])for(let i=0;i<8;i++){
  const u=.53+i*.82
  box(u*d,17.4-u*.446,23.99,.29,.26,.26,white)
 }
 box(0,13.86,21.2,13.7,1.22,5.31,white)
 box(0,14.56,21.2,14.28,.27,5.71,white)
 const pediment=new T.Shape()
 pediment.moveTo(-7,0);pediment.lineTo(7,0);pediment.lineTo(0,3.12);pediment.closePath()
 put(new T.ExtrudeGeometry(pediment,{depth:5.52,bevelEnabled:false}),lime,0,14.68,18.42)
 for(const dir of [-1,1]){
  put(new T.BoxGeometry(7.98,.32,5.95).rotateZ(-dir*.42),green,dir*3.54,16.31,21.21)
  put(new T.BoxGeometry(7.55,.18,.36).rotateZ(-dir*.42),white,dir*3.45,16,24)
 }
}

// The street elevation and roof lights follow the corner photographs.
// The west and courtyard elevations are inferred from the mapped footprint.
const museumAngle=Math.atan2(25.9,28.5)
const museumFrame=parkFrame(336.29,646.43,museumAngle)
let museumFloor=()=>null
function hillMuseum(points,block){
 const {at,box,put,solid}=museumFrame
 const render='#ece9dd',white='#f6f5ee',base='#a58c77',metal='#5c676c',glass='#334856'
 block(-2,2.77,base)
 block(.77,10.95,render)
 block(11.72,.21,metal)
 // Set back the upper hall from the two sloping roof strips.
 box(19.8,13.55,-16.94,28.52,3.55,24.94,white)
 box(19.8,15.42,-16.94,28.87,.23,25.22,metal)
 for(const [x,z,width,depth] of [[11.7,-2.16,23.5,4.35],[2.67,-16.9,5.46,25.3]]){
  const across=width>depth,run=across?depth:width
  const incline=Math.atan2(3.43,run),span=Math.hypot(run,3.43)
  const n=Math.ceil((across?width:depth)/1.92),step=(across?width:depth)/n
  for(let i=0;i<n;i++){
   const off=(i+.5-n/2)*step
   const sheet=new T.BoxGeometry(across?step:span,.13,across?span:step)
   if(across)sheet.rotateX(incline)
   else sheet.rotateZ(incline)
   put(sheet,x+(across?off:0),13.65,z+(across?0:off),i%3?'#acb8bb':'#b9c3c4')
   const rib=new T.BoxGeometry(across?.052:span,.13,across?span:.052)
   if(across)rib.rotateX(incline)
   else rib.rotateZ(incline)
   put(rib,x+(across?off-step/2:0),13.76,z+(across?0:off-step/2),metal)
  }
 }
 const end=new T.Shape()
 end.moveTo(0,0);end.lineTo(4.4,0);end.lineTo(4.4,3.47);end.closePath()
 put(new T.ExtrudeGeometry(end,{depth:.13,bevelEnabled:false}).rotateY(Math.PI/2),23.31,11.91,0,render)
 // High glazing behind the lower drum. No street windows in the exhibition wall.
 box(28.2,13.17,-4.32,9.5,2.84,.3,glass)
 for(let i=0;i<=7;i++)box(23.62+i*1.32,13.17,-4.13,.066,2.91,.083,metal)
 box(28.36,14.97,-4.29,9.92,.93,.54,white)
 box(11.68,11.76,.11,23.4,.31,.52,metal)
 box(11.7,6.12,.025,23.34,10.92,.08,'#e1ddcb')
 for(let j=0;j<12;j++)box(.54+j*1.98,6.09,.075,.025,10.93,.017,'#cbc7ba')
 // Curved terminal wall and the strip of clerestory glazing along the return.
 box(36.06,13.71,-14.08,4.91,3.64,22.87,white)
 box(38.56,14.26,-14.2,.09,1.58,20.72,glass)
 for(let j=0;j<=13;j++)box(38.62,14.26,-3.87-j*1.59,.07,1.63,.064,metal)
 const drum=(t,d,r,y,H,col)=>put(new T.CylinderGeometry(r,r,H,48),t,y+H/2,d,col)
 drum(35.19,-1.69,3.61,-.94,16.58,white)
 drum(35.19,-1.69,3.67,15.64,.11,metal)
 const arc=new Path2D(),center=at(35.19,-1.69)
 arc.arc(...center,3.61,0,Math.PI*2);indexWall(arc,[center],3.61)
 // Four dark ribbons recessed between the white spandrels above the vestibule.
 const door=28.74
 drum(door,-.86,3.96,3.22,9.26,white)
 for(let i=0;i<4;i++){
  const y=4.27+i*1.9
  drum(door,-.86,4.009,y,.83,glass)
  for(let j=-4;j<=4;j++){
   const a=j*.276
   box(door+4.02*Math.sin(a),y+.416,-.86+4.02*Math.cos(a),.048,.86,.05,metal)
  }
  drum(door,-.86,4.054,y,.057,metal)
 }
 box(door,1.61,.39,6.7,3.24,.91,white)
 solid(door,.41,6.7,.86)
 box(door,1.54,.87,4.74,2.91,.16,glass)
 for(let j=-3;j<=3;j++)box(door+j*.77,1.58,.99,.063,2.94,.13,white)
 for(const y of [.23,2.49,2.94])box(door,y,1,4.73,.078,.13,white)
 for(const d of [-1,1])box(door+d*.11,1.28,1.09,.041,.5,.08,'#c9b380')
 box(door,3.21,1.57,8.26,.19,3.53,metal)
 for(let i=0;i<8;i++)box(door+(i-3.5)*.98,3.078,1.82,.05,.083,2.98,white)
 for(const d of [-1,1]){
  box(door+1.97*d,.66,1.02,.58,.55,.09,'#c7c7bb')
  box(door+1.97*d,1.25,1.02,.58,.55,.09,'#879896')
  box(door+d*.77,1.32,1.056,.087,2.39,.075,white)
 }
 box(door,.042,1.64,6.47,.16,1.75,'#b3aea2')
 // Narrow service lights on the unphotographed rear elevations.
 for(const i of [1,3,6]){
  const [x,z]=points[i-1],[u,v]=points[i],len=Math.hypot(u-x,v-z)
  const rear=parkFrame(x,z,-Math.atan2(v-z,u-x))
  for(let j=2;j<len-1.6;j+=3.21){
   rear.box(j,9.4,-.08,2.16,1.31,.16,glass)
   rear.box(j,9.4,-.18,.058,1.34,.08,white)
   rear.box(j,8.7,-.21,2.42,.12,.49,white)
  }
 }
 batch(new T.CylinderGeometry(2.69,2.69,12.58,32),render,342.47,5.68,593.35)
 // OSM 98649874 follows the descending pavement parallel to the street.
 const levels=[],run=16/6,fall=.078
 for(let i=0;i<6;i++){
  const t=-5+(i+.5)*run
  const y=Math.max(...[-1,0,1].map(k=>elevation(...at(t+k*run/2,13.07))))+.023-.95*fall
  levels.push(y)
  // Shear the top and underside together to preserve vertical risers.
  for(const [u,w,H,col] of [[t,run,.78,'#978f81'],[t+run/2-.038,.077,.066,'#bfb5a4']]){
   const g=new T.BoxGeometry(w,H,1.9),p=g.attributes.position
   for(let j=0;j<p.count;j++)p.setY(j,p.getY(j)+fall*p.getZ(j))
   put(g,u,y-pad-H/2+(u===t?0:.003),12.12,col)
  }
 }
 const floor=pad+.122
 museumFloor=(X,Z)=>{
  const c=Math.cos(museumAngle),s=Math.sin(museumAngle)
  const t=(X-336.29)*c-(Z-646.43)*s,d=(X-336.29)*s+(Z-646.43)*c
  if(t>=-5&&t<11&&d>=11.17&&d<=13.07)return levels[Math.floor((t+5)/run)]+fall*(d-12.12)
  if(Math.abs(t-door)<3.235&&d>=.765&&d<=2.515)return floor
  return null
 }
 // A stepped white balustrade follows the descending pavement.
 const iron='#42494a',stone='#897b6c'
 for(let i=0;i<8;i++){
  const t=-1.24+3.38*i,d=9.95+t*.045
  const y=elevation(...at(t,d))-pad
  solid(t,d,3.37,.37)
  box(t,y-.21,d,3.37,.83,.44,stone)
  box(t,y+.26,d,3.37,.15,.46,white)
  box(t,y+1.09,d,3.38,.14,.41,white)
  box(t-1.6,y+.69,d,.31,1.22,.42,white)
  box(t-1.6,y+1.34,d,.44,.11,.52,white)
  for(let j=0;j<10;j++){
   const u=t-1.3+j*.294
   put(new T.CylinderGeometry(.076,.097,.76,8),u,y+.68,d,white)
   put(new T.CylinderGeometry(.119,.078,.2,8),u,y+.89,d,white)
  }
 }
 const endY=elevation(...at(24.1,11))-pad
 box(24.1,endY+.61,11,.47,1.58,.47,white)
 solid(24.1,11,.47,.47)
 // Low fieldstone wall and iron fence to the right of the entrance.
 for(let i=0;i<5;i++){
  const t=33.65+i*2.9,d=12.8+(t-33)*.08
  const y=elevation(...at(t,d))-pad
  solid(t,d,2.9,.54)
  box(t,y+.21,d,2.91,1.68,.54,'#696156')
  for(let r=0;r<5;r++){
   const n=5+(i+r)%2,w=2.9/n
   for(let j=0;j<n;j++)
    box(t-1.45+(j+.5)*w,y+.91-r*.27,d+.29,w-.021,.25,.12,
     ['#837666','#938779','#71685f','#84796d','#756754'][(j*3+i+r*2)%5])
  }
  box(t,y+1.09,d,2.94,.13,.69,white)
  box(t,y+1.53,d,2.92,.048,.06,iron)
  for(let j=0;j<19;j++)box(t+(j-9)*.153,y+1.43,d,.026,.64,.03,iron)
 }
 // Entry lights stand clear of both approaches.
 for(const t of [24.5,32.4]){
  const d=5.1,y=elevation(...at(t,d))-pad
  put(new T.CylinderGeometry(.045,.079,4.14,10),t,y+2.07,d,iron)
  put(new T.CylinderGeometry(.29,.16,.63,6),t,y+4.38,d,'#d9cdb6')
  put(new T.ConeGeometry(.38,.34,6),t,y+4.86,d,iron)
  solid(t,d,.16,.16)
 }
 for(const [t,h,k] of [[4,10.8,0],[12.2,10.7,2],[15.1,11.3,2],[18,10.4,2]]){
  const [X,Z]=at(t,3.38)
  plantTree(X,Z,k,h,t*.84)
 }

}
 function churchFrame(x,z,a){
  const gold='#d6a343',cap='#55605e'
  const c=Math.cos(a),s=Math.sin(a)
  function put(g,col,t,y,d,r=0){batch(g,col,x+t*c+d*s,y,z-t*s+d*c,a+r)}
  function box(t,y,d,w,h,b,col){put(new T.BoxGeometry(w,h,b),col,t,y,d)}
  function drum(t,y,d,r,h,col,n=32){put(new T.CylinderGeometry(r,r,h,n),col,t,y,d)}
  function arch(t,y,d,r,height,col,depth=.15){
   const shape=new T.Shape()
   shape.moveTo(-r,0);shape.lineTo(r,0);shape.lineTo(r,height)
   shape.absarc(0,height,r,0,Math.PI,false);shape.closePath()
   put(new T.ExtrudeGeometry(shape,{depth,bevelEnabled:false,curveSegments:12}),col,t,y,d)
  }
  function rim(t,y,d,r,width,col){
   put(new T.TorusGeometry(r,width,6,24,Math.PI),col,t,y,d)
  }
  function cross(t,y,d,k){
   box(t,y,d,.15*k,2.4*k,.15*k,gold)
   box(t,y+.31*k,d,1.42*k,.14*k,.14*k,gold)
  }
  function vault(t,y,d,r,h,col){
   put(new T.SphereGeometry(r,36,16,0,Math.PI*2,0,Math.PI*.5).scale(1,h/r,1),col,t,y,d)
   for(let i=0;i<16;i++){
    const rib=new T.TorusGeometry(r,.046,5,16,Math.PI/2).scale(1,h/r,1)
    put(rib,col===gold?'#b98431':cap,t,y,d,i*Math.PI/8)
   }
  }
  return {put,box,drum,arch,rim,cross,vault}
 }

// Cathedral precinct. Each portico is centred on its surveyed end wall.
let cathedralBase
const cathedralFronts=[[701.644,513.113,-1.005,16,4],[741.76,488.15,2.576,15.9,4],[736.61,515.4,.563,15.4,6]]
function cathedralBody(id,points,block){
 const main=id===95928875,h=main?14.3:9.6
 if(main)cathedralBase=pad
 block(-2,3.04,'#92877c')
 block(1.04,h-1.04,'#f5ecd8')
 block(h,.29,'#536862')
 for(let i=1;i<points.length;i++){
  const [x,z]=points[i-1],[u,v]=points[i],w=Math.hypot(u-x,v-z)
  const {box,arch,rim}=churchFrame((x+u)/2,(z+v)/2,Math.atan2(z-v,u-x))
  for(const [y,b,d] of [[1.06,.22,.46],[h-.95,.17,.4],[h-.28,.48,.72],[h,.14,.94]])box(0,y,0,w+.15,b,d,'#fff7e6')
  if(w<2.5)continue
  const n=Math.max(1,Math.round(w/4))
  for(let j=0;j<n;j++){
   const t=w*((j+.5)/n-.5),r=Math.min(.91,w/n*.26),base=main?3.5:2.1,d=main?5.3:3.85
   arch(t,base,.01,r,d,'#324048')
   rim(t,base+d,.13,r,.14,'#fff9e9')
   for(const k of [-1,0,1])box(t+k*r,base+d/2,.15,k?.24:.066,d,.21,k?'#fff9e9':'#a19680')
   for(const f of [.33,.66,1])box(t,base+d*f,.17,2*r,.075,.09,'#b3a68e')
   box(t,base,.16,2*r+.57,.21,.46,'#fffae9')
  }
 }
}
function cathedralCrown(){
 const x=725.65,z=497.65,a=.563
 const {put,drum,vault,cross}=churchFrame(x,z,a)
 const white='#fff6e3',metal='#4b7169'
 for(const s of [-1,1]){
  put(new T.BoxGeometry(47,.28,8.89).rotateX(s*.393),metal,-4.15,15.99,s*4.05)
  put(new T.BoxGeometry(8.42,.27,39.6).rotateZ(-s*.393),metal,s*3.86,15.97,1.07)
 }
 drum(0,16.3,0,8.4,4.2,white)
 drum(0,23.85,0,7.77,11.1,'#eee4ce')
 for(const y of [18.4,19,27.7,28.9,29.4])drum(0,y,0,8.24,.39,white)
 for(let i=0;i<16;i++){
  const b=i*Math.PI/8
  const f=churchFrame(x+7.72*Math.sin(b),z+7.72*Math.cos(b),b)
  f.arch(0,20,0,.79,5.55,'#263b47')
  f.rim(0,25.55,.14,.79,.13,white)
  for(const k of [-1,0,1])f.box(k*.79,22.77,.16,k?.19:.075,5.55,.18,white)
  for(let j=1;j<=4;j++)f.box(0,20+j*1.38,.16,1.58,.08,.08,white)
  f.drum(1.49,23.35,-.12,.28,8.5,white,10)
 }
 vault(0,29.55,0,8.42,6.45,metal)
 drum(0,36.8,0,.56,1.65,'#bf9035')
 cross(0,38.8,0,1)
}

// St Nicholas. The OSM rectangle covers both surviving rooms.
// Division, colours and vertical dimensions are estimates.
function nicholasChurch(block){
 const a=.473,x=757.6,z=477.7,c=Math.cos(a),s=Math.sin(a)
 const lime='#faf4e1',trim='#fff4dc',tin='#48695f',base='#938776'
 const f=churchFrame(x,z,a)
 block(-1.6,2.1,base);block(.5,5.1,lime)
 function room(d,depth,h){
  f.box(0,(5.6+h)/2,d,15.65,h-5.6,depth,lime)
  for(const [dy,w,b] of [[-.51,.14,.27],[-.21,.19,.47],[0,.16,.69]])f.box(0,h+dy,d,15.65+b,w,depth+b,trim)
  const half=depth/2+.39,rise=half*.46,len=Math.hypot(half,rise)
  const g=new T.Shape()
  g.moveTo(-half,0);g.lineTo(half,0);g.lineTo(0,rise);g.closePath()
  f.put(new T.ExtrudeGeometry(g,{bevelEnabled:false,depth:15.65}),lime,-7.825,h,d,Math.PI/2)
  for(const side of [-1,1]){
   const y=h+rise/2+.1,t=d+half*.5*side
   const slope=-side*Math.atan(.46)
   f.put(new T.BoxGeometry(16.63,.18,len+.1).rotateX(-slope),tin,0,y,t)
   for(let i=-13;i<=13;i++)f.put(new T.BoxGeometry(.035,.058,len).rotateX(-slope),'#719083',i*.617,y+.107,t)
  }
  f.put(new T.CylinderGeometry(.13,.13,16.75,10).rotateZ(Math.PI/2),tin,0,h+rise+.12,d)
 }
 room(-5.3,4.76,5.84);room(2.38,10.6,7.13)
 function window(q,t){
  q.arch(t,1.58,.025,.91,2.86,'#354c5a')
  q.rim(t,4.44,.15,1.02,.16,trim)
  for(const k of [-1,1])q.box(t+k*1.03,3,.14,.28,2.88,.32,trim)
  for(let i=-2;i<=2;i++)q.box(t+i*.32,3.21,.195,.044,3.3,.055,'#55584f')
  for(let j=0;j<5;j++)q.box(t,1.96+j*.62,.2,1.8,.046,.057,'#565b58')
  q.box(t,1.49,.21,2.56,.19,.54,trim)
 }
 const north=churchFrame(x-s*7.68,z-c*7.68,a+Math.PI)
 for(const t of [-7.36,-2.45,2.45,7.36]){
  north.box(t,2.88,.055,.59,4.87,.28,trim)
  north.box(t,.66,.09,.8,.25,.4,trim)
 }
 for(const [q,w] of [[north,15.65],[churchFrame(x-c*7.83,z+s*7.83,a-Math.PI/2),15.36]]){
  q.box(0,.49,.055,w,.11,.23,base)
  q.box(0,.035,.21,w+.32,.105,.52,'#807c73')
 }
 north.put(new T.CylinderGeometry(.094,.094,16.56,10).rotateZ(Math.PI/2),'#606662',0,5.84,.44)
 for(const t of [-6.91,6.91]){
  north.drum(t,3.04,.23,.087,5.44,'#707672',10)
  for(const y of [.48,2.92,5.47])north.drum(t,y,.23,.109,.074,'#474e4c',10)
  north.put(new T.CylinderGeometry(.09,.09,.37,10).rotateX(-.82),'#707672',t,.24,.35)
 }
 const south=churchFrame(x+s*7.68,z+c*7.68,a)
 for(const t of [-4.86,0,4.86])window(south,t)
 for(const t of [-7.36,-2.45,2.45,7.36]){
  south.box(t,3.41,.05,.67,6.06,.29,trim)
  for(const y of [.66,6.3])south.box(t,y,.1,.91,.26,.4,trim)
 }
 const west=churchFrame(x-c*7.83,z+s*7.83,a-Math.PI/2)
 for(const t of [-5.3,2.38]){
  west.arch(t,.06,.02,1.12,2.67,'#322b23')
  west.rim(t,2.73,.19,1.23,.16,trim)
  for(const k of [-1,1]){
   west.box(t+k*.51,1.36,.2,.99,2.58,.13,'#604536')
   for(let j=0;j<3;j++)west.box(t+k*.51,.52+j*.82,.28,.79,.64,.06,'#47342a')
   west.box(t+k*1.43,2.11,.16,.44,4.22,.42,trim)
   west.box(t+k*1.43,4.14,.2,.7,.25,.53,trim)
   west.box(t+k*.16,1.21,.38,.07,.29,.12,'#ba944a')
  }
  west.box(t,4.36,.2,3.94,.19,.66,trim)
 }
 const crest=new T.Shape()
 crest.moveTo(-2,0);crest.bezierCurveTo(-.78,.09,-1.03,1.38,0,1.38)
 crest.bezierCurveTo(1.03,1.38,.78,.09,2,0);crest.closePath()
 west.put(new T.ExtrudeGeometry(crest,{depth:.38,bevelEnabled:false}),trim,-5.3,4.44,.01)
 west.cross(-5.3,5.03,.46,.39)
 const east=churchFrame(x+c*7.83,z-s*7.83,a+Math.PI/2)
 for(const t of [-5.7,-2.38,.94,5.3])window(east,t)
 for(const i of [-1,0,1]){
  const t=2.38+3.36*i,y=i?8.41:9.94,k=i?.77:1
  f.drum(6.6,y-.16,t,.73*k,1.83,trim,12)
  f.drum(6.6,y+.73,t,.82*k,.19,tin,12)
  const profile=[[.46,0],[.8,.25],[.94,.65],[.83,1.02],[.47,1.36],[.14,1.72],[.04,2]]
  f.put(new T.LatheGeometry(profile.map(([r,h])=>new T.Vector2(r*k,h*k)),24),tin,6.6,y+.8,t)
  f.cross(6.6,y+.8+2.55*k,t,.52*k)
 }
}

// Fence and split stairs seen in the frontal photographs. Open gate for play.
function organForecourt(){
 const {x,z,a,at,top,landing}=organApproach
 const f=parkFrame(x,z,a),stone='#999083',iron='#343534',chalk='#ede9d9'
 const box=(t,y,d,w,h,b,col)=>f.box(t,y-pad,d,w,h,b,col)
 let seed=500495994
 const sample=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296)
 const rock=['#907d69','#706459','#897862','#786756','#83796c','#63594e','#776d60']
 function flight(t,d,w,run,count,y,h){
  for(let i=0;i<count;i++){
   const depth=d+run*(i+.5),level=y+.025-i*h
   box(t,level-.65,depth,w,1.3,run+.002,stone)
   box(t,level-.022,depth+run*.5,w,.044,.052,'#c7bfad')
  }
 }
 box(0,top-.475,-1.4,7.1,1,2.8,stone)
 flight(0,0,7.1,4.6/6,6,top,.16)
 box(.34,landing-.475,13.3,14.08,1,2.6,stone)
 for(const dir of [-1,1]){
  flight(.34+4.8*dir,14.6,4.48,4.1/8,8,landing,.15)
  const t=dir*2.08
  f.solid(t,0,.78,.85)
  for(const [h,w,H,col] of [[1.14,.77,3.54,chalk],[2.94,.97,.16,stone],[3.07,1.02,.1,chalk],[3.18,.88,.12,'#73573d'],[3.43,.22,.46,iron],[3.77,.35,.48,'#eed298'],[4.04,.47,.09,iron]])
   box(t,top+h,0,w,H,w,col)
  for(const e of [-1,1])box(t+e*.17,top+3.77,.17,.035,.5,.035,iron)
  const length=dir<0?22:12.45,start=2.46
  f.solid(dir*(start+length/2),0,length,.49)
  const blocks=Math.ceil(length/4.3)
  for(let j=0;j<blocks;j++){
   const w=length/blocks,u=dir*(start+w*(j+.5))
   box(u,top-.54,0,w,2.38,.54,'#736352')
   let crown=top+.6
   for(const H of [.24,.33,.28,.36,.25]){
    let start=-w/2
    while(start<w/2-.001){
     const end=w/2-start<.98?w/2:start+.33+sample()*.52
     box(u+(start+end)/2,crown-H/2,.27+sample()*.032,end-start-.016,H-.016,.111,rock[Math.floor(sample()*rock.length)])
     start=end
    }
    crown-=H
   }
   box(u,top+.67,0,w,.12,.68,stone)
   for(const h of [.84,2.01])box(u,top+h,0,w,.053,.065,iron)
   const bars=Math.ceil(w/.15)
   for(let k=0;k<bars;k++)box(u+w*((k+.5)/bars-.5),top+1.46,0,.029,1.62,.029,iron)
   const post=u+dir*w/2
   box(post,top+1.51,0,.41,1.77,.45,chalk)
   box(post,top+2.42,0,.51,.12,.53,stone)
  }
  // Gate leaves fold inside the fence, clear of the straight approach.
  const leaf=dir*1.72
  f.solid(leaf,-1.09,.075,1.74)
  for(const y of [.23,2.44])box(leaf,top+y,-1.09,.078,.073,1.74,iron)
  for(let i=0;i<13;i++)box(leaf,top+1.37,-.25-.14*i,.032,2.55,.032,iron)
 }
 // Raised bed between the two stair axes. Keep all foliage inside the coping.
 f.solid(.34,16.65,5.08,4.1)
 const slope=Math.atan2(1.2,4.1)
 function sloped(t,y,w,H,col){
  f.put(new T.BoxGeometry(w,H,Math.hypot(4.1,1.2)).rotateX(slope),t,y-pad,16.65,col)
 }
 sloped(.34,landing-.66,5.12,.53,'#564630')
 for(const d of [-1,1])sloped(.34+2.47*d,landing-.46,.18,.37,'#b6a48c')
 box(.34,landing-1.08,18.71,5.1,.42,.18,'#8e8170')
 for(let j=-4;j<=4;j++)for(let k=0;k<9;k++){
  const d=14.85+k*.431,t=.34+j*.505+.06*Math.sin(j+k)
  const y=landing+.26-(d-14.6)*1.2/4.1
  const [u,v]=at(t,d),tint=j%2?new T.Color(.73,.88,.36):new T.Color(1.34,1.31,1.16)
  const height=.34+.071*Math.sin(j+5*k)
  for(let m=0;m<3;m++)plantCard(shrubs,u,y-.17,v,.72,height,m*Math.PI/3+d,tint)
 }
}

let georgeBase,statueBase
const georgeAxis=-.816
const georgeFrame=parkFrame(279.69,687.35,georgeAxis)
function georgeChurch(block,white,lime,gold){
 georgeBase=pad
 hillMonument()
 for(let j=0;j<35;j++){
  const [u,v]=georgeFrame.at(13.45+.13*Math.sin(j),-10+j*.68)
  bush(u,v,.97+.09*Math.sin(j*2.7),1.68)
 }
 for(let j=0;j<10;j++){
  const [u,v]=georgeFrame.at(-18.9+j*.96,6.35)
  bush(u,v,1.21+.18*Math.cos(j),1.77)
 }
 const x=279.69,z=687.35,a=georgeAxis
 const fired='#a2593c',shadow='#67311e',edge='#714630',slate='#524b4b',light='#e2d7bf'
 const {box,put,drum,vault,cross}=churchFrame(x,z,a)
 block(.54,10.48,lime)
 block(11.02,.16,slate)
 // Hand-laid plinth bricks, alternating lengths on successive courses.
 const canvas=document.createElement('canvas')
 canvas.width=512;canvas.height=512
 const pen=canvas.getContext('2d')
 pen.fillStyle='#885841';pen.fillRect(0,0,512,512)
 let state=371484184
 const random=()=>((state=Math.imul(state,1664525)+1013904223>>>0)/4294967296)
 for(let row=0;row<32;row++)for(let j=-1;j<8;j++){
  const u=j*64+(row%2)*32
  pen.fillStyle=['#a46043','#b96c48','#9e5639','#ad6241','#a25135'][Math.floor(random()*5)]
  pen.fillRect(u,16*row+1,61,13)
  pen.fillStyle='#da996851';pen.fillRect(u,16*row+1,61,2)
 }
 const tex=new T.CanvasTexture(canvas)
 tex.wrapS=tex.wrapT=T.RepeatWrapping;tex.anisotropy=4;tex.colorSpace=T.SRGBColorSpace
 const masonry=new T.MeshLambertMaterial({map:tex})
 function bond(geo,w,h,X,Y,Z,angle){
  const uv=geo.attributes.uv
  for(let k=0;k<uv.count;k++)uv.setXY(k,uv.getX(k)*w/2.63,uv.getY(k)*h/2.52)
  const mesh=new T.Mesh(geo,masonry)
  mesh.rotation.y=angle;mesh.position.set(X,pad+Y,Z)
  mesh.castShadow=mesh.receiveShadow=true;world.add(mesh)
 }
 for(let i=0;i<4;i++){
  const angle=a+i*Math.PI/2,f=churchFrame(x,z,angle)
  const {box:b,arch,rim}=f,side=i%2,d=side?7.62:10.15,step=side?6.74:5.04
  const brickPanel=(t,y,w,h,depth=.224)=>bond(new T.PlaneGeometry(w,h),w,h,x+t*Math.cos(angle)+(d+depth)*Math.sin(angle),y,z-t*Math.sin(angle)+(d+depth)*Math.cos(angle),angle)
  function lightBay(t,y,r,h){
   arch(t,y,d+.24,r+.136,h,shadow)
   arch(t,y+.1,d+.39,r,h-.1,'#292521')
   b(t,y+h*.47,d+.56,.034,h,.034,'#836c53')
   for(const k of [.31,.65])b(t,y+h*k,d+.56,2*r,.044,.036,'#92755a')
  }
  for(const j of [-1,0,1]){
   const t=j*step,r=step/2-.07,y=j?10.86:13.12
   arch(t,.51,d-3.34,r,y-.51,lime,3.54)
   rim(t,y,d+.14,r,.156,slate)
   rim(t,y,d+.2,r-.27,.073,white)
   rim(t,y,d+.205,r-.46,.063,light)
   // Continue the curved sheet-metal roof behind the masonry gable.
   const shell=new T.CylinderGeometry(r+.055,r+.055,3.94,28,1,true,Math.PI/2,Math.PI)
   shell.rotateX(Math.PI/2)
   f.put(shell,slate,t,y,d-1.6)
   for(const dir of [-1,1]){
    const u=t+dir*(r-.17)
    b(u,y/2+.24,d+.24,.38,y-.45,.47,white)
    for(const level of [.74,.95,y-.2,y])b(u,level,d+.23,.49,.107,.52,light)
   }
   if(!j){
    brickPanel(0,11.86,step-.86,3.37)
    arch(0,12.95,d+.23,r-.59,.18,fired)
    for(const u of [-1,0,1])lightBay(u*(side?1.26:1.04),10.57,.276,2.52)
    for(let k=-2;k<=2;k++){
     b(k*.61,9.24,d+.28,.42,.91,.14,'#968c78')
     b(k*.61,9.24,d+.362,.31,.76,.048,white)
    }
    for(let k=-1;k<=1;k++)b(0,10.17+k*.113,d+.31,step-.78,.072,.16,edge)
   }
   if(i===0&&j===0){
    for(const [k,col] of [light,white,fired,white,shadow].entries())
     arch(0,.35,d+.21+k*.075,1.92-k*.186,2.77,col)
    for(const dir of [-1,1]){
     b(dir*.57,1.78,d+.681,1.07,2.67,.074,'#65432e')
     for(const h of [1.03,2.28])b(dir*.57,h,d+.738,.85,1.06,.053,'#493122')
     b(dir*.093,1.63,d+.79,.046,.42,.082,gold)
    }
    b(0,3.13,d+.71,2.27,.083,.09,edge)
    arch(0,5.69,d+.23,.52,.79,fired)
    arch(0,5.78,d+.38,.35,.7,shadow)
    for(let k=0;k<3;k++)b(0,.075+k*.137,d+1.54-k*.32,3.58,.15,.34,'#a49b88')
   }else if(j){
    if(i===0&&j===1||i===1&&j===-1){
     brickPanel(t,9.44,step-.69,2.98)
     brickPanel(t-.22,5.54,step-1.17,2.69)
     brickPanel(t+.53,3.21,1.56,2.14)
    }
    lightBay(t,5.5,.165,1.83)
    lightBay(t,1.16,.124,.64)
   }else lightBay(t,4.23,.32,3.09)
  }
 }
 box(0,12.22,0,8.85,3.05,12.6,lime)
 box(0,13.89,0,9.04,.32,12.8,slate)
 for(let i=0;i<4;i++){
  const f=churchFrame(x,z,a+i*Math.PI/2)
  f.arch(0,13.95,2.18,2.88,.93,shadow,1.49)
  f.rim(0,14.88,3.69,2.86,.13,slate)
  f.arch(0,14.01,3.69,2.56,.86,fired)
 }
 drum(0,16.81,0,3.05,.48,edge)
 bond(new T.CylinderGeometry(2.84,2.84,6.99,48,1,true),17.84,6.99,x,20.32,z,a)
 for(let i=0;i<12;i++){
  const f=churchFrame(x,z,a+i*Math.PI/6)
  f.arch(0,17.92,2.81,.386,4.55,shadow)
  f.arch(0,18.03,2.96,.217,4.43,'#261e1a')
  f.rim(0,22.47,3.02,.486,.075,'#be7651')
  f.box(.66,20.16,2.77,.16,5.96,.19,fired)
 }
 for(const y of [17.12,17.34,23.18,23.42,23.64])drum(0,y,0,2.97,.127,edge)
 drum(0,23.83,0,3.11,.29,'#c69451')
 vault(0,23.94,0,3.1,1.54,gold)
 drum(0,25.61,0,.24,.44,gold);cross(0,26.64,0,.84)
}

// Bronze figure on the west side of the terrace. Pose inferred from rear views.
function hillMonument(){
 const [x,z]=georgeFrame.at(-14.4,25.4)
 statueBase=elevation(x,z)
 const slab=parkFrame(x,z,georgeAxis),offset=statueBase-pad
 for(let j=0;j<3;j++){
  const w=5.6-j*.76
  slab.box(0,offset+.144*(j+1)-.24,0,w,.48,w,j===2?'#aca496':'#868174')
 }
 slab.solid(0,0,2.2,2.2)
 const f=churchFrame(x,z,georgeAxis+2.42)
 const bronze='#3d3c34',patina='#51554b',dark='#292c28',ash='#a39882'
 function put(g,t,y,d,col=bronze){f.put(g,col,t,offset+y,d)}
 function oval(t,y,d,w,h,b,col){
  put(new T.SphereGeometry(1,14,10).scale(w,h,b),t,y,d,col)
 }
 function rod(a,b,r,R,col=bronze){
  const p=new T.Vector3(...a),q=new T.Vector3(...b),v=q.clone().sub(p)
  const g=new T.CylinderGeometry(R,r,v.length(),10)
  g.applyQuaternion(new T.Quaternion().setFromUnitVectors(new T.Vector3(0,1,0),v.normalize()))
  put(g,...p.lerp(q,.5).toArray(),col)
 }
 for(const [y,h,r,col] of [[.5,.15,1.26,ash],[1.17,1.22,1.14,'#897f6c'],[1.81,.47,1.18,dark],[2.25,.42,1.1,ash],[2.49,.1,.91,dark]])
  put(new T.CylinderGeometry(r,r,h,8),0,y,0,col)
 for(let j=0;j<32;j++){
  const u=j*Math.PI/16
  oval(1.115*Math.sin(u),1.82,1.115*Math.cos(u),.082,.164,.081,bronze)
 }
 for(const d of [-1,1]){
  oval(.32*d,2.63,.18,.146,.11,.29,dark)
  rod([.32*d,2.65,.045],[.24*d,3.54,0],.113,.186)
 }
 // Fluted cloak with a shorter front hem and a gathered shoulder.
 const cloak=new T.CylinderGeometry(1,1,1,56,10),p=cloak.attributes.position
 for(let j=0;j<p.count;j++){
  const u=p.getX(j),v=p.getZ(j),k=p.getY(j)+.5
  const fold=.045*Math.cos(14*Math.atan2(v,u))*(1-k)
  const width=.72-.36*k+.26*k**6+fold
  p.setXYZ(j,u*width,2.94+2.46*k+.22*v*(1-k),v*(width*.66)-.15*(1-k))
 }
 put(cloak,0,0,0)
 oval(0,5.27,0,.61,.27,.39,patina)
 oval(0,5.79,.018,.263,.354,.265)
 oval(0,5.95,-.045,.29,.232,.3,dark)
 oval(0,6.113,0,.069,.096,.07,patina)
 oval(0,5.62,.206,.208,.28,.14,dark)
 oval(0,5.83,.273,.065,.09,.078,patina)
 for(const d of [-1,1]){
  const elbow=[d*.76,4.76,.21],wrist=[d*.38,4.61,.62]
  rod([d*.49,5.24,0],elbow,.218,.153)
  rod(elbow,wrist,.16,.118,patina);oval(...wrist,.143,.126,.14)
 }
 f.box(0,offset+4.71,.69,.88,.09,.61,patina)
 f.box(0,offset+4.91,.69,.69,.37,.45,bronze)
 oval(0,5.15,.69,.19,.17,.19,patina)
}

// Two adjoining grey roof sections visible from above. Estimated openings.
function riversideHall(){
 const a=.615,{box:b,put}=parkFrame(240.89,634.73,a)
 const trim='#dcd6c8',iron='#575e62'
 for(const [t,w,h] of [[5,10,5.04],[26.3,32.6,7.47]]){
  b(t,-.69,0,w,2,19.65,'#827c71')
  b(t,h/2,0,w,h,19.61,'#c7bfad')
  for(const s of [-1,1]){
   put(new T.BoxGeometry(w+.44,.16,10.43).rotateX(s*.18),t,h+.91,s*5.08,'#666a6f')
   b(t,h,s*10.11,w+.56,.22,.21,iron)
   b(t,.36,s*9.86,w,.72,.21,'#8e887f')
   const n=w>20?7:2
   for(let j=0;j<=n;j++){
    const u=t-w/2+.24+(w-.48)*j/n
    b(u,h/2,s*9.86,.42,h,.31,trim)
    if(j===n)continue
    const v=t-w/2+(j+.5)*w/n,y=h-2.37
    b(v,y,s*9.88,3.54,3.17,.23,iron)
    b(v,y,s*10.03,3.34,2.97,.1,'#607880')
    for(let i=-1;i<=1;i++)b(v+i*.84,y,s*10.1,.063,3,.065,trim)
    for(const delta of [-.61,.62])b(v,y+delta,s*10.1,3.35,.067,.071,trim)
    b(v,y-1.6,s*10.05,3.74,.14,.4,trim)
   }
  }
  const cap=new T.Shape()
  cap.moveTo(-9.8,0);cap.lineTo(0,1.87);cap.lineTo(9.8,0);cap.closePath()
  put(new T.ExtrudeGeometry(cap,{depth:w,bevelEnabled:false}).rotateY(Math.PI/2),t-w/2,h-.03,0,'#aaa596')
  b(t,h+1.88,0,w+.54,.11,.25,iron)
 }
 b(-.12,1.42,0,.26,2.84,3.2,iron)
 for(const s of [-1,1]){
  b(-.28,1.4,s*.74,.1,2.63,1.42,'#445056')
  b(-.36,1.82,s*.74,.09,1.3,1.23,'#607880')
  b(-.44,1.11,s*.15,.06,.47,.06,trim)
 }
 b(-.83,2.96,0,1.94,.18,4,iron)
}
const pitchPosts=[]
function riversideGoals(){
 const {at,box,solid}=parkFrame(267.53,592.69,.615)
 for(const t of [3,38]){
  for(const d of [7,11]){
   box(t,1.1,d,.115,2.66,.115,'#e3ddd1')
   solid(t,d,.14,.14);pitchPosts.push(at(t,d))
  }
  box(t,2.42,9,.12,.12,4.12,'#e3ddd1')
 }
}

// Approximate canopy clusters. Reserve the strip to the door and the yard drive.
function museumYardTrees(){
 for(const [x,z,height] of [[374,609,8.2],[380,612,10.4],[385,606,8.5],[392,610,9.3],[400,598,8.4],[405,591,10.2],[401,580,7.8],[358,585,8.7],[364,589,8.4],[377,570,6.1],[381,572,7.8]]){
  if(!free(x,z)||treeSites.some(([u,v])=>Math.hypot(u-x,v-z)<3.75))continue
  plantTree(x,z,x%2,height,z*.28)
  for(const s of [-1,1])bush(x+s*.87,z+s*.23,1.12+.25*Math.sin(x+s))
 }
}
