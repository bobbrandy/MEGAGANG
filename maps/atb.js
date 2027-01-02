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
 const hall=new T.Group()
 const {x,z,a,y}=crystalEntrance,c=Math.cos(a),r=Math.sin(a)
 hall.position.set(x,y+.09,z);hall.rotation.y=a
 world.add(hall)
 const prompt=document.createElement('button')
 prompt.id='atbPrompt';prompt.hidden=true
 prompt.style.backgroundImage='url("'+atbPanel+'")'
 document.body.append(prompt)
 let active=false
 const bought=new Set()
 function build(){
  for(const [color,vertices,poses] of atbModel.parts){
   const geo=new T.BufferGeometry()
   geo.setAttribute('position',new T.Float32BufferAttribute(vertices,3))
   geo.computeVertexNormals()
   const mesh=new T.InstancedMesh(geo,new T.MeshLambertMaterial({color:'#'+color,emissive:'#'+color,emissiveIntensity:.38}),poses.length/6)
   const matrix=new T.Matrix4()
   for(let j=0;j<poses.length;j+=6){
    matrix.makeScale(poses[j+3],poses[j+4],poses[j+5])
    mesh.setMatrixAt(j/6,matrix.setPosition(poses[j],poses[j+1],poses[j+2]))
   }
   hall.add(mesh)
  }
 }
 build()
 function local(X,Z){
  const u=X-x,v=Z-z
  return [u*c-v*r,u*r+v*c]
 }
 function inside(u,v){return Math.abs(u)<9.36&&v<=0&&v>-57}
 // Only the player and camera use this opening. City paths still exclude mobs.
 function passage(X,Z,pad){
  if(X<600||X>656||Z<322||Z>381)return
  const [u,v]=local(X,Z),side=Math.abs(u)
  if(side>9.6||v>1||v< -57.2||v>.15&&side>2)return
  if(v> -pad-.16)return side<1.95-pad
  if(side>8.34-pad||v< -57+pad)return false
  if(Math.abs(side-5)<1.07+pad&&Math.abs(v+4)<2.06+pad)return false
  return !atbModel.racks.some(([a,b])=>Math.abs(u-a)<.95+pad&&Math.abs(v-b)<3.3+pad)
 }
 function walk(X,Z){
  if(!transport.locked&&!tutorial.active&&!revo.active){
   const open=passage(X,Z,.38)
   if(open!==undefined)return open
  }
  return free(X,Z)
 }
 function update(){
  const p=hero.position
  const next=inside(...local(p.x,p.z))
  if(active&&!next)battle.immune=Math.max(1.5,battle.immune)
  active=next
  hall.visible=Math.hypot(p.x-x,p.z-z)<145
 }
 function near(){
  return !selecting&&!tutorial.active&&!transport.locked&&Math.hypot(hero.position.x-x,hero.position.z-z)<6
 }
 function shelf(){
  const [u,v]=local(hero.position.x,hero.position.z)
  return atbModel.racks.find(([a,b])=>Math.abs(u-a)<2.35&&Math.abs(v-b)<3.95)?.[2]
 }
 function show(){
  prompt.hidden=runMenu.open||expanded||battle.paused||(!active&&!near())
  if(prompt.hidden)return
  let text='АТБ · Забіжіть під арку в безпечну зону'
  if(active){
   const i=shelf()
   text='АТБ · Безпечна зона · '+career.balance()+' · Вихід біля кас\n'
   if(i===undefined)text+='Підійдіть до полиці · Бонуси до кінця забігу'
   else{
    const [name,cost,bonus]=goods[i]
    text+=name+' · '+bonus+' · '+(bought.has(i)?'Придбано':(career.data.kopecks<cost?'Бракує коштів':'E Купити')+' · '+cost+' коп.')
   }
  }
  if(prompt.textContent!==text)prompt.textContent=text
 }
 function act(){
  if(!active||runMenu.open||expanded||battle.paused||selecting)return
  const i=shelf()
  if(i===undefined||bought.has(i))return
  const [,cost,,apply]=goods[i]
  if(career.data.kopecks<cost)return
  career.data.kopecks-=cost;bought.add(i);apply();career.save()
  show()
 }
 prompt.onclick=()=>{prompt.blur();act()}
 return {get active(){return active},walk,passage,show,update,act,
  reset(){active=false;bought.clear();prompt.hidden=true;hall.visible=true}}
})()
