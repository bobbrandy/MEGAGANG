// Fixed world-space impacts, shared by reflected waves and ballistic spray.
const footWaves=(()=>{
 const hits=Array.from({length:8},()=>new T.Vector4(0,0,0,1))
 let next=0
 const point=new T.Vector3()
 function land(ankle){
  const state=ankle.userData
  if(!state.landed)return
  state.landed=false
  ankle.localToWorld(point.set(0,-.071,-.042*state.sign))
  const floor=elevation(point.x,point.z)
  if(Math.abs(point.y-floor)>.09)return
  hits[next].set(point.x,floor,point.z,0)
  next=(next+1)%hits.length
 }
 function update(dt){
  for(const hit of hits)hit.w=selecting?1:Math.min(1,hit.w+dt)
  if(selecting||transport.riding||!dt)return
  for(const ankle of ankles)land(ankle)
  for(const mob of mobs)if(mob.body.visible&&mob.body.position.distanceToSquared(hero.position)<64)
   for(const ankle of mob.soles)land(ankle)
 }
 return {hits,update}
})()

// Linear scene capture, depth-based contact shading and a restrained film curve.
const renderView=(()=>{
 const size=new T.Vector2(),screen=new T.Scene(),eye=new T.OrthographicCamera(-1,1,1,-1,0,1)
 if(!renderer.capabilities.isWebGL2)return ()=>renderer.render(world,camera)
 const buffer=new T.WebGLRenderTarget(1,1,{depthTexture:new T.DepthTexture(1,1),samples:2,
  type:renderer.extensions.has('EXT_color_buffer_float')?T.HalfFloatType:T.UnsignedByteType})
 const uniforms={hits:{value:footWaves.hits},lightDepth:{value:null},eyeToSun:{value:new T.Matrix4()},inverseLens:{value:camera.projectionMatrixInverse},sunView:{value:new T.Vector3()},frame:{value:buffer.texture},depth:{value:buffer.depthTexture},resolution:{value:size},lensScale:{value:1}}
 // Bake broad sky obstruction once. Red tracks masonry, green the canopy,
 // blue the local terrain datum so roofs and upper floors stay bright.
 const skyMask=(()=>{
  const c=document.createElement('canvas'),g=c.getContext('2d')
  c.width=c.height=2048*atlasScale
  g.scale(atlasScale,atlasScale)
  const base=document.createElement('canvas');base.width=base.height=501
  const ctx=base.getContext('2d'),img=ctx.createImageData(501,501)
  let low=Infinity,high=-Infinity
  for(const h of relief){low=Math.min(low,h);high=Math.max(high,h)}
  const span=Math.max(1,high-low)
  for(let i=0;i<relief.length;i++){
   img.data[4*i+2]=255*(relief[i]-low)/span
   img.data[4*i+3]=255
  }
  ctx.putImageData(img,0,0)
  g.scale(2.048,2.048);g.drawImage(base,-1,-1,1002,1002)
  g.globalCompositeOperation='screen'
  g.lineJoin='round'
  const walls=new Path2D()
  for(const [k,d] of data)if(k>=6)walls.addPath(new Path2D(d))
  for(const [width,level] of [[15,29],[9,36],[5,62],[2.5,76],[1,124]]){
   g.lineWidth=width;g.strokeStyle='rgb('+level+',0,0)';g.stroke(walls)
  }
  const shade=g.createRadialGradient(0,0,0,0,0,1)
  shade.addColorStop(0,'#00fa00');shade.addColorStop(.24,'#009b00')
  shade.addColorStop(.65,'#003b00');shade.addColorStop(1,'#000000')
  g.fillStyle=shade
  for(const [x,z,h] of treeSites){
   const radius=h*.53
   g.save();g.translate(x,z);g.scale(radius,radius);g.fillRect(-1,-1,2,2);g.restore()
  }
  const map=new T.CanvasTexture(c);map.flipY=false
  uniforms.heightRange={value:new T.Vector2(low*.01,span*.01)}
  return map
 })()
 uniforms.skyMask={value:skyMask}
 // Capsule endpoints follow the posed skeleton in world space.
 const capacity=24
 const heels=Array.from({length:capacity},()=>new T.Vector3())
 const toes=Array.from({length:capacity},()=>new T.Vector3())
 const pulse=new T.Vector4()
 const projected=new T.Vector3()
 Object.assign(uniforms,{pulse:{value:pulse},heels:{value:heels},toes:{value:toes},soleCount:{value:0},eyeWorld:{value:camera.matrixWorld}})
 function gatherFeet(){
  let count=0
  function add(ankle,sign){
   const matrix=ankle.matrixWorld
   heels[count].set(0,-.059,.052*sign).applyMatrix4(matrix)
   toes[count].set(0,-.058,-.149*sign).applyMatrix4(matrix)
   count++
  }
  if(hero.visible)for(const ankle of ankles)add(ankle,1)
  for(const m of mobs){
   if(count+m.soles.length>capacity)continue
   if(m.body.visible&&m.body.position.distanceToSquared(camera.position)<225)
    for(const ankle of m.soles)add(ankle,-1)
  }
  uniforms.soleCount.value=count
 }
 const shader=new T.ShaderMaterial({uniforms,depthTest:false,depthWrite:false,
 vertexShader:`varying vec2 coord;
 void main(){coord=uv;gl_Position=vec4(position.xy,0.,1.);}`,
 fragmentShader:`uniform sampler2D frame,depth,lightDepth,skyMask;
 uniform vec2 heightRange;
 #include <packing>
 uniform mat4 eyeToSun,inverseLens,eyeWorld;
 uniform int soleCount;
 uniform vec4 pulse,hits[8];
 uniform vec3 heels[24],toes[24];
 uniform vec3 sunView;
 uniform vec2 resolution;
 uniform float lensScale;
 varying vec2 coord;
 float distanceAt(vec2 uv){
  return .15/(1.-texture2D(depth,uv).r*(1.-.15/820.));
 }
 float brightness(vec3 rgb){
  return sqrt(max(0.,dot(rgb,vec3(.2126,.7152,.0722))));
 }
 // Follow diagonal edges. Isolated subpixel detail needs a small symmetric
 // contribution too, but keep straight letter stems and flat surfaces intact.
 vec3 smoothEdges(vec3 center){
  vec2 dx=vec2(1./resolution.x,0.),dy=vec2(0.,1./resolution.y);
  vec3 l=texture2D(frame,coord-dx).rgb,r=texture2D(frame,coord+dx).rgb;
  vec3 b=texture2D(frame,coord-dy).rgb,t=texture2D(frame,coord+dy).rgb;
  float m=brightness(center),w=brightness(l),e=brightness(r),s=brightness(b),n=brightness(t);
  float hi=max(m,max(max(w,e),max(s,n)));
  float span=hi-min(m,min(min(w,e),min(s,n)));
  if(span<max(.032,.12*hi))return center;
  vec2 tangent=vec2(n-s,w-e);
  vec2 stepUV=.78*tangent/(length(tangent)+.001)/resolution;
  vec3 along=.5*(texture2D(frame,coord+stepUV).rgb+texture2D(frame,coord-stepUV).rgb);
  float diagonal=2.*abs(tangent.x*tangent.y)/(dot(tangent,tangent)+.0001);
  float isolated=smoothstep(.26,.86,abs(m-.25*(w+e+s+n))/span);
  return mix(mix(center,along,.52*diagonal),.25*(l+r+b+t),.29*isolated);
 }
 void main(){
  float z=distanceAt(coord);
  vec4 sampleColor=texture2D(frame,coord);
  vec3 c=smoothEdges(sampleColor.rgb);
  // Pressure front travels with the voice projectile. Depth rejection keeps
  // nearby faces, the player's back and foreground branches undistorted.
  if(pulse.w>0. && z>pulse.z-.14){
   vec2 delta=(coord-pulse.xy)*resolution;
   float radius=pulse.w*lensScale/pulse.z;
   float r=length(delta)/max(1.,radius);
   if(r>.5 && r<1.28){
    float slope=(r-.93)*9.;
    float wave=slope*exp(-slope*slope)+.29*exp(-105.*(r-.69)*(r-.69));
    vec2 shift=delta/max(1.,length(delta))*wave*min(8.,radius*.12)/resolution;
    vec2 sampleUV=coord+shift;
    float visible=smoothstep(pulse.z-.15,pulse.z+.09,distanceAt(sampleUV));
    c=mix(c,texture2D(frame,sampleUV).rgb,visible);
    c+=vec3(.066,.054,.037)*max(wave,0.)*visible;
   }
  }
  float noise=fract(52.982*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))));
  // Reconstruct a tangent plane from the nearer neighbour on each axis.
  // Choose one side at silhouettes so the foreground cannot tilt the background.
  vec3 ray=(inverseLens*vec4(coord*2.-1.,1.,1.)).xyz;
  if(z<85.){
   vec2 px=1./resolution;
   float l=distanceAt(coord-vec2(px.x,0.))-z;
   float r=distanceAt(coord+vec2(px.x,0.))-z;
   float b=distanceAt(coord-vec2(0.,px.y))-z;
   float t=distanceAt(coord+vec2(0.,px.y))-z;
   float dx=abs(l)<abs(r)?-l:r,dy=abs(b)<abs(t)?-b:t;
   float pixelSize=z/lensScale;
   vec3 tangentX=vec3(pixelSize,0.,0.)+ray*dx;
   vec3 tangentY=vec3(0.,pixelSize,0.)+ray*dy;
   vec3 n=normalize(cross(tangentX,tangentY));
   float ao=0.,radius=clamp(.65/pixelSize,3.,56.);
   float a=noise*1.570796;
   vec2 dir=vec2(cos(a),sin(a));
   // Three interleaved distances per quadrant, with real view-space falloff.
   for(int i=0;i<12;i++){
    float u=(float(i)+.72)/12.;
    vec2 offset=round(dir*max(1.45,radius*u*u));
    float sampleZ=distanceAt(coord+offset*px);
    vec3 delta=ray*(sampleZ-z)+vec3(offset*(sampleZ/lensScale),0.);
    float d2=dot(delta,delta);
    float above=max(0.,dot(delta,n)-.0018-.09*pixelSize);
    float angle=max(0.,above*inversesqrt(d2+.00001)-.055);
    ao+=angle*(1.-smoothstep(.005,.445,d2));
    dir=mat2(-.737,.676,-.676,-.737)*dir;
   }
   float shade=min(.62,.136*ao)*(1.-smoothstep(38.,85.,z));
   c*=1.-shade*vec3(1.,.951,.893);
  }
  // Terrain and river use disjoint alpha ranges. Trace reflections against
  // visible depth and retain sky lighting where the ray leaves the screen.
  float wet=clamp((1.-sampleColor.a)/.75,0.,1.);
  bool river=sampleColor.a<.2 && abs((eyeWorld*vec4(ray*z,1.)).y+11.78)<.12;
  if(river && z<80.){
   vec3 up=vec3(eyeWorld[0].y,eyeWorld[1].y,eyeWorld[2].y);
   float tilt=sampleColor.a-.1;
   vec3 N=normalize(up+vec3(tilt*.44,0.,tilt)*mat3(eyeWorld)*.71);
   vec3 bounce=reflect(normalize(ray),N);
   float rim=1.-clamp(dot(bounce,up),0.,1.);
   vec3 start=ray*z+up*.058;
   float lastT=0.;
   for(int i=0;i<22;i++){
    float t=.18+float(i)*(.133+.104*float(i));
    vec3 probe=start+t*bounce;
    if(probe.z>-.15)break;
    vec2 uv=.5+probe.xy*lensScale/(-probe.z*resolution);
    if(any(greaterThan(abs(uv-.5),vec2(.499))))break;
    float gap=-probe.z-distanceAt(uv);
    if(gap>0. && gap<.51+.29*t){
     float lo=lastT,hi=t;
     for(int j=0;j<4;j++){
      float m=(lo+hi)*.5;
      vec3 q=start+m*bounce;
      vec2 at=.5+q.xy*lensScale/(-q.z*resolution);
      if(-q.z>distanceAt(at))hi=m;else lo=m;
     }
     vec3 q=start+hi*bounce;
     vec2 hit=.5+q.xy*lensScale/(-q.z*resolution);
     vec4 source=texture2D(frame,hit);
     float screenFade=1.-smoothstep(.415,.5,max(abs(hit.x-.5),abs(hit.y-.5)));
     float valid=step(.21,source.a)*(1.-smoothstep(.36,1.3,abs(-q.z-distanceAt(hit))));
     float weight=valid*screenFade*(1.-smoothstep(42.,80.,z))*(.28+.57*rim*rim);
     c=mix(c,source.rgb*vec3(.76,.87,.88),weight);
     if(valid>.2)break;
    }
    lastT=t;
   }
  }else if(wet>.12 && z<28.){
   vec3 up=vec3(eyeWorld[0].y,eyeWorld[1].y,eyeWorld[2].y);
   vec2 slope=vec2(0.);
   if(z<14.){
    vec3 surface=(eyeWorld*vec4(ray*z,1.)).xyz;
    for(int j=0;j<8;j++){
     float t=hits[j].w;
     if(t>.78)continue;
     vec3 d=surface-hits[j].xyz;
     if(abs(d.y)>.12||dot(d.xz,d.xz)>.56)continue;
     float r=length(d.xz);
     float phase=r-.079-t*.81;
     float envelope=exp(-92.*phase*phase)*(1.-smoothstep(.07,.78,t));
     slope+=d.xz/max(.03,r)*sin(phase*69.)*envelope;
    }
    float crest=dot(slope,slope);
    c*=1.-wet*.34*max(0.,-slope.y);
    c+=wet*(.098*crest+.049*slope.y)*vec3(.77,.9,1.);
   }
   vec3 waveNormal=normalize(up+vec3(slope.x,0.,slope.y)*mat3(eyeWorld)*.084);
   vec3 bounce=reflect(normalize(ray),waveNormal);
   float grazing=clamp(1.-dot(bounce,up),0.,1.);
   vec3 start=ray*z+up*.035;
   float previous=0.;
   for(int i=0;i<15;i++){
    float stepDist=.11+float(i)*(.11+.06*float(i));
    vec3 probe=start+bounce*stepDist;
    vec2 uv=.5+probe.xy*lensScale/(-probe.z*resolution);
    if(any(greaterThan(abs(uv-.5),vec2(.498))))break;
    float gap=-probe.z-distanceAt(uv);
    if(gap>0. && gap<.26+.1*stepDist){
     float f=clamp(previous/(previous-gap),0.,1.);
     vec3 hit=start+bounce*mix(max(0.,stepDist-.05-.12*float(i)),stepDist,f);
     vec2 addr=.5+hit.xy*lensScale/(-hit.z*resolution);
     vec3 reflected=texture2D(frame,addr).rgb;
     float visibility=wet*(1.-smoothstep(17.,28.,z))*(1.-smoothstep(.41,.5,max(abs(addr.x-.5),abs(addr.y-.5))));
     c=mix(c,reflected,visibility*(.09+.38*grazing*grazing));
     break;
    }
    previous=gap;
   }
  }
  vec3 worldPoint=(eyeWorld*vec4(ray*z,1.)).xyz;
  float shelter=0.;
  if(z<100.){
   vec3 mask=texture2D(skyMask,worldPoint.xz*.001).rgb;
   float height=max(0.,worldPoint.y-heightRange.x-mask.b*heightRange.y);
   float wall=mask.r*(.28*exp(-height*.26)+.27*exp(-height*1.65));
   float canopy=mask.g*(1.-smoothstep(2.,11.,height));
   // Market galleries and tunnels sit beneath a shared roof. The footprint
   // alone leaves the open passage as bright as the square.
   vec2 local=worldPoint.xz-vec2(776.,56.);
   vec2 market=abs(vec2(local.x-local.y,local.x+local.y))*.70710678;
   float radius=max(market.x,market.y),offset=min(market.x,market.y);
   float portal=1.-smoothstep(2.34,2.62,offset);
   float depthIn=min(radius-13.8,mix(34.15,36.16,portal)-radius);
   float shelterRoof=smoothstep(0.,mix(3.2,6.,portal),depthIn)*(1.-smoothstep(4.4,6.65,height));
   wall=1.-(1.-wall)*(1.-shelterRoof*.62);
   float fade=1.-smoothstep(43.,100.,z);
   shelter=fade*min(1.,wall+canopy);
   c*=mix(vec3(1.),(1.-wall*vec3(1.,.96,.89))*(1.-canopy*vec3(.39,.29,.26)),fade);
  }
  if(z<16. && soleCount>0){
   float shade=0.;
   for(int i=0;i<24;i++){
    if(i>=soleCount)break;
    vec3 v=worldPoint-heels[i];
    if(dot(v,v)>.31)continue;
    vec3 axis=toes[i]-heels[i];
    vec3 d=v-axis*clamp(dot(v,axis)/max(.001,dot(axis,axis)),0.,1.);
    float below=1.-smoothstep(.006,.042,d.y);
    float r2=dot(d.xz,d.xz)+1.85*d.y*d.y;
    shade+=below*(.54*exp(-r2*171.)+.26*exp(-r2*29.));
   }
   c*=1.-min(shade,.82)*(1.-smoothstep(11.,15.,z));
  }
  float reach=min(23.,z);
  vec3 stride=(eyeToSun*vec4(ray*reach/12.,0.)).xyz;
  vec3 point=eyeToSun[3].xyz+stride*noise;
  float lit=0.;
  for(int i=0;i<12;i++){
   vec2 edge=abs(point.xy-.5);
   float inside=1.-smoothstep(.42,.5,max(edge.x,edge.y));
   float shadowZ=unpackRGBAToDepth(texture2D(lightDepth,point.xy));
   lit+=step(point.z,shadowZ)*inside;
   point+=stride;
  }
  float forwardLight=pow(max(0.,dot(normalize(ray),sunView)),5.);
  float scattering=(.00058+.0052*forwardLight)*reach*lit/12.*(1.-.52*shelter);
  c=c*exp(-.0022*reach)+scattering*vec3(1.,.91,.73);
  float lum=dot(c,vec3(.2126,.7152,.0722));
  c=mix(vec3(lum),c,.91);
  c*=mix(vec3(.91,1.04,1.09),vec3(1.035,1.,.945),smoothstep(.055,.54,lum));
  c=c*(1.32+.16*c)/(1.+.72*c);
  c*=.77+.28*smoothstep(.008,.21,lum);
  vec2 p=coord*2.-1.;
  c*=1.-.18*smoothstep(.24,1.87,dot(p,p));
  gl_FragColor=vec4(c+.003,1.);
  #include <colorspace_fragment>
  gl_FragColor.rgb+=(noise-.5)*.009;
 }`})
 screen.add(new T.Mesh(new T.PlaneGeometry(2,2),shader))
 // Read the same wetness channel as the reflection pass. Probe the ground
 // just outside the sole, then depth-test the droplets against the scene.
 const sprayGeometry=new T.BufferGeometry()
 sprayGeometry.setAttribute('position',new T.BufferAttribute(new Float32Array(8*24*3),3))
 const spray=new T.Points(sprayGeometry,new T.ShaderMaterial({
  uniforms:{...uniforms,worldToClip:{value:new T.Matrix4()}},
  transparent:true,depthWrite:false,depthTest:false,
  vertexShader:`uniform vec4 hits[8];
   uniform mat4 worldToClip;
   uniform sampler2D frame,depth;
   uniform float lensScale;
   varying float opacity;
   float wetAt(vec3 p){
    vec4 clip=worldToClip*vec4(p,1.);
    vec2 uv=clip.xy/clip.w*.5+.5;
    float z=.15/(1.-texture2D(depth,uv).r*(1.-.15/820.));
    return (1.-smoothstep(.07,.24,abs(z-clip.w)))*smoothstep(.13,.62,1.-texture2D(frame,uv).a);
   }
   void main(){
    vec4 h=hits[gl_VertexID/24];
    float t=h.w-.036*fract(float(gl_VertexID)*.391);
    gl_Position=vec4(2.,2.,2.,1.);gl_PointSize=1.;opacity=0.;
    if(t<0.||t>.31)return;
    float id=float(gl_VertexID);
    float a=id*2.39996;
    vec2 dir=vec2(sin(a),cos(a));
    float speed=.47+1.12*fract(id*.617);
    float y=t*(speed-4.905*t);
    if(y<0.)return;
    vec3 base=h.xyz+vec3(dir.x,0.,dir.y)*(.078+.059*fract(id*.742));
    float reach=t*(.35+.91*fract(id*.831));
    vec3 p=base+vec3(dir.x*reach,y+.009,dir.y*reach);
    vec4 clip=worldToClip*vec4(p,1.);
    if(clip.w<.2||clip.w>12.)return;
    float coverage=wetAt(base);
    if(coverage<.01)return;
    gl_Position=clip;
    gl_PointSize=clamp(lensScale*(.006+.012*fract(id*.387))/clip.w,1.,9.);
    opacity=coverage*(.46+.33*fract(id*.232))*(1.-smoothstep(6.,12.,clip.w));
   }`,
  fragmentShader:`uniform sampler2D depth;
   uniform vec2 resolution;
   varying float opacity;
   void main(){
    if(gl_FragCoord.z>texture2D(depth,gl_FragCoord.xy/resolution).r)discard;
    vec2 p=gl_PointCoord-.5;
    float edge=1.-smoothstep(.22,.5,length(p));
    gl_FragColor=vec4(vec3(.64,.78,.87)*(.86-p.y),edge*opacity);
    #include <colorspace_fragment>
   }`
 }))
 spray.frustumCulled=false
 screen.add(spray)
 return ()=>{
  playerFocus.value.copy(hero.position)
  // Avoid the floating-point framebuffer and depth pass on mobile GPUs.
  if(touchMode&&webLight.checked){
   renderer.setRenderTarget(null)
   renderer.render(world,camera)
   return
  }
  renderer.getDrawingBufferSize(size)
  if(buffer.width!==size.x||buffer.height!==size.y)buffer.setSize(size.x,size.y)
  uniforms.lensScale.value=size.y*.5*camera.projectionMatrix.elements[5]
  webShadowUpdate();renderer.setRenderTarget(buffer);renderer.render(world,camera)
  spray.material.uniforms.worldToClip.value.multiplyMatrices(camera.projectionMatrix,camera.matrixWorldInverse)
  spray.visible=footWaves.hits.some(h=>h.w<.31)
  gatherFeet()
  const voice=combatFX.voice
  pulse.w=0
  if(voice.visible){
   projected.copy(voice.position).applyMatrix4(camera.matrixWorldInverse)
   const depth=-projected.z
   if(depth>.55){
    projected.applyMatrix4(camera.projectionMatrix)
    pulse.set(.5+.5*projected.x,.5+.5*projected.y,depth,.46+.43*Math.min(1,voice.userData.age*3))
   }
  }
  uniforms.lightDepth.value=sun.shadow.map.texture
  uniforms.eyeToSun.value.multiplyMatrices(sun.shadow.matrix,camera.matrixWorld)
  uniforms.sunView.value.subVectors(sun.position,sun.target.position).transformDirection(camera.matrixWorldInverse)
  renderer.setRenderTarget(null);renderer.render(screen,eye)
 }
})()

// Broad skylight reflected at grazing angles on cloth, hair and polished gear.
// Keep each material's existing texture projection and program variant.
const lightActor=(()=>{
 const done=new WeakSet()
 function apply(mat){
  if(!mat||done.has(mat)||!(mat.isMeshStandardMaterial||mat.isMeshLambertMaterial))return
  done.add(mat)
  const compile=mat.onBeforeCompile,key=mat.customProgramCacheKey()
  mat.customProgramCacheKey=()=>key+'-skylight'
  mat.onBeforeCompile=function(shader,renderer){
   compile.call(this,shader,renderer)
   shader.fragmentShader=shader.fragmentShader.replace('#include <opaque_fragment>',`
    vec3 skyN=inverseTransformDirection(normal,viewMatrix);
    float up=smoothstep(-.4,.85,skyN.y);
    float skyEdge=pow(1.-clamp(dot(normal,normalize(vViewPosition)),0.,1.),2.7);
    float windowLight=max(0.,dot(skyN,normalize(vec3(.74,.78,-.44))));
    vec3 skyTint=vec3(.69,.86,1.);
    float surface=${mat.isMeshStandardMaterial?"1.-.68*roughnessFactor":".38"};
    outgoingLight+=diffuseColor.rgb*(skyTint*(.15+.45*up)+vec3(.36,.32,.24)*windowLight);
    outgoingLight+=skyTint*surface*(.019*up+.26*skyEdge*(.24+up+windowLight));
    #include <opaque_fragment>`)
  }
  mat.needsUpdate=true
 }
 return root=>root.traverse(o=>{
  if(o.isMesh)Array.isArray(o.material)?o.material.forEach(apply):apply(o.material)
 })
})()
