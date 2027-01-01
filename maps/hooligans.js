// The combat pivot remains at waist height for paint collisions.
const streetPortrait=portraitSurface(photo(streetFaces),true)
function streetHead(chest,i,face,black,kind){
 const head=group(chest,0,.741,.044)
 head.scale.set(1.05,.92,1)
 const tile=[0,1,2,3,0][i]
 // Front faces +Z. Pin the cheeks to the temples outside the portrait.
 const rows=[[-.125,.009,.023,.052],[-.115,.042,.056,.031],[-.095,.063,.071,.016],[-.064,.074,.086,.004],[-.03,.081,.097],[.01,.085,.098],[.045,.086,.102],[.081,.078,.092],[.108,.06,.076],[.13,.027,.035],[.135,0,0]]
 const surface=[]
 for(let j=1;j<rows.length;j++)for(let k=0;k<5;k++)
  surface.push([0,1,2,3].map(n=>T.MathUtils.lerp(rows[j-1][n]||0,rows[j][n]||0,k/5)))
 surface.push(rows.at(-1))
 sections(head,surface,kind==='alt'?altPortrait:kind?(kind==='natasha'?natashaMap:crowdMap):streetPortrait,(y,u,v,j)=>{
  if(kind)return crowdUV(kind,y,u,surface[j][1])
  let x=.51+u*surface[j][1]*3.87,b=.49-y*3.85
  if(v>0)x=.51+(x-.51)*(1-.36*v)
  return [((tile%2)+x)/2,1-(Math.floor(tile/2)+Math.max(.018,b))/2]
 },(y,u,v,z)=>{
  if(v>0)return z
  return z+facialRelief(.085*u,y-.014)-.017*u*u*v
 })
 for(const s of [-1,1]){
  ear(head,face,s,.081,-.014,1)
  if(!kind&&i===4)oval(head,lens,s*.038,.015,.096,.037,.023,.008).rotation.y=s*.3
 }
 if(!kind&&i===4)oval(head,black,0,.02,.105,.017,.003,.004)
 if(!kind&&(i===0||i===3)){
  const cap=group(head,0,.014,0)
  sections(cap,[[.039,.091,.111],[.059,.094,.113],[.092,.086,.104],[.122,.062,.079],[.143,.01,.01]],black)
  if(i===0)oval(cap,black,0,.042,.106,.088,.006,.071).rotation.x=.1
  else sections(cap,[[.024,.09,.107],[.028,.096,.114],[.063,.095,.115],[.066,.09,.11]],black)
 }
 return head
}
// A continuous sling follows the same spine weights as the tracksuit.
function leaderKit(waist,chest,head,black){
 const web=fabric(0x302b25),edge=fabric(0x78694e)
 const brass=new T.MeshStandardMaterial({color:0xb99559,metalness:.58,roughness:.43})
 const path=new T.CatmullRomCurve3([
  [-.17,.145,.081],[-.098,.246,.136],[0,.36,.167],[.101,.488,.144],
  [.139,.558,.075],[.14,.568,0],[.137,.557,-.076],[.091,.494,-.144],
  [0,.36,-.166],[-.109,.23,-.131],[-.18,.148,-.079],[-.203,.133,0]
 ].map(p=>new V(...p)),true)
 function rail(offset){
  return new T.CatmullRomCurve3(path.getSpacedPoints(72).slice(0,-1).map((p,j)=>{
   const t=path.getTangentAt(j/72),normal=new V(p.x*3,Math.max(0,p.y-.49)*15,p.z*6)
   return p.addScaledVector(t.cross(normal).normalize(),offset)
  }),true)
 }
 const band=new T.PlaneGeometry(1,1,6,96)
 for(let i=0;i<=6;i++){
  const line=rail((i-3)*.009)
  for(let j=0;j<=96;j++)band.attributes.position.setXYZ(j*7+i,...line.getPoint(j/96).toArray())
 }
 band.computeVertexNormals()
 web.side=T.DoubleSide
 skinTorso(make(chest,band,web),waist,chest)
 for(const s of [-1,1]){
  skinTorso(make(chest,new T.TubeGeometry(rail(.024*s),96,.0016,5,true),edge),waist,chest)
  const temple=group(head,s*.081,.013,.043)
  gearBox(temple,black,0,0,0,.006,.009,.124)
  const shade=group(head,s*.036,.012,.095)
  shade.rotation.y=s*.31
  oval(shade,brass,0,0,0,.042,.029,.008)
  oval(shade,new T.MeshStandardMaterial({color:0x15191c,roughness:.18,metalness:.29}),0,0,.003,.04,.027,.009)
 }
 gearBox(head,brass,0,.021,.106,.022,.005,.005)
 const clip=group(chest,.087,.468,.153)
 clip.rotation.set(.21,-.19,-.68)
 for(const s of [-1,1]){
  gearBox(clip,brass,.031*s,0,0,.006,.052,.009)
  gearBox(clip,brass,0,.023*s,0,.064,.006,.009)
 }
 gearBox(clip,brass,0,0,.004,.064,.007,.008)
 const bag=group(waist,-.135,.121,.121)
 bag.rotation.set(.05,-.62,-.23)
 gearBox(bag,web,0,0,0,.199,.149,.087,.021)
 gearBox(bag,black,0,-.018,.043,.168,.085,.033,.014)
 gearBox(bag,edge,0,.027,.053,.176,.039,.017,.007)
 for(const s of [-1,1]){
  gearBox(bag,web,s*.055,.006,.064,.024,.094,.009)
  gearBox(bag,brass,s*.055,-.007,.071,.029,.017,.005)
 }
}
function hooligan(i,boss=false,kind){
 buildingOpponent=true
 try{return makeOpponent(i,boss,kind)}finally{buildingOpponent=false}
}
function makeOpponent(i,boss,kind){
 const look=streetTypes[kind],alt=kind==='alt'
 const body=group(world,0,0,0),waist=bone(body,0,-.03,0),chest=bone(waist,0,0,0)
 const base=look?look[1]:[0x30435b,0x434448,0x773735,0x345451,0x483e50][i]
 const jacket=fabric(base),trousers=fabric(look?look[2]:0x333844),stripe=cloth(0xbcb9ae),black=cloth(0x212125)
 const face=cloth(alt?0xe1b4a8:kind==='shawarma'?0x925c45:0xbc876e)
 if(look)body.scale.setScalar(look[3])
 const pattern=alt?altProfile:[[-.055,.209,.154],[-.016,.209,.154],[.012,.203,.152],[.043,.199,.15],[.068,.2,.14],[.18,.178,.128],[.235,.187,.134],[.25,.182,.13],[.39,.211,.152],[.491,.222,.136],[.54,.199,.114],[.594,.083,.086]]
 const rows=[]
 for(let k=1;k<pattern.length;k++){
  const a=pattern[k-1],b=pattern[k],steps=Math.ceil((b[0]-a[0])/.022)
  for(let n=0;n<steps;n++)rows.push(a.map((x,j)=>T.MathUtils.lerp(x,b[j],n/steps)))
 }
 rows.push(pattern.at(-1))
 const jacketBody=sections(chest,rows,jacket,null,(y,u,v,z)=>{
  const tension=Math.exp(-((y-.133)**2)/.024)
  const fold=Math.sin(75*y+4*u+Math.sin(8*u+i))+.46*Math.cos(107*y-u*5)
  return z-v*(alt?.001:.006)*tension*fold*(.4+Math.abs(u))
 })
 const skin=skinTorso(jacketBody,waist,chest)
 neck(chest,face,.609,.024,1)
 if(!alt)sections(chest,[[.543,.125,.11],[.58,.108,.103],[.636,.09,.096],[.636,.077,.081],[.578,.074,.073]],black)
 const head=streetHead(chest,i,face,black,kind)
 const zip=new T.CatmullRomCurve3([[-.05,.155],[.03,.154],[.18,.13],[.26,.136],[.39,.154],[.49,.138],[.59,.1],[.63,.098]].map(([y,z])=>new V(0,y,z)))
 if(!alt)skinTorso(make(chest,new T.TubeGeometry(zip,24,.003,6),stripe),waist,chest)
 if(boss&&!kind)leaderKit(waist,chest,head,black)
 const feet=[],arms=[],elbows=[],hands=[]
 for(const s of [-1,1]){
  const hip=bone(body,s*(alt?.081:.095),-.02,0),knee=bone(hip,0,-.415,0)
  const ankle=group(knee,0,-.397,0)
  feet.push({hip,knee,ankle})
  riggedLimb(hip,knee,false,s,alt?altLeg:trousers,alt?.94:1.055)
  footwear(ankle,-s,fabric(alt?0x141318:0x28272a),true)
  if(alt)platformBoot(ankle)
  const shoulder=bone(chest,s*(alt?.166:.212),.478,0)
  arms.push(shoulder)
  shoulder.rotation.z=s*.16
  const elbow=bone(shoulder,0,-.292,0)
  elbows.push(elbow)
  elbow.rotation.x=-2.03
  elbow.rotation.z=-s*.32
  riggedLimb(shoulder,elbow,true,s,alt?altArm:kind?jacket:trackSleeve(jacket,s),alt?.77:1.12)

  hands.push(fist(elbow,face,s,true))
  if(alt){
   hands.at(-1).scale.setScalar(.9)
   sections(elbow,[[-.27,.031,.033],[-.263,.038,.039],[-.229,.042,.044],[-.224,.039,.043]],black)
   sections(elbow,[[-.25,.041,.043],[-.244,.041,.043]],stripe)
  }
  if(boss&&!kind){
   const wrap=fabric(0xb3a68e)
   for(let j=0;j<6;j++){
    const r=[.043,.054,.056,.057,.063,.065][j]
    const turn=sections(elbow,[[0,r-.003,r],[.003,r,r+.002],[.017,r,r+.002],[.018,r-.003,r]],wrap)
    turn.position.y=-.294+j*.013
    turn.rotation.z=s*.087*Math.sin(j*2)
   }
  }
 }
 if(kind)streetCostume(kind,chest,head,hands)
 // Sample splashes in the original jacket coordinates so the stain bends with the torso.
 const pigment={value:new T.Color()},coverage={value:0},splashUV={value:new T.Vector2()}
 jacket.customProgramCacheKey=()=>alt?'altTop':'paintedJacket'
 jacket.onBeforeCompile=shader=>{
  Object.assign(shader.uniforms,{pigment,coverage,splashUV})
  shader.vertexShader='varying vec3 jacketPos;\n'+shader.vertexShader.replace('#include <begin_vertex>',`#include <begin_vertex>
   jacketPos=position;`)
  shader.fragmentShader='varying vec3 jacketPos; uniform vec3 pigment; uniform vec2 splashUV; uniform float coverage;\n'+shader.fragmentShader.replace('#include <map_fragment>',`#include <map_fragment>
   vec3 clothPoint=jacketPos;
   float width=abs(clothPoint.x);
   float yoke=clothPoint.y-.452+width*.21;
   float seam=1.-smoothstep(.001,.0035,abs(yoke));
   float piping=1.-smoothstep(.001,.003,abs(yoke-.005));
   diffuseColor.rgb*=1.-.57*seam+.31*piping;
   if(clothPoint.y<.002){
    diffuseColor.rgb*=.72+.1*cos(800.*clothPoint.x);
   }
   if(clothPoint.z>.035){
    float placket=abs(width-.009);
    diffuseColor.rgb*=.54+.46*smoothstep(.001,.004,placket);
    float slit=width-.144+.366*(clothPoint.y-.124);
    float pocket=smoothstep(.032,.045,clothPoint.y)*(1.-smoothstep(.196,.208,clothPoint.y));
    diffuseColor.rgb*=1.+pocket*(.43*exp(-abs(slit+.008)*210.)-.79*exp(-abs(slit)*230.));
   }
   ${alt?altTopShader:''}
   if(coverage>0. && jacketPos.z>0.){
    vec2 d=jacketPos.xy-splashUV;
    float a=atan(d.y,d.x);
    float r=length(d);
    float warp=a+.12*sin(5.*a)+.052*cos(11.*a);
    float rim=.081+.022*sin(3.*warp)+.013*sin(9.*warp)+.012*sin(31.*warp)+.008*cos(67.*warp);
    rim+=.052*pow(max(0.,cos(13.*warp)),12.)+.006*sin(98.*a+57.*r);
    float wet=1.-smoothstep(rim-.006,rim+.006,r);
    vec2 grid=d*36.;
    vec2 noise=fract(sin(mat2(21.3,67.1,59.1,18.3)*floor(grid))*1279.1);
    float fleck=length(fract(grid)-.2-.6*noise);
    wet=max(wet,(1.-smoothstep(.06,.14,fleck))*step(.42,noise.y)*(1.-smoothstep(.12,.27,r)));
    float streak=min(abs(d.x+.038+.002*sin(d.y*71.)),abs(d.x-.047+.003*cos(d.y*47.))+.003);
    wet=max(wet,(1.-smoothstep(.003,.007,streak))*smoothstep(-.19,-.17,d.y)*step(d.y,0.));
    diffuseColor.rgb=mix(diffuseColor.rgb,pigment*(.76+.18*wet),wet*coverage);
   }`)
 }
 function stain(color){
  pigment.value.copy(color)
  coverage.value=.96
  splashUV.value.set(.13*(Math.random()-.5),.09+.13*Math.random())
 }
 lightActor(body)
 const phase=i*1.25
 const stance=boss?-.17:[.08,-.13,.14,-.07,.03][i]
 let clock=phase,run=0
 // Visual anticipation uses time to contact. Damage is still decided by battle.contact.
 let striking=i%2,recovery=0,windup=0,reach=0
 // Keep the defeated rig in the scene independently of its combat target.
 let fallen=null
 function guard(){
  coverage.value=0
  run=0
  recovery=windup=reach=0;striking=i%2
  if(!fallen)return
  if(fallen.shade){
   fallen.shade.position.y=-.877
   fallen.shade.scale.setScalar(1)
   fallen.shade.material.opacity=.24
  }
  body.add(...fallen.root.children)
  fallen.root.removeFromParent()
  waist.rotation.x=0
  fallen=null
 }
 function collapse(){
  if(fallen)return
  const root=group(world,0,0,0)
  const scale=body.scale.y
  root.scale.copy(body.scale)
  root.add(...body.children)
  const p=body.position.clone(),yaw=body.rotation.y
  root.position.copy(p);root.rotation.y=yaw
  const joints=[waist,chest,head,...arms,...elbows,...feet.flatMap(f=>[f.hip,f.knee,f.ankle])]
  const start=joints.map(j=>j.rotation.clone())
  // Choose a clear landing strip behind the pelvis, turning sideways near walls.
  let turn=0
  for(const a of [0,.68,-.68,1.35,-1.35,2.1,-2.1,Math.PI]){
   if([.35,.8,1.23,1.56].every(d=>!insideWall(p.x-d*scale*Math.sin(yaw+a),p.z-d*scale*Math.cos(yaw+a)))){
    turn=a;break
   }
  }
  const ground=d=>footHeight(p.x-d*scale*Math.sin(yaw+turn),p.z-d*scale*Math.cos(yaw+turn))
  const floor=ground(.58),slope=Math.atan2(ground(1.37)-floor,.79*scale)
  fallen={shade:root.children.find(o=>o.isMesh),root,scale,p,yaw,turn,floor,slope,start,t:0,offset:waist.position.clone(),tint:skin.material.color.clone()}
  body.visible=false
 }
 function settle(dt){
  if(!fallen)return
  const f=fallen,t=f.t+=dt
  if(t>2.95){guard();return}
  if(t-dt>.95)return
  const ease=(a,b)=>T.MathUtils.smoothstep(t,a,b)
  const sink=ease(.03,.51),roll=ease(.07,.65),rest=ease(.42,.88)
  const bounce=Math.sin(Math.PI*ease(.51,.68))
  const {root,scale,p,yaw,turn,start}=f
  const angle=yaw+turn*ease(0,.45),d=.58*scale*ease(0,.57)
  root.rotation.y=angle
  root.position.set(p.x-d*Math.sin(angle),T.MathUtils.lerp(p.y,f.floor+.183*scale,sink)+.037*scale*bounce,p.z-d*Math.cos(angle))
  if(f.shade){
   f.shade.position.y=(f.floor+.023-root.position.y)/scale
   f.shade.scale.y=1+2*roll
   f.shade.material.opacity=.24+.76*roll
  }
  skin.material.color.copy(f.tint).lerp(new T.Color(base),ease(.05,.4))
  waist.position.copy(f.offset).lerp(new V(0,-.025,0),ease(0,.24))
  waist.rotation.x=(-1.57+f.slope)*roll
  const blend=ease(0,.21)
  function pose(node,index,x,y,z){
   const r=start[index],mix=(a,b)=>T.MathUtils.lerp(a,b,blend)
   node.rotation.set(mix(r.x,x),mix(r.y,y),mix(r.z,z))
  }
  pose(chest,1,-.23*(1-rest)+.14*bounce,.09*(1-rest),.08*roll)
  pose(head,2,.26*roll-.32*(1-rest)-.21*ease(.66,.83),.54*rest,0)
  feet.forEach(({hip,knee,ankle},j)=>{
   const s=j?1:-1
   pose(arms[j],3+j,-.45*(1-rest)-.08,s*.13,s*(.42+.59*(1-rest)+s*.17))
   pose(elbows[j],5+j,-.27-.88*(1-rest)-.14*s,0,-s*.29)
   const height=(root.position.y-f.floor)/scale-.112
   const spread=ease(.32,.84)
   const planted=2*Math.acos(T.MathUtils.clamp(Math.hypot(height,d+.025*s)/.812,0,1))
   const bend=T.MathUtils.lerp(planted,.36+.22*s,spread)
   const tilt=Math.acos(T.MathUtils.clamp(height/(.812*Math.cos(bend*.5)),0,1))
   hip.position.y=-.026
   pose(hip,7+j*3,-tilt-bend*.5,0,s*.17)
   pose(knee,8+j*3,bend,0,0)
   pose(ankle,9+j*3,.29*roll,s*.34*rest,0)
  })
 }
 function strike(dist){
  striking=1-striking
  recovery=.36
  reach=T.MathUtils.clamp((dist-.59)/.51,0,1)
  windup=0
 }
 return {body,head,jacket,arms,elbows,hands,waist,chest,feet,kind,soles:feet.map(f=>f.ankle),skin,i,base,guard,collapse,settle,stain,strike,walk(dt,moving,untilContact=Infinity,distance=1.12,speed=1.35){
  coverage.value=Math.max(0,coverage.value-dt*.24)
  // Advance by distance, in unscaled skeleton metres. Keep breathing on
  // a separate clock so waiting for an opening never advances a planted foot.
  const velocity=moving?speed/body.scale.y:0
  if(moving)run=T.MathUtils.smoothstep(velocity,1.08,3.54)
  clock+=dt*(2.5+.34*Math.sin(phase))
  const breath=Math.sin(clock)
  const cycles=velocity*strideSupport(run)/(2*strideReach(run))
  this.time=(this.time??phase)+dt*cycles*Math.PI*2
  this.motion=(this.motion??0)+(Number(!!moving)-(this.motion??0))*(1-Math.exp(-dt*17))
  const stride=this.motion,wave=Math.cos(this.time)*stride
  const chase=stride*T.MathUtils.smoothstep(distance,1.6,4.2)
  const sway=(1-stride)*(.021*Math.sin(clock*.73)+stance*.064)
  const drop=-.011-stride*(.026+.045*run+(.013+.02*run)*Math.cos(2*this.time-3.52+1.7*run))
  let lowerBy=0
  feet.forEach(({hip,knee,ankle},j)=>{
   hip.position.y=-.018+drop
   hip.rotation.z=(j?1:-1)*(.107-.08*stride)
   lowerBy=Math.max(lowerBy,stridePose(hip,knee,ankle,(this.time/(2*Math.PI)+j*.5)%1,stride,run,-1,drop,(j?1:-1)*(.106+stance*.19)))
  })
  for(const {ankle} of feet)plantFoot(ankle,lowerBy)
  const arm=recovery>0?striking:1-striking
  if(!recovery)reach=T.MathUtils.clamp((distance-.59)/.51,0,1)
  const impact=recovery>0?T.MathUtils.smoothstep(recovery,.035,.337):
   1-T.MathUtils.smoothstep(untilContact,0,.135)
  const ready=untilContact<.32&&untilContact>.115&&recovery<=0?1:0
  windup+=(ready-windup)*(1-Math.exp(-dt*23))
  const leading=arm?1:-1
  const flinch=T.MathUtils.smoothstep(this.flash||0,0,.25)
  const lunge=impact*(.32+.68*reach)
  chest.rotation.set(.115+.098*run*chase+.013*breath+.285*lunge-.075*windup-.29*flinch,
   wave*(.095-.267*chase)+(stance+.043*breath)*(1-impact)-leading*(.49*lunge+.24*windup)+.16*flinch,
   -.082*leading*lunge+sway+.042*wave,'YXZ')
  waist.position.x=sway+.013*wave
  waist.position.y=-.03+drop-lowerBy+.004*breath-.037*lunge-.016*windup
  waist.position.z=(boss?.012:.063)*lunge
  for(let j=0;j<2;j++){
   const side=j?1:-1,extend=j===arm?impact:0
   const pull=j===arm?windup:0
   const high=side*stance+.047*Math.sin(clock+side)
   const guardX=-.65-side*(.07+wave*.15)-high
   const swing=-side*Math.cos(this.time+.28)*(.44+.21*run)
   const shoulder=T.MathUtils.lerp(guardX,.08+.31*run+swing,chase)
   arms[j].rotation.set(T.MathUtils.lerp(shoulder+.29*pull,-1.42-.41*reach,extend),
    side*(-.09+.39*extend),side*(.16+.15*pull-.19*extend),'YXZ')
   elbows[j].rotation.y=0
   elbows[j].rotation.x=T.MathUtils.lerp(T.MathUtils.lerp(-2.03-.13*pull+high*.5,-.69-.61*run+.19*swing,chase),-1.51+1.27*reach,extend)
   elbows[j].rotation.z=-side*(.32-.22*extend-.2*chase)
  }
  if(kind==='grandma'||kind==='addict')chest.rotation.x+=.23
  if(kind&&kind!=='alt'&&kind!=='rocker'&&kind!=='addict'){
   const lift=kind==='vape'?.5+.5*Math.sin(clock*1.6):0
   if(arm!==1||impact<.1){
    arms[1].rotation.x=-.64-.16*lift
    elbows[1].rotation.x=-1.94-.48*lift
    elbows[1].rotation.z=-.42
   }
  }
  head.rotation.x=-chest.rotation.x*.77-.09*flinch
  head.rotation.y=-chest.rotation.y*.87
  head.rotation.z=-chest.rotation.z*.76+.015*breath
  recovery=Math.max(0,recovery-dt)

 }}
}
