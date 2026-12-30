// The two extra heroes share the game's skeleton, but have their own face UVs.
const friendLook=(()=>{
 const original=head.children.find(o=>o.material===portrait)
 const model=group(head,0,0,0)
 const blond=group(model,0,0,0),cap=group(model,0,0,0),party=group(model,0,0,0)
 // Eye centre, horizontal radius on either side, chin and crown in texture space.
 const landmarks=[
  [.505,.51,.288,.288,.951,.015],
  [.62,.56,.47,.29,.965,.025],
  [.52,.485,.391,.391,.976,.015],
  [.508,.38,.32,.32,.908,.01]
 ]
 const faces=[...bogdanchikFaces,yodaFace].map((src,i)=>{
  const [x,eye,left,right,chin,top]=landmarks[i]
  const mat=portraitSurface(photo(src),false,i===3?'friend':'blond')
  mat.customProgramCacheKey=()=> i===3?'friendFace':'blondFace'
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
 for(let k=0;k<720;k++){
  const a=1.15+3.98*k/720
  const shade=new T.Color([0xb38a51,0x886538,0xe3bc76,0xad8750][k%4])
  const length=.11+.075*Math.sin(a/2)**6+.023*Math.sin(75*a)
  let prev
  for(let j=0;j<=10;j++){
   const t=j/10,y=.112-t*length,r=Math.sqrt(1-(Math.max(0,y)/.154)**2)+.023*Math.sin(k)-.07*t*t
   const theta=a+.14*Math.sin(a)*t+.027*Math.sin(7*t+27*a)
   const p=[.109*r*Math.sin(theta),y,-.119*r*Math.cos(theta)+.013*t*t]
   if(prev){strands.push(...prev,...p);colors.push(...shade.toArray(),...shade.toArray())}
   prev=p
  }
 }
 const geo=new T.BufferGeometry()
 geo.setAttribute('position',new T.Float32BufferAttribute(strands,3))
 geo.setAttribute('color',new T.Float32BufferAttribute(colors,3))
 blond.add(new T.LineSegments(geo,new T.LineBasicMaterial({vertexColors:true})))
 const dark=fabric(0x161724)
 sections(cap,[[.048,.11,.119],[.089,.108,.118],[.128,.087,.097],[.153,.051,.056],[.16,.001,.001]],dark)
 oval(cap,dark,0,.047,.125,.103,.007,.08).rotation.x=.14
 oval(cap,dark,0,.161,0,.009,.005,.009)
 const cone=group(party,.012,.104,0)
 cone.rotation.z=-.29
 const gold=new T.MeshStandardMaterial({color:0xffbb39,metalness:.38,roughness:.32})
 const cream=cloth(0xfff9df)
 for(let j=0;j<7;j++){
  make(cone,new T.CylinderGeometry(.012*(6-j),.012*(7-j),.025,40),j%2?gold:cream,0,.025*(j+.5))
 }
 oval(cone,gold,0,.178,0,.012,.012,.012)
 // A single skinned garment with a continuous print across the chest.
 function shirt(i){
  const c=document.createElement('canvas');c.width=c.height=512
  const ctx=c.getContext('2d')
  ctx.fillStyle=['#121528','#303943','#101522','#16151b'][i];ctx.fillRect(0,0,512,512)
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
  }else{
   ctx.fillStyle=i===2?'#b8e889':'#ffb939';ctx.font='bold 80px system-ui'
   ctx.textAlign='center';ctx.fillText(i===2?'GG':'₿',256,153)
  }
  const map=new T.CanvasTexture(c);map.colorSpace=T.SRGBColorSpace;map.anisotropy=4
  return cloth(0xffffff,map)
 }
 const shirts=[0,1,2,3].map(shirt)
 const torso=sections(hero,garmentRows,shirts[0],(y,u,v)=>[v>0?.5+.49*u*Math.min(1,(1.498-y)*15):.01,1-(1.498-y)/.7])
 torso.position.y=-.889
 const body=drapeTorso(skinTorso(torso,pelvis,spine))
 const collar=group(spine,0,-.889,0)
 sections(collar,[[1.452,.117,.103],[1.493,.089,.08],[1.505,.071,.066]],dark)
 return function(index,i){
  model.visible=body.visible=collar.visible=index>=2
  if(!model.visible)return
  original.visible=locks.visible=glasses.visible=kit.bag.visible=kit.belt.visible=false
  wardrobe[i].coat.visible=wardrobe[i].collar.visible=false
  const look=index===3?3:i
  faces.forEach((face,j)=>face.visible=j===look)
  bandana.visible=look===0||look===2
  cap.visible=look===1;party.visible=look===3;blond.visible=!party.visible
  body.material=shirts[look]
  for(const sleeve of sleeves){
   sleeve.material=[shirts[look],look===0||look===2?flesh:shirts[look]]
   const {position,uv}=sleeve.geometry.attributes
   for(let j=0;j<uv.count;j++)uv.setXY(j,.01,.9+position.getY(j)/.7)
   uv.needsUpdate=true
  }
 }
})()
