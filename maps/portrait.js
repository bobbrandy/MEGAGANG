const hairSheet=photo(strandAtlas)
// Wrap a separate scalp around the temples. All projections are in head space.
const faceTime={value:0},speech={value:0}
const lidsGLSL=`
 // Close the upper lid first. Sample skin just above and below the eye
 // along the portrait's own vertical UV direction.
 float clock=mod(faceTime+eyeSeed,9.7);
 float beat=min(abs(clock-1.6),abs(clock-5.8-eyeSeed*.13));
 float closed=1.-smoothstep(.013,.107,beat);
 vec2 eye=vec2(abs(p.x)-eyeCenter.x,p.y-eyeCenter.y);
 float arc=eye.x*eye.x*11.;
 float lineY=.0055-.009*closed-arc*.52;
 float band=1.-smoothstep(.014,.022,abs(eye.x));
 float upperLid=smoothstep(lineY-.0015,lineY+.0015,eye.y)*(1.-smoothstep(.006,.011,eye.y));
 float lowerLid=(1.-smoothstep(-.007,-.004,eye.y))*(1.-smoothstep(.005,.011,-eye.y));
 vec3 lidColor=texture2D(map,vMapUv+eyeUV*(.009-eye.y)).rgb;
 vec3 cheekColor=texture2D(map,vMapUv+eyeUV*(-.011-eye.y)).rgb;
 float crease=1.-smoothstep(.00035,.0016,abs(eye.y-lineY));
 float influence=band*smoothstep(.04,.075,p.z)*smoothstep(.0,.32,closed);
 diffuseColor.rgb=mix(diffuseColor.rgb,cheekColor,lowerLid*influence);
 diffuseColor.rgb=mix(diffuseColor.rgb,mix(cheekColor,lidColor,.46),upperLid*influence);
 diffuseColor.rgb*=1.-.62*influence*crease;
`
function portraitSurface(map,short,actor=short?'street':'nikita'){
 const eyeCenter=new T.Vector2(...(actor==='street'?[.032,.014]:actor==='bogdan'?[.034,.002]:[.033,.001]))
 const eyeUV=new T.Vector2(...(actor==='street'?[0,1.925]:actor==='bogdan'?[0,3.55]:[-.436,1.868]))
 const mat=new T.MeshStandardMaterial({map,roughness:.79})
 mat.customProgramCacheKey=()=>short?'croppedScalp':'layeredHair'
 mat.onBeforeCompile=s=>{
  Object.assign(s.uniforms,{speech,faceTime,eyeCenter:{value:eyeCenter},eyeUV:{value:eyeUV}})
  s.uniforms.hairSheet={value:hairSheet}
  s.vertexShader='uniform float speech; varying vec3 localHead;\n'+s.vertexShader.replace('#include <begin_vertex>',`#include <begin_vertex>
   localHead=position*vec3(1.,1.,${short&&actor!=='yarik'?'1.':'-1.'});
   ${actor==='nikita'?`
    float jaw=speech*smoothstep(.066,.083,-position.y)*smoothstep(.0,.08,-position.z);
    transformed.y-=jaw*.012;
    transformed.z+=jaw*.003;`:''}`)
  s.fragmentShader='varying vec3 localHead; uniform sampler2D hairSheet; uniform float faceTime,speech; uniform vec2 eyeCenter,eyeUV;\n'+s.fragmentShader.replace('#include <map_fragment>',`#include <map_fragment>
   vec3 p=localHead;
   float eyeSeed=${actor==='street'?'floor(vMapUv.x*2.)*2.7+floor(vMapUv.y*2.)*4.6':actor==='bogdan'?'3.3':'0.'};
   ${actor==='friend'||actor==='blond'||actor==='yarik'?'':lidsGLSL}
   ${actor==='nikita'?`
    vec2 lips=vec2(p.x/.023,(p.y+.073+.001*speech)/(.001+.004*speech));
    float inner=(1.-smoothstep(.78,1.04,length(lips)))*smoothstep(.0,.3,speech)*step(.064,p.z);
    vec3 mouth=mix(vec3(.026,.005,.006),vec3(.29,.215,.16),smoothstep(.37,.54,lips.y));
    diffuseColor.rgb=mix(diffuseColor.rgb,mouth,inner);`:''}
   float angle=atan(p.x,-p.z);
   float side=abs(angle);
   float hairV=clamp((p.y+.092)/.235,.025,.975);
   vec2 atlasUV=vec2(.25+.102*angle,.5*hairV);
   vec3 scalp;
   float mask;
   ${short?`
    scalp=texture2D(hairSheet,atlasUV).rgb*.72;
    float low=smoothstep(-.095,-.046,p.y);
    float hairline=mix(.018,.069,smoothstep(.97,2.1,side));
    mask=max(1.-smoothstep(-.009,.025,p.z),smoothstep(hairline,.097,p.y)*(1.-smoothstep(1.7,2.65,side)));
    scalp=mix(vec3(.29,.145,.092),scalp,low);
    ${actor==='yarik'?`
     scalp=mix(vec3(.28,.155,.1),vec3(.055,.032,.018)+scalp*.54,smoothstep(-.072,.022,p.y));
     mask=1.-smoothstep(.012,.062,p.z);
    `:''}
   `:`
    vec3 nape=texture2D(hairSheet,atlasUV+vec2(0.,.5)).rgb;
    vec3 temples=texture2D(hairSheet,vec2(.52+.215*(2.14-abs(2.14-side)),.5+.49*hairV)).rgb;
    scalp=mix(nape,temples,smoothstep(.64,1.51,side))*vec3(.87,.98,1.12);
    ${actor==='blond'?'scalp=vec3(.46,.252,.045)+scalp*vec3(2.3,1.8,.85);':''}
    float edge=.039+.013*sin(105.*p.y+4.*sin(25.*p.x))+.018*smoothstep(.035,.107,p.y);
    mask=max(1.-smoothstep(edge-.025,edge+.014,p.z),smoothstep(.085,.123,p.y));
    // Keep the photographed ear out of the sideburn behind the sculpted pinna.
    float beardEdge=.052+.006*sin(135.*p.y)+.004*sin(363.*p.y);
    mask=max(mask,(1.-smoothstep(beardEdge,beardEdge+.019,p.z))*smoothstep(-.081,-.047,p.y));
    float hairBorder=.064+.014*smoothstep(-.029,.073,p.y)+.002*sin(354.*p.y);
    mask=max(mask,(1.-smoothstep(hairBorder-.009,hairBorder+.01,p.z))*smoothstep(-.039,.014,p.y));
    mask=max(mask,smoothstep(.074+.008*sin(54.*p.x),.114,p.y));
    mask=max(mask,smoothstep(.065,.083,abs(p.x))*(1.-smoothstep(.068,.091,p.z))*smoothstep(-.075,-.036,p.y));
    float jawSide=smoothstep(.04,.074,abs(p.x))*(1.-smoothstep(-.077,-.048,p.y));
    diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.265,.149,.106),jawSide*.87);
    mask*=smoothstep(-.105,-.061,p.y);
   `}
   diffuseColor.rgb=mix(diffuseColor.rgb,scalp,mask);
   diffuseColor.rgb*=1.-.26*(1.-smoothstep(-.123,-.079,p.y));`)
 }
 return mat
}
// Relief in metres. The frontal portrait supplies pigmentation, not the silhouette.
function facialRelief(x,y){
 function mound(a,b,w,h){
  return Math.exp(-(((Math.abs(x)-a)/w)**2+((y-b)/h)**2))
 }
 return .012*mound(0,-.012,.013,.035)+.015*mound(0,-.034,.014,.014)
  +.008*mound(.013,-.039,.009,.008)-.004*mound(.009,-.045,.005,.003)
  -.008*mound(.033,0,.019,.011)+.005*mound(.035,.014,.025,.009)
  +.006*mound(.047,-.021,.021,.015)
  +.007*mound(0,-.066,.034,.014)-.003*mound(0,-.068,.028,.002)
  +.008*mound(0,-.098,.023,.014)
}
function ear(parent,mat,side,x,y,front){
 const root=group(parent,side*(x-.002),y,front*.009)
 const pos=[],idx=[],shade=[],uv=[]
 // Uneven helix, split antihelix, recessed concha and soft attached lobe.
 const profile=[[0,.003,.43],[.19,.004,.52],[.33,.006,.58],[.45,.01,.88],[.54,.011,.93],[.66,.008,.69],[.76,.009,.75],[.84,.013,.96],[.94,.014,1],[1,.011,.86],[.98,.005,.76],[.8,-.003,.63],[0,-.009,.61]]
 for(let j=0;j<profile.length;j++){
  const [radius,d,light]=profile[j]
  for(let i=0;i<=36;i++){
   const a=i/36*2*Math.PI,b=Math.sin(a)*radius,c=Math.cos(a)*radius
   const z=.016*c*(1+.25*b)-.005*b+.002*b*b
   const lobe=T.MathUtils.smoothstep(-b,.42,.9)
   const ridge=Math.exp(-((c+.13-.42*b)**2+(b-.36)**2)/.064)
   const tragus=Math.exp(-((c-.42)**2+(b+.18)**2)/.047)
   const relief=d+.003*ridge+.004*tragus-.0035*b*b-.004*c
   pos.push(side*(relief-.002*lobe),.031*b+.002*c,front*z)
   const tone=light*(.88+.12*b+.11*ridge+.15*tragus)
   shade.push(tone,tone*.81,tone*.78);uv.push(.5+.5*c,.5+.5*b)
   const k=pos.length/3-1
   if(i&&j)idx.push(k-38,k-37,k,k-38,k,k-1)
  }
 }
 const geo=new T.BufferGeometry()
 for(const [key,data,size] of [['position',pos,3],['color',shade,3],['uv',uv,2]])geo.setAttribute(key,new T.Float32BufferAttribute(data,size))
 geo.setIndex(idx);geo.computeVertexNormals()
 const tissue=mat.clone();tissue.vertexColors=true;tissue.side=T.DoubleSide
 make(root,geo,tissue)
}

// Neck muscles broaden toward the clavicles. Bake soft occlusion beneath the jaw.
function neck(parent,material,y,z,sign){
 const tissue=material.clone()
 tissue.vertexColors=true
 const rows=[]
 for(let i=0;i<=38;i++){
  const h=-.073+.165*i/38
  const base=1-T.MathUtils.smoothstep(h,-.087,-.009)
  const nape=T.MathUtils.smoothstep(h,.012,.095)
  rows.push([h,.056+.039*base+.009*nape,.054+.019*base+.013*nape])
 }
 const mesh=sections(parent,rows,tissue,null,(h,u,v,d)=>{
  const cord=Math.exp(-(((Math.abs(u)-.34-h*5.2)/.18)**2))
  const throat=Math.exp(-(((h-.014)/.016)**2+(u/.19)**2))
  return d+sign*T.MathUtils.smoothstep(sign*d,0,.03)*(.004*cord+.003*throat)
 })
 mesh.position.set(0,y,z)
 const pos=mesh.geometry.attributes.position,colors=[]
 for(let i=0;i<pos.count;i++){
  const h=pos.getY(i),f=sign*pos.getZ(i),x=Math.abs(pos.getX(i))
  const tendon=Math.exp(-(((x-.021-h*.37)/.011)**2))
  const exposure=(.86+.15*tendon)*(.55+.45*T.MathUtils.smoothstep(h,-.036,-.006))*(1-.68*T.MathUtils.smoothstep(h,.003,.067))
  const tone=exposure*(.92-.22*f/.064)
  colors.push(tone,tone*.94,tone*.88)
 }
 mesh.geometry.setAttribute('color',new T.Float32BufferAttribute(colors,3))
}
