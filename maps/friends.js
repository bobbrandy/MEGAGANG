const runnerFaces={hats:[]}
// Additional heroes share the game's skeleton, but have their own face UVs.
const friendLook=(()=>{
 const original=head.children.find(o=>o.material===portrait)
 const model=group(head,0,0,0)
 const portraits={bogdanchik:0,yoda:3,evgeniy:4,yarik:5,maksim:6,guitarist:7,nikita:8,bogdan:9}
 const faces=[],expressions={}
 for(const [id,i] of Object.entries(portraits)){
  const src=rolePhotos[id]?.face??(id==='yoda'?yodaFace:maksimFace)
  const [x,eye,left,right,chin,top]=i===3?[.508,.38,.32,.32,.908,.01]:
    i===6?[.509,.47,.304,.304,.965,.018]:[.5,.5,.5,.5,1,0]
  const actor=id==='nikita'?'blond':'friend'
  const mat=portraitSurface(photo(src),false,actor)
  mat.customProgramCacheKey=()=>actor+'Face'
  if(rolePhotos[id+'Hit']){
   const hit=portraitSurface(photo(rolePhotos[id+'Hit'].face),false,actor)
   hit.customProgramCacheKey=mat.customProgramCacheKey
   expressions[id]=[mat,hit]
  }
  faces[i]=sections(model,rings,mat,(y,u,v,j)=>{
   const width=Math.min(1,rings[j][1]*10)
   return [x+width*u*(u<0?left:right),1-eye+y*(y<0?(chin-eye)/.125:(eye-top)/.135)]
  },(y,u,v,z)=>v<=0?z:z-facialRelief(u*.098,y)-.021*u*u*v)
 }
 runnerFaces.react=(id,hurt,face=faces[portraits[id]])=>{
  if(expressions[id]&&face)face.material=expressions[id][hurt?1:0]
 }
 const dark=fabric(0x161724)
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
 const shirts=Array.from({length:8},(_,i)=>shirt(i))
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
 const cuts={6:curls}
 for(const [id,i] of Object.entries(portraits)){
  if(rolePhotos[id])cuts[i]=guitar.mesh(model,rolePhotos[id].hair)
 }
 runnerFaces.hats.push(cuts[5])
 runnerFaces.hair=new Set(Object.values(cuts))
 runnerFaces.friend=id=>{
  const look=portraits[id]
  return cuts[look]?[faces[look],cuts[look]]:[faces[look]]
 }
 return function(id,i){
  const look=portraits[id]
  runnerFaces.react(id,false)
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
