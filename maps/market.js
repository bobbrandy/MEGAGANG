// A separate scene borrows the selected character and the game's WebGL renderer.
const market=(()=>{
 const open=document.querySelector('#marketOpen')
 const panel=document.createElement('section')
 panel.id='market';panel.hidden=true
 panel.innerHTML=`
  <div class="marketTitle">МЕГА<span>МАРКЕТ</span><output></output></div>
  <button id="leaveMarket">← До меню</button>
  <div id="offer" aria-live="polite"><strong></strong><div></div><button></button></div>
  <div id="walkHint"></div><i hidden></i>`
 document.body.append(panel)
 const balance=panel.querySelector('output'),leave=panel.querySelector('#leaveMarket')
 const offer=panel.querySelector('#offer'),buy=offer.querySelector('button')
 const hint=panel.querySelector('#walkHint'),stick=panel.querySelector('i')
 hint.textContent=touchMode?'Веди пальцем, щоб підійти до зброї':'WASD або стрілки  ·  Підійди до зброї'
 const hall=new T.Scene(),eye=new T.PerspectiveCamera(54,1,.1,65)
 const stands=[],home=new V(),stickMove=new T.Vector2()
 let near=null,pointer=null,ox,oy,shadow
 function sign(parent,text,x,y,z,w,h,bg,ink){
  const map=instrumentMap(512,96,g=>{
   g.fillStyle=bg;g.fillRect(0,0,512,96)
   g.fillStyle=ink;g.font='900 62px Arial';g.fillText(text,256,51,476)
  })
  return make(parent,new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({map}),x,y,z)
 }
 function build(){
  hall.background=new T.Color(0x263344)
  hall.fog=new T.Fog(0x577486,11,32)
  hall.add(new T.HemisphereLight(0xfffcf4,0xb7cfea,1.65))
  const sun=new T.DirectionalLight(0xfff1d8,1.8)
  sun.position.set(-4,8,4);hall.add(sun)
  // Batch the stocked shelves, price strips and tile floor in one draw.
  const blocks=[],cube=new T.BoxGeometry()
  function box(x,y,z,w,h,d,color){
   blocks.push([new T.Matrix4().makeScale(w,h,d).setPosition(x,y,z),new T.Color(color)])
  }
  for(let x=-8;x<8;x++)for(let z=-23;z<12;z++)
   box(x+.5,-.06,z+.5,.992,.12,.992,(x+z)%2?0xa2b9ba:0xc2d1ce)
  const packs=[0xe95139,0xffcb38,0x098575,0x2975b6,0xe9a64a,0x9b3b66]
  for(const side of [-1,1]){
   box(side*7.45,3,-6,.2,6,34,0x295666)
   for(let j=0;j<10;j++){
    const z=8-j*3
    box(side*6.92,2.95,z,1,.38,2.95,j%2?0x008983:0x15445c)
    box(side*6.39,2.78,z,.06,.055,2.85,0xfffacf)
    for(let k=0;k<5;k++){
     const y=.2+k*.51
     box(side*6.94,y,z,1,.09,2.99,0x344256)
     for(let i=0;i<10;i++){
      const c=packs[(j+k*2+Math.floor(i/4))%6],p=z+i*.29-1.3
      box(side*6.78,y+.22,p,.48,.35,.266,c)
      box(side*6.53,y+.22,p,.016,.105,.19,0xffebbd)
      if(i%3===0)box(side*6.43,y,p,.03,.075,.19,0xffc526)
     }
    }
   }
  }
  box(0,3,-22,15,7,.25,0x163545)
  sign(hall,'МЕГА  /  МАРКЕТ',0,3.8,-21.8,9,1.6,'#d2ff2a','#111529')
  for(let i=-3;i<=3;i++){
   box(i*2,1.38,-21.4,1.94,2.76,.7,0x217187)
   for(let k=0;k<4;k++){
    box(i*2,.32+k*.57,-21,1.88,.05,.22,0x92e4fa)
    for(let j=-3;j<=3;j++)box(i*2+j*.25,.55+k*.57,-21,.19,.38,.2,packs[(k+i+6)%6])
   }
  }
  for(const x of [-2,2]){
   for(let z=4;z>=-16;z-=4.6){
    sign(hall,'▲    ▲    ▲',x,.012,z,1.05,.34,'#223745','#d2ff2a').rotation.x=-Math.PI/2
   }
  }
  const fixtures=new T.InstancedMesh(cube,new T.MeshStandardMaterial(),blocks.length)
  blocks.forEach(([matrix,color],i)=>{fixtures.setMatrixAt(i,matrix);fixtures.setColorAt(i,color)})
  hall.add(fixtures)
  const shade=instrumentMap(128,128,g=>{
   const fade=g.createRadialGradient(64,64,0,64,64,64)
   fade.addColorStop(0,'#101427bd');fade.addColorStop(1,'#10142700')
   g.fillStyle=fade;g.fillRect(0,0,128,128)
  })
  function footprint(parent,w,d){
   const plane=make(parent,new T.PlaneGeometry(w,d),new T.MeshBasicMaterial({map:shade,transparent:true,depthWrite:false}),0,.01,0)
   plane.rotation.x=-Math.PI/2
   return plane
  }
  shadow=footprint(hall,1.65,1.2)
  const layout=['camera','voice','paint','beer','phone','mud','shawarma','revo','coffee','jug','cheburek','iqos','spit','crypto']
  const lit=new T.MeshBasicMaterial({color:0xd2ff2a}),unlit=new T.MeshBasicMaterial({color:0x52667b})
  layout.forEach((id,i)=>{
   const x=(i%3-1)*4,z=-Math.floor(i/3)*4.6
   const base=group(hall,x,0,z),[name,,,,,accent]=arsenal.weapons[id]
   footprint(base,3.95,2.65)
   const trim=new T.MeshBasicMaterial({color:accent})
   function counter(y,w,h,d,material){
    make(base,cube,material,0,y,0).scale.set(w,h,d)
   }
   const dark=new T.MeshStandardMaterial({color:0x202c40})
   counter(.39,1.95,.78,1.18,dark)
   counter(.16,1.97,.055,1.2,trim)
   counter(.79,2.13,.09,1.36,trim)
   counter(.85,2.08,.04,1.32,dark)
   sign(base,name,0,.54,.603,1.93,.38,'#141623','#fff9df').rotation.x=-.26
   const display=group(base,0,1.48,0)
   const levels=career.prices.map((_,j)=>{
    const pip=make(base,cube,unlit,(j-2)*.34,.88,.53)
    pip.scale.set(.29,.012,.09)
    return pip
   })
   const item=new T.Group()
   // Keep the lens and printed can, leaving their hand rigs on the character.
   const source={camera:handCamera,revo:revo.can,crypto:trading.tablet}[id]
   if(source){
    for(const child of source.children){
     if(!child.children.some(part=>part.material===flesh))item.add(child.clone())
    }
   }else mountWeapon(item,id)
   if(id==='voice')sign(display,'ААА!',0,0,0,.49,.28,'#171423','#ffd155')
   if(id==='camera')item.rotation.y=Math.PI
   const bounds=new T.Box3().setFromObject(item),size=bounds.getSize(new V())
   item.position.copy(bounds.getCenter(new V())).negate()
   display.scale.setScalar(.96/Math.max(size.x,size.y,size.z))
   display.add(item)
   function refreshLevel(){
    levels.forEach((pip,j)=>pip.material=j<career.data.upgrades[id]?lit:unlit)
   }
   stands.push({id,x,z,base,display,trim,accent,refreshLevel})
  })
 }
 function show(){
  for(const s of stands)s.refreshLevel()
  balance.textContent='Сміття  '+career.data.silver
  hint.hidden=!!near;offer.hidden=!near
  if(!near)return
  const {id}=near,n=career.data.upgrades[id],price=career.prices[n]
  offer.querySelector('strong').textContent=arsenal.weapons[id][0]+'  ·  Рівень '+n+'/'+career.prices.length
  offer.querySelector('div').textContent='Перезаряджання  '+(n?'−':'')+career.discount(n)+'%'+
   (price?' → −'+career.discount(n+1)+'%':'')+(!career.saved?' · Збереження недоступне':'')
  buy.disabled=!price||career.data.silver<price
  buy.textContent=!price?'Максимальний рівень':buy.disabled?'Бракує '+(price-career.data.silver)+' од. сміття':
   (touchMode?'':'[E]  ')+'Покращити за '+price+' од. сміття'
 }
 buy.onclick=()=>{
  if(near&&!buy.disabled){career.upgrade(near.id);show()}
 }
 open.onclick=()=>{
  if(!stands.length)build()
  for(const s of stands)s.base.visible=s.id!=='crypto'||startingWeapons()===arsenal.yoda
  trading.preview()
  home.copy(hero.position);hall.add(hero)
  hero.visible=true;hero.position.set(0,0,3.65);hero.rotation.set(0,0,0)
  resetFacing();keys={};near=null
  lobby.hidden=true;panel.hidden=false;show();open.blur()
 }
 leave.onclick=()=>{
  if(near)near.trim.color.set(near.accent)
  panel.hidden=true;lobby.hidden=false
  world.add(hero);hero.position.copy(home);resetFacing()
  keys={};release();open.focus()
 }
 window.addEventListener('keydown',e=>{
  if(panel.hidden||e.ctrlKey||e.altKey||e.metaKey)return
  if(e.code==='Escape')leave.click()
  else if(e.code==='KeyE'){if(!e.repeat)buy.click()}
  else if(['KeyW','KeyS','KeyA','KeyD','ArrowLeft','ArrowRight','ArrowUp','ArrowDown'].includes(e.code))keys[e.code]=1
  else return
  e.preventDefault()
 })
 panel.onpointerdown=e=>{
  if(pointer!==null||e.target.closest('button'))return
  panel.setPointerCapture(pointer=e.pointerId)
  ox=e.clientX;oy=e.clientY
  stick.hidden=false;stick.style.left=ox+'px';stick.style.top=oy+'px'
 }
 panel.onpointermove=e=>{
  if(e.pointerId===pointer)stickMove.set(e.clientX-ox,e.clientY-oy).multiplyScalar(1/42).clampLength(0,1)
 }
 function release(){pointer=null;stickMove.set(0,0);stick.hidden=true}
 panel.onlostpointercapture=e=>{if(e.pointerId===pointer)release()}
 window.addEventListener('blur',release)
 function step(t,dt){
  const p=hero.position
  const input=(key,arrow)=>Number(!!(keys[key]||keys[arrow]))
  const dx=input('KeyD','ArrowRight')-input('KeyA','ArrowLeft')+stickMove.x
  const dz=input('KeyS','ArrowDown')-input('KeyW','ArrowUp')+stickMove.y
  const distance=Math.hypot(dx,dz),v=4*dt/Math.max(distance,1)
  const blocked=(x,z)=>stands.some(s=>s.base.visible&&Math.abs(x-s.x)<1.36&&Math.abs(z-s.z)<1)
  const x=T.MathUtils.clamp(p.x+dx*v,-6,6),z=T.MathUtils.clamp(p.z+dz*v,-20.4,5)
  const before=p.clone()
  if(!blocked(x,p.z))p.x=x
  if(!blocked(p.x,z))p.z=z
  const speed=p.distanceTo(before)/(dt||1)
  if(distance>.05)hero.rotation.y=Math.atan2(-dx,-dz)
  animateStyle(t,speed>.05,dt,speed,true)
  shadow.position.set(p.x,.01,p.z)
  let closest=null,min=1.98
  for(const s of stands){
   if(!s.base.visible)continue
   const d=Math.hypot(p.x-s.x,p.z-s.z)
   if(d<min){closest=s;min=d}
   s.display.rotation.y=.32*Math.sin(t*.001+s.x)+(s.id==='phone'?1.5:0)
   s.display.position.y=1.48+.055*Math.sin(t*.002+s.z)
   s.display.visible=s.z-p.z<.9||Math.abs(s.x-p.x)>1
  }
  if(near!==closest){
   if(near)near.trim.color.set(near.accent)
   near=closest
   if(near)near.trim.color.set(0xd2ff2a)
   show()
  }
  eye.aspect=innerWidth/innerHeight
  eye.fov=eye.aspect<1?68:54;eye.updateProjectionMatrix()
  const cx=p.x*Math.max(.35,1-eye.aspect*.33)
  eye.position.set(cx,5.6,p.z+4.8)
  eye.lookAt(cx,.65,p.z-1.55)
  renderer.render(hall,eye)
 }
 return {get active(){return !panel.hidden},step}
})()
