const runnerFaces={hats:[]}
// Additional heroes share the game's skeleton, but have their own face UVs.
const friendLook=(()=>{
 const original=head.children.find(o=>o.material===portrait)
 const model=group(head,0,0,0)
 const blond=group(model,0,0,0),cap=group(model,0,0,0)
 // Eye centre, horizontal radius on either side, chin and crown in texture space.
 const landmarks=[
  [.5,.5,.5,.5,1,0],
  [.62,.56,.47,.29,.965,.025],
  [.52,.485,.391,.391,.976,.015],
  [.508,.38,.32,.32,.908,.01],
  [.5,.5,.5,.5,1,0],
  [.5,.5,.5,.5,1,0],
  [.509,.47,.304,.304,.965,.018],
  ...Array.from({length:3},()=>[.5,.5,.5,.5,1,0])
 ]
 const faces=[malyiModel.face,...bogdanchikFaces.slice(1),yodaFace,mamkaFace,rolePhotos.yarik.face,maksimFace,rolePhotos.guitarist.face,rolePhotos.nikita.face,rolePhotos.bogdan.face].map((src,i)=>{
  const [x,eye,left,right,chin,top]=landmarks[i]
  const actor=i===9?'yarik':[1,2,4].includes(i)?'blond':'friend'
  const mat=portraitSurface(photo(src),i===9,actor)
  mat.customProgramCacheKey=()=>actor+'Face'
  if(i===1)mat.color.setRGB(1.65,1.05,.86)
  if(i===2)mat.color.setRGB(1.28,1.55,1.64)
  return sections(model,rings,mat,(y,u,v,j)=>{
   const width=Math.min(1,rings[j][1]*10)
   const offset=i===1&&u>0?right*Math.tanh(2.1*u):u*(u<0?left:right)
   return [x+width*offset,1-eye+y*(y<0?(chin-eye)/.125:(eye-top)/.135)]
  },(y,u,v,z)=>v<=0?z:z-facialRelief(u*.098,y)-.021*u*u*v)
 })
 const bandana=sections(model,[[.048,.106,.114],[.067,.105,.115],[.088,.099,.108],[.105,.09,.098]],
  cloth(0xffffff,faces[0].material.map),(y,u,v)=>[.505+.31*u,.69+(y-.048)*3.2])
 // Swept strands follow the scalp, leaving the forehead clear for the bandana.
 const strands=[],colors=[]
 const highlights=[0xffdc83,0xd59d41,0xffedb2,0xeeb951,0xf6cb67].map(c=>new T.Color(c))
 function strand(points,shade){
  for(let i=1;i<points.length;i++){
   strands.push(...points[i-1],...points[i])
   colors.push(...shade.toArray(),...shade.toArray())
  }
 }
 for(let k=0;k<720;k++){
  const a=.88+4.52*k/720
  const points=[]
  const length=.123+.075*Math.sin(a/2)**6+.015*Math.sin(41*a)+.008*Math.cos(k)
  for(let j=0;j<=10;j++){
   const t=j/10,y=.103-t*length
   const tuck=.16*T.MathUtils.smoothstep(y,.028,.06)
   const r=Math.sqrt(1-(Math.max(0,y)/.154)**2)+.025*Math.sin(k)-.055*t*t-tuck
   const theta=a+.14*Math.sin(a)*t+.027*Math.sin(7*t+27*a)
   const p=[.114*r*Math.sin(theta),y,-.122*r*Math.cos(theta)+.013*t*t]
   points.push(p)
  }
  strand(points,highlights[k%highlights.length])
 }
 // Sweep the forelock up and back above the bandana, underneath the cap.
 for(let k=0;k<520;k++){
  const u=k/260-1,points=[]
  const lift=(.053+.004*Math.cos(9*u)+.004*Math.sin(k))*(1-u*u)
  for(let j=0;j<=14;j++){
   const t=j/14,arch=Math.sin(Math.PI*t)
   points.push([.075*u-.022*arch*(1-u*u),.097+lift*arch**.72,(-.072+.144*t)*(1-u*u)+.004*Math.sin(k)])
  }
  strand(points,highlights[k%highlights.length])
 }
 const geo=new T.BufferGeometry()
 geo.setAttribute('position',new T.Float32BufferAttribute(strands,3))
 geo.setAttribute('color',new T.Float32BufferAttribute(colors,3))
 blond.add(new T.LineSegments(geo,new T.LineBasicMaterial({vertexColors:true})))
 const dark=fabric(0x161724)
 sections(cap,[[.048,.11,.119],[.089,.108,.118],[.128,.087,.097],[.153,.051,.056],[.16,.001,.001]],dark)
 oval(cap,dark,0,.047,.125,.103,.007,.08).rotation.x=.14
 oval(cap,dark,0,.161,0,.009,.005,.009)
 // A single skinned garment with a continuous print across the chest.
 function shirt(i){
  if(i===5)return null
  if(i===7)return fabric(0x15151a)
  const c=document.createElement('canvas');c.width=c.height=512
  const ctx=c.getContext('2d')
  ctx.fillStyle=['#121528','#303943','#101522','#16151b','#e6e2d9','#c18a6c','#e3d3b9'][i];ctx.fillRect(0,0,512,512)
  if(i===0){
   ctx.fillStyle='#459ed6'
   for(let y=0;y<512;y+=24)ctx.fillRect(0,y,512,10)
  }else if(i===1){
   ctx.fillStyle='#eeeae4';ctx.beginPath()
   ctx.moveTo(132,0);ctx.lineTo(380,0);ctx.lineTo(314,512);ctx.lineTo(198,512);ctx.fill()
   ctx.strokeStyle='#c5242f';ctx.lineWidth=8
   for(const w of [31,76]){
    ctx.beginPath();ctx.ellipse(256,153,w,76,0,0,2*Math.PI);ctx.stroke()
   }
   ctx.fillStyle='#c5242f';ctx.fillRect(180,149,152,8)
  }else if(i===6){
   ctx.fillStyle='#252636';ctx.font='bold 34px serif';ctx.fillText('♫',321,144)
  }else if(i===4){
   ctx.fillStyle='#11151c';ctx.beginPath()
   ctx.moveTo(145,0);ctx.lineTo(367,0);ctx.lineTo(316,512);ctx.lineTo(196,512);ctx.fill()
   ctx.font='bold 56px monospace';ctx.textAlign='center';ctx.fillStyle='#69ffd0';ctx.fillText('</>',256,148)
   ctx.fillStyle='#36323a'
   for(let y=52;y<490;y+=90){
    ctx.beginPath();ctx.arc(136+y*.1,y,6,0,Math.PI*2);ctx.fill()
   }
  }else{
   ctx.fillStyle=i===2?'#b8e889':'#ffb939';ctx.font='bold 80px system-ui'
   ctx.textAlign='center';ctx.fillText(i===2?'GG':'₿',256,153)
  }
  const map=new T.CanvasTexture(c);map.colorSpace=T.SRGBColorSpace;map.anisotropy=4
  return cloth(0xffffff,map)
 }
 const shirts=landmarks.slice(0,8).map((_,i)=>shirt(i))
 const torso=sections(hero,garmentRows,shirts[0],(y,u,v)=>[v>0?.5+.49*u*Math.min(1,(1.498-y)*15):.01,1-(1.498-y)/.7])
 torso.position.y=-.889
 const body=drapeTorso(skinTorso(torso,pelvis,spine))
 const collar=group(spine,0,-.889,0)
 sections(collar,[[1.452,.117,.103],[1.493,.089,.08],[1.505,.071,.066]],dark)
 // Blender front/back panels follow the same shoulder and waist bones.
 const suits={}
 for(const [id,images] of Object.entries(classSkins)){
  const suit=suits[id]={}
  for(const [part,src] of Object.entries(images)){
   suit[part]=cloth(0xffffff,photo(src))
   suit[part].name='suit/'+id+'/'+part
  }
  suit.peer=peerMaterial(suit)
 }
 const jacket=['front','back'].map(side=>{
  const panel=sections(hero,garmentRows,suits.yarik[side],
   (y,u)=>[.5-.499*u,(y-.805)/.694],null,.5)
  if(side==='front')panel.geometry.rotateY(Math.PI)
  panel.position.y=-.889
  return drapeTorso(skinTorso(panel,pelvis,spine))
 })
 function stripe(mesh,arm,suit){
  const tape=arm?suit.arm:suit.leg
  const {columns,side}=mesh.userData
  const {position,uv}=mesh.geometry.attributes
  for(let k=0;k<uv.count;k++){
   const t=k%(columns+1)/columns
   uv.setXY(k,t+.25*side,1-T.MathUtils.clamp((arm?.065-position.getY(k):-position.getY(k))/(arm?.634:.807),0,1))
  }
  uv.needsUpdate=true
  mesh.material=[tape,tape]
 }
 // The network rig faces +Z. Project the same two Blender panels in bind space.
 function peerMaterial(suit){
  const peerTop=cloth(0xffffff,suit.front.map)
  peerTop.customProgramCacheKey=()=> 'bydloPanels'
  peerTop.onBeforeCompile=shader=>{
   shader.uniforms.backPanel={value:suit.back.map}
   shader.vertexShader='varying vec3 panelPos;\n'+shader.vertexShader.replace('#include <begin_vertex>',`
    #include <begin_vertex>
    panelPos=position;`)
   shader.fragmentShader='varying vec3 panelPos; uniform sampler2D backPanel;\n'+shader.fragmentShader.replace('#include <map_fragment>',`
    vec2 panelUV=clamp(vec2(.5+2.42*panelPos.x,(panelPos.y+.055)/.649),.001,.999);
    diffuseColor*=panelPos.z>0.?texture2D(map,panelUV):texture2D(backPanel,vec2(1.-panelUV.x,panelUV.y));`)
  }
  return peerTop
 }
 runnerFaces.dressSuit=(rig,id)=>{
  const suit=suits[id]
  rig.skin.material=suit?suit.peer:rig.jacket
  for(const root of [...rig.arms,...rig.feet.map(f=>f.hip)]){
   const limb=root.children.find(o=>o.isSkinnedMesh)
   if(!limb)continue
   const uv=limb.geometry.attributes.uv
   if(suit){
    limb.userData.original??={material:limb.material,uv:uv.clone()}
    stripe(limb,rig.arms.includes(root),suit)
   }else if(limb.userData.original){
    limb.material=limb.userData.original.material
    uv.copy(limb.userData.original.uv);uv.needsUpdate=true
   }
  }
 }
 const curls=guitar.mesh(model,musicianModel.curls)
 make(curls,new T.TorusGeometry(.014,.003,6,20),dark,.1,-.047,-.019)
 const parted=guitar.mesh(model,malyiModel.hair)
 const cuts={0:parted,5:guitar.mesh(model,rolePhotos.yarik.hair),6:curls,
  7:guitar.mesh(model,rolePhotos.guitarist.hair),8:guitar.mesh(model,rolePhotos.nikita.hair)}
 runnerFaces.hats.push(cap,bandana)
 runnerFaces.hair=new Set([...Object.values(cuts),locks,cap,bandana,blond,...runnerFaces.hats])
 const portraits={yoda:3,evgeniy:4,yarik:5,maksim:6,guitarist:7,nikita:8,bogdan:9}
 const lookFor=(id,i)=>id==='bogdanchik'?i:portraits[id]??-1
 runnerFaces.friend=(id,i)=>{
  const look=lookFor(id,i)
  const parts=[faces[look]]
  if(cuts[look])parts.push(cuts[look])
  else if(look<3)parts.push(blond,look===1?cap:bandana)
  return parts
 }
 return function(id,i){
  const look=lookFor(id,i)
  model.visible=look>=0
  const suit=suits[id]
  body.visible=model.visible&&!suit
  for(const cut of Object.values(cuts))cut.visible=cut===cuts[look]
  for(const panel of jacket)panel.visible=!!suit
  collar.visible=model.visible||!!suit
  if(suit){
   jacket[0].material=suit.front
   jacket[1].material=suit.back
   kit.bag.visible=kit.belt.visible=false
   wardrobe[i].coat.visible=wardrobe[i].collar.visible=false
   for(const sleeve of sleeves)stripe(sleeve,true,suit)
   for(const leg of limbs)stripe(leg,false,suit)
  }
  if(!model.visible)return
  original.visible=locks.visible=glasses.visible=kit.bag.visible=kit.belt.visible=false
  wardrobe[i].coat.visible=wardrobe[i].collar.visible=false
  faces.forEach((face,j)=>face.visible=j===look)
  bandana.visible=look===2
  cap.visible=look===1;blond.visible=look===1||look===2
  if(suit)return
  body.material=shirts[look]
  for(const sleeve of sleeves){
   if(look===7){sleeve.material=[flesh,flesh];continue}
   sleeve.material=[shirts[look],look===0||look===2||look===6?flesh:shirts[look]]
   const {position,uv}=sleeve.geometry.attributes
   for(let j=0;j<uv.count;j++)uv.setXY(j,.01,.9+position.getY(j)/.7)
   uv.needsUpdate=true
  }
 }
})()
