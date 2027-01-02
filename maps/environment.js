// Fixed UV regions keep adjacent crowns outside each silhouette.
const linden=new T.TextureLoader().load(lindenPhoto)
linden.colorSpace=T.SRGBColorSpace;linden.anisotropy=4
const canopy=new T.TextureLoader().load(foliagePhoto)
canopy.colorSpace=T.SRGBColorSpace
canopy.anisotropy=4
// Use the same displacement in the colour pass and the sun's depth pass.
// Keep the canopy and the sun shadow intact when a trunk crosses the view.
// Fade only fragments inside a widening corridor between lens and player.
const playerFocus={value:new T.Vector3()}
function clearSight(shader,trunk=false){
 if(trunk){
  shader.uniforms.playerFocus=playerFocus
  shader.vertexShader='uniform vec3 playerFocus; varying float woodFade;\n'+shader.vertexShader.replace('#include <project_vertex>',`#include <project_vertex>
   vec2 segment=playerFocus.xz-cameraPosition.xz;
   vec2 tree=instanceMatrix[3].xz-cameraPosition.xz;
   float t=dot(tree,segment)/max(dot(segment,segment),.001);
   float gap=length(tree-clamp(t,0.,1.)*segment);
   woodFade=max(smoothstep(.42,.79,gap),smoothstep(.97,1.08,t));`)
  shader.fragmentShader='varying float woodFade;\n'+shader.fragmentShader.replace('#include <clipping_planes_fragment>',`#include <clipping_planes_fragment>
   if(woodFade<1. && woodFade<=fract(52.982*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715)))))discard;`)
  return
 }
 shader.uniforms.playerFocus=playerFocus
 shader.vertexShader='uniform vec3 playerFocus; varying vec3 sightPoint; varying vec3 sightAxis;\n'+shader.vertexShader.replace('#include <project_vertex>',`#include <project_vertex>
  sightPoint=mvPosition.xyz;
  sightAxis=(viewMatrix*vec4(playerFocus+vec3(0.,1.02,0.),1.)).xyz;`)
 shader.fragmentShader='varying vec3 sightPoint; varying vec3 sightAxis;\n'+shader.fragmentShader.replace('#include <clipping_planes_fragment>',`#include <clipping_planes_fragment>
  if(sightPoint.z>sightAxis.z+.08){
   float t=clamp(sightPoint.z/min(-.1,sightAxis.z),0.,1.);
   vec2 offsetSight=sightPoint.xy-t*sightAxis.xy;
   offsetSight.y*=.57;
   float gap=length(offsetSight);
   float cutoff=.21+.44*t;
   if(gap<cutoff)discard;
   if(gap<cutoff+.23){
    float maskSight=fract(52.982*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))));
    if(maskSight>smoothstep(cutoff,cutoff+.23,gap))discard;
   }
  }`)
}

const breezeTime={value:0}
// A moving 12.8 m patch retains footprints in world space while plants recover.
// Red records low shoe contacts, green the broader passage of a torso.
const plantPressure=(()=>{
 const n=128,origin=new T.Vector2(),foot=new T.Vector3()
 const pixels=new Float32Array(n*n*2),prior=new Float32Array(pixels.length)
 const map=new T.DataTexture(new Uint8Array(pixels.length),n,n,T.RGFormat)
 map.magFilter=map.minFilter=T.LinearFilter
 map.needsUpdate=true
 function stamp(x,z,radius,channel,amount){
  const u=x*10-origin.x-.5,v=z*10-origin.y-.5
  const right=Math.min(n-1,u+radius),bottom=Math.min(n-1,v+radius)
  for(let j=Math.max(0,Math.ceil(v-radius));j<=bottom;j++){
   for(let i=Math.max(0,Math.ceil(u-radius));i<=right;i++){
    const d=((i-u)**2+(j-v)**2)/(radius*radius)
    if(d>=1)continue
    const k=2*(i+n*j)+channel
    pixels[k]=Math.max(pixels[k],255*amount*(1-d)*(1-d))
   }
  }
 }
 function actor(p,soles,scale){
  if(Math.abs(p.x-hero.position.x)>6.6||Math.abs(p.z-hero.position.z)>6.6)return
  stamp(p.x,p.z,7.6*scale,1,1)
  for(const ankle of soles){
   ankle.getWorldPosition(foot)
   const gap=(foot.y-footHeight(foot.x,foot.z))/scale
   const force=1-T.MathUtils.smoothstep(gap,.11,.31)
   if(force>0)stamp(foot.x,foot.z,3.8*scale,0,force)
  }
 }
 function step(dt){
  const p=hero.position,x=Math.round(p.x*10)-n/2,z=Math.round(p.z*10)-n/2
  const dx=x-origin.x,dz=z-origin.y
  if(dx||dz){
   prior.set(pixels);pixels.fill(0)
   const first=Math.max(0,-dx),end=Math.min(n,n-dx)
   if(end>first)for(let j=Math.max(0,-dz);j<Math.min(n,n-dz);j++){
    const source=(j+dz)*n+dx
    pixels.set(prior.subarray(2*(source+first),2*(source+end)),2*(n*j+first))
   }
   origin.set(x,z)
  }
  const grass=Math.exp(-dt*1.65),bush=Math.exp(-dt*4.4)
  for(let k=0;k<pixels.length;k+=2){
   pixels[k]*=grass;pixels[k+1]*=bush
  }
  if(!transport.riding)actor(p,ankles,1)
  for(const m of mobs)if(m.body.visible)actor(m.body.position,m.soles,m.body.scale.y)
  map.image.data.set(pixels)
  map.needsUpdate=true
 }
 function apply(shader,blade){
  shader.uniforms.contactField={value:map}
  shader.uniforms.fieldOrigin={value:origin}
  shader.vertexShader='uniform sampler2D contactField; uniform vec2 fieldOrigin;\n'+shader.vertexShader.replace('#include <project_vertex>',`
   vec3 plant=(instanceMatrix*vec4(position,1.)).xyz;
   vec2 patchUV=(plant.xz*10.-fieldOrigin)/128.;
   if(max(abs(patchUV.x-.5),abs(patchUV.y-.5))<.49){
    vec2 tick=vec2(1./128.,0.);
    float pressure=texture2D(contactField,patchUV).${blade?'r':'g'};
    if(pressure>.001){
     vec2 push=vec2(texture2D(contactField,patchUV-tick.xy).${blade?'r':'g'}-texture2D(contactField,patchUV+tick.xy).${blade?'r':'g'},
                    texture2D(contactField,patchUV-tick.yx).${blade?'r':'g'}-texture2D(contactField,patchUV+tick.yx).${blade?'r':'g'});
     float h=max(position.y,0.);
     vec2 localPush=vec2(dot(push,instanceMatrix[0].xz),dot(push,instanceMatrix[2].xz))/length(instanceMatrix[0].xyz);
     transformed.xz+=localPush*h*${blade?'1.25':'1.42'};
     transformed.y-=h*pressure*${blade?'.81':'.42'};
    }
   }
   #include <project_vertex>`)
 }
 return {step,apply}
})()
function breeze(mesh,blade=false,shrub=false){
 const mat=mesh.material
 const depth=new T.MeshDepthMaterial({depthPacking:T.RGBADepthPacking,map:mat.map,alphaTest:mat.alphaTest,side:mat.side})
 if(mesh.castShadow)mesh.customDepthMaterial=depth
 for(const material of [mat,depth]){
  const original=material.onBeforeCompile
  material.customProgramCacheKey=()=>blade?'grassWind':shrub?'shrubWind':'canopyWind'
  material.onBeforeCompile=(shader,renderer)=>{
   original.call(material,shader,renderer)
   if(blade||shrub)plantPressure.apply(shader,blade)
   if(blade){
    // Waxy translucent blades receive diffuse light from both sides.
    shader.fragmentShader=shader.fragmentShader.replace('#include <normal_fragment_begin>',`#include <normal_fragment_begin>
     normal*=faceDirection;`).replace('#include <opaque_fragment>',`
     outgoingLight+=diffuseColor.rgb*.155;
     #include <opaque_fragment>`)
    shader.vertexShader=shader.vertexShader.replace('#include <defaultnormal_vertex>',`#include <defaultnormal_vertex>
     transformedNormal=normalize(transformedNormal*.37+mat3(viewMatrix)*vec3(0.,1.,0.));`)
   }
   shader.uniforms.windTime=breezeTime
   shader.vertexShader='uniform float windTime;\n'+shader.vertexShader.replace('#include <begin_vertex>',`#include <begin_vertex>
    vec2 root=instanceMatrix[3].xz;
    float phase=dot(root,vec2(.31,.17))-windTime*1.52;
    float gust=sin(phase)+.36*sin(phase*2.7+windTime*.52);
    float bend=${blade?'max(position.y,0.)*.147':'pow(position.y+.5,2.)*.012'};
    vec3 localWind=vec3(instanceMatrix[0].x,0.,instanceMatrix[2].x);
    transformed+=normalize(localWind)*bend*gust;`)
  }
 }
}
function vegetationPlane(left,right,bottom=0,capacity=6000){
 const geometry=new T.PlaneGeometry(1,1),uv=geometry.attributes.uv
 for(let j=0;j<uv.count;j++)uv.setXY(j,(left+(right-left)*uv.getX(j))/1536,bottom+(1-bottom)*uv.getY(j))
 // Cut the photographed lower trunk out of each crown, including its shadow.
 const mat=new T.MeshLambertMaterial({map:linden,alphaTest:.47,side:T.DoubleSide})
 // Upward-biased normals prevent dark vertical bands where cards cross.
 mat.onBeforeCompile=s=>{
  s.vertexShader=s.vertexShader.replace('#include <defaultnormal_vertex>',`#include <defaultnormal_vertex>
   transformedNormal=mat3(viewMatrix)*vec3(0.,1.,0.);`)
  clearSight(s)
  s.fragmentShader=s.fragmentShader.replace('#include <normal_fragment_begin>' ,`#include <normal_fragment_begin>
   normal*=faceDirection;`)
 }
 const m=new T.InstancedMesh(geometry,mat,capacity)
 m.count=0;m.castShadow=true;m.receiveShadow=true;breeze(m)
 world.add(m)
 return m
}
const shrubs=vegetationPlane(0,1536,0,18000)
const treeSites=[],bushSites=[],extraShrubs=[]
const placement=new T.Object3D()
function plantCard(m,x,y,z,w,h,angle,tint){
 if(m===shrubs&&m.count>=m.instanceMatrix.count){
  // Extra cards receive light but do not add another shadow pass.
  m=extraShrubs[extraShrubs.length-1]
  if(!m||m.count===m.instanceMatrix.count){
   m=new T.InstancedMesh(shrubs.geometry,shrubs.material,16384)
   m.count=0;m.receiveShadow=true
   world.add(m);extraShrubs.push(m)
  }
 }
 if(m.count>=m.instanceMatrix.count)return
 placement.position.set(x,y+h/2,z);placement.scale.set(w,h,1)
 placement.rotation.y=angle;placement.updateMatrix()
 m.setMatrixAt(m.count,placement.matrix);m.setColorAt(m.count++,tint)
}
function plantTree(x,z,type,h,turn){
 // Kotliarevskoho 17: move two trees off the gable and side wall.
 if(x===177&&z===991)[x,z]=[171,987]
 if(Math.hypot(x-167.755,z-993.234)<.03)[x,z]=[164,992]
 if(z>930&&z<995&&southPaths.some(path=>g.isPointInPath(path,x,z)))return
 if(railClearance(x,z))return
 // Keep the museum street balustrade and its footway clear of tree trunks.
 if(x>=356&&x<=390&&z>=635&&z<=664&&Math.abs((x-389.22)*26.62+(z-636.05)*32.92)<48)return
 // Soborna 11. Keep the two shop approaches and the east wall clear.
 if(x>640&&x<687&&z>560&&z<595){
  const c=Math.cos(soborna11Angle),s=Math.sin(soborna11Angle)
  const t=(x-682.51)*c-(z-581.32)*s,d=(x-682.51)*s+(z-581.32)*c
  if(d>0&&d<12&&(Math.abs(t-20.3)<3||Math.abs(t-34.1)<2))
   [x,z]=parkFrame(682.51,581.32,soborna11Angle).at(t<27?14:29,d>7.5?d:4.1)
  if(t<0&&t>-2&&d<0&&d>-13)[x,z]=parkFrame(682.51,581.32,soborna11Angle).at(-3.3,d)
 }
 treeSites.push([x,z,h,turn,type])
}
function addTree(x,z){
 const type=Math.floor(rand()*2),h=7+rand()*7,turn=rand()*Math.PI
 if(Math.abs((x-241)*.82-(z-448)*.57)<3.6&&Math.abs((x-241)*.57+(z-448)*.82)<12)return
 plantTree(x,z,type,h,turn)
}
function bush(x,z,h,w=h*1.6){
 // Keep the entire apron clear, including the shoulders of the garage doors.
 if(x>554&&x<582&&z>148&&z<202&&sotniCourtAccess.some(({id,e})=>{
  if(id!==1058013869&&id!==1058015868)return false
  const t=(x-e.x)*e.dx+(z-e.z)*e.dz,d=(x-e.x)*e.dz-(z-e.z)*e.dx
  return t>-.4&&t<e.l+.4&&d>0&&d<4.9
 }))return
 if(railClearance(x,z))return
 bushSites.push([x,z,h])
 const tint=new T.Color(.55,.74,.58).multiplyScalar(.83+.19*Math.sin(x*11+z))
 for(let i=0;i<3;i++)plantCard(shrubs,x,elevation(x,z)-.06,z,w,h,i*Math.PI/3+x*29,tint)
}
const noiseCanvas=document.createElement('canvas');noiseCanvas.width=noiseCanvas.height=512
const nc=noiseCanvas.getContext('2d')
nc.fillStyle='#888';nc.fillRect(0,0,512,512)
for(let i=0;i<95000;i++){
 nc.fillStyle=rand()<.5?'#ffffff66':'#00000066'
 nc.fillRect(rand()*512,rand()*512,1+rand()*2,1+rand()*6)
}
const grain=new T.CanvasTexture(noiseCanvas)
grain.wrapS=grain.wrapT=T.RepeatWrapping;grain.anisotropy=8

// Map evidence controls positions. Species and mature height remain estimates.
// Keep the original random stream and favour individual nodes over sampled rows.
const centrePlantings=[]
function fitCentreGreen(lawn){
 const locked=new Set()
 function clear(x,z){
  return x>=3&&x<=997&&z>=3&&z<=997&&lawn(x,z)&&free(x,z)&&!railClearance(x,z)
 }
 for(const [id,kind,u,v] of centreGreen){
  const hedge=kind==='hedge'
  let placed=false
  for(const distance of (hedge?[0,.32]:[0,.45,.9,1.35,1.8])){
   for(let j=0;j<(distance?12:1);j++){
    const x=u+Math.sin(j*Math.PI/6)*distance,z=v+Math.cos(j*Math.PI/6)*distance
    if(!clear(x,z))continue
    if(hedge){
     if(!bushSites.some(([a,b])=>(x-a)**2+(z-b)**2<.09))bush(x,z,.85+.05*Math.sin(u),1.22)
     centrePlantings.push([id,kind,x,z,.85])
    }else{
     let best=null,near=3.45**2
     for(const site of treeSites){
      const d=(x-site[0])**2+(z-site[1])**2
      if(d<near){best=site;near=d}
     }
     if(best&&locked.has(best))continue
     if(best){
      best[0]=x;best[1]=z
     }else{
      const k=Math.round(u*100+v*250)
      plantTree(x,z,k%2,7.4+(k%38)*.1,k%628*.01)
      best=treeSites[treeSites.length-1]
     }
     locked.add(best)
     centrePlantings.push([id,kind,...best])
    }
    placed=true
    break
   }
   if(placed)break
  }
 }
}

// Estimated trees only. Keep the centre footway axes clear without rerolling species.
const walkTreeMoves=[
 [567.03536,163.30436,564.535,165.304],
 [577.44956,194.79352,575.45,190.794],
 [417.2735,115.3343,415.07,112.52,true],
 [430.1846,112.3242,431.98,110.41,true],
 [618.2,197.48,617.87,197.11,true], // existing tree pit in paving
 [364.48,178.45,359.98,178.45],
 [364.08,168.86,359.58,168.86],
 [363.11,145.08,358.94,144.25],
 [362.74,135.98,358.57,135.15],
 [750,147,752.29,145.47],
 [571,489,570.17,487.75],
 [500,464,501.85,464.77],
 [528,442,525.7,439.7],
 [519,424,516.5,424],
 [274,442,271.92,442.86],
 [225,465,223.95,462.46,true], // surveyed verge, independent of random grass colour
 [241,459,240.46,456.3],
 [306,433,306.34,431.28],
 [333,450,335.54,448.95],
 [947.23,384.82,948.11,380.41],
 [916.5,353.33,918.03,349.63],
 [345.74,117.67,343.93,114.97],
 [430.5,692.48,427.49,693.73],
 [463.46,303.04,464.32,300.96],
 [419.6,306.05,419.89,304.58],
 [812.48,471.18,813.72,474.18]
]
function clearWalkTrees(lawn){
 for(const [x,z,u,v,paved] of walkTreeMoves){
  const tree=treeSites.find(([a,b])=>(x-a)**2+(z-b)**2<.001)
  if(!tree||centrePlantings.some(([,k,a,b])=>(x-a)**2+(z-b)**2<.001))continue
  if((!paved&&!lawn(u,v))||!free(u,v)||railClearance(u,v))continue
  tree[0]=u
  tree[1]=v
 }
}

// Scatter on the grass mask only. Keep the simulation's random stream independent.
function groundCover(){
 const pixels=g.getImageData(0,0,map.width,map.height).data
 function lawn(x,z){
  for(const [cx,cz,dx,dz,half] of pavedEntrances){
   if(Math.abs((x-cx)*dx+(z-cz)*dz)<half+.38&&Math.abs((x-cx)*dz-(z-cz)*dx)<1.86)return false
  }
  const i=4*(Math.floor(z*3)*map.width+Math.floor(x*3))
  return pixels[i+1]>pixels[i]+6&&pixels[i]>pixels[i+2]&&pixels[i]<155
 }
 let state=731
 const random=()=> (state=state*16807%2147483647)/2147483647
 for(const [x,z,h] of treeSites){
  for(let j=0;j<4;j++){
   const a=random()*6.28,r=.45+random()*h*.21
   const u=x+r*Math.sin(a),v=z+r*Math.cos(a)
   if(lawn(u,v))bush(u,v,.34+random()*.81)
  }
 }
 for(const [x,z] of [[785,102],[802,101],[780,105],[806,106],[786,112],[800,111]]){
  if(lawn(x,z)&&free(x,z)){plantTree(x,z,0,9+random()*4,x);bush(x,z,1.2)}
 }
 fitCentreGreen(lawn)
 // Keep the forecourt lamps and the council rear facade clear of scattered trees.
 for(let i=treeSites.length-1;i>=0;i--){
  const [x,z]=treeSites[i]
  if(Math.hypot(x-875.42,z-151.73)<.6||Math.hypot(x-861.61,z-131.64)<.6)treeSites.splice(i,1)
 }
 for(const [x,z,type,h,turn] of cinemaSite.trees){
  if(lawn(x,z)&&free(x,z)&&!treeSites.some(([u,v])=>Math.hypot(u-x,v-z)<2.5))plantTree(x,z,type,h,turn)
 }
 clearWalkTrees(lawn)
 // Keep trees in the two planted strips, away from the three doorways.
 const archEdge=sotniArchesFront
 for(const [t,d] of [[2.3,5.75],[8.65,5.75],[20.26,5.75],[25.7,5.75]]){
  const [x,z]=archEdge.at(t,d)
  const tree=treeSites.find(([a,b])=>Math.hypot(x-a,z-b)<2.1)
  if(tree){tree[0]=x;tree[1]=z}
  else if(free(x,z))plantTree(x,z,0,9+t*.06,t)
 }
 // Paving rectangles exported with the Blender sites, in map metres.
 for(const [x,z,dx,dz,w,b] of [...brigadeFlat21Paths,...brigadeFlat25Paths,...dormSixPaths,...sixStorePaths,...sotniArchesPaths,...sotniCourtPaths]){
  const X=Math.abs(dx)*w+Math.abs(dz)*b+.5,Z=Math.abs(dz)*w+Math.abs(dx)*b+.5
  for(let i=Math.floor((x-X)*3);i<=(x+X)*3;i++)for(let j=Math.floor((z-Z)*3);j<=(z+Z)*3;j++){
   const u=(i+.5)/3-x,v=(j+.5)/3-z
   if(Math.abs(u*dx+v*dz)<w+.38&&Math.abs(u*dz-v*dx)<b+.38)pixels[4*(j*map.width+i)+1]=0
  }
 }
 // Conform the lawn cutout to the two widths of the exchange forecourt.
 for(let a=900;a<1043;a++)for(let b=470;b<545;b++){
  const x=(a+.5)/3-300.69,z=(b+.5)/3-169.525
  const depth=x-.0194*z
  if(depth>0&&depth<45.9&&Math.abs(z+.0194*x)<(depth<20.1?10.42:6.04))pixels[4*(b*map.width+a)+1]=0
 }
 // Mask the Blender driveway in the grass cache without changing tree placement.
 for(let j=1;j<nwHallDrive.length;j++){
  const [x,z]=nwHallDrive[j-1],[u,v]=nwHallDrive[j]
  const dx=u-x,dz=v-z,len2=dx*dx+dz*dz
  for(let a=Math.floor((Math.min(x,u)-3)*3);a<=(Math.max(x,u)+3)*3;a++)
   for(let b=Math.floor((Math.min(z,v)-3)*3);b<=(Math.max(z,v)+3)*3;b++){
    const X=(a+.5)/3-x,Z=(b+.5)/3-z
    const t=Math.max(0,Math.min(1,(X*dx+Z*dz)/len2))
    if((X-t*dx)**2+(Z-t*dz)**2<2.46**2)pixels[4*(b*map.width+a)+1]=0
   }
 }
 for(const mesh of extraShrubs){
  mesh.userData.total=mesh.count
  groundBatch(mesh,18,4)()
 }
 const ctx=surfaces.contactMap.image.getContext('2d')
 for(const [x,z,h] of treeSites){
  const radius=h*.49
  const shade=ctx.createRadialGradient(x,z,0,x,z,radius)
  shade.addColorStop(0,'#000000ad');shade.addColorStop(.24,'#00000060');shade.addColorStop(1,'#00000000')
  ctx.fillStyle=shade;ctx.fillRect(x-radius,z-radius,2*radius,2*radius)
 }
 surfaces.contactMap.needsUpdate=true
 surfaces.farShade=distantShadows()
 // Cache one local patch of grass blades around the camera, with stable world-space seeds.
 const blades=new T.BufferGeometry(),pos=[],col=[]
 const indices=[]
 for(let i=0;i<14;i++){
  const a=random()*6.28,dx=Math.cos(a),dz=Math.sin(a)
  const radius=random()*.211,x=radius*dx,z=radius*dz
  const h=.075+random()*.16,w=.004+random()*.004,lean=.028+.14*random()
  const tone=.58+.56*random(),dry=random()>.83
  const start=pos.length/3
  for(const t of [0,.57,1]){
   const d=lean*t*t,r=w*(1-.45*t)
   for(const side of t===1?[0]:[-1,1]){
    pos.push(x+dx*d-dz*r*side,h*t*(1.32-.32*t)-.26*d,z+dz*d+dx*r*side)
    const l=tone*(.16+.84*t)
    col.push((dry?.38:.164)*l,(dry?.284:.255)*l,.061*l)
   }
  }
  indices.push(start,start+1,start+2,start+2,start+1,start+3,start+2,start+3,start+4)
 }
 blades.setIndex(indices)
 blades.setAttribute('position',new T.Float32BufferAttribute(pos,3))
 blades.setAttribute('color',new T.Float32BufferAttribute(col,3))
 blades.computeVertexNormals()
 const grass=new T.InstancedMesh(blades,new T.MeshLambertMaterial({side:T.DoubleSide,vertexColors:true}),12000)
 breeze(grass,true);grass.receiveShadow=true;grass.frustumCulled=false;world.add(grass)
 // Each patch has a deterministic seed. Keep only the current neighbourhood
 // and generate the entering row or column as the player crosses a boundary.
 function patchCache(mesh){
  let previous=new Map(),current=new Map()
  function append(i,j,generate){
   const key=i+4096*j,offset=mesh.count
   let patch=previous.get(key)
   const matrices=mesh.instanceMatrix.array,colors=mesh.instanceColor?.array
   if(patch){
    matrices.set(patch.matrices,offset*16)
    if(colors)colors.set(patch.colors,offset*3)
    mesh.count+=patch.count
   }else{
    generate(i,j)
    patch={count:mesh.count-offset,matrices:matrices.slice(offset*16,mesh.count*16),
     colors:colors?.slice(offset*3,mesh.count*3)}
   }
   current.set(key,patch)
  }
  function finish(){previous=current;current=new Map()}
  return {append,finish}
 }
 const tallPatches=patchCache(grass)
 const rebuildGrass=groundBatch(grass,4,.65)
 // A short understory covers the spaces between taller tufts. The same
 // world cell produces the same blades on every visit, even after teleporting.
 function shortGrass(){
  const points=[],tones=[],roots=[],fadeEnd=17.5
  for(let i=0;i<52;i++){
   const a=i*2.399963,reach=.234*Math.sqrt((i+.5)/52)
   const x=reach*Math.cos(a),z=reach*Math.sin(a)
   const turn=random()*6.283,c=Math.cos(turn),s=Math.sin(turn)
   const h=.042+.093*random(),w=.004+.008*random(),lean=.012+.067*random()
   const dry=random()>.79,light=.68+.48*random()
   points.push(x-w*c,0,z-w*s,x+w*c,0,z+w*s,x-lean*s,h,z+lean*c)
   for(const k of [.47,.55,1.14]){
    roots.push(x,z)
    tones.push((dry?.366:.164)*k*light,(dry?.317:.248)*k*light,(dry?.137:.068)*k*light)
   }
  }
  const geo=new T.BufferGeometry()
  geo.setAttribute('position',new T.Float32BufferAttribute(points,3))
  geo.setAttribute('bladeRoot',new T.Float32BufferAttribute(roots,2))
  geo.setAttribute('color',new T.Float32BufferAttribute(tones,3))
  geo.computeVertexNormals()
  const mat=new T.MeshLambertMaterial({side:T.DoubleSide,vertexColors:true})
  const m=new T.InstancedMesh(geo,mat,11*11*144)
  m.receiveShadow=true;m.count=0;m.setColorAt(0,new T.Color())
  mat.onBeforeCompile=s=>{
   s.uniforms.grassCentre=playerFocus
   s.vertexShader='attribute vec2 bladeRoot; uniform vec3 grassCentre;\n'+s.vertexShader.replace('#include <project_vertex>',`
    float distanceGrass=distance(grassCentre.xz,instanceMatrix[3].xz);
    float taper=1.-smoothstep(10.,${fadeEnd},distanceGrass);
    transformed.y*=taper;
    transformed.xz=mix(position.xz,transformed.xz,taper);
    // Collapse the flat triangle too, so no sliver remains when the CPU drops it.
    transformed.xz=mix(transformed.xz,bladeRoot,smoothstep(${fadeEnd-1},${fadeEnd},distanceGrass));
    #include <project_vertex>`)
   }
  breeze(m,true)
  m.material.customProgramCacheKey=()=>'shortSward'
  world.add(m)
  const rebuild=groundBatch(m,2,.51,fadeEnd),tint=new T.Color()
  const patches=patchCache(m)
  function generate(i,j){
    state=1+Math.abs(739391*i+27823*j)%2147483646
    for(let k=0;k<144;k++){
     const x=4*i+(k%12+random())/3,z=4*j+(Math.floor(k/12)+random())/3
     if(!lawn(x,z))continue
     const y=elevation(x,z)
     if(y< -11.78)continue
     const dx=(elevation(x+.18,z)-elevation(x-.18,z))/.36
     const dz=(elevation(x,z+.18)-elevation(x,z-.18))/.36
     if(dx*dx+dz*dz>.73)continue
     const patch=.5+.24*Math.cos(x*1.73+Math.sin(z*1.31))+.26*Math.sin(z*2.17+x*.84)
     const colour=.76+.42*patch+.18*random()
     placement.position.set(x,y-.009,z)
     placement.rotation.set(-Math.atan(dz),random()*6.28,Math.atan(dx),'ZXY')
     placement.scale.set(1,.41+.69*patch+.48*random(),1)
     placement.updateMatrix()
     m.setMatrixAt(m.count,placement.matrix)
     m.setColorAt(m.count++,tint.setRGB(colour*1.08,colour,colour*.88))
    }
  }
  let previous
  return p=>{
   const cx=Math.floor(p.x/4),cz=Math.floor(p.z/4),key=cx+cz*1024
   if(key===previous)return
   const savedOrder=placement.rotation.order
   previous=key;m.count=0
   for(let i=cx-5;i<=cx+5;i++)for(let j=cz-5;j<=cz+5;j++){
    if((i-cx)**2+(j-cz)**2>35)continue
    patches.append(i,j,generate)
   }
   patches.finish()
   placement.rotation.set(0,0,0,savedOrder)
   rebuild()
  }
 }
 function generateTall(i,j){
   state=1+Math.abs(1723*i+93563*j)
   for(let b=0;b<155;b++){
    const x=(i+random())*8,z=(j+random())*8
    if(!lawn(x,z))continue
    placement.position.set(x,elevation(x,z)-.018,z)
    placement.rotation.set(0,random()*6.28,0);placement.scale.setScalar(.52+random()*.85)
    placement.updateMatrix();grass.setMatrixAt(grass.count++,placement.matrix)
   }
 }
 const updateSward=shortGrass()
 const updateTrunks=forestFloor(),updateBushes=nearShrubs(),scatter=leafLitter(lawn)
 let lastCell,shrubCell
 return p=>{
  const patch=Math.floor(p.x/2)+Math.floor(p.z/2)*1024
  if(patch!==shrubCell){updateSward(p);updateBushes(p);shrubCell=patch}
  const cx=Math.floor(p.x/8),cz=Math.floor(p.z/8),key=cx+cz*256
  updateTrunks(p)
  if(key===lastCell)return
  scatter(p)
  lastCell=key;grass.count=0
  for(let i=cx-3;i<=cx+3;i++)for(let j=cz-3;j<=cz+3;j++){
   tallPatches.append(i,j,generateTall)
  }
  tallPatches.finish()
  rebuildGrass()
 }
}

// A shallow folded leaf catches grazing light. Group litter around the canopy drip line.
function leafLitter(lawn){
 const geo=new T.BufferGeometry()
 geo.setAttribute('position',new T.Float32BufferAttribute([
  0,0,-.068,-.037,.009,0,0,0,.063, 0,0,-.068,0,0,.063,.036,.014,0
 ],3));geo.computeVertexNormals()
 const leaves=new T.InstancedMesh(geo,new T.MeshLambertMaterial({side:T.DoubleSide}),36000)
 leaves.count=0;leaves.receiveShadow=true
 const stone=new T.InstancedMesh(new T.IcosahedronGeometry(.052,0),new T.MeshStandardMaterial({roughness:.92}),7000)
 stone.receiveShadow=true;stone.count=0
 const shades=[0x67532b,0x897040,0x55452c,0x595c32,0x9e7134,0x574d40].map(c=>new T.Color(c))
 let seed=127
 const rnd=()=> (seed=seed*16807%2147483647)/2147483647
 // Spatially index tree centres, then regenerate the same cluster at a
 // given tree regardless of which direction the player approached from.
 const cells=new Map(),plants=woodlandHerbs()
 for(const site of treeSites){
  const key=Math.floor(site[0]/12)+128*Math.floor(site[1]/12)
  if(!cells.has(key))cells.set(key,[])
  cells.get(key).push(site)
 }
 const shadowStamp=document.createElement('canvas')
 shadowStamp.width=shadowStamp.height=64
 const brush=shadowStamp.getContext('2d'),fade=brush.createRadialGradient(32,32,1,32,32,32)
 fade.addColorStop(0,'#090e07cf');fade.addColorStop(.42,'#0e130964');fade.addColorStop(1,'#11150d00')
 brush.fillStyle=fade;brush.fillRect(0,0,64,64)
 const shadows=new T.InstancedMesh(new T.PlaneGeometry(1,1).rotateX(-Math.PI/2),
  new T.MeshBasicMaterial({map:new T.CanvasTexture(shadowStamp),transparent:true,depthWrite:false}),plants.instanceMatrix.count)
 shadows.count=0;world.add(shadows)
 const pack=[leaves,stone,plants,shadows].map(m=>{
  if(m!==shadows)m.setColorAt(0,new T.Color(1,1,1))
  return groundBatch(m,4,1)
 })
 world.add(leaves,stone)
 const green=new T.Color()
 return p=>{
  leaves.count=stone.count=plants.count=shadows.count=0
  const cx=Math.floor(p.x/12),cz=Math.floor(p.z/12)
  const nearby=[]
  for(let i=cx-3;i<=cx+3;i++)for(let j=cz-3;j<=cz+3;j++)
   for(const [x,z,h] of cells.get(i+128*j)||[]){
    const d=(x-p.x)**2+(z-p.z)**2
    if(d<34**2)nearby.push([x,z,h,d])
   }
  nearby.sort((a,b)=>a[3]-b[3])
  for(const [x,z,h,d] of nearby){
   seed=1+Math.abs(Math.floor(x*7919+z*104729))%2147483646
   for(let k=0;k<8;k++){
    const angle=rnd()*6.283,r=.75+rnd()*h*.34
    const a=x+r*Math.sin(angle),b=z+r*Math.cos(angle)
    const size=.47+rnd()*.7
    for(let n=0;n<4;n++){
     const u=a+(rnd()-.5)*1.6,v=b+(rnd()-.5)*1.6
     const scale=size*(.39+rnd()*.69),rot=rnd()*6.283
     if(plants.count>=plants.instanceMatrix.count||d>26**2||!lawn(u,v)||!lawn(u+.32,v)||!lawn(u-.32,v)||!lawn(u,v+.32)||!lawn(u,v-.32))continue
     placement.position.set(u,elevation(u,v)-.025,v)
     placement.rotation.set(0,rot,0)
     placement.scale.set(scale*(1+.34*Math.cos(u*11)),scale*(.95+.38*Math.sin(a*7)),scale)
     placement.updateMatrix()
     plants.setMatrixAt(plants.count,placement.matrix)
     plants.setColorAt(plants.count++,green.setRGB(.59+.33*scale,.66+.26*scale,.74+.33*scale))
     const slopeX=elevation(u+.5,v)-elevation(u-.5,v),slopeZ=elevation(u,v+.5)-elevation(u,v-.5)
     placement.position.y+=.043
     placement.rotation.set(slopeZ,0,-slopeX);placement.scale.setScalar(scale*.95)
     placement.updateMatrix()
     shadows.setMatrixAt(shadows.count++,placement.matrix)
    }
   }
   for(let k=0;k<85;k++){
    const angle=rnd()*Math.PI*2,r=rnd()*h*.56
    const u=x+r*Math.sin(angle),v=z+r*Math.cos(angle)
    const m=rnd()<.075?stone:leaves
    const scale=.62+rnd(),length=.76+rnd(),shade=shades[Math.floor(rnd()*shades.length)]
    if(m.count>=m.instanceMatrix.count||(!lawn(u,v)&&k%9!==0))continue
    placement.position.set(u,elevation(u,v)+.013,v)
    placement.rotation.set(0,angle,0)
    placement.scale.set(scale,m===stone?.45:1,length)
    placement.updateMatrix()
    m.setMatrixAt(m.count,placement.matrix);m.setColorAt(m.count++,shade)
   }
  }
  for(const rebuild of pack)rebuild()
 }
}
// Preserve every instance, but pack only visible groups into the draw buffer.
// Never filter casters this way: an offscreen object can cast a visible shadow.
const groundBatches=[]
function groundBatch(mesh,cellSize,padding,focusRadius=0){
 if(mesh.castShadow)throw Error('Ground batch must not cast shadows')
 const matrices=mesh.instanceMatrix.array.slice()
 const colors=mesh.instanceColor?.array.slice()
 mesh.frustumCulled=false
 mesh.instanceMatrix.setUsage(T.DynamicDrawUsage)
 if(colors)mesh.instanceColor.setUsage(T.DynamicDrawUsage)
 let cells=[]
 function rebuild(){
  const groups=new Map(),point=new T.Vector3(),src=mesh.instanceMatrix.array
  for(let i=0;i<mesh.count;i++){
   point.fromArray(src,i*16+12)
   const key=Math.floor(point.x/cellSize)+4096*Math.floor(point.z/cellSize)
   let cell=groups.get(key)
   if(!cell){
    cell={box:new T.Box3(),ids:[],visible:null}
    groups.set(key,cell)
   }
   cell.box.expandByPoint(point)
   cell.ids.push(i)
  }
  cells=Array.from(groups.values())
  let cursor=0
  for(const cell of cells){
   cell.box.expandByScalar(padding)
   cell.start=cursor
   for(const i of cell.ids){
    matrices.set(src.subarray(i*16,i*16+16),cursor*16)
    if(colors)colors.set(mesh.instanceColor.array.subarray(i*3,i*3+3),cursor*3)
    cursor++
   }
   cell.end=cursor
   delete cell.ids
  }
 }
 groundBatches.push((view,eye,limit)=>{
  let changed=false
  for(const cell of cells){
   let visible=view.intersectsBox(cell.box)&&cell.box.distanceToPoint(eye)<limit
   if(visible&&focusRadius){
    // Use the same horizontal player distance as the shader. The eye trails
    // the player and the terrain can slope, so a 3D camera bound clips too soon.
    const {x,z}=playerFocus.value,{min,max}=cell.box
    const dx=Math.max(0,min.x-x,x-max.x),dz=Math.max(0,min.z-z,z-max.z)
    visible=dx*dx+dz*dz<=focusRadius*focusRadius
   }
   if(visible!==cell.visible){cell.visible=visible;changed=true}
  }
  if(!changed)return
  let count=0
  for(const cell of cells)if(cell.visible){
   mesh.instanceMatrix.array.set(matrices.subarray(cell.start*16,cell.end*16),count*16)
   if(colors)mesh.instanceColor.array.set(colors.subarray(cell.start*3,cell.end*3),count*3)
   count+=cell.end-cell.start
  }
  mesh.count=count
  if(!count)return
  mesh.instanceMatrix.clearUpdateRanges()
  mesh.instanceMatrix.addUpdateRange(0,count*16)
  mesh.instanceMatrix.needsUpdate=true
  if(colors){
   mesh.instanceColor.clearUpdateRanges()
   mesh.instanceColor.addUpdateRange(0,count*3)
   mesh.instanceColor.needsUpdate=true
  }
 })
 return rebuild
}
