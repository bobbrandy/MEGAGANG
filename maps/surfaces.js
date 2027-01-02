const loader=new T.TextureLoader()
function photo(src,linear=false){
 const t=loader.load(src)
 if(!linear)t.colorSpace=T.SRGBColorSpace
 t.wrapS=t.wrapT=T.RepeatWrapping;t.anisotropy=8
 return t
}
const surfaces={wear:laneWear(),flags:photo(pavingPhoto),duff:photo(woodlandPhoto),turf:photo(grass_groundDiffuse),road:photo(asphalt_02Diffuse),grassN:photo(grass_groundnor_gl,true),roadN:photo(asphalt_02nor_gl,true)}
// Ground contact shading extends beyond the moving shadow camera.
// Keep the map used by navigation and collision checks untouched.
function wallContact(){
 const canvas=document.createElement('canvas'),ctx=canvas.getContext('2d')
 canvas.width=canvas.height=2048*atlasScale
 ctx.scale(atlasScale,atlasScale)
 ctx.fillStyle='#fff';ctx.fillRect(0,0,2048,2048)
 ctx.scale(2.048,2.048);ctx.lineJoin='round'
 for(const [width,tone] of [[6,246],[4,232],[2.5,212],[1.5,183],[.8,145]]){
  ctx.strokeStyle='rgb('+[tone,tone,tone].join(',')+')'
  ctx.lineWidth=width
  for(const path of walls)ctx.stroke(path)
 }
 // A short, soft occlusion footprint under each projecting stone step.
 ctx.globalCompositeOperation='darken'
 for(const [x,z,a] of entryPads){
  ctx.save();ctx.translate(x,z);ctx.rotate(-a)
  for(const [extent,shade] of [[.46,'#dadada'],[.23,'#ababab'],[.09,'#737373']]){
   ctx.fillStyle=shade
   ctx.fillRect(-1.2-extent,-.58-extent,2.4+2*extent,1.16+2*extent)
  }
  ctx.restore()
 }
 ctx.globalCompositeOperation='source-over'
 return new T.CanvasTexture(canvas)
}
surfaces.contactMap=wallContact()
// Tileable depressions at several scales, generated once without changing gameplay RNG.
function drainage(){
 const size=256,data=new Uint8Array(size*size)
 let seed=9421
 const layers=[5,12,27,64,127].map(n=>{
  const field=Float32Array.from({length:n*n},()=> (seed=seed*16807%2147483647)/2147483647)
  const at=(x,y)=>field[(x%n)+(y%n)*n]
  return (u,v)=>{
   const x=Math.floor(u*n),y=Math.floor(v*n)
   const a=T.MathUtils.smoothstep(u*n-x,0,1),b=T.MathUtils.smoothstep(v*n-y,0,1)
   return (1-b)*((1-a)*at(x,y)+a*at(x+1,y))+b*((1-a)*at(x,y+1)+a*at(x+1,y+1))
  }
 })
 for(let j=0;j<size*size;j++){
  const u=(j%size)/size,v=Math.floor(j/size)/size
  data[j]=255*layers.reduce((sum,layer,i)=>sum+layer(u,v)*[.43,.28,.16,.09,.04][i],0)
 }
 const map=new T.DataTexture(data,size,size,T.RedFormat)
 map.wrapS=map.wrapT=T.RepeatWrapping
 map.minFilter=T.LinearMipmapLinearFilter;map.magFilter=T.LinearFilter
 map.generateMipmaps=true;map.needsUpdate=true
 return map
}
surfaces.drain=drainage()
// Orthographic projection along followSun's fixed direction. Keep this map
// independent of contact shading, which also controls ground material masks.
function distantShadows(){
 const canvas=document.createElement('canvas'),ctx=canvas.getContext('2d')
 canvas.width=canvas.height=2048*atlasScale
 ctx.scale(atlasScale,atlasScale)
 ctx.fillStyle='#fff';ctx.fillRect(0,0,2048,2048)
 ctx.scale(2.048,2.048)
 ctx.fillStyle='#151515'
 for(const [rings,h] of shadowBlocks){
  const u=h*39/37,v=-h*28/37
  ctx.beginPath()
  for(const ring of rings){
   ctx.moveTo(ring[0][0]+u,ring[0][1]+v)
   for(const [x,z] of ring)ctx.lineTo(x+u,z+v)
   ctx.closePath()
  }
  ctx.fill('evenodd')
  for(const ring of rings)for(let i=1;i<ring.length;i++){
   const [x,z]=ring[i-1],[a,b]=ring[i]
   ctx.beginPath();ctx.moveTo(x,z);ctx.lineTo(a,b)
   ctx.lineTo(a+u,b+v);ctx.lineTo(x+u,z+v);ctx.closePath();ctx.fill()
  }
 }
 shadowBlocks.length=0
 ctx.globalCompositeOperation='darken'
 for(const [x,z,h,turn] of treeSites){
  const cx=x+.73*h,cz=z-.52*h,r=.46*h
  const shade=ctx.createRadialGradient(cx,cz,0,cx,cz,r)
  shade.addColorStop(0,'#383838');shade.addColorStop(.58,'#6e6e6e');shade.addColorStop(1,'#ffffff')
  ctx.fillStyle=shade;ctx.fillRect(cx-r,cz-r,r*2,r*2)
  ctx.strokeStyle='#777';ctx.lineWidth=.25
  ctx.beginPath();ctx.moveTo(x,z);ctx.lineTo(cx,cz);ctx.stroke()
 }
 return new T.CanvasTexture(canvas)
}
ground.material=new T.MeshStandardMaterial({map:tex,roughness:.92})
ground.material.onBeforeCompile=s=>{
 for(const [k,value] of Object.entries(surfaces))s.uniforms[k]={value}
 s.uniforms.wetSky={value:sky.material.map}
 s.fragmentShader='uniform sampler2D bankMask,farShade,wetSky,drain,wear,flags,duff,turf,road,grassN,roadN,contactMap;\n'+s.fragmentShader.replace('#include <map_fragment>',`#include <map_fragment>
 vec2 tile=vMapUv*240.;
 vec2 q=vec2(vMapUv.x,1.-vMapUv.y)*1000.-vec2(172.5,416.);
 vec2 court=abs(mat2(.7338,-.6795,.6795,.7338)*q);
 float sport=(1.-step(23.3,court.x))*(1.-step(16.3,court.y));
 vec3 rawGround=diffuseColor.rgb;
 float beach=smoothstep(.15,.23,diffuseColor.g-diffuseColor.b)*step(.59,diffuseColor.r);
 // The painted map is a low-resolution land-use mask. Stone and road detail
 // stay at a fixed metre scale regardless of the resolution of that mask.
 float lawn=smoothstep(.002,.026,diffuseColor.g-diffuseColor.r);
 float danceRadius=length(q-vec2(153.84,-28.82));
 float dance=1.-smoothstep(16.7,17.,danceRadius);
 lawn*=1.-dance;
 float street=1.-smoothstep(.15,.26,diffuseColor.r);
 // Asphalt apron along both southern wings, with a broken grass edge.
 vec2 hall=q-vec2(603.5,-360.);
 vec2 wing=vec2(hall.y-hall.x,hall.y+hall.x)*.70710678;
 float side=max(wing.x,wing.y),along=min(wing.x,wing.y);
 float apron=smoothstep(32.8,34.,side)*(1.-smoothstep(42.4,43.4,side))*
             smoothstep(-34.2,-33.5,along);
 float forecourt=smoothstep(33.,34.,wing.x)*(1.-smoothstep(49.25,49.7,wing.x))*
                 (1.-smoothstep(42.15,42.7,abs(wing.y)));
 apron=max(apron,forecourt);
 street=mix(street,1.,apron);
 lawn*=1.-apron;
 float paving=(1.-beach)*(1.-street)*(1.-lawn)*(1.-sport)*step(diffuseColor.b,diffuseColor.g);
 vec3 base=texture2D(turf,tile).rgb;
 float aggregate=texture2D(road,tile*1.9).g;
 float patchTone=texture2D(turf,tile*.21).g;
 vec2 flagUV=vMapUv*vec2(400.,345.);
 vec3 stone=texture2D(flags,flagUV).rgb;
 float weather=texture2D(road,tile*.113).r;
 float grit=clamp(.65+1.23*aggregate+.81*patchTone,.58,1.22);
 vec3 pavingColor=stone*mix(vec3(1.09,1.18,1.25),vec3(1.52,1.42,1.31),smoothstep(.05,.24,weather));
 // Quartz flecks and darkened joints, resolved only within walking distance.
 float closeStone=1.-smoothstep(.05,.4,length(fwidth(flagUV)));
 float inset=smoothstep(.058,.21,stone.g);
 pavingColor*=mix(vec3(1.),mix(vec3(.78,.76,.72),vec3(1.11,1.08,1.03),inset),closeStone);
 diffuseColor.rgb=mix(diffuseColor.rgb,pavingColor*grit,paving);
 base=mix(base,texture2D(turf,tile.yx*.64).rgb,.26);
 vec3 asphalt=texture2D(road,tile*.68).rgb;
 vec3 repairs=texture2D(road,mat2(.81,.59,-.59,.81)*tile*.57).rgb;
 vec3 streetMask=texture2D(wear,vMapUv).rgb;
 float wheelTracks=streetMask.r;
 float fillMask=streetMask.g+.63*(aggregate-.12)+.41*(patchTone-.15);
 float edgeAA=clamp(fwidth(fillMask)*.7,.045,.24);
 float overlay=smoothstep(.48-edgeAA,.48+edgeAA,fillMask);
 float seam=1.-smoothstep(.046,.079+edgeAA,abs(fillMask-.48));
 float gutter=streetMask.b*smoothstep(.024,.23,weather+aggregate*.41);
 asphalt=mix(asphalt,repairs,smoothstep(.083,.194,weather));
 // Fresh aggregate and dark bitumen along the saw cut. Mud collects
 // along the low edge by the kerb, where tyre wear is lightest.
 asphalt=mix(asphalt,repairs*vec3(.69,.718,.76),overlay);
 asphalt*=vec3(.86,.95,1.045)*(1.-.41*seam);
 asphalt*=1.+.82*(aggregate-.12)*closeStone;
 asphalt=mix(asphalt,vec3(.094,.071,.047)*(.55+3.1*aggregate),gutter*.73);
 float worn=smoothstep(.11,.18,weather+.23*aggregate);
 float margin=1.-smoothstep(.2,.8,abs(side-34.25));
 asphalt*=mix(vec3(1.),vec3(1.37,1.28,1.18)*(.84+.43*worn-.34*margin),apron);
 diffuseColor.rgb=mix(diffuseColor.rgb,asphalt*(.88+.77*patchTone+1.14*weather)*wheelTracks,street);
 diffuseColor.rgb=mix(diffuseColor.rgb,base*mix(vec3(.73,1.29,1.13),vec3(1.23,1.43,.93),smoothstep(.09,.24,patchTone))*(.78+1.1*patchTone),lawn);
 diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.78,.62,.40)*(.81+.38*texture2D(road,tile*1.6).r),beach);
 diffuseColor.rgb=mix(diffuseColor.rgb,rawGround*(.85+.36*texture2D(road,tile).r),sport);
 vec2 pitch=abs(mat2(.696707,-.717356,.717356,.696707)*(q-vec2(483.03,-149.93)));
 if(pitch.x<13.26 && pitch.y<8.15){
   float bounds=max(pitch.x-12.2,pitch.y-7.3);
   float goal=max(8.8-pitch.x,pitch.y-3.9);
   float mark=min(abs(bounds),min(abs(length(pitch)-2.52),pitch.x));
   if(bounds<0.)mark=min(mark,abs(goal));
   float width=max(.025,fwidth(mark));
   float stripe=(1.-smoothstep(.07,.07+width,mark))*min(1.,.26/width);
   diffuseColor.rgb=mix(vec3(.215,.204,.166),vec3(.78,.76,.645),stripe)*(.78+.93*aggregate);
 }
 // Large square paving slabs in the enclosed courtyard.
 float yard=1.-smoothstep(15.85,16.15,max(abs(wing.x),abs(wing.y)));
 vec2 slabs=wing/1.76,cell=floor(slabs);
 vec2 edges=abs(fract(slabs)-.5);
 float joint=.5-max(edges.x,edges.y);
 float aa=max(.001,fwidth(joint)*.6);
 float gap=1.-smoothstep(.005-aa,.005+aa,joint);
 float change=fract(sin(dot(cell,vec2(34.15,78.33)))*234.273);
 vec3 slabColor=vec3(.39,.349,.314)*(.75+.17*change+.48*aggregate+.7*weather-.36*gap);
 diffuseColor.rgb=mix(diffuseColor.rgb,slabColor,yard);
 paving*=1.-yard;street=max(street,yard);lawn*=1.-yard;
 // Staggered granite setts along the old palace drive.
 vec2 pc=mat2(-.60775,.79413,-.79413,-.60775)*(q-vec2(138.39,108.455));
 float setts=(1.-smoothstep(2.35,2.65,abs(pc.y-19.2+.034*pc.x)))*
              (1.-smoothstep(14.,16.,abs(pc.x-1.)))*(1.-lawn);
 vec2 stoneSlope=vec2(0.);
 float stoneAA=1.-smoothstep(.2,.8,length(fwidth(pc)*vec2(4.4,6.1)));
 if(setts>0. && stoneAA>0.){
 vec2 blocks=pc*vec2(4.4,6.1);
 blocks.x+=.5*mod(floor(blocks.y),2.);
 vec2 localStone=fract(blocks)-.5;
 vec2 sqStone=localStone*localStone;
 float rim=length(sqStone*sqStone);
 float stoneTone=fract(sin(dot(floor(blocks),vec2(27.27,46.21)))*2123.8);
 vec3 granite=vec3(.21,.198,.181)*(.72+1.5*aggregate+.34*weather);
 granite*=1.+stoneAA*(.37*(stoneTone-.5)-.55*smoothstep(.031,.059,rim));
 diffuseColor.rgb=mix(diffuseColor.rgb,granite,setts*stoneAA);
 stoneSlope=mat2(-.608,-.794,.794,-.608)*localStone*setts*stoneAA*.66;
 }
 float cover=texture2D(contactMap,vMapUv).r;
 vec3 litter=texture2D(duff,tile*1.52).rgb;
 float woodland=clamp(.24+2.6*(1.-cover)+.9*(.17-patchTone),.09,.92);
 diffuseColor.rgb=mix(diffuseColor.rgb,litter*vec3(.86,1.05,.91),lawn*woodland);
 diffuseColor.rgb=mix(diffuseColor.rgb,litter,paving*pow(1.-cover,.85)*.44);
 diffuseColor.rgb=mix(diffuseColor.rgb,rawGround*(.69+1.18*aggregate+.21*patchTone),dance);
 // Local exposure of the steep cut below Castle Hill. Use the same
 // aggregate and soil samples as the paths without new texture lookups.
 vec2 deltaBridge=q-vec2(-1.555,401.735);
 vec2 slopeUV=vec2(dot(deltaBridge,vec2(.7531,-.6579)),dot(deltaBridge,vec2(.6579,.7531)));
 float cut=smoothstep(98.,107.,slopeUV.x)*(1.-smoothstep(122.,132.,slopeUV.x))*
           smoothstep(7.,13.,-slopeUV.y)*(1.-smoothstep(39.,53.,-slopeUV.y));
 float streak=abs(sin(.43*slopeUV.y+.145*slopeUV.x+2.9*patchTone));
 float bare=smoothstep(.14,.41,weather+.78*patchTone+.11*streak+.17*aggregate);
 vec3 slopeSoil=mix(vec3(.107,.071,.047),vec3(.31,.255,.188),bare);
 diffuseColor.rgb=mix(diffuseColor.rgb,slopeSoil*(.55+1.57*aggregate+weather),cut*(.38+.58*bare));
 // Water collects in low, worn patches. Keep the pattern fixed to the map.
 float basin=texture2D(drain,tile*.247).r*.74+texture2D(drain,tile.yx*.073).r*.26;
 float bank=texture2D(bankMask,vec2(vMapUv.x,1.-vMapUv.y)).r;
 float shore=smoothstep(.22,.96,bank+.43*(basin-.5)+.6*(aggregate-.12))*max(lawn,beach);
 vec3 silt=mix(vec3(.073,.062,.041),vec3(.23,.179,.104),beach);
 diffuseColor.rgb=mix(diffuseColor.rgb,silt*(.61+2.25*aggregate+.81*patchTone),shore*.86);
 float hardscape=max(paving,street*(1.-lawn));
 float eligible=(1.-sport)*(1.-beach)*max(hardscape,lawn*woodland*.71);
 float depress=basin+.25*(mix(aggregate,stone.g,paving)-.106)+.12*(patchTone-.17);
 depress+=street*(.059*overlay-.088*gutter-.04*seam);
 // Drain puddles gradually where the streamed ground takes over.
 vec2 edgeMetres=min(vMapUv,1.-vMapUv)*1000.;
 float interior=smoothstep(.15,8.,min(edgeMetres.x,edgeMetres.y));
 eligible*=interior;
 diffuseColor.rgb=mix(diffuseColor.rgb,texture2D(road,tile*.68).rgb*.83,
                      (1.-interior)*street*(1.-lawn)*(1.-sport));
 float damp=max(.79*shore,eligible*(1.-smoothstep(.395,.545,depress)));
 float film=eligible*(1.-smoothstep(.375,.441,depress));
 diffuseColor.rgb*=cover*(1.-.37*damp); `).replace('#include <roughnessmap_fragment>',`#include <roughnessmap_fragment>
 roughnessFactor=mix(roughnessFactor,.47,damp);
 roughnessFactor=mix(roughnessFactor,.19,film);`).replace('#include <normal_fragment_maps>',`#include <normal_fragment_maps>
 vec3 bump=mix(texture2D(roadN,tile*.68),texture2D(grassN,tile),lawn).xyz*2.-1.;
 // A small height difference across a joint catches the light on the lip.
 vec2 dx=vec2(.0028,0.);
 vec2 bevel=vec2(texture2D(flags,flagUV-dx).g-texture2D(flags,flagUV+dx).g,
                  texture2D(flags,flagUV-dx.yx).g-texture2D(flags,flagUV+dx.yx).g);
 bump.xy=mix(bump.xy,bump.xy*.38+bevel*1.34,paving*(1.-dance));
 bump.xy+=stoneSlope;
 normal=normalize(normal+mat3(viewMatrix)*vec3(bump.x,0.,-bump.y)*(.8-.63*film));`).replace('#include <lights_fragment_end>',`#include <lights_fragment_end>
 #if defined(USE_SHADOWMAP) && NUM_DIR_LIGHT_SHADOWS > 0
  vec2 edgeDist=abs(vDirectionalShadowCoord[0].xy-.5);
  float border=smoothstep(.455,.5,max(edgeDist.x,edgeDist.y));
  float shadeFar=1.-texture2D(farShade,vMapUv,.7).r;
  reflectedLight.directDiffuse*=1.-border*shadeFar;
  reflectedLight.directSpecular*=1.-border*shadeFar;
 #endif`).replace('#include <opaque_fragment>',`
 float facingWater=clamp(dot(normal,normalize(vViewPosition)),0.,1.);
 float sheen=(.028+.33*pow(1.-facingWater,3.))*(.23*damp+.77*film);
 vec3 refl=inverseTransformDirection(reflect(-normalize(vViewPosition),normal),viewMatrix);
 vec2 skyUV=vec2(atan(refl.z,refl.x)/6.283185+.245,asin(clamp(refl.y,-1.,1.))/3.141593+.5);
 vec3 lightOverhead=texture2D(wetSky,skyUV,2.).rgb;
 vec2 reflectUV=vMapUv+vec2(refl.x,-refl.z)*.005/max(.37,refl.y);
 float openSky=smoothstep(.35,1.,texture2D(contactMap,reflectUV).r);
 outgoingLight+=lightOverhead*sheen*(.19+.81*openSky);
 #include <opaque_fragment>
 gl_FragColor.a=1.-film*.75;`)

}
const stucco=photo(grey_plasterDiffuse),plasterNormal=photo(grey_plasternor_gl,true)
const sky=new T.Mesh(new T.SphereGeometry(680,64,32),new T.MeshBasicMaterial({side:T.BackSide,map:photo(skyPhoto),fog:false,depthWrite:false}))
sky.scale.x=-1;sky.rotation.y=1.6;sky.position.y=-20
// Fade the photographic horizon into the same air colour as distant geometry.
sky.material.onBeforeCompile=shader=>{
 shader.uniforms.airTint={value:world.fog.color}
 shader.fragmentShader='uniform vec3 airTint;\n'+shader.fragmentShader.replace('#include <map_fragment>',`#include <map_fragment>
  float elevationAngle=(vMapUv.y-.5)*3.14159265;
  diffuseColor.rgb*=vec3(.96,1.046,1.09);
  diffuseColor.rgb=mix(airTint,diffuseColor.rgb,smoothstep(.013,.24,elevationAngle));`)
}
world.add(sky)
const finishes=[
 [brown_brick_02Diffuse,brown_brick_02nor_gl,'c69879 d4ad8e 885848 aa634a'],
 [painted_brickDiffuse,painted_bricknor_gl,'edcfab d6c6b7 d9c9ae e7e5df d7c6a9'],
 [grey_roof_tilesDiffuse,grey_roof_tilesnor_gl,'6d7476 525f52 686660 72483c'],
 [clay_roof_tilesDiffuse,clay_roof_tilesnor_gl,'774137 943d36 734337'],
 [brick_wall_003Diffuse,brick_wall_003nor_gl,'b4b1a3 e3c88e c4bcb0 c7ae8d e1dacf'],
 [null,null,'f5d399 f4e3c8 e5a682 e3ae6d e1d4b8 eddbaa eed0a2 ded4bf cfc7b8 eee5d3']
]
function pierFinish(){
 const map=stucco.clone()
 for(const m of solids){
  if(m.material.color.getHexString()!=='85827a')continue
  const {position:p,normal:n}=m.geometry.attributes,uv=[]
  for(let i=0;i<p.count;i++){
   const x=p.getX(i),z=p.getZ(i)
   uv.push((x*n.getZ(i)-z*n.getX(i)+Math.abs(n.getY(i))*x)*.31,(Math.abs(n.getY(i))>.5?z:p.getY(i))*.31)
  }
  m.geometry.setAttribute('uv',new T.Float32BufferAttribute(uv,2))
  m.material=new T.MeshStandardMaterial({map,normalMap:plasterNormal,color:0xafa99b,roughness:.88})
  m.material.onBeforeCompile=s=>{
   s.uniforms.sprayNoise={value:surfaces.drain}
   s.vertexShader='varying float pierY;\n'+s.vertexShader.replace('#include <begin_vertex>',`#include <begin_vertex>
    pierY=position.y+11.78;`)
   s.fragmentShader='varying float pierY; uniform sampler2D sprayNoise;\n'+s.fragmentShader.replace('#include <map_fragment>',`#include <map_fragment>
    float drip=texture2D(sprayNoise,vMapUv*vec2(2.7,.32)).r;
    float salt=texture2D(sprayNoise,vMapUv*3.1).r;
    float waterline=pierY+.48*(drip-.5)+.22*(salt-.5);
    float soaked=1.-smoothstep(.19,.62,waterline);
    float tide=1.-smoothstep(.012,.065,abs(waterline-.47));
    diffuseColor.rgb*=mix(vec3(.81+.36*drip),vec3(.31,.389,.24),soaked);
    diffuseColor.rgb+=vec3(.044,.045,.036)*tide;
   `)
  }
 }
}
function finishCity(){
 pierFinish()
 millStone()
 for(const [color,norm,keys] of finishes){
  const map=color?photo(color):stucco,normalMap=norm?photo(norm,true):plasterNormal
  for(const m of solids){
   if(!keys.split(' ').includes(m.material.color.getHexString()))continue
   const geo=m.geometry,n=geo.attributes.normal,p=geo.attributes.position,uv=[]
   for(let i=0;i<p.count;i++){
    const wall=Math.abs(n.getY(i))<.42
    const u=wall?p.getX(i)*n.getZ(i)-p.getZ(i)*n.getX(i):p.getX(i)
    uv.push(u*.31,(wall?p.getY(i):p.getZ(i))*.31)
   }
   geo.setAttribute('uv',new T.Float32BufferAttribute(uv,2))
   const tint=m.material.color.clone().lerp(new T.Color(0xffffff),color?.74:0).multiplyScalar(color?1.32:1.75)
   // Neutralise the brown scan for the two pale brick elevations.
   if(m.material.color.getHexString()==='e1dacf')tint.setRGB(1.95,2.18,2.42)
   if(m.material.color.getHexString()==='c7ae8d')tint.setRGB(1.62,1.66,1.63)
   if(m.material.color.getHexString()==='ded4bf')tint.multiplyScalar(1.46)
   if(m.material.color.getHexString()==='eee5d3')tint.multiplyScalar(1.57)
   if(m.material.color.getHexString()==='aa634a')tint.set('#ecaa90')
   m.material=new T.MeshStandardMaterial({color:tint,map,normalMap,roughness:.83})
   m.material.userData.patina=true
   m.material.onBeforeCompile=shader=>{
    shader.uniforms.patina={value:surfaces.drain}
    shader.vertexShader='attribute float wallHeight; varying float aboveGrade;\n'+shader.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\n aboveGrade=wallHeight;')
    shader.fragmentShader='uniform sampler2D patina; varying float aboveGrade;\n'+shader.fragmentShader.replace('#include <map_fragment>',`#include <map_fragment>
     float wash=texture2D(patina,vMapUv*vec2(.42,.062)).r;
     float cloud=texture2D(patina,vMapUv*.094).r;
     float rising=1.-smoothstep(.17,.95+.86*wash,aboveGrade+.42*(cloud-.5));
     float streak=smoothstep(.55,.79,wash)*smoothstep(.32,.68,cloud);
     diffuseColor.rgb*=clamp(.76+.46*cloud-.23*streak,.58,1.18);
     diffuseColor.rgb=mix(diffuseColor.rgb,diffuseColor.rgb*vec3(.58,.61,.54)+vec3(.017,.011,.004),rising);
    `)
   }
  }
 }
}
// Weathered lime render with a darker splash zone near the pavement.
function limeRender(){
 for(const m of solids){
  if(!['efd3ac','eee5cd','938776','fff4dc','e5dcc9','f1ede0','faf4e1','f5ecd8','eee4ce','fff7e6','fff6e3','fff9e9'].includes(m.material.color.getHexString()))continue
  const p=m.geometry.attributes.position,n=m.geometry.attributes.normal,uv=[],colors=[]
  for(let i=0;i<p.count;i++){
   const x=p.getX(i),z=p.getZ(i),y=p.getY(i)
   const light=.45+.55*T.MathUtils.smoothstep(y-elevation(x,z),0,1.1)
   colors.push(light,light,light)
   if(Math.abs(n.getY(i))>.7)uv.push(x*.26,z*.26)
   else uv.push((x*n.getZ(i)-z*n.getX(i))*.26,y*.26)
  }
  m.geometry.setAttribute('uv',new T.Float32BufferAttribute(uv,2))
  m.geometry.setAttribute('color',new T.Float32BufferAttribute(colors,3))
  m.material=new T.MeshStandardMaterial({color:m.material.color.multiplyScalar(1.05),vertexColors:true,map:stucco,normalMap:plasterNormal,normalScale:new T.Vector2(.76,.76),roughness:.92})
  m.material.onBeforeCompile=shader=>{
   shader.fragmentShader=shader.fragmentShader.replace('#include <map_fragment>', `vec3 plaster=texture2D(map,vMapUv).rgb;
    float streak=texture2D(map,vMapUv*vec2(2.4,.46)).r;
    diffuseColor.rgb*=clamp(vec3(.48+.42*streak)+plaster*.86,vec3(.4),vec3(1.16));`)
  }
 }
}

// Spherical environment reflection shared by shop windows, hotel and vehicle glazing.
// Three planes at distinct depths behind architectural glass. Use the same
// world-space origin for adjacent panes so shelving continues across mullions.
const roofField=new T.CanvasTexture(skylineCanvas)
roofField.flipY=false
roofField.generateMipmaps=false
roofField.minFilter=T.LinearFilter
// Probe the height field along a reflected ray. Only resolve a silhouette,
// floor bands and rough window spacing at the first occupied city block.
const streetReflection=`
 uniform sampler2D roofField;
 vec3 streetView(vec3 skyView,vec3 p,vec3 ray){
  if(ray.y>.81||ray.y<-.34)return skyView;
  vec3 hit=vec3(0.);
  float travel=0.;
  for(int i=0;i<12;i++){
   float d=3.5+float(i)*(1.55+.33*float(i));
   vec3 q=p+d*ray;
   vec4 block=texture2D(roofField,q.xz*.001);
   if(block.a>.53&&block.r*63.75-16.>q.y){
    travel=d;hit=block.rgb;break;
   }
  }
  if(travel==0.)return skyView;
  vec3 q=p+travel*ray;
  float floorY=fract((q.y+16.-hit.g*63.75)*.31);
  float bay=abs(fract((q.x*ray.z-q.z*ray.x)*.39)-.5);
  float windowBand=smoothstep(.12,.32,floorY)*(1.-smoothstep(.68,.87,floorY))*(1.-smoothstep(.17,.37,bay));
  vec3 street=mix(vec3(.096,.108,.107),vec3(.29,.238,.174),hit.b)*(1.-windowBand*.54);
  return mix(street,skyView,.12+.53*smoothstep(18.,68.,travel));
 }
`
const shopRows=11
const interiorGLSL=`
 vec3 faceN=inverseTransformDirection(normal,viewMatrix);
 vec3 toEye=inverseTransformDirection(normalize(vViewPosition),viewMatrix);
 vec3 paneWorld=cameraPosition-toEye*length(vViewPosition);
 vec3 rightPane=normalize(vec3(faceN.z+.00001,0.,-faceN.x));
 vec2 originPane=vec2(dot(paneWorld,rightPane),paneWorld.y);
 vec2 slopePane=-vec2(dot(toEye,rightPane),toEye.y)/max(.21,dot(faceN,toEye));
 originPane.y-=sill.x;
 float spanY=max(.52,sill.y);
 vec2 rear=originPane+3.4*slopePane;
 vec2 racks=originPane+1.93*slopePane;
 vec2 front=originPane+.54*slopePane;
 bool individual=opening.z>.35;
 vec2 roomKey=individual?floor(opening.xy*4.+.5):vec2(floor(dot(paneWorld,faceN)*2.),0.);
 float roomRand=fract(sin(dot(roomKey,vec2(.7147,1.319))+floor(sill.x*4.+.5)*.381)*136.58);
 float curtainKey=fract(roomRand*13.31);
 float localX=individual?dot(paneWorld.xz-opening.xy,rightPane.xz):0.;
 vec3 roomTint=mix(vec3(.032,.039,.037),vec3(.132,.082,.041),roomRand);
 roomTint*=.36+1.28*fract(roomRand*8.3);
 float cornice=clamp(rear.y/spanY,0.,1.);
 vec3 interior=roomTint*(.42+.58*cornice);
 float paneDivider=abs(fract(rear.x*.28)-.5);
 interior*=.48+.52*smoothstep(.014,.028,paneDivider);
 bool retail=(spanY>1.92||(opening.z>2.55&&spanY>1.6))&&sill.z<1.46;
 if(cafeRoom){
  // Separate depths for seat backs, tabletops and pendant lights.
  float tableX=abs(fract(racks.x/2.65)-.5)*2.65;
  float floorY=racks.y+sill.z;
  if((tableX<.63 && abs(floorY-.76)<.055)||(tableX<.065 && floorY<.76))
   interior=vec3(.21,.098,.038);
  float seatX=abs(fract(front.x/2.65)-.5)*2.65;
  float seatY=front.y+sill.z;
  if(abs(seatX-.82)<.21 && seatY<.99 && seatY>.08)
   interior=vec3(.12,.038,.019)*(.64+.36*smoothstep(.86,.99,seatY));
  vec2 lamp=vec2(fract(rear.x/2.65)-.5,rear.y+sill.z-2.04);
  if(abs(lamp.x)<.004 && lamp.y>0.)interior=vec3(.009);
  if(lamp.y>0. && lamp.y<.23 && abs(lamp.x)<.091-.28*lamp.y)interior=vec3(.095,.046,.023);
  interior+=vec3(1.,.61,.25)*exp(-dot(lamp*vec2(16.,13.),lamp*vec2(16.,13.)));
 }else if(retail && length(vViewPosition)<65.){
  // Continue the display beyond the entrance using the same two depth planes.
  float lod=clamp(log2(max(1.,length(vViewPosition)*.23)),0.,4.);
  float baseHeight=clamp(sill.z,.12,.55);
  vec2 farUV=vec2(.005+.49*fract(rear.x*.094),(5.+clamp(1.-(rear.y+baseHeight)*.307,.04,.96))/${shopRows}.);
  vec2 rackUV=vec2(.505+.49*fract(racks.x*.112),(5.+clamp(1.-(racks.y+baseHeight)*.364,.04,.96))/${shopRows}.);
  vec3 wallStock=textureLod(shopStock,farUV,lod).rgb;
  vec4 stock=textureLod(shopStock,rackUV,lod);
  float lighting=.44+.18*smoothstep(.35,1.9,racks.y+baseHeight);
  interior=mix(wallStock*.33,stock.rgb*lighting,stock.a);
  interior*=.76+.24*smoothstep(.0,.42,racks.y+baseHeight);
 }
 vec2 bulb=vec2(fract(rear.x*.59)-.5,rear.y/spanY-.85);
 interior+=vec3(.65,.47,.23)*exp(-dot(bulb*vec2(9.,44.),bulb*vec2(9.,44.)));
 float blind=fract(front.y*16.);
 float shadeStart=.09+.84*fract(roomRand*5.87);
 float slats=smoothstep(shadeStart,shadeStart+.03,front.y/spanY)*(1.-smoothstep(.51,.69,blind));
 float clothX=individual?(localX+.16*slopePane.x)/max(.4,opening.z):fract(front.x*.38)-.5;
 float tie=.055*sin(clamp(front.y/spanY,0.,1.)*3.14159);
 float curtains=smoothstep(.08+.32*curtainKey,.11+.32*curtainKey,abs(clothX)-tie);
 float folds=.78+.21*sin((individual?localX+.16*slopePane.x:front.x)*54.+roomRand*9.);
 vec3 cloth=mix(vec3(.073,.092,.096),vec3(.31,.252,.18),fract(roomRand*4.3));
 if(!retail&&!cafeRoom){
  if(roomRand<.28)interior=mix(interior,vec3(.18,.167,.14),slats*.84);
  else if(roomRand<.87)interior=mix(interior,cloth*folds,curtains);
 }
 float windowWeight=paneMask*(1.-smoothstep(.19,.42,abs(faceN.y)))*(1.-smoothstep(27.,65.,length(vViewPosition)));
 outgoingLight=mix(outgoingLight,outgoingLight*.34+interior*.79+outside*(.094+.52*fresnel),windowWeight*(1.-fresnel));
`
let shopStock
function glazing(material,mask=false){
 const measured=!!material.userData.glass,cafe=!!material.userData.cafe
 const building=mask||material.userData.glass||material.userData.hotelGlass&&!material.transparent
 material.customProgramCacheKey=()=>mask?'windowSheet':cafe?'cafeGlass':measured?'measuredGlass':building?'architecturalGlass':'solidGlass'
 material.onBeforeCompile=s=>{
  if(building)s.uniforms.shopStock={value:shopStock}
  s.uniforms.surroundings={value:sky.material.map};s.uniforms.roofField={value:roofField}
  if(measured)s.vertexShader='attribute vec3 windowSpan,paneLayout; varying vec3 sill,opening;\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\n sill=windowSpan; opening=paneLayout;')
  const bounds=measured?'varying vec3 sill,opening;':'const vec3 opening=vec3(0.); const vec3 sill=vec3(0.,1.9,3.);'
  s.fragmentShader=streetReflection+'const bool cafeRoom='+(cafe?'true':'false')+';\n'+bounds+'uniform sampler2D surroundings,shopStock;\n'+s.fragmentShader.replace('#include <opaque_fragment>',`
   vec3 reflected=inverseTransformDirection(reflect(-normalize(vViewPosition),normal),viewMatrix);
   vec2 glassUV=vec2(atan(reflected.z,reflected.x)/6.283185+.245,asin(clamp(reflected.y,-1.,1.))/3.141593+.5);
   vec3 outside=texture2D(surroundings,glassUV).rgb;
   float fresnel=pow(1.-abs(dot(normalize(vViewPosition),normal)),3.);
   float paneMask=${mask?'smoothstep(.0,.045,diffuseColor.b-diffuseColor.r)':'1.'};
   if(paneMask>.25)outside=streetView(outside,cameraPosition-inverseTransformDirection(normalize(vViewPosition),viewMatrix)*length(vViewPosition),reflected);
   outgoingLight=mix(outgoingLight,outgoingLight*.43+outside*(.21+.53*fresnel),paneMask);
   ${building?(measured?interiorGLSL:interiorGLSL.replace('originPane.y-=sill.x;', 'originPane.y=fract(originPane.y/3.1)*1.9;')):''}
   #include <opaque_fragment>`)
 }
}
function ageCity(){
 shopStock=shopInteriors()
 for(const {material} of world.children){
  if(material?.userData.windowSheet)glazing(material,true)
  if(material?.userData.hotelGlass)glazing(material)
 }
 const panes=new Set('364957 49606b 61808c 728c92 38515c 35464e 526776 354c5a 415765 566975 465e61 354957 697d86 374f5d 455962 455968'.split(' '))
 for(const m of solids){
  if(m.material.map)continue
  if(['f4f2dc','d1cdbc'].includes(m.material.color.getHexString())){
   m.material.userData.roadPaint=true
   m.material.onBeforeCompile=s=>{
    s.uniforms.chipNoise={value:surfaces.drain}
    s.uniforms.lanes={value:surfaces.wear}
    s.uniforms.asphaltBase={value:surfaces.road}
    s.vertexShader='varying vec2 paintUV;\n'+s.vertexShader.replace('#include <begin_vertex>',`#include <begin_vertex>
     paintUV=vec2(position.x,1000.-position.z)*.001;`)
    s.fragmentShader='varying vec2 paintUV; uniform sampler2D chipNoise,lanes,asphaltBase;\n'+s.fragmentShader.replace('#include <color_fragment>',`#include <color_fragment>
     float lane=texture2D(lanes,paintUV).r;
     float tire=1.-smoothstep(.72,.89,lane);
     float coating=texture2D(chipNoise,paintUV*1530.).r;
     float grit=texture2D(asphaltBase,paintUV*456.).g;
     float paint=smoothstep(.17,.51,coating+.41*grit-.103*tire);
     vec3 under=texture2D(asphaltBase,paintUV*163.2).rgb;
     diffuseColor.rgb=mix(under*.77,diffuseColor.rgb*(.47+grit+.18*lane),paint);`)
   }
   continue
  }
  // The registry office and campus have reflective glazing without retail shelving.
  if(m.material.color.getHexString()==='607880'){
   m.material.userData.reflective=true;glazing(m.material);continue
  }
  if(panes.has(m.material.color.getHexString())){
   m.material.userData.cafe=m.material.color.getHexString()==='364957'
   m.material.userData.glass=true;glazing(m.material);continue
  }
  m.material.onBeforeCompile=s=>{
   s.uniforms.weather={value:stucco}
   s.vertexShader='varying vec3 locationWS;\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nlocationWS=position;')
   s.fragmentShader='varying vec3 locationWS; uniform sampler2D weather;\n'+s.fragmentShader.replace('#include <normal_fragment_begin>',`#include <normal_fragment_begin>
    vec3 n=inverseTransformDirection(normal,viewMatrix);
    vec2 surface=abs(n.y)>.68?locationWS.xz:vec2(dot(locationWS.xz,vec2(n.z,-n.x)),locationWS.y);
    ${m.material.color.getHexString()==='c6b598'?`
    vec2 grid=surface*vec2(6.25,8.);
    vec2 border=abs(fract(grid)-.5);
    float joint=smoothstep(.452,.49,max(border.x,border.y));
    float tileTone=texture2D(weather,floor(grid)*.075).r;
    diffuseColor.rgb*=mix(.91+.21*tileTone,.65,joint*(1.-smoothstep(.16,.53,length(fwidth(grid)))));
    `:''}
    float stains=texture2D(weather,surface*vec2(.24,.12)).r;
    float grit=texture2D(weather,surface*1.6).r;
    diffuseColor.rgb*=clamp(.65+.58*stains+.45*grit,.59,1.22);`)
  }
 }
}

// Two hand-drawn depth layers per shop category. Distances are measured
// from the doorway, keeping furniture continuous across separate panes.
// Glass graphics stay fixed to the pane while the interior shifts in perspective.
function windowGraphics(){
 const canvas=document.createElement('canvas'),g=canvas.getContext('2d')
 canvas.width=1024;canvas.height=512
 g.textAlign='center';g.fillStyle=g.strokeStyle='#fff7e2'
 function type(str,x,y,font){
  g.font=font;g.fillText(str,x,y)
 }
 function rule(x,y,w){g.fillRect(x,y,w,4)}
 g.lineWidth=4
 g.strokeRect(18,18,476,476)
 type('ГРАФІК РОБОТИ',256,102,'bold 44px Arial')
 rule(52,137,408)
 type('ПН  –  ПТ',256,195,'34px Arial')
 type('09:00 – 19:00',256,262,'bold 60px Arial')
 type('СБ  –  НД',256,337,'34px Arial')
 type('10:00 – 17:00',256,407,'bold 60px Arial')
 rule(52,444,408)
 g.translate(768,256)
 for(const r of [220,209]){
  g.beginPath();g.arc(0,0,r,0,Math.PI*2);g.stroke()
 }
 g.lineWidth=10;g.lineCap='round'
 g.beginPath();g.arc(0,-29,84,0,Math.PI);g.closePath();g.stroke()
 g.beginPath();g.arc(86,1,29,-1.62,1.93);g.stroke()
 rule(-107,68,214)
 for(const x of [-36,0,36]){
  g.beginPath();g.moveTo(x,-61);g.bezierCurveTo(x+24,-85,x-30,-96,x+5,-131);g.stroke()
 }
 type('КАВА',0,141,'bold 52px Georgia')
 const pos=[],uv=[]
 for(const {x,y,z,w,h,t,type,a} of displayPanes){
  const door=t<0&&Math.abs(t)<.8,cup=type===1&&t>.8&&w>1
  if(!door&&!cup)continue
  const size=door?.282:.57,k=door?0:.5
  const c=Math.cos(a),s=Math.sin(a)
  for(const [u,v] of [[0,0],[0,1],[1,1],[0,0],[1,1],[1,0]]){
   const b=(u-.5)*size
   pos.push(x+b*c-s*.009,y+(v-.5)*size+(door?.23:.16),z-b*s-c*.009)
   uv.push(k+(1-u)*.5,v)
  }
 }
 const geo=new T.BufferGeometry()
 geo.setAttribute('position',new T.Float32BufferAttribute(pos,3))
 geo.setAttribute('uv',new T.Float32BufferAttribute(uv,2))
 const map=new T.CanvasTexture(canvas);map.colorSpace=T.SRGBColorSpace;map.anisotropy=8
 world.add(new T.Mesh(geo,new T.MeshBasicMaterial({map,transparent:true,opacity:.8,depthWrite:false})))
}
function shopInteriors(){
 windowGraphics()
 const canvas=document.createElement('canvas'),g=canvas.getContext('2d')
 canvas.width=2048*atlasScale;canvas.height=256*shopRows*atlasScale
 g.scale(atlasScale,atlasScale)
 const rect=(x,y,w,h,c)=>{g.fillStyle=c;g.fillRect(x,y,w,h)}
 const oval=(x,y,w,h,c)=>{g.fillStyle=c;g.beginPath();g.ellipse(x,y,w,h,0,0,6.284);g.fill()}
 let seed=829
 const rnd=()=> (seed=seed*16807%2147483647)/2147483647
 const goods=['#aa663d','#d5ba89','#945344','#60694c','#5c8484','#a69978','#dfd8bd','#59473a']
 const pick=()=>goods[Math.floor(rnd()*goods.length)]
 // Group stock by product line, with recessed light under each shelf.
 function gondola(x,top,rows,kind){
  const pharmacy=kind===4,beauty=kind===10
  const colors=pharmacy?['#eaefeb','#bbe1d9','#d0dfed','#fef6e6']:beauty?
   ['#f5eede','#ebbcbe','#ac675d','#593b46','#bedadc','#ddc091']:goods
  const h=rows*36
  rect(x+2,top-12,124,h+16,'#423735')
  rect(x+3,top-11,122,10,beauty?'#d46530':pharmacy?'#518d77':'#665448')
  for(let j=0;j<rows;j++){
   const y=top+j*36
   const shade=g.createLinearGradient(0,y,0,y+36)
   shade.addColorStop(0,'#fff3d4');shade.addColorStop(.21,'#b3a799');shade.addColorStop(1,'#433c39')
   rect(x+5,y,118,34,shade)
   for(let k=0;k<3;k++){
    const u=x+6+39*k,ink=colors[Math.floor(rnd()*colors.length)]
    const bottle=!pharmacy&&rnd()<.7,count=bottle?4:3,H=14+Math.floor(rnd()*13)
    for(let i=0;i<count;i++){
     if(rnd()<.086)continue
     const a=u+i*39/count,b=y+32-H,w=39/count-1.6
     if(bottle){
      oval(a+w/2,b+3,w/2,4,ink);rect(a,b+3,w,H-3,ink)
      rect(a+2,b-4,w-4,4,j%2?'#383132':'#ebd9b6')
     }else rect(a,b,w,H,ink)
     rect(a+w-2,b+3,2,H-3,'#20171951')
     rect(a+1,b+3,1,H-4,'#ffffff8a')
     rect(a+1,b+H*.34,w-2,5,pharmacy?pick():'#fff4dcaa')
     rect(a+2,b+H*.34+1,w-4,1,'#443933')
    }
    rect(u,y+32,39,4,'#938c82')
    rect(u+2,y+32,12,4,rnd()<.28?'#ffcd49':'#fff5df')
    rect(u+4,y+33,7,1,'#544332')
   }
  }
  rect(x+2,top+h,124,256-top-h,'#615853')
 }
 for(let type=0;type<shopRows;type++){
  g.save();g.translate(0,type*256)
  const wall=g.createLinearGradient(0,0,0,256)
  wall.addColorStop(0,'#1c1c1f');wall.addColorStop(.35,['#968e78','#97664b','#988579','#71777b','#92a9a2','#80715e','#756557','#bba798','#805e4d','#89a09e','#ead8cb'][type])
  wall.addColorStop(1,'#302d2b')
  rect(0,0,1024,256,wall)
  for(let i=0;i<8;i++){
   const x=i*128
   rect(x,0,3,256,'#191a2066')
   rect(x+18,18,92,3,'#fce9c7')
   if(type===8||type===9){
    rect(x+4,32,120,165,type===8?'#332326':'#c3d6d1')
    for(let n=0;n<4;n++){
     const y=69+40*n
     rect(x+5,y,118,3,'#554c45')
     rect(x+7,y-35,114,2,'#ffecbd')
     for(let k=0;k<3;k++){
      const u=x+24+k*40
      if(type===9){
       g.strokeStyle=k===1?'#735031':'#282630';g.lineWidth=2.2
       for(const side of [-1,1]){
        g.beginPath();g.ellipse(u+side*8,y-12,7,5,0,0,Math.PI*2);g.stroke()
       }
       rect(u-2,y-14,4,2,'#362923')
       rect(u-2,y-6,4,6,'#617074')
      }else{
       oval(u,y-12,14,13,'#c5ad91')
       rect(u-7,y-28,14,14,'#b49d86')
       g.strokeStyle='#ffdf86';g.lineWidth=1.8
       g.beginPath();g.moveTo(u-9,y-23);g.lineTo(u,y-9);g.lineTo(u+9,y-23);g.stroke()
       oval(u,y-9,2,2,'#fff5b7')
      }
     }
    }
   }else if(type===7){
    const glass=g.createLinearGradient(x,43,x+90,145)
    glass.addColorStop(0,'#506063');glass.addColorStop(.52,'#b3bcb3');glass.addColorStop(1,'#697579')
    rect(x+19,39,90,116,'#3b302b')
    rect(x+23,43,82,108,glass)
    for(const side of [14,114])for(let n=0;n<6;n++)oval(x+side,45+n*19,3,3,'#ffefcc')
    rect(x+6,150,116,7,'#332823')
    rect(x+9,157,31,65,'#534139')
    for(let n=0;n<3;n++)rect(x+19,163+n*19,12,2,'#bfa579')
   }else if(type===1&&i%3){
    for(let k=0;k<15;k++)rect(x+k*8,33,3,179,'#2f21193c')
    rect(x+18,115,93,6,'#372a1f')
    for(let k=0;k<4;k++){
     const a=x+23+k*22
     rect(a,88,14,27,pick());rect(a+4,79,6,12,'#47342a');rect(a,98,14,10,'#c7ad7d')
    }
   }else if(type===0||type===1){
    rect(x+19,48,85,62,'#312a25')
    rect(x+23,52,77,54,type?'#383631':'#d2c7af')
    for(let n=0;n<6;n++)rect(x+29,59+n*7,24+rnd()*40,2,type?'#c3ac89':'#61766b')
   }else if(type===10||type===4||type===5){
    gondola(x,48,5,type)
   }else for(let j=0;j<4;j++){
    const y=76+j*42
    for(let u=0;u<119;u+=12)rect(x+5+u,y,10,-10-rnd()*22,type===4&&rnd()<.7?'#d1dfd9':pick())
    rect(x,y,128,5,'#2c2521')
   }
  }
  g.translate(1024,0)
  for(let i=0;i<8;i++){
   const x=128*i
   if(type===8||type===9){
    rect(x,175,128,81,type===8?'#553c32':'#94a59d')
    rect(x,136,128,39,'#a5cfcd45')
    for(const y of [136,175])rect(x,y,128,3,'#cfbda5')
    rect(x,137,3,38,'#a99d91')
    for(let j=0;j<4;j++){
     const u=x+15+j*32
     rect(u-12,165,24,9,'#312c29')
     oval(u,161,9,4,type===8?'#dfb86e':'#445459')
    }
   }else if(type===7){
    if(i%3===0)continue
    oval(x+64,241,39,6,'#888886')
    rect(x+59,193,10,49,'#b2b1ab')
    rect(x+22,158,84,45,'#221f21')
    oval(x+64,157,42,12,'#423635')
    rect(x+27,155,74,39,'#3b3030')
    rect(x+32,159,61,2,'#63504b')
    for(const side of [14,106]){
     rect(x+side,174,8,23,'#a5a29a')
     rect(x+side-3,165,14,13,'#30272a')
    }
   }else if(type===3){
    // Pickup cubbies, parcels and contrasting green shelf labels.
    for(let j=0;j<4;j++){
     const y=95+j*42
     rect(x,y,128,5,'#222527')
     rect(x,y+1,128,1,'#aaa59a')
     rect(x+1,y-38,4,40,'#3a3b3d')
     for(let k=0;k<3;k++){
      const left=x+8+39*k,H=14+rnd()*23
      if(rnd()<.17)continue
      rect(left,y-H,36,H,pick())
      rect(left+14,y-H,7,H,'#e4c18572')
      rect(left+3,y-H+3,10,7,'#ede5d7')
      rect(left+4,y-H+5,7,2,'#69635b')
     }
     rect(x+41,y,31,5,'#6fbc74')
    }
   }else if(type===0){
    if(i%4===0){
     // Low upholstered seats give a clear sightline to the rear wall.
     for(const u of [x+4,x+66]){
      rect(u+5,200,4,50,'#79766c');rect(u+49,200,4,50,'#79766c')
      rect(u,157,58,50,'#344847');rect(u+1,158,56,4,'#586e69')
      rect(u,195,58,11,'#536562')
     }
    }else if(i%4===2){
     rect(x+44,190,42,60,'#999890')
     rect(x+42,188,46,6,'#d7cdb5')
     for(let j=0;j<20;j++){
      g.save();g.translate(x+65,190);g.rotate(Math.sin(j*4)*.57)
      oval(0,-38-j%5*7,4+j%4,44+j%5*7,j%2?'#446347':'#738551')
      g.restore()
     }
    }else{
     rect(x+6,150,116,100,'#796450')
     for(let k=0;k<16;k++)rect(x+7+k*7,152,2,97,'#554333')
     rect(x+1,145,126,9,'#c7c1af')
     rect(x+40,128,7,17,'#292929')
     rect(x+12,99,59,35,'#27282a');rect(x+15,102,53,28,'#393c3b')
     rect(x+35,112,12,3,'#9e9a87')
     rect(x+89,112,23,33,'#f2eee1');rect(x+90,116,21,6,'#6b9385')
     for(let k=0;k<4;k++)rect(x+92,126+k*3,15,1,'#68675d')
    }
   }else if(type===1){
    rect(x+57,155,8,94,'#251e19');oval(x+61,155,54,7,'#915933')
    for(const t of [5,91]){
     rect(x+t,136,32,49,'#563528');rect(x+t,181,4,70,'#271d1a');rect(x+t+28,181,4,70,'#271d1a')
    }
    if(i%3===0){
     rect(x+55,135,13,20,'#875939')
     for(let j=0;j<9;j++)oval(x+61+rnd()*24-12,112+rnd()*23,5,9,j%2?'#627750':'#495334')
    }else{
     rect(x+45,144,14,10,'#cdbb9e');oval(x+52,144,7,2,'#483022')
     oval(x+52,155,12,2,'#cdbb9e')
    }
   }else if(type===6){
    for(let row=0;row<4;row++){
     const y=77+row*41
     rect(x,y,128,5,'#352f29')
     for(let q=0;q<2;q++){
      const left=x+6+62*q
      g.fillStyle=pick();g.beginPath()
      for(const [u,v] of [[0,0],[1,-19],[14,-14],[21,-21],[34,-10],[49,-7],[52,-2],[48,0]])g.lineTo(left+u,y+v)
      g.fill();rect(left,y-3,51,3,'#c7bb9c')
      for(let r=0;r<3;r++)rect(left+20+r*4,y-15+3*r,5,1,'#e6d9c0')
     }
    }
   }else if(type===2){
    rect(x,66,128,4,'#4e4239')
    for(let k=0;k<3;k++){
     const a=x+23+k*40
     rect(a,68,2,11,'#443531');g.fillStyle=pick();g.beginPath()
     for(const [u,v] of [[-21,87],[-6,77],[6,77],[21,87],[27,120],[16,125],[13,111],[16,162],[-16,162],[-13,111],[-16,125],[-27,120]])g.lineTo(a+u,v)
     g.fill();rect(a-8,83,4,76,'#231c1938')
    }
   }else{
    if(i%4!==2)gondola(x,i%3===0?91:127,i%3===0?4:3,type)
    rect(x+10,27,108,4,'#fff6dc')
    continue
   }
   if(i%2===0){
    rect(x+62,0,2,46,'#201e1a')
    oval(x+63,48,19,10,'#34302b')
    oval(x+63,54,16,4,'#ffdea2')
   }
  }
  g.restore()
 }
 const atlas=new T.CanvasTexture(canvas)
 atlas.colorSpace=T.SRGBColorSpace;atlas.flipY=false;atlas.anisotropy=4
 const positions=[],coords=[],info=[]
 for(const {x,y,z,w,h,t,type,a,seed} of displayPanes){
  const c=Math.cos(a),s=Math.sin(a)
  for(const [u,v] of [[-1,-1],[-1,1],[1,1],[-1,-1],[1,1],[1,-1]]){
   const offset=u*w*.5
   positions.push(x+c*offset,y+v*h*.5,z-s*offset)
   coords.push(t+offset,1.36+v*h*.5+(Math.abs(t)<.8?-.04:0))
   info.push(type,seed)
  }
 }
 const geo=new T.BufferGeometry()
 for(const [key,data,size] of [['position',positions,3],['uv',coords,2],['shop',info,2]])geo.setAttribute(key,new T.Float32BufferAttribute(data,size))
 geo.computeVertexNormals()
 const mat=new T.MeshBasicMaterial()
 mat.onBeforeCompile=s=>{
  s.uniforms.roofField={value:roofField};s.uniforms.shelves={value:atlas};s.uniforms.paneSky={value:sky.material.map}
  const vars='varying vec3 eyeRay,wallN; varying vec2 localPane,store;\n'
  s.vertexShader=vars+'attribute vec2 shop;\n'+s.vertexShader.replace('#include <begin_vertex>',`#include <begin_vertex>
   eyeRay=cameraPosition-position;wallN=normal;localPane=uv;store=shop;`)
  s.fragmentShader=streetReflection+vars+'uniform sampler2D shelves,paneSky;\n'+s.fragmentShader.replace('#include <opaque_fragment>',`
   vec3 eye=normalize(eyeRay),N=normalize(wallN);
   float facing=max(.14,dot(N,eye));
   vec2 slope=vec2(dot(eye,vec3(-N.z,0.,N.x)),eye.y)/facing;
   vec2 back=localPane-3.1*slope,front=localPane-.73*slope;
   vec2 origin=vec2(.17*store.y,store.x);
   vec2 rearUV=vec2(.005+.49*fract(back.x*.094+origin.x),(store.x+clamp(1.-back.y*.307,.015,.985))/${shopRows}.);
   vec2 nearUV=vec2(.505+.49*fract(front.x*.112+origin.x),(store.x+clamp(1.-front.y*.364,.015,.985))/${shopRows}.);
   vec3 rear=texture2D(shelves,rearUV).rgb;
   vec4 nearShelf=texture2D(shelves,nearUV);
   // Leave the doorway clear and let the racks recede into both corners.
   float aisle=smoothstep(.86,1.02,abs(front.x));
   float lighting=.54+.33*smoothstep(.4,1.8,front.y)+.11*cos(5.6*front.x+store.y);
   vec3 room=mix(rear*.55,nearShelf.rgb*(lighting+.21),nearShelf.a*aisle);
   if(store.x>9.5||abs(store.x-4.5)<.6){
    // Trace the central aisle to a side rack, floor or end wall.
    float side=(1.16+sign(slope.x)*localPane.x)/max(.001,abs(slope.x));
    float tile=localPane.y/max(.001,slope.y);
    float d=min(6.4,min(side,tile));
    vec2 hit=localPane-d*slope;
    float u=side<6.4?side:hit.x;
    vec2 rack=vec2(.005+.49*fract(u*.094+origin.x),(store.x+clamp(1.-hit.y*.307,.015,.985))/${shopRows}.);
    vec3 inside=texture2D(shelves,rack).rgb*(side<6.4?.31:.24);
    if(tile==d){
     vec2 grid=abs(fract(vec2(hit.x,d)*1.6)-.5);
     inside=vec3(.27,.246,.21)*(1.-.18*smoothstep(.47,.5,max(grid.x,grid.y)));
    }
    room=mix(inside,room,smoothstep(1.13,1.16,abs(front.x)));
   }
   if(abs(store.x-1.)<.1){
    room*=vec3(1.34,1.12,.97);
    vec2 bulb=vec2(fract(front.x*.448+.68*store.y)-.25,front.y-2.17);
    room+=vec3(.39,.21,.066)*exp(-dot(bulb,bulb)*39.)*aisle;
   }
   room*=1.-.39*smoothstep(1.9,2.38,localPane.y);
   vec3 r=reflect(-eye,N);
   vec3 outside=texture2D(paneSky,vec2(atan(r.z,r.x)/6.283185+.245,asin(r.y)/3.141593+.5)).rgb;
   outside=streetView(outside,cameraPosition-eyeRay,r);
   float fresnel=pow(1.-min(1.,facing),3.);
   float strip=1.-smoothstep(.012,.017,abs(localPane.y-1.09));
   outgoingLight=room*(.72-.41*fresnel)+outside*(.106+.65*fresnel)+vec3(.008,.015,.019);
   if(store.x<.5 && abs(localPane.x)>.86){
    // Frosted safety film runs across the fixed panes only.
    float height=localPane.y;
    float aa=max(.001,fwidth(height));
    float film=1.-smoothstep(.187-aa,.187+aa,abs(height-1.08));
    float lineDist=min(abs(height-.848),abs(height-1.312));
    float line=1.-smoothstep(.011-aa,.011+aa,lineDist);
    float etched=.26*film+.41*line;
    vec3 frosting=vec3(.33,.365,.35)+outside*.17;
    outgoingLight=mix(outgoingLight,frosting,etched);
   }else outgoingLight=mix(outgoingLight,vec3(.54,.51,.43),strip*.36);
   #include <opaque_fragment>`)
 }
 world.add(new T.Mesh(geo,mat))
 return atlas
}
