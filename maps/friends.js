// Additional heroes share the game's skeleton, but have their own face UVs.
const friendLook=(()=>{
 const original=head.children.find(o=>o.material===portrait)
 const model=group(head,0,0,0)
 const blond=group(model,0,0,0),cap=group(model,0,0,0)
 // Eye centre, horizontal radius on either side, chin and crown in texture space.
 const landmarks=[
  [.505,.51,.288,.288,.951,.015],
  [.62,.56,.47,.29,.965,.025],
  [.52,.485,.391,.391,.976,.015],
  [.508,.38,.32,.32,.908,.01],
  [.505,.435,.301,.301,.978,.015],
  [.509,.464,.32,.32,.963,.014],
  [.509,.47,.304,.304,.965,.018],
  [.5,.5,.34,.34,.94,.045]
 ]
 const faces=[...bogdanchikFaces,yodaFace,evgeniyFace,yarikFace,maksimFace,guitaristModel.face].map((src,i)=>{
  const [x,eye,left,right,chin,top]=landmarks[i]
  const mat=portraitSurface(photo(src),i===5,i===5?'yarik':i>=3?'friend':'blond')
  mat.customProgramCacheKey=()=> i===5?'yarikFace':i>=3?'friendFace':'blondFace'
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
  }else if(i===5){
   // Small branching tattoo on the right ribs, above the black waistband.
   ctx.fillStyle='#18191c';ctx.fillRect(0,438,512,74)
   const shade=ctx.createLinearGradient(0,0,0,424)
   shade.addColorStop(0,'#aa745b');shade.addColorStop(.24,'#d0997d')
   shade.addColorStop(.55,'#c38b6d');shade.addColorStop(1,'#af795e')
   ctx.fillStyle=shade;ctx.fillRect(0,0,512,438)
   ctx.strokeStyle='#8c5a485e';ctx.lineWidth=4
   ctx.stroke(new Path2D('M155 45 Q220 48 245 61 M357 45 Q292 48 267 61 M256 67 L256 152 M247 378 q9 5 18 2'))
   ctx.save();ctx.translate(24,0)
   ctx.strokeStyle='#483638';ctx.lineWidth=3
   ctx.stroke(new Path2D('M143 239l19 -11 18 5 16 -9 12 4 13 -7M165 231l-6 14 9 10m12 -22 5 15 14 8m-7 -30-6 -15 12 -5m-35 22-6 -16'))
   ctx.fillStyle='#812b33';ctx.beginPath();ctx.ellipse(181,230,9,4,0,0,Math.PI*2);ctx.fill();ctx.restore()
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
 const shirts=landmarks.map((_,i)=>shirt(i))
 const torso=sections(hero,garmentRows,shirts[0],(y,u,v)=>[v>0?.5+.49*u*Math.min(1,(1.498-y)*15):.01,1-(1.498-y)/.7])
 torso.position.y=-.889
 const body=drapeTorso(skinTorso(torso,pelvis,spine))
 const collar=group(spine,0,-.889,0)
 sections(collar,[[1.452,.117,.103],[1.493,.089,.08],[1.505,.071,.066]],dark)
 // Shade the fabric in its rest pose. No moving specular highlights,
 // shadow-map shimmer or high-frequency bump texture on the yellow panels.
 function raincoat(color,map=null){
  const mat=new T.MeshBasicMaterial({color,map,side:T.DoubleSide})
  mat.onBeforeCompile=shader=>{
   shader.vertexShader='varying float fabricShade;\n'+shader.vertexShader.replace('#include <begin_vertex>',`
    #include <begin_vertex>
    fabricShade=.61+.28*normal.y+.105*normal.x+.17*abs(normal.z);
   `)
   shader.fragmentShader='varying float fabricShade;\n'+shader.fragmentShader.replace('#include <color_fragment>',`
    #include <color_fragment>
    diffuseColor.rgb*=fabricShade;
   `)
  }
  return mat
 }
 const yellow=raincoat(0xffcc00)
 const print=document.createElement('canvas')
 print.width=print.height=512
 const ink=print.getContext('2d')
 ink.fillStyle='#ffcb04';ink.fillRect(0,0,512,512)
 ink.fillStyle='#e7ae09'
 for(const x of [0,494])ink.fillRect(x,0,18,512)
 for(let y=42;y<512;y+=71){
  ink.fillStyle='#fff4c9'
  ink.beginPath();ink.arc(9,y,5,0,2*Math.PI);ink.fill()
 }
 ink.fillStyle='#191920';ink.fillRect(190,122,132,46)
 ink.fillStyle='#ff314a';ink.beginPath();ink.arc(211,145,10,0,2*Math.PI);ink.fill()
 ink.fillStyle='#ffffff';ink.font='900 36px Arial';ink.fillText('LIVE',229,158,84)
 const printMap=new T.CanvasTexture(print)
 printMap.colorSpace=T.SRGBColorSpace;printMap.anisotropy=4
 const vinyl=raincoat(0xffffff,printMap)
 const rows=[[.61,.251,.211,.041],[.67,.244,.203,.033],[.73,.233,.192,.022],[.77,.224,.19,.011],
  ...garmentRows.map(([y,w,d])=>[y,w+.019,d+.023+.018*(1-T.MathUtils.smoothstep(y,.82,1.04))])]
 const shell=sections(hero,rows,vinyl,(y,u,v)=>[.5-Math.atan2(u,-v)/(1.62*Math.PI),(y-.61)/.888],
  (y,u,v,z)=>z+.006*Math.sin(16*u+3*y)*v,.81)
 // Flare the open front around the thighs, leaving the back continuous.
 const pos=shell.geometry.attributes.position
 for(let i=0;i<pos.count;i++){
  const flare=1-T.MathUtils.smoothstep(pos.getY(i),.61,.94)
  const front=1-T.MathUtils.smoothstep(pos.getZ(i),-.13,.015)
  pos.setX(i,pos.getX(i)*(1+.52*flare*front))
 }
 shell.geometry.computeVertexNormals()
 shell.position.y=-.889
 const coat=drapeTorso(skinTorso(shell,pelvis,spine))
 const hood=group(spine,0,-.889,0)
 sections(hood,[[1.287,.078,.042,.127],[1.395,.16,.09,.095],[1.482,.146,.119,.047],[1.532,.111,.095,.03],[1.51,.092,.087,.021]],yellow,null,null,.73)
 const curls=guitar.mesh(model,musicianModel.curls)
 make(curls,new T.TorusGeometry(.014,.003,6,20),dark,.1,-.047,-.019)
 const shortCurls=guitar.mesh(model,guitaristModel.locks)
 runnerFaces.hats.push(cap,bandana)
 runnerFaces.hair=new Set([locks,cap,bandana,blond,curls,shortCurls,...runnerFaces.hats])
 const portraits={yoda:3,evgeniy:4,yarik:5,maksim:6,guitarist:7}
 const lookFor=(id,i)=>id==='bogdanchik'?i:portraits[id]??-1
 runnerFaces.friend=(id,i)=>{
  const look=lookFor(id,i)
  const parts=[faces[look]]
  if(look===7)parts.push(shortCurls)
  if(look===6)parts.push(curls)
  if(look<3)parts.push(blond,look===1?cap:bandana)
  return parts
 }
 return function(id,i){
  const look=lookFor(id,i)
  model.visible=body.visible=look>=0
  shortCurls.visible=look===7
  curls.visible=look===6
  coat.visible=hood.visible=look===5
  collar.visible=model.visible&&!coat.visible
  if(!model.visible)return
  original.visible=locks.visible=glasses.visible=kit.bag.visible=kit.belt.visible=false
  wardrobe[i].coat.visible=wardrobe[i].collar.visible=false
  faces.forEach((face,j)=>face.visible=j===look)
  bandana.visible=look===0||look===2
  cap.visible=look===1;blond.visible=id==='bogdanchik'
  body.material=shirts[look]
  for(const sleeve of sleeves){
   if(look===7){sleeve.material=[flesh,flesh];continue}
   if(look===5){sleeve.material=[yellow,yellow];continue}
   sleeve.material=[shirts[look],look===0||look===2||look===6?flesh:shirts[look]]
   const {position,uv}=sleeve.geometry.attributes
   for(let j=0;j<uv.count;j++)uv.setXY(j,.01,.9+position.getY(j)/.7)
   uv.needsUpdate=true
  }
 }
})()
