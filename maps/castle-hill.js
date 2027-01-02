// Castle Hill. Facade frames use the two different long axes of the mapped plans.
// All vertical dimensions and the rhythms of the openings are reconstructions.
let organSteps=(x,z,y)=>y
function footHeight(x,z){
 if(x>234&&x<240&&z>296&&z<302&&roseLanding){
  const {e,level}=roseLanding
  const t=(x-e.x)*e.dx+(z-e.z)*e.dz,d=(x-e.x)*e.dz-(z-e.z)*e.dx
  if(d>=0&&d<=3.35&&Math.abs(t-9.54)<1.48){
   const grade=Math.min(1,(3.35-d)/1.27)
   return elevation(x,z)*(1-grade)+(level+.455)*grade
  }
 }
 if(x>563&&x<570&&z>6&&z<12){const h=sotni50Steps(x,z);if(h!==null)return h}
 if(x>487&&x<494&&z>71&&z<77){const h=sotni58Steps(x,z);if(h!==null)return h}
 if(x>540&&x<547&&z>58&&z<64){const h=sotni29Steps(x,z);if(h!==null)return h}
 if(x>481&&x<504&&z>137&&z<175){const h=dormTwoSteps(x,z);if(h!==null)return h}
 if(x>548&&x<557&&z>191&&z<200){const h=clubThreeSteps(x,z);if(h!==null)return h}
 if(x>561&&x<609&&z>200&&z<229){const h=kurbasaSixSteps(x,z);if(h!==null)return h}
 if(x>599&&x<604&&z>237&&z<242){const h=annexStep(x,z);if(h!==null)return h}
 if(x>570&&x<618&&z>245&&z<308){const h=kurbasaSevenSteps(x,z);if(h!==null)return h}
 if(x>623&&x<633&&z>212&&z<223){const h=kurbasaFiveSteps(x,z);if(h!==null)return h}
 if(x>618&&x<628&&z>185&&z<196){const h=kurbasaFourSteps(x,z);if(h!==null)return h}
 if(x>661&&x<671&&z>179&&z<189){const h=kurbasaThreeSteps(x,z);if(h!==null)return h}
 if(x>641&&x<655&&z>75&&z<89){const y=dachaHeight(x,z);if(y!==null)return y}
 if(x>666&&x<670&&z>15&&z<19){const y=squareSixFloor(x,z);if(y!==null)return y}
 if(x>665&&x<679&&z>99&&z<112){const y=kyivSteps(x,z);if(y!==null)return y}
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
 for(const [u,v,a,w,,run] of cathedralFronts){
  const d=(x-u)*Math.sin(a)+(z-v)*Math.cos(a)
  if(d>=0&&d<=run&&Math.abs((x-u)*Math.cos(a)-(z-v)*Math.sin(a))<w/2+.5)
   return cathedralBase+.16*Math.min(7,1+Math.floor((run-d)/.315))
 }
 const landing=squareLanding(x,z)
 if(landing!==null)return landing
 return hotelSteps(x,z,palaceSteps(x,z,campusSteps(x,z,organSteps(x,z,theatreGround(x,z,elevation(x,z))))))
}
const hillLots={
 98649661:['hillOrgan',hillOrganKit],
 371484184:['hillGeorge',hillGeorgeKit],
 135739158:['hillSport',hillSportKit],
 284493416:['hillRiviera',hillRivieraKit],
 1576361010:['hillDynastia',hillDynastiaKit]
}
function hillChurch(id){
 if(id===371484184)return georgeChurch()
 const x=345.8,z=698.2,a=2.269
 const cs=Math.cos(a),sn=Math.sin(a),base=pad
 const approach=elevation(x+24.6*sn,z+24.6*cs)
 const risers=Math.max(1,Math.ceil((base+1.02-approach)/.18))
 const rise=(base+1.02-approach)/risers
 const run=2.14/risers
 organSteps=(X,Z,ground)=>{
  const t=(X-x)*cs-(Z-z)*sn,d=(X-x)*sn+(Z-z)*cs
  if(Math.abs(t)>6.6||d<19.28||d>=24.6)return organApproach.floor(X,Z,ground)
  return Math.max(ground,base+1.02-rise*Math.max(0,Math.floor((d-22.46)/run)))
 }
 organForecourt()
 for(const t of [-5.4,-2.75,2.75,5.4]){
  const pillar=new Path2D()
  pillar.arc(x+t*cs+22.26*sn,z-t*sn+22.26*cs,.74,0,Math.PI*2)
  indexWall(pillar,[[x+t*cs+22.26*sn,z-t*sn+22.26*cs]],.74)
 }
}

// The street elevation and roof lights follow the corner photographs.
// The west and courtyard elevations are inferred from the mapped footprint.
const museumAngle=Math.atan2(25.9,28.5)
const museumFrame=parkFrame(336.29,646.43,museumAngle)
let museumFloor=()=>null
function hillMuseum(block){
 const {at,put,solid}=museumFrame,door=28.74
 block(-2,2,'#a58c77')
 Object.assign(cityKit,hillMuseumSite)
 for(const name of ['hillMuseumHall','hillMuseumEntry'])facadePart(name,336.29,0,646.43,museumAngle)
 const arc=new Path2D(),center=at(35.19,-1.69)
 arc.arc(...center,3.61,0,Math.PI*2);indexWall(arc,[center],3.61)
 solid(door,.41,6.7,.86)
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
 for(let i=0;i<8;i++){
  const t=-1.24+3.38*i
  solid(t,9.95+t*.045,3.37,.37)
 }
 solid(24.1,11,.47,.47)
 for(let i=0;i<5;i++){
  const t=33.65+i*2.9
  solid(t,11.86+(t-33)*.08,2.94,.69)
 }
 for(const t of [24.5,32.4])solid(t,5.1,.16,.16)
 // OSM 498237785 across the road. Stop at the existing stair opening.
 const dx=356.3-389.22,dz=662.67-636.05
 const span=Math.hypot(dx,dz),a=-Math.atan2(dz,dx),n=14
 parkFrame(389.22,636.05,a).solid(span/2,0,span,.41)
 for(let j=0;j<n;j++){
  const u=(j+.5)/n,x=389.22+dx*u,z=636.05+dz*u
  cityAdditions.push(['hillMuseumRail',x,elevation(x,z),z,a,span/(3*n),1,false,1])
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
function addCathedral(){
 cathedralBase=pad
 // These five OSM ways form one building. Use the same height at their seams.
 for(const [name,kit,[x,z,a]] of [
  ['transfiguration',transfigurationKit,transfigurationPlacement],
  ['soborSW',soborSWKit,soborSWPlacement],
  ['soborSE',soborSEKit,soborSEPlacement],
  ['soborNE',soborNEKit,soborNEPlacement],
  ['soborNW',soborNWKit,soborNWPlacement]
 ])openParkKit(name,kit,x,z,a)
 const [x,z,a]=transfigurationPlacement
 facadePart('transfigurationStairs',x,0,z,a)
 const site=parkFrame(x,z,a)
 for(const rail of cathedralRails)site.solid(...rail)
 for(const [u,v,angle,w,columns,run] of cathedralFronts){
  const f=parkFrame(u,v,angle)
  for(const t of columns){
   const [px,pz]=f.at(t,3.15)
   const post=new Path2D()
   post.arc(px,pz,.76,0,Math.PI*2)
   indexWall(post,[[px,pz]],.8)
  }
  for(const s of [-1,1])f.solid(s*(w/2+.08),run-.98,.81,2.07)
 }
}

// St Nicholas mesh and paving are exported by tools/nicholas.py.
const nicholasEntries=[]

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
function georgeChurch(){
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
