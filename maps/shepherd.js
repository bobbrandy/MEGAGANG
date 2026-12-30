// The profile is registered in texture pixels. Convert to metres at the rig root.
const shepherdTexture=photo(shepherdMap)
function streetDog(){
 const body=group(world,0,0,0),rig=group(body,0,0,0)
 body.scale.setScalar(.59)
 rig.scale.setScalar(1/330)
 const base=0xffffff,coat=cloth(base,shepherdTexture)
 coat.side=T.DoubleSide
 const torso=group(rig,0,0,0),legs=[],soles=[]
 // Cross sections follow the spine or a limb. Interpolate the silhouette before
 // projecting the side view, so moving joints retain the original fur pattern.
 function loft(parent,rows,vertical=false,mat=coat,mapUV=null){
  const pos=[],uv=[],idx=[],N=28
  const path=new T.CatmullRomCurve3(rows.map(([a,b,c])=>new V(a,b,c)))
  for(let j=0;j<=(rows.length-1)*3;j++){
   const {x:a,y:b,z:c}=path.getPointAt(j/((rows.length-1)*3))
   const t=path.getUtoTmapping(j/((rows.length-1)*3))*(rows.length-1)
   const l=Math.min(rows.length-2,Math.floor(t))
   const width=T.MathUtils.lerp(rows[l][3],rows[l+1][3],t-l)
   for(let i=0;i<=N;i++){
    const angle=i*2*Math.PI/N,x=Math.sin(angle)*width,v=Math.cos(angle)
    const h=(b+c)/2+(c-b)*v/2
    const y=vertical?a:h,z=vertical?h:a
    pos.push(x,285-y,z-600)
    const [u,w]=mapUV?mapUV(x,y,z,v):[vertical?(b+c)/2+(z-(b+c)/2)*.77:z,vertical?y:(b+c)/2+(y-(b+c)/2)*.84]
    uv.push(u/1254,1-w/1254)
    const n=pos.length/3-1
    if(i&&j)idx.push(n-N-2,n-1,n,n-N-2,n,n-N-1)
   }
  }
  const geo=new T.BufferGeometry()
  geo.setAttribute('position',new T.Float32BufferAttribute(pos,3))
  geo.setAttribute('uv',new T.Float32BufferAttribute(uv,2))
  geo.setIndex(idx);geo.computeVertexNormals()
  return make(parent,geo,mat)
 }
 const skin=loft(torso,[[336,262,273,3],[362,228,324,52],[432,200,357,81],[534,182,344,75],[629,175,365,86],[729,161,377,96],[789,139,371,96],[846,108,334,84],[895,77,265,76],[931,66,211,65],[960,78,171,47],[979,122,146,5]])
 const head=group(torso,0,155,338),face=group(head,0,-155,-338)
 const mask=coat.clone()
 mask.customProgramCacheKey=()=> 'shepherdFace'
 mask.onBeforeCompile=s=>{
  s.vertexShader='varying vec3 muzzle;\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\n muzzle=position;')
  s.fragmentShader='varying vec3 muzzle;\n'+s.fragmentShader.replace('#include <map_fragment>',`#include <map_fragment>
   vec2 front=vec2(629.+muzzle.x*3.48,1254.-(926.+(173.-muzzle.y)*3.42));
   float blend=smoothstep(341.,386.,muzzle.z)*(1.-smoothstep(41.,64.,abs(muzzle.x)));
   diffuseColor.rgb=mix(diffuseColor.rgb,texture2D(map,front/1254.).rgb,blend);
  `)
 }
 loft(face,[[888,104,161,22],[922,65,191,57],[955,66,180,66],[974,79,172,59],[994,97,163,43],[1007,117,161,33],[1043,134,158,28],[1060,143,153,15]],false,mask)
 const nose=cloth(0x191719),mouth=cloth(0x281a1c)
 nose.roughness=.43
 oval(face,nose,0,137,454,20,12,11)
 const jaw=group(head,0,-26,34)
 oval(jaw,mouth,0,-6,32,28,10,49)
 oval(jaw,cloth(0xad6468),0,1,42,19,4,36)
 for(const s of [-1,1]){
  const ear=loft(face,[[8,930,934,2],[36,913,943,16],[70,899,950,25],[94,899,949,23],[105,915,938,12]],true,coat,
   (x,y,z)=>[628+s*(167+(90-y)*.57)+x*3,611+(y-8)*2.58])
  ear.position.x=s*42
  ear.geometry.computeVertexNormals()
  oval(face,cloth(0x231810),s*30,177,386,7,5,5)
  oval(face,cloth(0xffefd3),s*30,179,391,1.4,1.4,1)
  make(face,new T.ConeGeometry(4,14,9),cloth(0xe4d9ae),s*19,123,430).rotation.z=Math.PI
  for(const back of [true,false]){
   const rows=back?[[219,415,445,8],[255,367,500,49],[317,345,508,61],[365,345,466,54],[426,326,401,36],[472,303,351,25],[513,308,347,19],[552,309,346,19],[570,318,351,17]]:[[207,787,818,8],[241,750,842,38],[314,742,835,43],[368,748,815,32],[414,751,801,24],[493,754,797,20],[523,756,793,17],[556,770,806,18],[570,777,808,16]]
   const limb=loft(rig,rows,true,coat,(x,y,z)=>[back&&y>480?323+.38*(z-324):z+(back?5:3),y])
   limb.position.x=s*(back?58:61)
   const paw=group(rig,limb.position.x,-276,back?-264:192)
   const pad=cloth(0xbf905c)
   oval(paw,pad,0,0,6,23,17,29)
   for(const toe of [-1,0,1])oval(paw,pad,toe*13,-7,31-Math.abs(toe)*4,10,10,17)
   const attr=limb.geometry.attributes.position
   legs.push({limb,attr,rest:attr.array.slice(),paw,s,back})
   soles.push(paw)
  }
 }
 const tail=loft(rig,[[231,405,435,8],[253,368,511,36],[285,326,471,41],[314,264,392,38],[351,232,318,33],[400,224,274,15]])
 const tailUV=tail.geometry.attributes.uv
 for(let k=0;k<tailUV.count;k++){
  const t=Math.floor(k/29)/15,u=Math.cos(k%29*Math.PI*2/28)
  tailUV.setXY(k,(242+135*t+u*13)/1254,1-(498-245*t+u*9)/1254)
 }
 const tailPos=tail.geometry.attributes.position,restTail=tailPos.array.slice()
 lightActor(body)
 let time=0,bite=0,breath=0,fallen
 function guard(){
  if(fallen){body.add(rig);fallen.removeFromParent();fallen=null}
  rig.rotation.z=0;rig.position.y=0;bite=0
 }
 return {body,base,skin,soles,kind:'dog',guard,stain(c){coat.color.copy(c)},
  strike(){bite=.34},
  collapse(){
   fallen=group(world,0,0,0);fallen.position.copy(body.position);fallen.rotation.copy(body.rotation)
   fallen.scale.copy(body.scale);fallen.add(rig);body.visible=false
  },
  settle(dt){
   if(!fallen)return
   rig.rotation.z=Math.min(1.48,rig.rotation.z+dt*4)
   rig.position.y=-.57*Math.sin(rig.rotation.z)
   if(rig.rotation.z>=1.48)fallen.position.y-=dt*.42
   if(fallen.position.y<body.position.y-1)guard()
  },
  walk(dt,moving,until,dist,speed){
   breath+=dt;bite=Math.max(0,bite-dt)
   const lunge=Math.sin(Math.PI*bite/.34)
   const stride=moving?Math.min(171,96+speed*14):0
   if(stride)time+=dt*speed*330/.59/(stride*4)
   torso.position.y=(moving?9*Math.cos(time*4*Math.PI):2*Math.sin(breath*3))+24*lunge
   head.position.z=338+55*lunge
   head.rotation.x=.037*Math.cos(breath*4)-.12*lunge
   jaw.rotation.x=.1+.46*lunge+.04*Math.sin(breath*7)
   for(let i=0;i<tailPos.count;i++){
    const z=restTail[3*i+2],bend=Math.max(0,(-z-220)/145)
    tailPos.setX(i,restTail[3*i]+bend*54*Math.sin(breath*5-bend))
   }
   tailPos.needsUpdate=true
   for(const {attr,rest,paw,s,back} of legs){
    const t=(time+((s>0)===back?.5:0))%1
    const swing=t>.5?Math.sin((t-.5)*Math.PI*2):0
    const dz=stride*(t<.5?1-4*t:-Math.cos((t-.5)*Math.PI*2))+(moving?0:s*19)
    const lift=swing*stride*.57
    for(let i=0;i<attr.count;i+=29){
     const y=rest[3*i+1],w=T.MathUtils.smoothstep(-y,-25,275)
     const flex=(back?1:-1)*Math.sin(w*Math.PI)*(lift*.54+dz*dz*.0012)
     for(let j=i;j<i+29;j++){
      attr.setY(j,rest[j*3+1]+lift*w+torso.position.y*(1-w))
      attr.setZ(j,rest[j*3+2]+dz*w+flex)
     }
    }
    attr.needsUpdate=true
    paw.position.set(paw.position.x,-276+lift,(back?-264:192)+dz)
    paw.rotation.x=.56*swing
   }
  }}
}
