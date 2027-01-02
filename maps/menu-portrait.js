// One city exposure per layout. Only the actor and a full-screen print pass move.
const menuPortrait=(()=>{
 const stage=new T.Scene(),eye=new T.PerspectiveCamera(15,1,.05,12)
 const key=new T.DirectionalLight(0xffead2,3.8)
 key.position.set(-4,5,4)
 stage.add(key,new T.HemisphereLight(0xfffaff,0xe3bcb0,1.58))
 const city=new T.WebGLRenderTarget(1,1),actor=new T.WebGLRenderTarget(1,1)
 const screen=new T.Scene(),lens=new T.OrthographicCamera(-1,1,1,-1,0,2)
 const uniforms={
  keepGold:{value:false},town:{value:city.texture},model:{value:actor.texture},tone:{value:new T.Vector3()},
  shape:{value:new T.Vector2()},pointer:{value:new T.Vector2()},slide:{value:0}
 }
 screen.add(new T.Mesh(new T.PlaneGeometry(2,2),new T.ShaderMaterial({
  uniforms,
  vertexShader:`varying vec2 v;
   void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}`,
  fragmentShader:`varying vec2 v;
   uniform sampler2D town,model;
   uniform vec3 tone;
   uniform vec2 shape,pointer;
   uniform float slide;
   uniform bool keepGold;
   void main(){
    vec2 p=(v-vec2(shape.x*.5,0.5))*vec2(shape.y,1.);
    vec2 uv=p/vec2(1.34,1.)+.5;
    uv.x-=slide;
    vec2 cityUV=(v-.5)*.965+.5+pointer*.009;
    vec3 street=pow(texture2D(town,cityUV).rgb,vec3(.4545));
    float value=dot(street,vec3(.28,.58,.14));
    float glow=1.-smoothstep(.06,.68,length(p-vec2(.0,.24)));
    vec3 ink=vec3(.047,.04,.083);
    vec3 bg=mix(ink,tone,clamp(.06+value*.78+glow*.32,0.,1.));
    bg+=street*.16+glow*glow*.21;
    bg=mix(vec3(.32,.08,.56)*(.35+value),bg,smoothstep(.05,.95,v.y));
    vec2 paper=p*175.;
    float dotSize=length(fract(mat2(.8,.6,-.6,.8)*paper)-.5);
    float dots=1.-smoothstep(.19,.28,dotSize);
    bg*=1.-dots*.21;
    vec3 color=bg;
    if(abs(uv.x-.5)<.497){
     vec4 face=texture2D(model,uv);
     float hi=0.,lo=1.;
     for(int i=0;i<8;i++){
      float a=float(i)*.785398;
      vec2 d=vec2(cos(a),sin(a));
      hi=max(hi,texture2D(model,uv+.006*d).a);
      lo=min(lo,texture2D(model,uv+.008*d).a);
     }
     vec3 skin=pow(face.rgb,vec3(.4545));
     float l=dot(skin,vec3(.28,.58,.14));
     float shade=floor(l*6.+.5)/6.;
     skin=clamp((skin-.46)*1.23+.43+(shade-l)*.52,.0,1.);
     skin*=1.-dots*(1.-smoothstep(.18,.68,l))*.32;
     // Keep the golden strands and raincoat out of the purple duotone.
     float gold=keepGold?smoothstep(.14,.30,skin.g-skin.b)*smoothstep(.48,.68,skin.g):0.;
     skin=mix(skin,mix(vec3(.018,.006,.09),vec3(1.,.77,1.),dot(skin,vec3(.3,.55,.15))),.82*(1.-.91*gold));
     skin+=tone*(1.-lo)*(.18+.21*v.y);
     color=mix(mix(bg,vec3(1.),hi),skin,face.a);
    }
    float grain=fract(52.982*fract(dot(gl_FragCoord.xy,vec2(.06711,.00584))));
    gl_FragColor=vec4(color+(grain-.5)*.052,1.);
   }`
 })))
 const target=new T.Vector2(),size=new T.Vector2()
 let dirty=true,entered=0,from=new T.Vector3(),to=new T.Vector3(),changed=0
 const ease=x=>1-Math.pow(1-T.MathUtils.clamp(x,0,1),3)
 function tint(hex){
  from.copy(uniforms.tone.value)
  to.set(...hex.slice(1).match(/../g).map(s=>parseInt(s,16)/255))
  if(!changed)from.copy(to)
  changed=performance.now()
 }
 function enter(){entered=0}
 function release(){
  if(!dirty){actor.dispose();city.dispose();dirty=true}
 }
 function draw(t){
  const u=uniforms,p=hero.position
  renderer.getDrawingBufferSize(size)
  const h=Math.min(size.y,1440),w=Math.round(h*1.34)
  const aspect=innerWidth/innerHeight,narrow=innerWidth<=740
  if(dirty||city.width!==Math.round(h*aspect)||city.height!==h){
   actor.setSize(w,h);city.setSize(Math.round(h*aspect),h)
   camera.position.set(p.x,p.y+1.55,p.z+2)
   camera.lookAt(p.x,p.y+2.25,p.z-8)
   sky.position.copy(camera.position)
   hero.visible=false
   renderer.setRenderTarget(city);renderer.render(world,camera)
   hero.visible=true;dirty=false
  }
  const id=heroIds[picker.selectedIndex]
  u.keepGold.value=id==='bogdanchik'||id==='yarik'
  u.pointer.value.lerp(target,.09)
  const {x,y}=u.pointer.value
  u.shape.value.set(narrow?1:1.44,aspect)
  const now=performance.now()
  if(!entered)entered=now
  u.slide.value=.42*(1-ease((now-entered)/400))
  u.tone.value.lerpVectors(from,to,ease((now-changed)/340))
  hero.rotation.y=2.76+.022*Math.sin(t*.001)
  legs.forEach(l=>l.rotation.x=0)
  arm.rotation.x=.12;brush.rotation.set(-2.26,0,-.2)
  animateStyle(t,false)
  head.rotation.y+=(id==='nikita'?-.29:id==='bogdan'?-.05:.23)-.103*x+.026*Math.sin(t*.0015)
  head.rotation.x+=.053*y+.02*Math.sin(t*.002)
  if(equipmentRoom.open){equipmentRoom.draw(stage,eye,p);return}
  const hat=career.data.heroes[id].worn[0]
  eye.aspect=w/h;eye.updateProjectionMatrix()
  eye.position.set(p.x,p.y+1.625,p.z+(narrow?3.7:(id==='maksim'||id==='guitarist')?3.81:hat?2.45:id==='nikita'?1.46:id==='yarik'?2.17:1.64))
  eye.lookAt(p.x,p.y+(narrow?1.407:(id==='maksim'||id==='guitarist')?(hat?1.41:1.35):hat?1.59:id==='bogdan'?1.637:id==='yarik'?1.56:1.632),p.z)
  eye.position.y+=1.62*(hero.scale.y-1)
  if(narrow)eye.setViewOffset(w,h,0,h*.217,w,h)
  else eye.clearViewOffset()
  stage.add(hero)
  const alpha=renderer.getClearAlpha()
  renderer.setClearAlpha(0)
  try{
   renderer.setRenderTarget(actor);renderer.render(stage,eye)
  }finally{
   renderer.setClearAlpha(alpha)
   world.add(hero);renderer.setRenderTarget(null)
  }
  renderer.render(screen,lens)
 }
 return {draw,enter,tint,target,release}
})()
