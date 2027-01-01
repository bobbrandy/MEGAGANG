// The workstation stays in the world so the monitor and phone also appear in first person.
const deskMode=(()=>{
 const root=group(world,0,0,0),furniture=group(root,0,0,0),aura=group(root,0,.055,0)
 const graphite=cloth(0x1b2532),steel=cloth(0x526475),oak=cloth(0xc18953),pad=fabric(0x193348)
 const glow=color=>new T.MeshBasicMaterial({color})
 const mint=glow(0x51ffd0),violet=glow(0xa388ff),screen=glow(0x081b2d)
 function block(parent,mat,x,y,z,w,h,d){
  return make(parent,new T.BoxGeometry(w,h,d),mat,x,y,z)
 }
 // Desk, tower, monitor and peripherals.
 block(furniture,oak,0,.755,-.835,1.56,.065,.75)
 for(const x of [-.69,.69]){
  block(furniture,steel,x,.38,-.84,.06,.75,.11)
  block(furniture,graphite,x,.035,-.84,.12,.07,.69)
 }
 block(furniture,graphite,.55,1.01,-.96,.21,.45,.37)
 for(const y of [.94,1.11])make(furniture,new T.TorusGeometry(.065,.007,6,24),violet,.55,y,-.77)
 block(furniture,steel,0,.806,-1,.34,.036,.19)
 block(furniture,graphite,0,.94,-1,.056,.25,.04)
 block(furniture,graphite,0,1.2,-1,.805,.47,.047)
 block(furniture,screen,0,1.2,-.974,.765,.426,.006)
 for(let j=0;j<10;j++){
  const w=.12+.03*(j*7%12)
  block(furniture,j%3?mint:violet,-.33+w/2+.033*(j%3),1.37-j*.037,-.969,w,.012,.003)
 }
 block(furniture,pad,0,.795,-.645,.91,.012,.31)
 block(furniture,graphite,-.05,.816,-.65,.53,.031,.18)
 for(let j=0;j<4;j++)block(furniture,j===3?mint:steel,-.05,.834,-.71+.04*j,.48,.006,.02)
 oval(furniture,steel,.31,.824,-.65,.041,.026,.067)
 // Chair back, cushion and five spokes.
 block(furniture,pad,0,.43,.015,.48,.09,.455)
 block(furniture,graphite,0,.24,.015,.081,.38,.081)
 block(furniture,pad,0,.72,.224,.443,.59,.085).rotation.x=.1
 block(furniture,mint,0,.94,.293,.34,.017,.007)
 for(let i=0;i<5;i++){
  const spoke=group(furniture,0,0,0)
  spoke.rotation.y=i*2*Math.PI/5
  block(spoke,steel,0,.082,.135,.043,.04,.27)
  oval(spoke,graphite,0,.046,.265,.036,.045,.045)
 }
 const mobile=group(root,.055,1.025,-.394)
 mobile.rotation.x=-.56
 block(mobile,graphite,0,0,0,.086,.165,.014)
 block(mobile,screen,0,0,.008,.076,.148,.003)
 for(let i=0;i<5;i++)block(mobile,i%2?mint:violet,(i%2?1:-1)*.01,.05-i*.024,.011,.043,.012,.002)
 const [,,base,,radius]=arsenal.weapons.desk
 const color=new T.Color(0x55ffd1)
 // Geometry and damage share a 35% sector centred on local -Z.
 const arc=2*Math.PI*.35,start=(Math.PI-arc)/2,threshold=Math.cos(arc/2)
 const field=make(aura,new T.RingGeometry(0,radius,56,8,start,arc),new T.ShaderMaterial({
  transparent:true,depthWrite:false,side:T.DoubleSide,
  uniforms:{boundary:{value:new T.Vector2(-threshold,Math.sin(arc/2))},tint:{value:color},pulse:{value:0}},
  vertexShader:`varying vec2 point;
   void main(){
    point=uv*2.-1.;
    gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);
   }`,
  fragmentShader:`uniform vec2 boundary;varying vec2 point;uniform vec3 tint;uniform float pulse;
   void main(){
    float r=length(point);
    float edge=max(smoothstep(.979,.99,r),1.-smoothstep(.004,.012,dot(abs(point),boundary)));
    float wave=1.-smoothstep(.01,.06,abs(pulse-r));
    gl_FragColor=vec4(tint,.13+.62*edge+.36*wave);
    #include <colorspace_fragment>
   }`
 }))
 field.rotation.x=-Math.PI/2;field.castShadow=field.receiveShadow=false
 let terrainAngle=null
 function fitGround(){
  const angle=root.rotation.y
  if(terrainAngle!==null&&Math.abs(angle-terrainAngle)<.015)return
  terrainAngle=angle
  const p=root.position,c=Math.cos(angle),s=Math.sin(angle)
  const pos=field.geometry.attributes.position
  for(let i=0;i<pos.count;i++){
   const x=pos.getX(i),z=-pos.getY(i)
   pos.setZ(i,footHeight(p.x+c*x+s*z,p.z-s*x+c*z)-p.y)
  }
  pos.needsUpdate=true
 }
 const crosses=[]
 for(let i=0;i<9;i++){
  const a=start+(i+.5)*arc/9,r=i%2?2.12:radius-.24
  const cross=group(aura,r*Math.cos(a),0,-r*Math.sin(a))
  block(cross,mint,0,0,0,.14,.04,.04)
  block(cross,mint,0,0,0,.04,.14,.04)
  crosses.push(cross)
 }
 let idle=0,sit=0,phase=0
 function reset(){
  terrainAngle=null
  idle=sit=phase=0
  root.visible=aura.visible=mobile.visible=false
 }
 reset()
 function step(dt,targets,hit){
  const item=battle.items.find(w=>w.id==='desk')
  const action=casting.current
  if(!item||battle.hp<=0||battle.running||battle.air>0||battle.dash||transport.locked||action&&action.time<action.duration){
   if(item)item.time=0
   reset()
   return
  }
  idle+=dt
  if(idle<.18)return
  root.visible=true
  root.position.copy(hero.position)
  root.rotation.y=hero.rotation.y+turnRoot.rotation.y
  sit=T.MathUtils.smoothstep(idle,.18,.62)
  furniture.scale.y=Math.max(.001,T.MathUtils.smoothstep(idle,.18,.46))
  mobile.visible=sit>.88
  aura.visible=sit===1
  if(!aura.visible)return
  fitGround()
  const interval=battle.cooldown('desk')
  phase+=dt*(1+.09*districtRun.stat('tempo'))/interval
  if(phase>=1){
   phase-=1
   battle.hp=Math.min(battle.maxHp,battle.hp+3)
   const damage=battle.power(base,item.rank)
   const fx=-Math.sin(root.rotation.y),fz=-Math.cos(root.rotation.y)
   for(const {m} of targets){
    const dx=m.body.position.x-root.position.x,dz=m.body.position.z-root.position.z
    const distance=Math.hypot(dx,dz)
    if(distance<=radius&&dx*fx+dz*fz>=distance*threshold-1e-8)hit(m,damage,color,'desk')
   }
  }
  item.time=interval*(1-phase)
  field.material.uniforms.pulse.value=phase
  crosses.forEach((cross,i)=>{
   const f=(phase+i*.39)%1
   cross.position.y=.14+f*1.1
   cross.scale.setScalar(Math.sin(Math.PI*f))
   cross.rotation.y=-turnRoot.rotation.y
  })
 }
 function pose(){
  const mix=(a,b)=>T.MathUtils.lerp(a,b,sit)
  pelvis.position.y=mix(pelvis.position.y,.54)
  spine.rotation.y*=1-sit;head.rotation.y*=1-sit
  spine.rotation.x=mix(spine.rotation.x,-.14)
  head.rotation.x=mix(head.rotation.x,-.6)
  for(let i=0;i<2;i++){
   legs[i].position.y=pelvis.position.y
   legs[i].rotation.x=mix(legs[i].rotation.x,1.44)
   knees[i].rotation.x=mix(knees[i].rotation.x,-1.44)
   ankles[i].rotation.x=mix(ankles[i].rotation.x,0)
  }
  // Wrist targets use chest coordinates. The phone stays below the eyes.
  for(const [shoulder,limb,side] of [[arm,right,1],[idleArm,left,-1]]){
   const start=shoulder.quaternion.clone(),bend=limb.elbow.rotation.x
   reachWrist(shoulder,limb,side,new V(.055+side*.056,.525,-.316))
   shoulder.quaternion.slerp(start,1-sit)
   limb.elbow.rotation.x=mix(bend,limb.elbow.rotation.x)
  }
 }
 function remoteField(){
  const copy=field.clone()
  copy.material=field.material.clone()
  copy.geometry=new T.RingGeometry(0,radius,56,1,start,arc)
  copy.position.y=.065
  return copy
 }
 return {reset,step,pose,remoteField,furniture,get preparing(){return idle>0},get active(){return root.visible},get seated(){return aura.visible}}
})()
