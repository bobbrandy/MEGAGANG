// A separate scene borrows the selected character and the game's WebGL renderer.
const market=(()=>{
 const open=document.querySelector('#marketOpen')
 const panel=document.createElement('section')
 panel.id='market';panel.hidden=true
 panel.innerHTML=`
  <div class="marketTitle">АТБ<output></output></div>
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
   g.fillStyle=ink;g.font='900 62px Arial';g.fillText(text,256,51,476)
  })
  return make(parent,new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({map}),x,y,z)
 }
 // Match the glass arcade of crystalPassage in district.js. Its local
 // entrance faces +Z so the same camera can follow the hero into the aisle.
 const entrance=group(hall,0,0,6.6),doors=[],goods=[]
 let arrival=0,basket
 function storefront(cube,packaging){
  const steel=new T.MeshStandardMaterial({color:0x343d41})
  const red=new T.MeshBasicMaterial({color:0xed2933})
  const white=new T.MeshBasicMaterial({color:0xffffff})
  const glass=new T.MeshBasicMaterial({color:0x87cee9,transparent:true,opacity:.26,depthWrite:false})
  function bar(parent,x,y,z,w,h,d,mat=steel){
   const part=make(parent,cube,mat,x,y,z)
   part.scale.set(w,h,d)
   return part
  }
  const sky=instrumentMap(512,512,g=>{
   const grad=g.createLinearGradient(0,0,0,512)
   grad.addColorStop(0,'#42617d');grad.addColorStop(.58,'#a8c9da');grad.addColorStop(1,'#314651')
   g.fillStyle=grad;g.fillRect(0,0,512,512)
   for(let i=0;i<32;i++){
    const y=320+Math.sin(i*17)*43
    g.fillStyle='#31485699';g.fillRect(i*16,y,16,220)
    g.fillStyle='#a5d1dc66'
    for(let j=0;j<12;j++)g.fillRect(i*16+3,y+6+j*13,8,6)
   }
   g.fillStyle='#ffffff21'
   g.transform(1,0,-.47,1,0,0)
   for(const x of [140,330,610]){g.fillRect(x,0,59,512);g.fillRect(x+69,0,11,512)}
  })
  const mirror=new T.MeshBasicMaterial({map:sky})
  const arch=new T.Shape()
  arch.moveTo(-3.38,3);arch.lineTo(3.38,3)
  arch.absarc(0,6,3.38,0,Math.PI,false)
  const pane=new T.ShapeGeometry(arch),uv=pane.attributes.uv
  for(let i=0;i<uv.count;i++)uv.setXY(i,uv.getX(i)/6.76+.5,(uv.getY(i)-3)/6.38)
  make(entrance,pane,mirror)
  make(entrance,new T.TorusGeometry(3.38,.115,8,40,Math.PI),steel,0,6,.05)
  for(let i=-2;i<=2;i++)bar(entrance,i*1.12,6,0.06,.062,6,.09)
  for(const y of [3,4.5,6,7.5])bar(entrance,0,y,.09,y>6?6:6.76,.08,.1)
  for(const s of [-1,1]){
   bar(entrance,s*3.38,3,.04,.22,6,.24)
   bar(entrance,s*7,3,0,7,6,.12,mirror)
   for(let i=1;i<=5;i++)bar(entrance,s*(3.38+i*1.4),3,.1,.08,6,.12)
   for(let i=1;i<=4;i++)bar(entrance,s*7,i*1.5,.1,7,.08,.13)
   bar(entrance,s*2.24,1.5,0,2.24,3,.03,glass)
   bar(entrance,s*2.24,1.07,.06,2.24,.09,.04,red)
   bar(entrance,s*1.12,1.5,.06,.09,3,.12)
   const door=group(entrance,s*.56,0,.18)
   doors.push(door)
   bar(door,0,1.5,0,1.12,3,.04,glass)
   for(const x of [-.54,.54])bar(door,x,1.5,0,.045,3,.08)
   bar(door,0,1.07,.04,1.08,.09,.04,red)
   bar(door,0,.08,0,1.12,.16,.08)
   sign(door,s<0?'◀':'▶',0,1.55,.05,.22,.21,'#ed2933','#ffffff')
  }
  bar(entrance,0,3,.34,7,.18,.9)
  bar(entrance,0,2.9,.7,6.8,.035,.05,white)
  const logo=instrumentMap(768,320,g=>{
   g.font='900 302px Arial';g.lineWidth=15;g.strokeStyle='#fff'
   g.strokeText('АТБ',384,171);g.fillStyle='#ed2933';g.fillText('АТБ',384,171)
  })
  make(entrance,new T.PlaneGeometry(4.5,1.86),new T.MeshBasicMaterial({map:logo,transparent:true}),0,5.25,.25)
  sign(entrance,'ЛАСКАВО ПРОСИМО',0,3.52,.23,2.95,.49,'#21272c','#ffffff')
  // Keep the basket upright while its handles follow the moving wrist.
  basket=group(hall,0,0,0)
  bar(basket,0,-.47,0,.34,.03,.49,red)
  for(const s of [-1,1]){
   for(let i=0;i<4;i++){
    bar(basket,s*.16,-.44+i*.065,0,.022,.035,.49,red)
    bar(basket,0,-.44+i*.065,s*.235,.34,.035,.022,red)
   }
   for(const x of [-.15,.15])bar(basket,x,-.35,s*.225,.03,.23,.03,red)
   bar(basket,0,-.125,s*.15,.021,.31,.025).rotation.x=-s*.68
  }
  bar(basket,-.064,0,0,.17,.028,.035)
  for(let i=0;i<6;i++){
   const pack=make(basket,cube,packaging[i],(i%2-.5)*.138,-.3,(Math.floor(i/2)-1)*.14)
   pack.scale.set(.126,.32,.125);goods.push(pack)
  }
 }
 function build(){
  hall.background=new T.Color(0xabcde3)
  hall.fog=new T.Fog(0x84888d,15,40)
  hall.add(new T.HemisphereLight(0xfffcf4,0xb7cfea,1.65))
  const sun=new T.DirectionalLight(0xfff1d8,1.8)
  sun.position.set(-4,8,4);hall.add(sun)
  // Batch the stocked shelves, price strips and tile floor in one draw.
  const blocks=[],cube=new T.BoxGeometry()
  function box(x,y,z,w,h,d,color){
   blocks.push([new T.Matrix4().makeScale(w,h,d).setPosition(x,y,z),new T.Color(color)])
  }
  for(let x=-8;x<8;x++)for(let z=-23;z<7;z++)
   box(x+.5,-.06,z+.5,.992,.12,.992,(x+z)%2?0xbdbab5:0xc8c6c1)
  for(let x=-12;x<12;x++)for(let z=7;z<18;z++)
   box(x+.5,-.06,z+.5,.99,.12,.99,(x+z)%3?0x898c90:0x999ca2)
  box(0,.01,6.65,3,.02,1.35,0x353639)
  for(const s of [-1,1]){
   for(let i=0;i<4;i++){
    const x=s*(2.5+i*1.65)
    box(x,.42,8.4,.15,.84,.15,0x303335)
    box(x,.7,8.4,.16,.08,.16,0xe33436)
   }
   box(s*5,.36,9.8,2.4,.72,.83,0x4b4c4a)
   for(let i=0;i<9;i++)box(s*(4+i*.25),.8,9.8,.29,.45+.15*Math.sin(i*3.7),.68,i%2?0x507036:0x426531)
  }
  box(0,4.85,-8,15,.2,28,0x252629)
  for(let z=5;z>=-21;z-=2){
   box(0,4.61,z,15,.16,.13,0x39393b)
   for(const x of [-5,0,5])box(x,4.46,z,3.75,.075,.22,0xffffff)
  }
  const packs=[0xe95139,0xffcb38,0x098575,0x2975b6,0xe9a64a,0x9b3b66]
  for(const side of [-1,1]){
   box(side*7.45,3,-7.8,.2,6,28.6,0x39393b)
   for(let j=0;j<9;j++){
    const z=5-j*3
    box(side*6.92,2.95,z,1,.38,2.95,j%2?0xd62030:0x252629)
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
  box(0,3,-22,15,7,.25,0x242527)
  sign(hall,'АТБ   •   НИЗЬКІ ЦІНИ',0,3.56,-21.8,6.5,1.08,'#d82030','#ffffff')
  for(let i=-3;i<=3;i++){
   box(i*2,1.38,-21.4,1.94,2.76,.7,0x31343b)
   for(let k=0;k<4;k++){
    box(i*2,.32+k*.57,-21,1.88,.05,.22,0x92e4fa)
    for(let j=-3;j<=3;j++)box(i*2+j*.25,.55+k*.57,-21,.19,.38,.2,packs[(k+i+6)%6])
   }
  }
  for(const x of [-5,5]){
   for(let z=4;z>=-16;z-=4.6){
    sign(hall,'▲    ▲    ▲',x,.012,z,1.05,.34,'#bc1e2c','#ffffff').rotation.x=-Math.PI/2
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
    g.fillStyle='#fff';g.font='900 36px Arial';g.fillText(label,96,59,176)
   })
   return new T.MeshStandardMaterial({map})
  })
  storefront(cube,packaging)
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
   const back=make(hall,cube,new T.MeshStandardMaterial({color:0x252527}),0,.11,z)
   back.scale.set(width,.22,.85)
   backs.push(back)
   stock(0,1.08,-.32,width,2.16,.14,0x323234)
   stock(0,.1,0,width,.2,.9,0x182338)
   stock(0,2.23,0,width,.24,.87,0x292a2c)
   stock(0,2.115,.43,width,.025,.02,0xffeeaf)
   for(const side of [-1,1]){
    sign(row,'АКЦІЯ',side*(width/2-.63),2.23,.445,1.12,.23,'#de1728','#ffffff')
   }
   const departments=['СНІДАНКИ','НАПОЇ','ПЕРЕКУСИ','БАКАЛІЯ']
   sign(row,'0'+(rowIndex+1)+'   /   '+departments[rowIndex],0,2.23,.444,1.82,.22,'#292a2c','#fffbea')
   for(let j=0;j<=ids.length;j++)stock(j*2.35-width/2,1.14,.02,.046,2.06,.77,0x536273)
   const shelves=[.21,.6,.99,1.73,2.1]
   shelves.forEach((y,k)=>{
    stock(0,y,.06,width,.05,.79,0xc0cacf)
    stock(0,y,.464,width,.085,.025,0x252527)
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
   ids.forEach((id,index)=>{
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
    const source={camera:handCamera,revo:revo.can,crypto:trading.tablet,desk:deskMode.furniture}[id]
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
  if(selected&&!buy.disabled){career.upgrade(selected.id)
   const pack=goods.find(item=>!item.visible)
   if(pack)pack.visible=true
   show()}
 }
 open.onclick=()=>{
  if(!stands.length)build()
  for(const s of stands){
   s.base.visible=(s.id!=='crypto'||startingWeapons()===arsenal.yoda)&&(s.id!=='desk'||startingWeapons()===arsenal.evgeniy)
   s.filler.visible=!s.base.visible
  }
  for(const row of rows)row.visible=true
  for(const back of backs)back.visible=false
  arrival=matchMedia('(prefers-reduced-motion: reduce)').matches?0:3
  entrance.visible=!!arrival
  for(const pack of goods)pack.visible=false
  trading.preview()
  home.copy(hero.position);hall.add(hero)
  hero.visible=true;hero.position.set(0,0,3.65);hero.rotation.set(0,0,0)
  resetFacing();keys={};near=null
  lobby.hidden=true;panel.hidden=false;show();hint.hidden=!!arrival;open.blur()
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
  basket.visible=!selected&&!arrival
  if(arrival){
   arrival=Math.max(0,arrival-dt)
   const progress=1-arrival/3,blend=(a,b)=>T.MathUtils.smoothstep(progress,a,b)
   p.z=3.65+arrival*3.2
   animateStyle(t,true,dt,3.2,true)
   shadow.position.set(0,.01,p.z)
   doors.forEach((door,i)=>door.position.x=(i?1:-1)*(.56+1.08*blend(.34,.62)))
   const follow=blend(0,.85)
   eye.position.set((1-follow)*1.3,2.95-.85*blend(.28,.7)+.85*blend(.82,1),p.z+3.15+2.55*(1-follow))
   eye.fov=(narrow?71:57)+12*(1-follow)
   eye.lookAt(0,1.05+1.94*(1-follow),6.6-4.55*follow)
   entrance.visible=arrival>0
   hint.hidden=!!arrival
  }else if(selected){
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
   right.hand.getWorldPosition(basket.position)
   basket.rotation.y=hero.rotation.y
   basket.translateX(.14)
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
