// A separate scene borrows the selected character and the game's WebGL renderer.
const market=(()=>{
 const open=document.querySelector('#marketOpen')
 const panel=document.createElement('section')
 panel.id='market';panel.hidden=true
 panel.innerHTML=`
  <div class="marketTitle">МЕГА<span>МАРКЕТ</span><output></output></div>
  <button id="leaveMarket">← До меню</button>
  <button id="inspect" hidden></button>
  <div id="offer" hidden>
   <div class="dial"><div id="wheel"></div><div aria-live="polite"><strong></strong><small></small></div></div>
   <p></p><label for="upgradeLevel"></label><progress id="upgradeLevel" value="0"></progress>
   <button id="buyUpgrade"></button>
  </div>
  <div id="walkHint"></div><i hidden></i>`
 document.body.append(panel)
 const balance=panel.querySelector('output'),leave=panel.querySelector('#leaveMarket')
 const offer=panel.querySelector('#offer'),buy=offer.querySelector('#buyUpgrade')
 const inspect=panel.querySelector('#inspect'),wheel=panel.querySelector('#wheel')
 const rows=[],backs=[]
 let selected=null,options=[],lastScroll=0
 const hint=panel.querySelector('#walkHint'),stick=panel.querySelector('i')
 hint.textContent=touchMode?'Веди пальцем, щоб підійти до полиці':'WASD або стрілки  ·  Підійди до полиці'
 const hall=new T.Scene(),eye=new T.PerspectiveCamera(54,1,.1,65)
 const stands=[],home=new V(),stickMove=new T.Vector2()
 let near=null,pointer=null,ox,oy,shadow
 function sign(parent,text,x,y,z,w,h,bg,ink){
  const map=instrumentMap(512,96,g=>{
   g.fillStyle=bg;g.fillRect(0,0,512,96)
   g.fillStyle=ink;g.font='900 62px StreetOswald, Arial';g.fillText(text,256,51,476)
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
  for(const x of [-5,5]){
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
  // Each aisle has its own instanced groceries so the camera can cut away
  // a shelf between the player and the camera without hiding other rows.
  const labels=['МОЛОКО','СІК','КАВА','ПЛАСТІВЦІ','ЧАЙ','СОДА']
  const packaging=labels.map((label,j)=>{
   const map=instrumentMap(192,256,g=>{
    g.fillStyle='#'+packs[j].toString(16).padStart(6,'0')
    g.fillRect(0,0,192,256)
    g.fillStyle='#fff4cc';g.fillRect(0,12,192,6);g.fillRect(0,225,192,15)
    g.beginPath();g.arc(96,148,55,0,Math.PI*2);g.fill()
    g.fillStyle=['#a43526','#ed8014','#613529','#ce8722','#418752','#4b3577'][j]
    for(let n=0;n<3;n++){
     g.beginPath();g.ellipse(70+n*25,145+12*(n%2),14,23,.55,0,Math.PI*2);g.fill()
    }
    g.fillStyle='#17293a';g.fillRect(0,31,192,52)
    g.fillStyle='#fff';g.font='900 36px StreetOswald, Arial';g.fillText(label,96,59,176)
   })
   return new T.MeshStandardMaterial({map})
  })
  const cylinder=new T.CylinderGeometry(.5,.5,1,16)
  const lit=new T.MeshBasicMaterial({color:0xd2ff2a}),unlit=new T.MeshBasicMaterial({color:0x52667b})
  const layout=[['camera','voice','paint'],['beer','phone','mud','desk'],['shawarma','revo','coffee','jug'],
   ['cheburek','iqos','spit','crypto']]
  layout.forEach((ids,rowIndex)=>{
   const z=-rowIndex*5.7,row=group(hall,0,0,z)
   rows.push(row)
   const batches=new Map()
   function stock(x,y,z,w,h,d,color,geometry=cube){
    const material=typeof color==='number'?plain:color
    const key=geometry.id+'/'+material.id
    if(!batches.has(key))batches.set(key,{geometry,material,list:[]})
    batches.get(key).list.push([new T.Matrix4().makeScale(w,h,d).setPosition(x,y,z),
     new T.Color(material===plain?color:0xffffff)])
   }
   const plain=new T.MeshStandardMaterial()
   const width=ids.length*2.35
   footprint(row,width*1.35,2.1)
   const back=make(hall,cube,new T.MeshStandardMaterial({color:0x233d49}),0,.11,z)
   back.scale.set(width,.22,.85)
   backs.push(back)
   stock(0,1.08,-.32,width,2.16,.14,0x243546)
   stock(0,.1,0,width,.2,.9,0x182338)
   stock(0,2.23,0,width,.24,.87,0x125260)
   stock(0,2.115,.43,width,.025,.02,0xffeeaf)
   const departments=['СНІДАНКИ','НАПОЇ','ПЕРЕКУСИ','БАКАЛІЯ']
   sign(row,'0'+(rowIndex+1)+'   /   '+departments[rowIndex],0,2.23,.444,1.82,.22,'#125260','#fffbea')
   for(let j=0;j<=ids.length;j++)stock(j*2.35-width/2,1.14,.02,.046,2.06,.77,0x536273)
   const shelves=[.21,.6,.99,1.73,2.1]
   shelves.forEach((y,k)=>{
    stock(0,y,.06,width,.05,.79,0xc0cacf)
    stock(0,y,.464,width,.085,.025,0x1e3649)
    if(k===4)return
    for(let i=0;i<ids.length*12;i++){
     const x=(i+.5)*2.35/12-width/2
     const slot=i%12
     if(k===2&&slot>=3&&slot<=8)continue
     const type=(Math.floor(i/3)+rowIndex+k*2)%6
     const h=k===2?.41:.26+.026*(type%3)
     if(type===2||type===5){
      stock(x,y+h/2+.03,.29,.16,h,.16,packs[type],cylinder)
      stock(x,y+h+.031,.29,.162,.018,.162,0xe3c68b,cylinder)
      stock(x,y+h*.52,.29,.163,h*.36,.163,0xffe6be,cylinder)
      stock(x,y+h*.52,.29,.164,h*.19,.164,0x573636,cylinder)
     }else{
      stock(x,y+h/2+.03,.25,.173,h,.29,packaging[type])
      stock(x,y+h/2+.03,-.065,.173,h,.29,packaging[type])
     }
     if(i%3===1&&(k!==3||slot<3||slot>=9)){
      stock(x,y,.486,.19,.072,.012,0xffdb55)
      stock(x,y,.495,.12,.02,.01,0x342444)
     }
    }
   })
   for(const {geometry,material,list} of batches.values()){
    const mesh=new T.InstancedMesh(geometry,material,list.length)
    list.forEach(([matrix,color],i)=>{mesh.setMatrixAt(i,matrix);mesh.setColorAt(i,color)})
    row.add(mesh)
   }
   // The musician and the coder use the same shelf for their personal item.
   ids.flatMap((id,index)=>id==='desk'?[{id,index},{id:'guitar',index}]:[{id,index}]).forEach(({id,index})=>{
    const x=(index-(ids.length-1)/2)*2.35
    const filler=group(row,x,0,0)
    if(id==='crypto'||id==='desk'){
     for(let j=0;j<6;j++)make(filler,cube,packaging[1],(j-2.5)*.19,1.22,.25).scale.set(.174,.41,.29)
    }
    const base=group(row,x,0,0),name=arsenal.weapons[id][0]
    const trim=new T.MeshBasicMaterial({color:0xffcb38})
    make(base,cube,trim,0,.99,.5).scale.set(1.17,.155,.03)
    sign(base,name,0,.99,.52,1.1,.135,'#101929','#fffbea')
    const display=group(base,0,1.38,.22)
    const levels=career.prices.map((_,j)=>{
     const pip=make(base,cube,unlit,(j-2)*.19,1.73,.49)
     pip.scale.set(.16,.045,.02)
     return pip
    })
    const item=new T.Group()
    // Keep the lens and printed can, leaving their hand rigs on the character.
    const source={camera:handCamera,revo:revo.can,crypto:trading.tablet,desk:deskMode.furniture,guitar:guitar.instrument}[id]
    if(source){
     for(const child of source.children){
      if(!child.children.some(part=>part.material===flesh))item.add(child.clone())
     }
    }else mountWeapon(item,id)
    if(id==='voice')sign(display,'ААА!',0,0,0,.49,.28,'#171423','#ffd155')
    if(id==='camera')item.rotation.y=Math.PI
    const bounds=new T.Box3().setFromObject(item),size=bounds.getSize(new V())
    item.position.copy(bounds.getCenter(new V())).negate()
    display.scale.setScalar(Math.min(.83/size.x,.57/size.y,.68/size.z))
    display.add(item)
    function refreshLevel(){
     levels.forEach((pip,j)=>pip.material=j<career.data.upgrades[id]?lit:unlit)
    }
    stands.push({id,x,z,row,base,filler,display,trim,refreshLevel})
   })
  })
 }
 function show(){
  for(const s of stands){
   s.refreshLevel()
   s.trim.color.set(s===(selected||near)?0xd2ff2a:0xffcb38)
  }
  balance.textContent='Сміття  '+career.data.silver
  hint.hidden=!!near;inspect.hidden=!near||!!selected;offer.hidden=!selected
  leave.textContent=selected?'← До полиць':'← До меню'
  if(!near)return
  inspect.textContent=(touchMode?'':'[E]  ')+'Оглянути  ·  '+arsenal.weapons[near.id][0]
  if(!selected)return
  const {id}=selected,n=career.data.upgrades[id],price=career.prices[n]
  const [name,desc]=arsenal.weapons[id]
  offer.querySelector('strong').textContent=name
  offer.querySelector('small').textContent='РІВЕНЬ '+n+' / '+career.prices.length+(touchMode?'':'  ·  ← →')
  offer.querySelector('p').textContent=desc
  offer.querySelector('label').textContent='Перезаряджання  '+(n?'−':'')+career.discount(n)+'%'+
   (price?' → −'+career.discount(n+1)+'%':'')+(!career.saved?' · Збереження недоступне':'')
  offer.querySelector('progress').value=n/career.prices.length
  buy.disabled=!price||career.data.silver<price
  buy.textContent=!price?'Максимальний рівень':buy.disabled?'Бракує '+(price-career.data.silver)+' од. сміття':
   (touchMode?'':'[E]  ')+'Покращити за '+price+' од. сміття'
  for(const button of wheel.children)button.setAttribute('aria-pressed',button.dataset.id===id)
 }
 function choose(s){
  selected=s
  show()
 }
 inspect.onclick=()=>{
  if(!near||selected)return
  release();keys={}
  options=stands.filter(s=>s.row===near.row&&s.base.visible)
  wheel.replaceChildren()
  options.forEach((s,i)=>{
   const btn=document.createElement('button')
   const angle=2*Math.PI*(i-(options.length-1)/2)/options.length
   btn.style.left=50+38*Math.sin(angle)+'%'
   btn.style.top=50-38*Math.cos(angle)+'%'
   btn.dataset.id=s.id
   btn.setAttribute('aria-label',arsenal.weapons[s.id][0])
   btn.innerHTML=battle.icon(s.id)
   btn.onclick=()=>choose(s)
   wheel.append(btn)
  })
  choose(near)
 }
 function cycle(dir){
  choose(options[(options.indexOf(selected)+dir+options.length)%options.length])
 }
 buy.onclick=()=>{
  if(selected&&!buy.disabled){career.upgrade(selected.id);show()}
 }
 open.onclick=()=>{
  if(!stands.length)build()
  for(const s of stands){
   s.base.visible=(s.id!=='crypto'||startingWeapons()===arsenal.yoda)&&personalWeaponAllowed(s.id,heroIds[picker.selectedIndex])
   s.filler.visible=!s.base.visible&&!(s.id==='desk'&&startingWeapons()===arsenal.maksim)
  }
  trading.preview()
  home.copy(hero.position);hall.add(hero)
  hero.visible=true;hero.position.set(0,0,3.65);hero.rotation.set(0,0,0)
  resetFacing();keys={};near=null
  lobby.hidden=true;panel.hidden=false;show();open.blur()
 }
 leave.onclick=()=>{
  if(selected){choose(null);return}
  panel.hidden=true;lobby.hidden=false
  world.add(hero);hero.position.copy(home);resetFacing()
  keys={};release();open.focus()
 }
 window.addEventListener('keydown',e=>{
  if(panel.hidden||e.ctrlKey||e.altKey||e.metaKey)return
  if(e.code==='Escape'){if(!e.repeat)leave.click()}
  else if(e.code==='KeyE'){if(!e.repeat)(selected?buy:inspect).click()}
  else if(selected&&['ArrowLeft','ArrowUp','KeyA','KeyW'].includes(e.code))cycle(-1)
  else if(selected&&['ArrowRight','ArrowDown','KeyD','KeyS'].includes(e.code))cycle(1)
  else if(['KeyW','KeyS','KeyA','KeyD','ArrowLeft','ArrowRight','ArrowUp','ArrowDown'].includes(e.code))keys[e.code]=1
  else return
  e.preventDefault()
 })
 panel.onwheel=e=>{
  if(selected&&e.deltaY&&performance.now()-lastScroll>160){
   cycle(Math.sign(e.deltaY));lastScroll=performance.now()
  }
 }
 panel.onpointerdown=e=>{
  if(selected||pointer!==null||e.target.closest('button'))return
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
  eye.aspect=innerWidth/innerHeight
  const narrow=eye.aspect<=1
  hero.visible=shadow.visible=!selected
  if(selected){
   for(const row of rows)row.visible=row===selected.row
   for(const back of backs)back.visible=false
   const target=selected.x-(narrow?0:.51)
   eye.position.x+= (target-eye.position.x)*(1-Math.exp(-dt*13))
   eye.position.y=narrow?.64:1.55
   eye.position.z=selected.z+(narrow?2.45:Math.max(2.42,3.54/eye.aspect))
   eye.fov=narrow?60:39
   eye.lookAt(eye.position.x,narrow?.64:1.32,selected.z)
  }else{
   walk(t,dt)
   rows.forEach((row,i)=>{
    row.visible=row.position.z<p.z||Math.abs(p.x)>backs[i].scale.x/2+.24
    backs[i].visible=!row.visible
   })
   const cx=p.x*Math.max(.78,1-eye.aspect*.19)
   eye.position.set(cx,2.95,p.z+3.15)
   eye.fov=narrow?71:57
   eye.lookAt(cx,1.05,p.z-1.6)
  }
  for(const s of stands){
   if(!s.row.visible)continue
   s.display.rotation.y=.27*Math.sin(t*.001+s.x)+(s.id==='phone'?1.5:0)
   s.display.position.y=1.36+.023*Math.sin(t*.002+s.z)
  }
  eye.updateProjectionMatrix()
  renderer.render(hall,eye)
 }
 function walk(t,dt){
  const p=hero.position
  const input=(key,arrow)=>Number(!!(keys[key]||keys[arrow]))
  const dx=input('KeyD','ArrowRight')-input('KeyA','ArrowLeft')+stickMove.x
  const dz=input('KeyS','ArrowDown')-input('KeyW','ArrowUp')+stickMove.y
  const distance=Math.hypot(dx,dz),v=4*dt/Math.max(distance,1)
  const blocked=(x,z)=>stands.some(s=>Math.abs(x-s.x)<1.49&&Math.abs(z-s.z)<.83)
  const x=T.MathUtils.clamp(p.x+dx*v,-6,6),z=T.MathUtils.clamp(p.z+dz*v,-20.4,5)
  const before=p.clone()
  if(!blocked(x,p.z))p.x=x
  if(!blocked(p.x,z))p.z=z
  const speed=p.distanceTo(before)/(dt||1)
  if(distance>.05)hero.rotation.y=Math.atan2(-dx,-dz)
  animateStyle(t,speed>.05,dt,speed,true)
  shadow.position.set(p.x,.01,p.z)
  let closest=null,min=2.15
  for(const s of stands){
   if(!s.base.visible||s.z>=p.z)continue
   const d=Math.hypot(p.x-s.x,p.z-s.z)
   if(d<min){closest=s;min=d}
  }
  if(near!==closest){near=closest;show()}
 }
 return {get active(){return !panel.hidden},step}
})()
