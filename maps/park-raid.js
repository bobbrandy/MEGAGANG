// The feet are the combat target. Keep the giant's visual height out of ray tests.
let raidAudio
function createCityRaid({market=false,vega=false,model,portrait,clips,loudness,breaths=0,route,title,slot}){
 const shoulder=market ? .278 : .36,hip=market ? .126 : .16
 const body=group(world,0,0,0),rig=group(body,0,-1,0)
 body.visible=false
 rig.scale.setScalar(10.15)
 const joints={body:rig,face:group(rig,0,1.57,0)}
 for(const [side,s] of [['L',-1],['R',1]]){
  joints['arm'+side]=group(rig,s*shoulder,1.46,0)
  joints['stride'+side]=group(rig,s*hip,.89,0)
 }
 const mats={}
 for(const {item,bone,color,xyz,tri} of model.meshes){
  if(vega?item!=='atlant':market?item!=='clinic':item!=='maksymka'&&item!=='officer')continue
  const g=new T.BufferGeometry()
  g.setAttribute('position',new T.Float32BufferAttribute(xyz,3));g.setIndex(tri);g.computeVertexNormals()
  const mat=mats[color]??=new T.MeshStandardMaterial({color:new T.Color(...model.colors[color]),roughness:.7})
  make(joints[bone],g,mat)
 }
 const faceMat=portraitSurface(photo(portrait),true,'yarik')
 faceMat.customProgramCacheKey=()=> 'yarikFace'
 faceMat.color.setScalar(vega?1.13:market?1.06:1.43)
 const face=sections(joints.face,rings,faceMat,(y,u,v,j)=>{
  const w=Math.min(1,rings[j][1]*10)
  if(vega)return [(131+w*u*84)/250,1-(171-y*(y<0?993:830))/335]
  if(market)return [(126+w*u*99)/250,1-(179-y*(y<0?1180:1030))/334]
  return [(107+w*u*(u<0?81:65))/204,1-(122-y*(y<0?1040:706))/272]
 },(y,u,v,z)=>v<=0?z:z-facialRelief(u*.098,y)-.021*u*u*v)
 if(market){face.scale.set(1.55,1.49,1.49);face.position.y=.194}
 else{face.scale.set(1.86,1.69,1.69);face.position.y=.209}
 // Decode embedded clips locally. The deployed page only accepts same-origin media URLs.
 let context,voice,last=null,until=0
 const lines=[],effort=[]
 function prepareVoice(){
  if(!window.AudioContext)return
  if(!context){
   context=raidAudio??=new AudioContext()
   // Integrated LUFS measured on the decoded MP3s (FFmpeg loudnorm).
   // Match speech at -17 LUFS once on load, soft-limit only the highest peaks.
   for(const [index,src] of clips.entries()){
    const bytes=Uint8Array.from(atob(src.split(',')[1]),c=>c.charCodeAt(0))
    context.decodeAudioData(bytes.buffer).then(buffer=>{
     const gain=10**((-17-(loudness[index]??-17))/20)
     for(let ch=0;ch<buffer.numberOfChannels;ch++){
      const samples=buffer.getChannelData(ch)
      for(let i=0;i<samples.length;i++){
       const v=samples[i]*gain
       samples[i]=Math.abs(v)<=.7?v:Math.sign(v)*(.7+.2*Math.tanh((Math.abs(v)-.7)/.2))
      }
     }
     const pool=index>=clips.length-breaths?effort:lines
     pool.push(buffer)
    }).catch(()=>{})
   }
  }
  if(context.state==='suspended')context.resume().catch(()=>{})
 }
 document.querySelector('#start').addEventListener('click',prepareVoice)
 function speak(pool=lines){
  if(!pool.length||context.state!=='running'||performance.now()<until)return
  const choices=pool.filter(line=>line!==last)
  const options=choices.length?choices:pool
  last=options[Math.floor(Math.random()*options.length)]
  voice=context.createBufferSource()
  voice.buffer=last
  voice.connect(context.destination)
  voice.start()
  until=performance.now()+2000+Math.random()*13000
 }
 const bar=document.createElement('div')
 bar.id=vega?'vegaHealth':market?'marketHealth':'parkHealth';bar.hidden=true
 bar.innerHTML='<img alt=""><strong></strong><small></small><div><i></i><b></b></div>'
 bar.querySelector('strong').textContent=title
 bar.querySelector('img').src=portrait
 document.querySelector('#combatHud').append(bar)
 function display(){
  const data=nearby()
  bar.hidden=!data
  if(!data)return
  bar.querySelector('small').textContent=data.ready?'Поруч · '+data.count:'Рейд'
  bar.querySelector('b').textContent=Math.ceil(data.hp)+' / '+data.maxHp
  bar.querySelector('i').style.width=data.hp/data.maxHp*100+'%'
 }
 const jacket=vega?mats.skin:market?mats.ink:mats.grey
 const target={body,id:0,slot,remote:true,boss:true,skin:{material:jacket},stain(){},canHit:false}
 const base=jacket.color.clone()
 const offline={hp:60000,maxHp:60000,count:0,ready:false}
 let state=null,stamp=0,clock=0
 function sync(data,audible=false){
  const previous=state
  state=data;stamp=performance.now()
  if(!data?.hp){bar.hidden=true;voice?.stop();voice=null;body.visible=target.canHit=false;return}
  Object.assign(target,{hp:data.hp,spawn:data.spawn,canHit:data.ready})
  step(0);display()
  // Compare consecutive snapshots of the same boss, including hits by other players.
  if(audible&&data.ready&&previous?.spawn===data.spawn&&previous?.hp>data.hp)speak()
 }
 function step(dt){
  const age=performance.now()-stamp
  const pose=state||(location.protocol==='file:'?route(Date.now()):null)
  if(!pose||pose.remaining||Math.hypot(hero.position.x-pose.x,hero.position.z-pose.z)>180){
   body.visible=false;bar.hidden=true;return
  }
  body.visible=true
  const p=body.position
  const t=body.userData.placed&&(p.x-pose.x)**2+(p.z-pose.z)**2<36?1-Math.exp(-dt*12):1
  body.userData.placed=true
  p.x+=(pose.x-p.x)*t;p.z+=(pose.z-p.z)*t;p.y=footHeight(p.x,p.z)+1
  body.rotation.y=pose.angle
  if(bar.hidden===!!nearby())display()
  clock+=dt*2.7
  const phase=((pose.phase??0)+age)%4000
  const wind=pose.ready&&phase>3100?Math.sin((phase-3100)/900*2.25):0
  const stride=Math.sin(clock)*.15
  joints.strideL.rotation.x=stride+.58*wind;joints.strideR.rotation.x=-stride
  joints.armL.rotation.x=market?-.09+.46*wind:-stride+.8*wind
  joints.armR.rotation.x=stride+(market?1.43:2.35)*wind
  joints.armR.rotation.z=.31*wind
  if(vega){
   joints.armL.rotation.x=-stride+2.35*wind
   joints.armL.rotation.z=-.31*wind
  }
  joints.face.rotation.x=-.19+.04*Math.sin(clock/2)
  rig.position.y=-1+.11*Math.abs(Math.sin(clock))
  jacket.color.lerp(base,Math.min(1,dt*7))
 }
 function nearby(){
  return body.visible&&body.position.distanceTo(hero.position)<40?(state||offline):null
 }
 return {target,sync,step,nearby,stomp(){if(nearby()?.ready)speak(effort)},get state(){return state}}
}
const parkRaid=createCityRaid({model:gearModel,portrait:paniniFace,clips:paniniVoice,loudness:[-29.08,-30.64,-35.77,-38.76,-28.25,-30.03],route:parkPose,title:'Максимка МС Паніні',slot:-2})
const marketRaid=createCityRaid({market:true,model:clinicModel,portrait:clinicFace,clips:clinicVoice,loudness:[-51.95,-53.10,-54.58,-52.45,-50.47,-53.50],route:marketPose,title:'Наташа Клініка',slot:-3})
const vegaRaid=createCityRaid({vega:true,model:atlantModel,portrait:atlantFace,clips:atlantVoice,loudness:atlantLevels,breaths:2,route:vegaPose,title:'Атлант Шепель',slot:-4})
const cityRaids=[parkRaid,marketRaid,vegaRaid]
