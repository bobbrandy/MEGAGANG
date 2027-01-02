// The portal is centred on crystalPassage's glass arch.
const atb=(()=>{
 const goods=[
  ['Батончик',25,'Швидкість +15%',()=>battle.stride=1.15],
  ['Сік',35,'Час перезарядки −15%',()=>battle.reloadFactor=.85],
  ['Пиво',40,'Захист +5 п.п.',()=>battle.gear.guard+=5],
  ['Вода',20,'Відновлення ривка −25%',()=>battle.dashInterval=2.25],
  ['Кава',50,'Шкода +10%',()=>battle.gear.power+=10],
  ['Молоко',30,'Макс. здоров’я +20',()=>{battle.hp+=20;battle.maxHp+=20}]
 ]
 const hall=new T.Scene(),view=new T.PerspectiveCamera(54,1,.1,150)
 const prompt=document.createElement('button')
 prompt.id='atbPrompt';prompt.hidden=true
 prompt.style.backgroundImage='url("'+atbPanel+'")'
 document.body.append(prompt)
 const tills=[4,10,16,22,28,34]
 let outside,ready=false
 const bought=new Set()
 function build(){
  hall.background=new T.Color(0xdce4e9)
  hall.add(new T.HemisphereLight(0xffffff,0xdfd5c9,1.8))
  const sun=new T.DirectionalLight(0xfff7e9,1.5)
  sun.position.set(-5,9,4);hall.add(sun)
  for(const [color,vertices,poses] of atbModel.parts){
   const geo=new T.BufferGeometry()
   geo.setAttribute('position',new T.Float32BufferAttribute(vertices,3))
   geo.computeVertexNormals()
   const mesh=new T.InstancedMesh(geo,new T.MeshStandardMaterial({color:'#'+color}),poses.length/6)
   const matrix=new T.Matrix4()
   for(let j=0;j<poses.length;j+=6){
    matrix.makeScale(poses[j+3],poses[j+4],poses[j+5])
    mesh.setMatrixAt(j/6,matrix.setPosition(poses[j],poses[j+1],poses[j+2]))
   }
   hall.add(mesh)
  }
  ready=true
 }
 function near(){
  const p=hero.position
  return !selecting&&!tutorial.active&&!transport.locked&&!revo.active&&!battle.air&&battle.hp>0&&Math.hypot(p.x-647.26,p.z-373.07)<5.5
 }
 function shelf(){
  const p=hero.position
  return atbModel.racks.find(([x,z])=>Math.abs(p.x-x)<2.45&&Math.abs(p.z-z)<4.4)?.[2]
 }
 function show(){
  prompt.hidden=runMenu.open||expanded||battle.paused||(!outside&&!near())
  if(prompt.hidden)return
  let text='АТБ · Забіжіть під арку в безпечну зону'
  if(outside){
   const i=shelf()
   text='АТБ · Безпечна зона · '+career.balance()+' · Вихід ↓ біля кас\n'
   if(i===undefined)text+='До полиць ↑ · Бонуси до кінця забігу'
   else{
    const [name,cost,bonus]=goods[i]
    text+=name+' · '+bonus+' · '+(bought.has(i)?'Придбано':(career.data.kopecks<cost?'Бракує коштів':'E Купити')+' · '+cost+' коп.')
   }
  }
  if(prompt.textContent!==text)prompt.textContent=text
 }
 function leave(){
  if(!outside)return
  world.add(hero);hero.position.copy(outside.position);yaw=outside.yaw;pitch=outside.pitch
  outside=null;keys={};battle.immune=Math.max(1.5,battle.immune)
  document.body.classList.remove('inAtb')
  onlineCity.changeRoom()
  show()
 }
 function enter(){
  if(!near())return false
  const dx=hero.position.x-647.26,dz=hero.position.z-373.07
  const depth=dx*.672+dz*.740
  if(depth<0||depth>1.55||Math.abs(dx*.740-dz*.672)>1.85)return false
  act()
  return !!outside
 }
 function act(){
  if(runMenu.open||expanded||battle.paused||selecting)return
  if(!outside){
   if(!near())return
   if(!ready)build()
   const position=hero.position.clone()
   if(free(650,376))position.set(650,footHeight(650,376),376)
   outside={position,yaw:Math.atan2(12.8,-14.1),pitch}
   hall.add(hero);hero.position.set(0,0,56);hero.visible=true;hero.rotation.set(0,0,0)
   sfx.stop();document.body.classList.add('inAtb')
   onlineCity.changeRoom()
  }else{
   const i=shelf()
   if(i===undefined||bought.has(i))return
   const [,cost,,apply]=goods[i]
   if(career.data.kopecks<cost)return
   career.data.kopecks-=cost;bought.add(i);apply();career.save()
  }
  show()
 }
 prompt.onclick=()=>{
  prompt.blur()
  if(outside)act()
 }
 function clear(x,z){
  return Math.abs(x)<38.2&&Math.abs(z)<59.4&&
   !atbModel.racks.some(([u,v])=>Math.abs(x-u)<1.32&&Math.abs(z-v)<3.68)&&
   !(Math.abs(z-54)<2.5&&tills.some(u=>Math.abs(Math.abs(x)-u)<1.45))
 }
 function frame(t,dt){
  sight.hidden=true
  const p=hero.position,a=(keys.KeyD||keys.ArrowRight||0)-(keys.KeyA||keys.ArrowLeft||0)
  const b=(keys.KeyW||keys.ArrowUp||0)-(keys.KeyS||keys.ArrowDown||0)
  const speed=(keys.ShiftLeft?6.8:3.8)*battle.stride
  const d=dt*speed/(Math.hypot(a,b)||1)
  if(clear(p.x+a*d,p.z))p.x+=a*d
  if(clear(p.x,p.z-b*d))p.z-=b*d
  if(p.z>58&&Math.abs(p.x)<2.5){leave();return}
  if(a||b)hero.rotation.y=-Math.atan2(a,b)
  animateStyle(t,a||b,dt,speed,true)
  view.aspect=camera.aspect;view.updateProjectionMatrix()
  view.position.set(p.x,7.6,p.z+6.6)
  view.lookAt(p.x,0,p.z-2.6)
  renderer.render(hall,view);show()
 }
 return {get active(){return !!outside},hall,show,frame,enter,leave,act,reset(){leave();bought.clear();prompt.hidden=true}}
})()
