// The face atlas is aligned to the eye line. Keep the existing ear and neck rig.
const runnerFaces={}
const bogdanLook=(()=>{
 const original=head.children.find(o=>o.material===portrait)
 const model=group(head,0,0,0)
 const skinMat=portraitSurface(photo(bogdanFace),true,'bogdan')
 const shader=skinMat.onBeforeCompile
 skinMat.customProgramCacheKey=()=> 'bogdanStubble'
 skinMat.onBeforeCompile=s=>{
  shader(s)
  s.vertexShader=s.vertexShader.replace('localHead=position*vec3(1.,1.,1.)','localHead=position*vec3(1.,1.,-1.)')
  s.fragmentShader=s.fragmentShader.replace('diffuseColor.rgb=mix(diffuseColor.rgb,scalp,mask);',`
    float edge=.018-.42*max(p.y-.018,0.)+.006*sin(63.*p.y);
    float back=1.-smoothstep(edge-.039,edge+.028,p.z);
    float nape=1.-smoothstep(-.083,-.033,p.y+.13*abs(p.x));
    float crown=smoothstep(.062,.134,p.y+.28*p.z);
    vec3 buzz=texture2D(hairSheet,atlasUV).rgb;
    vec3 stubble=mix(buzz*.52,vec3(.41,.235,.19)+buzz*.38,crown*.86);
    stubble=mix(stubble,vec3(.31,.168,.113),nape*(1.-smoothstep(-.02,.024,p.z)));
    mask=max(back,crown*.72);
    diffuseColor.rgb=mix(diffuseColor.rgb,stubble,mask);`)
 }
 const shape=rings.map(([y,w,d,z])=>{
  const jaw=T.MathUtils.smoothstep(-y,.066,.125)
  const chin=T.MathUtils.smoothstep(-y,.1,.125)
  return [y-.016*jaw,w*(1+.12*jaw),d+.009*jaw-.014*chin,z+.008*chin]
 })
 sections(model,shape,skinMat,(y,u,v,j)=>{
  const row=123-y*(y>0?868:1020)
  const width=Math.min(shape[j][1]*930,92*Math.sqrt(Math.max(0,1-((row-140)/139)**2)))
  return [(96+u*width)/192,1-row/280]
 },(y,u,v,z)=>v>0?z-facialRelief(u*.098,y)-.015*u*u*v:z)
 const cap=group(model,0,0,0),hat=group(model,0,0,0)
 sections(cap,[[.045,.109,.118],[.075,.111,.12],[.115,.096,.105],[.14,.067,.071],[.151,.002,.003]],fabric(0xe4ddca))
 oval(cap,fabric(0xab622c),0,.05,-.119,.104,.006,.081).rotation.x=.1
 const knit=fabric(0x932839)
 sections(hat,[[.032,.109,.115],[.042,.115,.119],[.089,.115,.123],[.121,.104,.115],[.153,.068,.084],[.167,.003,.004]],knit)
 sections(hat,[[.034,.112,.12],[.038,.117,.123],[.077,.118,.126],[.081,.115,.122]],knit)
 // Each triangle belongs to exactly one atlas tile, even at the side seams.
 const atlas=photo(bogdanWardrobe)
 const materials=[.49,.89,.92].map(roughness=>new T.MeshStandardMaterial({
  map:atlas,bumpMap:atlas,bumpScale:.0018,roughness,emissiveMap:atlas,emissive:0x343032
 }))
 const rows=[]
 for(let j=1;j<torsoRows.length;j++){
  const a=torsoRows[j-1],b=torsoRows[j]
  const steps=Math.ceil((b[0]-a[0])/.009)
  for(let k=0;k<steps;k++)rows.push(a.map((x,i)=>T.MathUtils.lerp(x,b[i],k/steps)))
 }
 rows.push(torsoRows.at(-1))
 const torso=sections(hero,rows,materials[0],null,(y,u,v,z)=>{
  const wave=Math.sin(y*76+u*4+Math.sin(7*u))+.58*Math.sin(y*121-u*5)
  return z+v*(.0045*wave*Math.exp(-((y-1.06)**2)/.052)-.007)
 })
 const geo=torso.geometry.toNonIndexed()
 torso.geometry.dispose();torso.geometry=geo
 const {position,uv}=geo.attributes
 for(let k=0;k<position.count;k+=3){
  const rear=position.getZ(k)+position.getZ(k+1)+position.getZ(k+2)>0
  for(let j=k;j<k+3;j++){
   const y=position.getY(j),x=position.getX(j)
   const scale=T.MathUtils.lerp(.17,.218,T.MathUtils.smoothstep(y,1.14,1.43))
   const t=(1.498-y)/.693
   const u=T.MathUtils.clamp(x/scale,-1,1)*(rear?1:-1)
   uv.setXY(j,(.5+.431*u)/3,1-((rear?1:0)+.012+.974*t)/2)
  }
 }
 const baseUV=uv.array.slice()
 torso.position.y=-.889
 const body=drapeTorso(skinTorso(torso,pelvis,spine),.75)
 const trims=[0,1,2].map(()=>group(spine,0,-.889,0))
 const black=fabric(0x28272a)
 const collarRows=[[1.426,.124,.108,.012],[1.468,.105,.093,.009],[1.509,.088,.083,.006],[1.513,.077,.074,.006],[1.47,.062,.059,.006]]
 sections(trims[0],collarRows,cloth(0x29272a),null,null,.69)
 sections(trims[1],collarRows,fabric(0x60262a),null,null,.67)
 sections(trims[2],[[1.27,.05,.035,.134],[1.34,.126,.068,.12],[1.43,.166,.101,.092],[1.483,.153,.12,.064],[1.51,.131,.115,.045],[1.49,.082,.088,.028]],black,null,null,.74)
 function seam(parent,points,r,mat){
  make(parent,new T.TubeGeometry(new T.CatmullRomCurve3(points.map(p=>new V(...p))),18,r,5),mat)
 }
 const stitch=fabric(0xbab59f)
 for(let j=0;j<6;j++){
  const a=j*Math.PI/3
  seam(cap,[[.045,.109,.118],[.075,.111,.12],[.115,.096,.105],[.14,.067,.071],[.151,.002,.003]].map(([y,w,d])=>[w*Math.sin(a),y,-d*Math.cos(a)]),.0014,stitch)
 }
 oval(cap,stitch,0,.152,0,.01,.005,.01)
 const patch=make(cap,new T.PlaneGeometry(.046,.025),fabric(0xb78d63),0,.076,-.121)
 patch.rotation.y=Math.PI
 const rib=fabric(0x76222d)
 // Repeat one stitch around the elliptical cuff in one render pass.
 const stitchPath=new T.CatmullRomCurve3([new V(0,.039,.123),new V(0,.058,.125),new V(0,.077,.126)])
 const ribs=new T.InstancedMesh(new T.TubeGeometry(stitchPath,4,.00125,5),rib,110)
 for(let j=0;j<ribs.count;j++){
  const transform=new T.Matrix4().makeScale(.945,1,1)
  ribs.setMatrixAt(j,transform.multiply(new T.Matrix4().makeRotationY(2*Math.PI*j/ribs.count)))
 }
 hat.add(ribs)
 // Short, tapered whiskers follow the projected jaw and leave the lips clear.
 runnerFaces.hats=[cap,hat]
 runnerFaces.bogdan=i=>model.children.filter(part=>part!==cap&&part!==hat||part===[cap,hat][i])
 const whiskers=[],colors=[]
 let seed=371
 const rand=()=>((seed=seed*16807%2147483647)/2147483647)
 for(let k=0;k<4500;k++){
  const j=3+Math.floor(rand()*26),[y,w,d,z]=shape[j]
  const a=(rand()-.5)*3.4,u=Math.sin(a),v=Math.cos(a)
  if(y>-.086+.054*Math.abs(u)**3+rand()*.009)continue
  const x=-w*u,b=z-d*v-(v>0?facialRelief(u*.098,y)+.015*u*u*v:0)
  const l=.002+.006*rand(),c=.012+.066*rand()**3
  whiskers.push(x,y,b,x+x*l*.29+(rand()-.5)*.003,y-l,b-v*.003)
  colors.push(c,c*.65,c*.49,c*.7,c*.47,c*.41)
 }
 const hairGeo=new T.BufferGeometry()
 hairGeo.setAttribute('position',new T.Float32BufferAttribute(whiskers,3))
 hairGeo.setAttribute('color',new T.Float32BufferAttribute(colors,3))
 model.add(new T.LineSegments(hairGeo,new T.LineBasicMaterial({vertexColors:true,transparent:true,opacity:.32,depthWrite:false})))
 return function(active,i,customSuit=false){
  original.visible=locks.visible=!active
  model.visible=active
  body.visible=active&&!customSuit
  cap.visible=i===0;hat.visible=i===1
  trims.forEach((g,j)=>g.visible=body.visible&&j===i)
  if(!active)return
  glasses.visible=false
  wardrobe[i].coat.visible=wardrobe[i].collar.visible=false
  if(customSuit)return
  body.material=materials[i]
  for(let j=0;j<uv.count;j++)uv.setX(j,baseUV[j*2]+i/3)
  uv.needsUpdate=true
  kit.bag.visible=kit.belt.visible=i===1
  for(const sleeve of sleeves){
   const {position,uv}=sleeve.geometry.attributes
   const side=sleeve.userData.side
   sleeve.material=[materials[i],materials[i]]
   for(let j=0;j<uv.count;j++){
    const t=(.065-position.getY(j))/.634
    const a=2*Math.PI*(j%(sleeve.userData.columns+1))/sleeve.userData.columns
    const u=i===1?.49+.157*Math.sin(a):.5+side*(.452+.039*Math.sin(a))
    uv.setXY(j,(i+u)/3,.49-.472*t)
   }
   uv.needsUpdate=true
  }
 }
})()
