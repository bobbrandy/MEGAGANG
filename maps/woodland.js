// Share branch tips between the wood and foliage meshes.
function broadleafSprays(type,emit){
 let state=1273+type*472
 const random=()=> (state=state*16807%2147483647)/2147483647
 for(let j=0;j<58;j++){
  const t=j/58,a=2.39996*j+type*.63
  const spread=(1.87+.98*random())*Math.sin(1.05+1.93*t)
  const height=3.31+5.62*t+random()*.83
  const width=1.75+random()*.84
  const angle=Math.PI/2-a+.72*(random()-.5)
  const tilt=(1-t)*.94+random()*.96-.16
  emit(spread*Math.cos(a),height,spread*Math.sin(a),angle,tilt,width,.38+random()*.25+.29*t,j)
 }
}
// Sweep tapered rings along each trunk, fork and root. Coordinates describe a 10 m tree.
function timberGeometry(variant,detail){
 const pos=[],uv=[],idx=[],colors=[]
 function limb(path,n,repeat){
  const axis=new T.Vector3(),right=new T.Vector3(1,0,0),out=new T.Vector3()
  const origin=pos.length/3
  let length=0
  for(let j=0;j<path.length;j++){
   const [x,y,z,r]=path[j],a=path[Math.max(0,j-1)],b=path[Math.min(path.length-1,j+1)]
   axis.set(b[0]-a[0],b[1]-a[1],b[2]-a[2]).normalize()
   right.addScaledVector(axis,-axis.dot(right)).normalize()
   out.crossVectors(right,axis)
   if(j)length+=Math.hypot(x-a[0],y-a[1],z-a[2])
   for(let i=0;i<=n;i++){
    const angle=i/n*Math.PI*2
    const radius=r*(1+.07*Math.cos(3*angle+length)+.055*Math.cos(7*angle+variant))
    const u=Math.cos(angle)*radius,v=Math.sin(angle)*radius
    pos.push(x+right.x*u+out.x*v,y+right.y*u+out.y*v,z+right.z*u+out.z*v)
    uv.push(i/n*repeat,length*.72+variant*.26)
    const ao=.48+.52*T.MathUtils.smoothstep(y,-.1,.68)
    colors.push(ao,ao+.05*(1-ao),ao*.91)
    const k=origin+j*(n+1)+i
    if(i&&j)idx.push(k-n-2,k-1,k,k-n-2,k,k-n-1)
   }
  }
 }
 const pine=variant===2
 const trunk=[ [0,-.26,0,.42],[0,.06,0,.315],[.02,.37,.01,.262],
 [.036,1.28,-.015,.22],[-.016,2.25,.04,.199],[0,2.96,0,.179],
 [.08,3.8,.04,.153],[.13,5.1,.12,.099],[0,7.6,0,.027] ]
 if(!detail)trunk.splice(1,3)
 limb(trunk.map(([x,y,z,r])=>[x,y,z,pine?r*.66:r]),detail?16:5,1)
 for(let j=0;j<(detail?(pine?6:5):2);j++){
  const a=j*2.39+variant*.63,c=Math.cos(a),s=Math.sin(a)
  const y=pine?1.8+j*.56:2.08+j*.53
  limb([[0,y,0,.134],[.48*c,y+.58,.48*s,.113],[.82*c,y+1.32,.82*s,.079],
   [1.73*c,y+2,1.73*s,.04],[2.12*c,y+2.7,2.12*s,.009]],detail?8:3,.58)
 }
 if(detail&&!pine)broadleafSprays(variant,(x,y,z,angle,tilt,width,shade,j)=>{
  if(j>24)return
  const dx=Math.sin(angle)*Math.sin(tilt),dz=Math.cos(angle)*Math.sin(tilt)
  const u=x-.4*width*dx,v=z-.4*width*dz,h=y-.4*width*Math.cos(tilt)
  if(j<13){
   const a=angle+.67*Math.sin(j*13)
   const tip=[u+.68*Math.cos(a),h+.06+.34*Math.cos(j),v+.68*Math.sin(a),.008]
   limb([[u*.43,h-.24,v*.47,.029],[u*.83,h-.21,v*.89,.021],tip,
    [tip[0]+.31*Math.cos(a+.48),tip[1]+.32,tip[2]+.31*Math.sin(a+.48),.002]],4,.16)
  }
  limb([[0,h-.68,0,.076],[u*.43,h-.24,v*.47,.055],[u,h,v,.029],[x,y,z,.007]],5,.27)
 })
 if(detail)for(let j=0;j<7;j++){
  const a=j*.898+variant,c=Math.cos(a),s=Math.sin(a),l=.88+.22*Math.sin(9*j)
  limb([[.09*c,.49,.09*s,.126],[.25*c,.16,.25*s,.118],[.5*c,.047,.5*s,.076],
   [.76*l*c-.066*s,.008,.76*l*s+.066*c,.046],[l*c,-.09,l*s,.016]],7,.45)
 }
 const geo=new T.BufferGeometry()
 for(const [key,data,size] of [['position',pos,3],['uv',uv,2],['color',colors,3]])geo.setAttribute(key,new T.Float32BufferAttribute(data,size))
 geo.setIndex(idx);geo.computeVertexNormals()
 return geo
}
// Use the same silhouette for bark, foliage and shadow passes.
function bendTree(shader){
 shader.vertexShader=shader.vertexShader.replace('#include <begin_vertex>',`#include <begin_vertex>
  vec2 seedTree=instanceMatrix[3].xz;
  vec3 habit=sin(vec3(dot(seedTree,vec2(.73,1.31)),dot(seedTree,vec2(1.7,-.94)),dot(seedTree,vec2(.61,-1.23))));
  float stem=max(0.,position.y-.5);
  float branch=smoothstep(.35,2.4,length(position.xz))*smoothstep(.5,1.8,position.y);
  float swayTree=sin(stem*.89+habit.x*3.)*.115;
  transformed.xz+=habit.xy*(stem*.109+swayTree*smoothstep(.0,1.55,stem));
  transformed.xz+=position.xz*branch*(habit.zx*.22+.09*habit.y);
  transformed.y+=branch*dot(position.xz,habit.yz)*.27*smoothstep(1.,3.,position.y);`)
}
function forestFloor(){
 const bark=photo(barkPhoto)
 const mat=new T.MeshStandardMaterial({map:bark,bumpMap:bark,bumpScale:.006,roughness:.93,vertexColors:true})
 mat.onBeforeCompile=s=>{clearSight(s,true);bendTree(s)}
 const woodDepth=new T.MeshDepthMaterial({depthPacking:T.RGBADepthPacking})
 woodDepth.onBeforeCompile=bendTree
 const patches=new Map(),templates=[0,1,2].map(v=>[timberGeometry(v,false),timberGeometry(v,true)])
 for(const site of treeSites){
  const [x,z,,,type]=site
  const key=Math.floor(x/42)+32*Math.floor(z/42)+1024*type
  if(!patches.has(key))patches.set(key,[])
  patches.get(key).push(site)
 }
 const leaves=crownMaterials(canopy),sprays=crownMaterials(linden)
 const crowns=[0,1,2].map(v=>[crownGeometry(v,false),crownGeometry(v,true)])
 const tiles=[]
 for(const sites of patches.values()){
  const pair=templates[sites[0][4]]
  const mesh=new T.InstancedMesh(pair[1],mat,sites.length)
  mesh.customDepthMaterial=woodDepth
  mesh.castShadow=mesh.receiveShadow=true
  sites.forEach(([x,z,h,turn,type],i)=>{
   placement.position.set(x,elevation(x,z),z)
   placement.rotation.set(0,turn,0);placement.scale.setScalar(h*.1)
   placement.updateMatrix();mesh.setMatrixAt(i,placement.matrix)
   const warmth=Math.sin(x*.71+z*1.12)
   mesh.setColorAt(i,new T.Color(.86+.12*warmth,.92,.79-.09*warmth).multiplyScalar(.95+.16*Math.sin(turn*11)))
  })
  mesh.computeBoundingSphere()
  mesh.boundingSphere.radius+=2
  const foliage=crowns[sites[0][4]]
  const crown=new T.InstancedMesh(foliage[1],leaves.mat,sites.length)
  crown.instanceMatrix=mesh.instanceMatrix
  crown.instanceColor=mesh.instanceColor
  crown.customDepthMaterial=leaves.depth
  crown.castShadow=crown.receiveShadow=true
  crown.computeBoundingSphere()
  crown.boundingSphere.radius+=3
  tiles.push({mesh,pair,crown,foliage,pine:sites[0][4]===2});world.add(mesh,crown)
 }
 return p=>{
  for(const {mesh,pair,crown,foliage,pine} of tiles){
   const b=mesh.boundingSphere,dist=b.center.distanceTo(p)-b.radius
   crown.visible=mesh.visible=dist<210
   const near=dist<15
   const foliageMaterials=near&&!pine?sprays:leaves
   crown.material=foliageMaterials.mat
   crown.customDepthMaterial=foliageMaterials.depth
   crown.geometry=foliage[near?1:0]
   mesh.geometry=pair[dist<16?1:0]
  }
 }
}

// Folded leaflets along curved stems. Geometry is shared within each species.
// The same map follows each folded leaflet from stalk to tip.
function leafVeins(){
 const c=document.createElement('canvas')
 c.width=128;c.height=192
 const ctx=c.getContext('2d'),img=ctx.createImageData(128,192)
 let seed=127
 for(let y=0;y<192;y++)for(let x=0;x<128;x++){
  const i=4*(y*128+x),u=Math.abs(x-63.5)/64,t=1-y/192
  const branch=8*t-1.42*u+.44*u*u+(x>64?.24:0)
  const rib=Math.exp(-((branch-Math.round(branch))**2)*480)
  const fleck=(seed=seed*16807%2147483647)/2147483647
  const a=184+22*fleck+12*Math.sin(16*t+u*5)+32*rib+58*Math.exp(-u*61)+19*u
  img.data.set([a+9*u,a,a*.84,255],i)
 }
 ctx.putImageData(img,0,0)
 return new T.CanvasTexture(c)
}
function undergrowth(variant,close){
 const pos=[],col=[],idx=[],uv=[]
 let state=183+variant*781
 const rnd=()=> (state=state*16807%2147483647)/2147483647
 const add=(point,light)=>{
  uv.push(.25,.5)
  pos.push(...point.toArray())
  col.push(.087*light,.165*light,.045*light)
  return pos.length/3-1
 }
 function leaf(base,dir,across,length,width,light){
  const first=pos.length/3,steps=close?(fern?3:5):2
  const curl=.16+.22*Math.sin(base.y*65)
  across.normalize()
  for(let k=0;k<=steps;k++){
   const t=k/steps
   const span=width*(.022+Math.pow(Math.sin(Math.PI*t),.77)*(1.23-.5*t))
   const center=base.clone().addScaledVector(dir,length*t)
   center.y-=length*curl*t*t
   for(let j=-1;j<=1;j++){
    const point=center.clone().addScaledVector(across,j*span)
    point.y+=span*(Math.abs(j)*.34+j*.32*Math.sin(base.x*33))
    const n=add(point,light*(.48+.62*Math.sqrt(t))*(j===0?.81:1+j*.085))
    uv[2*n]=.5+.5*j;uv[2*n+1]=t
    if(k&&j>-1)idx.push(n-4,n-1,n-3,n-3,n-1,n)
   }
  }
 }
 const fern=variant===0
 for(let j=0;j<(fern?10:17);j++){
  const a=j*2.4+rnd()*.4,size=.68+rnd()*.39,spread=.32+rnd()*.47
  const along=new T.Vector3(Math.cos(a),0,Math.sin(a)),across=new T.Vector3(-along.z,0,along.x)
  const steps=fern?10:6
  let prev
  for(let k=0;k<=steps;k++){
   const t=k/steps,base=along.clone().multiplyScalar(size*spread*t*(.6+t*.4))
   base.y=size*t*(fern?1.32-.97*spread*t:1.04-.46*spread*t)
   const start=add(base.clone().addScaledVector(across,.005),.44)
   add(base.clone().addScaledVector(across,-.005),.46)
   if(k)idx.push(prev,prev+1,start,start,prev+1,start+1)
   prev=start
   if(!k)continue
   for(const side of [-1,1]){
    const dir=across.clone().multiplyScalar(side).addScaledVector(along,.55+.54*t)
    dir.y=fern?.27:.49+rnd()*.41
    dir.normalize()
    const length=(fern?.165:.22)*size*(1.13-t*.66)
    leaf(base,dir,new T.Vector3(-dir.z,0,dir.x),length,length*(fern?.132:.31),(.49+rnd()*.63)*(.52+t*.64))
   }
  }
 }
 const geo=new T.BufferGeometry()
 geo.setAttribute('uv',new T.Float32BufferAttribute(uv,2))
 geo.setAttribute('position',new T.Float32BufferAttribute(pos,3))
 geo.setAttribute('color',new T.Float32BufferAttribute(col,3))
 geo.setIndex(idx);geo.computeVertexNormals()
 return geo
}
function nearShrubs(){
 const branches=nearBranches()
 const map=leafVeins()
 const species=[0,1,2,0,1,2].map((n,index)=>{
  const m=new T.InstancedMesh(undergrowth(n,index<3),new T.MeshStandardMaterial({map,roughness:.58,side:T.DoubleSide,vertexColors:true}),256)
  m.count=0;m.frustumCulled=false;m.receiveShadow=true;m.castShadow=n===1
  m.material.onBeforeCompile=shader=>clearSight(shader)
  breeze(m,false,true);world.add(m)
  if(!m.castShadow)m.userData.rebuild=groundBatch(m,2,2.4)
  return m
 })
 return p=>{
  branches(p)
  for(const m of species)m.count=0
  for(const [x,z,h] of bushSites){
   const distanceSq=(x-p.x)**2+(z-p.z)**2
   if(distanceSq>22**2)continue
   for(let j=0;j<(distanceSq<15**2?3:1);j++){
    const a=13*x+z*2.54+j*2.4
    const u=x+Math.sin(a)*h*.55,v=z+Math.cos(a)*h*.55
    const m=species[j+(distanceSq<100?0:3)]
    if(m.count>=m.instanceMatrix.count)continue
    placement.position.set(u,elevation(u,v)-.04,v);placement.rotation.set(0,a,0)
    placement.scale.setScalar(h*(.84+.32*Math.sin(a)))
    placement.updateMatrix()
    m.setMatrixAt(m.count++,placement.matrix)
   }
  }
  for(const m of species){
   if(m.castShadow)m.instanceMatrix.needsUpdate=true
   else m.userData.rebuild()
  }
 }
}

// Crown geometry uses the same local ten-metre coordinate system as the forks.
// Each cluster curves around its branch and faces outwards at a different angle.
function crownGeometry(type,detail){
 const pos=[],uv=[],idx=[],col=[],mask=[]
 const pine=type===2
 let seed=1273+type*472
 const random=()=> (seed=seed*16807%2147483647)/2147483647
 function cluster(x,y,z,azimuth,tilt,width,height,atlas,shade){
  const [l,r]=[[12,485],[524,1052],[1088,1532]][atlas]
  const n=detail?3:1,m=detail?2:1,base=pos.length/3
  const ca=Math.cos(azimuth),sa=Math.sin(azimuth),ct=Math.cos(tilt),st=Math.sin(tilt)
  const bottom=detail?(pine?.45:.53):[.29,.34,.19][atlas]
  const mirror=random()<.5
  for(let j=0;j<=m;j++)for(let i=0;i<=n;i++){
   const u=i/n-.5,v=j/m-.5
   const arch=detail?width*(.10-.51*u*u-.28*v*v+.14*u*v):0
   const along=height*v*st+arch*ct
   pos.push(x+ca*u*width+sa*along,y+height*v*ct-arch*st,z-sa*u*width+ca*along)
   if(detail&&!pine)uv.push(mirror?1-i/n:i/n,j/m)
   else uv.push((l+(r-l)*(mirror?1-i/n:i/n))/1536,bottom+(1-bottom)*j/m)
   mask.push(u,v)
   const light=shade*(1+.29*v)
   col.push(light*.89,light,light*.91)
   if(i&&j){
    const k=base+j*(n+1)+i
    idx.push(k-n-2,k-n-1,k,k-n-2,k,k-1)
   }
  }
 }
 if(!detail){
  for(let j=0;j<3;j++)cluster(0,pine?5.95:6.48,0,j*Math.PI/3,0,pine?4.6:7,pine?8.1:7,type,1)
 }else if(!pine){
  broadleafSprays(type,(x,y,z,angle,tilt,w,shade,j)=>{
   if(j<18){
    const dx=Math.cos(angle)*w*.22,dz=-Math.sin(angle)*w*.22
    cluster(x+dx,y+.03,z+dz,angle+.47,tilt*.57,w*.71,w*.79,0,shade)
    cluster(x-dx,y-.13,z-dz,angle-.59,tilt+.55,w*.68,w*.69,0,shade*.86)
   }else cluster(x,y,z,angle,tilt,w,w*.92,0,shade)
  })
  for(let j=0;j<10;j++)cluster(0,4.2+j*.48,0,j*2.39,.33,3.55,3.2,0,.43)
 }else{
  // Spiral tiers break up the skyline. Shallow lower sprays are visible from below.
  for(let j=0;j<20;j++){
   const t=j/20,a=2.39996*j+type*.63
   const width=pine?3.14-1.42*t:3.64+random()*.83
   const spread=pine?1.26*(1-t):1.99*Math.sin(1.02+2.02*t)
   const y=(pine?2.54:3.68)+(pine?6.16:4.83)*t+random()*.46
   const x=spread*Math.cos(a),z=spread*Math.sin(a)
   const tilt=j%3===0?1.14:.24+random()*.65
   cluster(x,y,z,Math.PI/2-a,tilt,width,width*.92,pine?2:(j%4===0?1-type:type),.66+random()*.24+t*.31)
  }
  for(let j=0;j<3;j++)cluster(0,8.48,0,j*Math.PI/3,.12,pine?1.97:3.86,3.44,type,1.15)
 }
 const geo=new T.BufferGeometry()
 for(const [key,data,size] of [['position',pos,3],['uv',uv,2],['color',col,3],['leafCoord',mask,2]])geo.setAttribute(key,new T.Float32BufferAttribute(data,size))
 geo.setIndex(idx);geo.computeVertexNormals()
 return geo
}
function crownMaterials(texture){
 const mat=new T.MeshLambertMaterial({map:texture,vertexColors:true,side:T.DoubleSide,alphaTest:.43})
 const depth=new T.MeshDepthMaterial({depthPacking:T.RGBADepthPacking,map:texture,side:T.DoubleSide,alphaTest:.43})
 for(const surface of [mat,depth]){
  surface.customProgramCacheKey=()=>texture===linden?'linden':'distantCrowns'
  surface.onBeforeCompile=s=>{
   if(surface===mat){
    clearSight(s)
    s.vertexShader=s.vertexShader.replace('#include <defaultnormal_vertex>',`#include <defaultnormal_vertex>
      vec3 crownN=normalize(vec3(position.x,1.9+(position.y-4.)*.52,position.z));
      transformedNormal=normalize(mat3(viewMatrix)*mat3(instanceMatrix)*crownN);`)
    s.fragmentShader=s.fragmentShader.replace('#include <normal_fragment_begin>',`#include <normal_fragment_begin>
      normal*=faceDirection;`)
   }
   s.uniforms.windTime=breezeTime
   s.vertexShader='attribute vec2 leafCoord; varying vec2 leafUV; uniform float windTime;\n'+s.vertexShader.replace('#include <begin_vertex>',`#include <begin_vertex>
    leafUV=leafCoord;
    float phase=dot(instanceMatrix[3].xz,vec2(.31,.17))-windTime*1.52;
    float gust=sin(phase)+.36*sin(phase*2.7+windTime*.52);
    transformed.x+=.00135*position.y*position.y*gust;
    transformed.y+=.037*sin(2.4*phase+position.x+position.z)*leafCoord.x;`)
   bendTree(s)
   if(texture===linden)s.fragmentShader='varying vec2 leafUV;\n'+s.fragmentShader.replace('#include <alphatest_fragment>',`
    float ragged=.018*sin(69.*leafUV.x+41.*leafUV.y)+.015*cos(147.*leafUV.y-83.*leafUV.x);
    vec2 distLeaf=abs(leafUV);
    float margin=max(max(distLeaf.x,distLeaf.y),length(distLeaf)*.83);
    if(margin>.47+ragged)discard;
    #include <alphatest_fragment>`)
   else s.fragmentShader='varying vec2 leafUV;\n'+s.fragmentShader.replace('#include <alphatest_fragment>',`
    float trim=.035+.016*sin(137.*leafUV.x)+.011*cos(253.*leafUV.x)+.33*leafUV.x*leafUV.x;
    if(leafUV.y+.5<trim)discard;
    #include <alphatest_fragment>`)
  }
 }
 return {mat,depth}
}
// Pendant shoots grow from the same forks used by timberGeometry.
function hangingShoots(type){
 const pos=[],uv=[],col=[],idx=[]
 function add(p,x,y,c){
  pos.push(p.x,p.y,p.z);uv.push(x,y);col.push(...c)
  return pos.length/3-1
 }
 broadleafSprays(type,(x,y,z,angle,tilt,width,shade,j)=>{
  if(j>=12)return
  const forward=new T.Vector3(Math.sin(angle),0,Math.cos(angle))
  const across=new T.Vector3(forward.z,0,-forward.x)
  const base=new T.Vector3(x,y,z).addScaledVector(forward,-.4*width*Math.sin(tilt))
  base.y-=.4*width*Math.cos(tilt)
  for(const s of [-1,1]){
   const depth=.61+.34*Math.cos(17*j+s)
   let prev
   for(let k=0;k<=9;k++){
    const t=k/9
    const node=base.clone().addScaledVector(forward,t*(1.13+.27*s)).addScaledVector(across,s*t*(.53+.12*Math.sin(j+t*4)))
    node.y+=.36*t-depth*t*t
    const r=.012-.008*t
    const v=add(node.clone().addScaledVector(across,r),0,0,[.084,.055,.034])
    add(node.clone().addScaledVector(across,-r),1,0,[.108,.066,.037])
    const upper=node.clone(),lower=node.clone()
    upper.y+=r;lower.y-=r
    add(upper,0,0,[.127,.084,.043])
    add(lower,1,0,[.077,.046,.026])
    if(k)idx.push(prev,prev+1,v,prev+1,v+1,v,prev+2,prev+3,v+2,prev+3,v+3,v+2)
    prev=v
    if(k<3)continue
    for(const side of [-1,1]){
     const a=j*7+k*1.72+s+side*.85
     const blade=across.clone().multiplyScalar(side).addScaledVector(forward,.48+.41*Math.sin(a))
     blade.y=-.61+.57*Math.cos(a*3)
     blade.normalize()
     const rib=new T.Vector3(-blade.z,.42*Math.sin(a),blade.x).normalize()
     const len=.149+.041*Math.sin(a*7)
     const exposure=.79+.26*Math.sin(a*12)+.24*t
     // The first section is a narrow petiole. Twist the blade about the midrib.
     let prevRow
     for(const f of [0,.12,.32,.56,.8,1]){
      const u=Math.max(0,(f-.12)/.88)
      const width=.009+.325*Math.pow(Math.sin(Math.PI*u),.76)*(1.23-.54*u)
      const arc=.135*Math.sin(u*3.14)-.11*u*u
      const row=pos.length/3
      for(const edge of [-1,0,1]){
       const p=node.clone().addScaledVector(blade,len*f).addScaledVector(rib,len*width*edge)
       p.y+=len*(arc+width*(edge*.53*Math.sin(a+u*2.7)-Math.abs(edge)*.23))
       const light=exposure*(.66+.36*f+.09*edge*Math.sin(a))
       add(p,.5+.49*edge,f,[.095*light,.185*light,.033*light])
      }
      if(prevRow!==undefined)for(let q=0;q<2;q++){
       const v=prevRow+q
       idx.push(v,v+1,v+3,v+1,v+4,v+3)
      }
      prevRow=row
     }
    }
   }
  }
 })
 const geo=new T.BufferGeometry()
 for(const [name,array,size] of [['position',pos,3],['uv',uv,2],['color',col,3]])geo.setAttribute(name,new T.Float32BufferAttribute(array,size))
 geo.setIndex(idx);geo.computeVertexNormals()
 return geo
}
function nearBranches(){
 const map=leafVeins()
 const material=new T.MeshLambertMaterial({map,side:T.DoubleSide,vertexColors:true})
 material.onBeforeCompile=shader=>{
  clearSight(shader);bendTree(shader)
  shader.uniforms.shootSun={value:new T.Vector3(-39,37,28).normalize()}
  shader.fragmentShader='uniform vec3 shootSun;\n'+shader.fragmentShader.replace('#include <opaque_fragment>',`
   vec3 lightDir=mat3(viewMatrix)*shootSun;
   float through=max(0.,-dot(normal,lightDir));
   float glow=pow(max(0.,dot(normalize(vViewPosition),-lightDir)),4.);
   float blade=smoothstep(.04,.19,vMapUv.y);
   outgoingLight+=diffuseColor.rgb*vec3(1.13,1.,.51)*blade*(.18+through*(.29+.54*glow));
   #include <opaque_fragment>`)
  shader.uniforms.windTime=breezeTime
  shader.vertexShader='uniform float windTime;\n'+shader.vertexShader.replace('#include <project_vertex>',`
   float phase=dot(instanceMatrix[3].xz,vec2(.31,.17))-windTime*1.52;
   transformed.x+=.018*sin(phase)+.009*uv.y*sin(phase*2.7+position.z*5.);
   transformed.y+=.011*uv.y*sin(phase*3.+position.x*5.);
   #include <project_vertex>`)
 }
 const batches=[0,1].map(type=>{
  const m=new T.InstancedMesh(hangingShoots(type),material,48)
  m.receiveShadow=true;m.frustumCulled=false;m.count=0;world.add(m)
  return m
 })
 return p=>{
  for(const m of batches)m.count=0
  for(const [x,z,h,turn,type] of treeSites){
   if(type===2||(x-p.x)**2+(z-p.z)**2>17*17)continue
   const m=batches[type]
   if(m.count===m.instanceMatrix.count)continue
   placement.position.set(x,elevation(x,z),z)
   placement.rotation.set(0,turn,0);placement.scale.setScalar(h*.1)
   placement.updateMatrix();m.setMatrixAt(m.count++,placement.matrix)
  }
  for(const m of batches)m.instanceMatrix.needsUpdate=true
 }
}
// A folded blade with a raised centre rib. Vary the arc between upright
// young leaves and older outer leaves drooping back towards the soil.
function woodlandHerbs(){
 const xyz=[],uv=[],rgb=[],idx=[]
 for(let j=0;j<12;j++){
  const a=j*2.39996,s=Math.sin(a),c=Math.cos(a),spread=.19+j*.03
  const rise=.44-.016*j+.07*Math.sin(7*j)
  const base=xyz.length/3
  for(let k=0;k<=5;k++){
   const t=k/5,r=.025+spread*t
   const y=rise*Math.sin(t*(1.46+.096*j))
   const w=.003+(.05+.026*Math.cos(j*2.2))*Math.sin(Math.PI*t)**.72
   for(const side of [-1,0,1]){
    const bend=side*w+.035*Math.sin(t*3.1+j)*t
    xyz.push(r*s+c*bend,y-w*(.21*Math.abs(side)+.31*side*Math.sin(a+3*t)),r*c-s*bend)
    uv.push(.5+.5*side,t)
    const light=(.22+.84*t)*(.93+.2*Math.cos(j*3.7))
    rgb.push(light*(.124+.04*t),light*.255,light*.058)
   }
   if(k)for(let l=0;l<2;l++){
    const i=base+(k-1)*3+l
    idx.push(i,i+3,i+1,i+1,i+3,i+4)
   }
  }
 }
 const geo=new T.BufferGeometry()
 for(const [key,data,n] of [['position',xyz,3],['uv',uv,2],['color',rgb,3]])geo.setAttribute(key,new T.Float32BufferAttribute(data,n))
 geo.setIndex(idx);geo.computeVertexNormals()
 const plants=new T.InstancedMesh(geo,new T.MeshStandardMaterial({map:leafVeins(),vertexColors:true,roughness:.48,side:T.DoubleSide}),900)
 plants.count=0;plants.receiveShadow=true;plants.frustumCulled=false
 breeze(plants,false,true)
 plants.material.customProgramCacheKey=()=>'broadGroundLeaves'
 world.add(plants)
 return plants
}
