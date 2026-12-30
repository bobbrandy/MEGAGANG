// Use lighter meshes for crowds. The hero keeps the original detail.
let buildingOpponent=false
// Local bind space keeps a skeleton independent of spawning and world coordinates.
function bone(parent,x,y,z){
 const b=new T.Bone()
 parent.add(b);b.position.set(x,y,z)
 return b
}
function riggedLimb(root,joint,armPiece,side,material,scale=1){
 const jointY=-joint.position.y
 // Distance below shoulder/hip, transverse and sagittal radii, centreline offset.
 const profile=armPiece?[
 [-.065,.001,.001,0],[-.053,.046,.054,0],[-.022,.066,.079,0],[.03,.071,.085,0],
 [.102,.066,.077,0],[.17,.064,.071,0],[.21,.062,.07,.002],[.236,.065,.069,.004],
 [.255,.06,.065,.005],[.275,.062,.067,.004],[jointY,.057,.062,0],
 [.329,.059,.063,-.004],[.374,.059,.062,-.004],[.429,.054,.058,-.003],
 [.487,.046,.052,0],[.522,.052,.054,0],[.537,.044,.048,0],[.563,.044,.047,0],[.568,.032,.034,0],[.569,0,0,0]
 ]:[
 [-.023,.07,.08,0],[.016,.076,.085,.002],[.078,.081,.09,.003],[.135,.089,.104,.004],[.203,.082,.096,0],
 [.299,.075,.088,-.003],[.342,.073,.081,-.005],[.36,.077,.082,-.006],
 [.378,.071,.078,-.007],[jointY,.071,.08,-.006],[.453,.066,.071,0],[.49,.067,.077,.009],
 [.562,.07,.084,.013],[.639,.065,.076,.011],[.71,.057,.066,.006],[.734,.065,.073,.005],
 [.752,.058,.068,0],[.771,.067,.075,0],[.799,.061,.071,0],[.806,.052,.06,0],[.807,0,0,0]
 ]
 const pos=[],uv=[],weights=[],bones=[],indices=[],cols=buildingOpponent?16:32
 const steps=buildingOpponent?2:3
 for(let row=0;row<=(profile.length-1)*steps;row++){
  const k=Math.min(profile.length-2,Math.floor(row/steps)),f=row/steps-k
  const [d,w,r,offset]=profile[k].map((a,i)=>a+(profile[k+1][i]-a)*f)
  const blend=T.MathUtils.smoothstep(d,jointY-.092,jointY+.092)
  for(let col=0;col<=cols;col++){
   const angle=col/cols*Math.PI*2,u=Math.sin(angle),v=Math.cos(angle)
   const crease=(armPiece?.0024:.0032)*Math.sin(116*d+3.3*u+side*v)*Math.exp(-((d-jointY)**2)/.012)
   const radius=scale*(1+crease/.075+.021*Math.sin(6*angle+8*d))
   pos.push(w*u*radius,-d,r*v*radius+offset)
   uv.push(col/cols,1-d/profile.at(-1)[0])
   bones.push(0,1,0,0);weights.push(1-blend,blend,0,0)
   const i=row*(cols+1)+col
   if(row&&col)indices.push(i-cols-2,i-1,i,i-cols-2,i,i-cols-1)
  }
 }
 const geo=new T.BufferGeometry()
 geo.setAttribute('position',new T.Float32BufferAttribute(pos,3))
 geo.setAttribute('uv',new T.Float32BufferAttribute(uv,2))
 geo.setAttribute('skinIndex',new T.Uint16BufferAttribute(bones,4))
 geo.setAttribute('skinWeight',new T.Float32BufferAttribute(weights,4))
 geo.setIndex(indices);geo.computeVertexNormals()
 const mesh=new T.SkinnedMesh(geo,material)
 root.add(mesh)
 mesh.bind(new T.Skeleton([root,joint],[new T.Matrix4(),new T.Matrix4().makeTranslation(0,jointY,0)]),new T.Matrix4())
 mesh.boundingSphere=new T.Sphere(new T.Vector3(),armPiece?.7:.95)
 mesh.castShadow=mesh.receiveShadow=true
 mesh.userData.side=side
 mesh.userData.columns=cols
 const split=profile.findIndex(p=>p[0]===jointY)*steps*cols*6
 geo.addGroup(0,split,0);geo.addGroup(split,indices.length-split,1)
 return mesh
}
function dressLimb(m,center,isArm,short){
 m.material=[travelCloth,short?flesh:travelCloth]
 const side=m.userData.side,{position,uv}=m.geometry.attributes
 for(let k=0;k<position.count;k++){
  const d=-position.getY(k),u=Math.sin(k%(m.userData.columns+1)*Math.PI*2/m.userData.columns)
  const t=T.MathUtils.clamp(isArm?(d+.065)/.634:d/.807,0,1)
  const x=isArm?center+side*(119+43*t)+14*u:center+side*(58+29*t)+36*u
  const y=isArm?(short?76+Math.min(1,t/.57)*111:119+288*t):466+462*t
  uv.setXY(k,x/1536,1-y/1024)
 }
 uv.needsUpdate=true
}

// Let the hem follow the pelvis while the shoulder line turns with the upper body.
// Mesh vertices and both joint pivots share the waist as their bind origin.
function skinTorso(source,waist,chest){
 const geo=source.geometry,position=geo.attributes.position
 geo.translate(...source.position.toArray())
 const index=[],weights=[]
 for(let i=0;i<position.count;i++){
  const y=position.getY(i)
  const w=T.MathUtils.smoothstep(y,-.045,.44)
  index.push(0,1,0,0);weights.push(1-w,w,0,0)
 }
 geo.setAttribute('skinIndex',new T.Uint16BufferAttribute(index,4))
 geo.setAttribute('skinWeight',new T.Float32BufferAttribute(weights,4))
 const mesh=new T.SkinnedMesh(geo,source.material)
 waist.add(mesh)
 mesh.bind(new T.Skeleton([waist,chest],[new T.Matrix4(),new T.Matrix4()]),new T.Matrix4())
 mesh.castShadow=mesh.receiveShadow=true
 mesh.boundingSphere=new T.Sphere(new T.Vector3(0,.25,0),.75)
 source.removeFromParent()
 return mesh
}
function trackSleeve(jacket,side){
 const m=jacket.clone()
 m.onBeforeCompile=s=>{
  s.fragmentShader=s.fragmentShader.replace('#include <map_fragment>',`#include <map_fragment>
  float edge = abs(vMapUv.x - ${side>0?'.25':'.75'});
  float stripe = (1.-smoothstep(.007,.013,abs(edge-.028)))*smoothstep(.09,.13,vMapUv.y)*(1.-smoothstep(.89,.94,vMapUv.y));
  diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.52,.49,.43),stripe);`)
 }
 m.customProgramCacheKey=()=> 'track'+side
 return m
}

// Sweep a tapered profile along each phalanx. All five digits share one mesh.
function handAnatomy(parent,material,side,closed,gripWidth=0,receiver=false){
 const pos=[],col=[],idx=[],uv=[]
 const forward=closed||gripWidth||receiver?1:-1
 function digit(points,thumb=false){
  const n=10,start=pos.length/3,axis=new T.Vector3(),a=new T.Vector3(0,0,1),b=new T.Vector3()
  for(let j=0;j<points.length;j++){
   const [x,y,z,r,ao]=points[j],p=points[Math.max(0,j-1)],q=points[Math.min(points.length-1,j+1)]
   axis.set((q[0]-p[0])*side,q[1]-p[1],(q[2]-p[2])*forward).normalize()
   if(Math.abs(axis.dot(a))>.995)a.set(0,1,0)
   a.addScaledVector(axis,-axis.dot(a)).normalize();b.crossVectors(axis,a)
   for(let i=0;i<=n;i++){
    const angle=i/n*Math.PI*2,c=Math.cos(angle)*r,s=Math.sin(angle)*r
    pos.push(side*x+c*a.x+s*b.x,y+c*a.y+s*b.y,forward*z+c*a.z+s*b.z)
    const light=ao*(.89+.11*Math.cos(2*angle))
    col.push(light,light*(thumb?.88:.93),light*.91);uv.push(i/n,j/points.length)
    const k=start+j*(n+1)+i
    if(i&&j)idx.push(k-n-2,k-n-1,k,k-n-2,k,k-1)
   }
  }
 }
 if(receiver){
  // Index and middle fingers hook over the far edge. The pinky rests lower.
  for(let j=0;j<4;j++){
   const h=.031-j*.02,r=[.0096,.0102,.0094,.0081][j]
   const tip=[-.064,-.067,-.061,-.049][j],tilt=[.006,.003,-.001,-.004][j]
   digit([[-.002,h,.016,.001,.7],[.001,h,.008,r*1.12,.76],[.006,h,-.007,r*1.23,.95],
    [.005,h+tilt*.3,-.022,r*1.1,1],[.002,h+tilt*.5,-.029,r*.97,.84],
    [-.001,h+tilt*.65,-.035,r*1.05,1],[-.004,h+tilt*.8,tip+.009,r*.91,.9],
    [-.005,h+tilt,tip,r*.86,.99],[-.011,h+tilt,tip-.005,r*.72,.87],
    [-.017,h+tilt,tip-.006,.0001,.71]])
  }
  digit([[0,-.024,.018,.015,.8],[-.01,-.002,.027,.014,.85],[-.027,.011,.029,.012,.96],[-.036,.025,.02,.01,1],[-.038,.031,.013,.002,.83]],true)
 }else if(gripWidth){
  const cameraGrip=gripWidth>.025
  const w=gripWidth,d=cameraGrip?.035:.022
  for(let j=0;j<4;j++){
   const h=.029-j*.0195,r=[.010,.011,.010,.0088][j]
   const length=[.029,.035,.032,.024][j],tilt=cameraGrip&&j===0?.011:-j*.001
   digit([[w*.54,h,.031,r*1.35,.72],[w,h,.014,r*1.15,.88],
    [w+.002,h+tilt*.3,-d*.51,r,1],[w,h+tilt*.5,-d*.8,r*1.05,.95],
    [w-.007,h+tilt*.7,-d,r,.86],[w-length*.62,h+tilt,-d-.002,r*.95,1],
    [w-length,h+tilt,-d+.002,r*.85,.95],[w-length-.005,h+tilt,-d+.004,r*.61,.89],
    [w-length-.008,h+tilt,-d+.006,.0001,.87]])
  }
  digit([[.019,.011,.036,.017,.74],[-.003,.022,.033,.014,.85],[-.023,.024,cameraGrip?.046:.021,.012,.95],[-.03,.026,cameraGrip?.05:.004,.01,1],[-.029,.025,cameraGrip?.055:-.002,.001,.89]],true)
 }else{
  for(let i=0;i<4;i++){
   const z=.03-i*.0195,r=[.0102,.0105,.0096,.0087][i],l=[.073,.079,.072,.059][i]
   const x=.009-i*.0015,h=-.017+i*.002
   const spread=(1.4-i)*.005
   const points=[[x,.016,z*.76,r*1.25,.78],[x,h,z,r*1.12,1]]
   let u=x,v=h
   for(const [length,bend,width,light] of [[.33,.12,1,.94],[.09,.23,1.04,1],[.08,.46,.91,.77],[.19,.58,.87,.94],[.08,.76,.9,1],[.17,.86,.81,.94],[.06,1,.56,.98],[.025,1,.01,.95]]){
    const angle=closed?bend<.23?.26:bend<.5?1.18:bend<.76?1.87:2.86:bend+.075*i
    u-=Math.sin(angle)*length*l;v-=Math.cos(angle)*length*l
    points.push([u,v,z+(closed?0:spread*(h-v)/l),r*width,light])
   }
   digit(points)
  }
  digit(closed?[[.005,.035,.01,.015,.7],[-.016,.016,.027,.016,.86],[-.034,-.001,.031,.013,1],[-.039,-.019,.02,.012,.88],[-.036,-.025,.008,.009,.97],[-.035,-.026,.004,.001,1]]:
  [[0,.032,.013,.017,.77],[-.013,.018,.028,.016,.91],[-.021,.001,.04,.013,.88],[-.024,-.016,.046,.012,1],[-.027,-.03,.044,.009,.93],[-.027,-.034,.043,.001,1]],true)
 }
 const geo=new T.BufferGeometry()
 for(const [name,arr,size] of [['position',pos,3],['color',col,3],['uv',uv,2]])geo.setAttribute(name,new T.Float32BufferAttribute(arr,size))
 geo.setIndex(idx);geo.computeVertexNormals()
 const tissue=material.clone();tissue.vertexColors=true
 make(parent,geo,tissue)
}

// Relative morphs are evaluated before skinning, including in the shadow pass.
// One shape lifts the hem, the second alternates tension along the two sides.
const draped=[]
function drapeTorso(mesh,scale=1){
 const geo=mesh.geometry,p=geo.attributes.position
 const hem=[],twist=[],leftFold=[],rightFold=[]
 for(let i=0;i<p.count;i++){
  const x=p.getX(i),y=p.getY(i),z=p.getZ(i)
  const edge=1-T.MathUtils.smoothstep(y,-.085,.115)
  const side=Math.tanh(10*x),back=Math.tanh(14*z)
  const waist=Math.exp(-((y-.163)**2)/.024)
  const diagonal=.0034*waist*Math.sin(53*y+17*x+1.6*Math.sin(28*y))
  for(const s of [-1,1]){
   const pull=(1-T.MathUtils.smoothstep(y,-.012,.131))*T.MathUtils.smoothstep(-z,.0,.068)*T.MathUtils.smoothstep(x*s,-.056,.087)
   const fold=s<0?leftFold:rightFold
   fold.push(.009*s*pull,.077*pull,-.078*pull)
  }
  hem.push(x*.063*edge,edge*(.012+.006*Math.cos(23*x)),edge*(.012+.021*back))
  twist.push(-.017*edge+diagonal*side,.014*edge*side+.003*waist*side,side*.018*edge+diagonal*back)
 }
 geo.morphTargetsRelative=true
 geo.morphAttributes.position=[hem,twist,leftFold,rightFold].map(arr=>new T.Float32BufferAttribute(arr,3))
 mesh.updateMorphTargets()
 draped.push({mesh,scale})
 return mesh
}
