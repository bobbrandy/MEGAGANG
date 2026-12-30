// Portrait tile, outerwear, trousers, height, walking pace.
const streetTypes={
 alt:[0,0x16141c,0x302336,.94,1.08],
 vape:[1,0x3e867d,0x272935,.92,1.12],
 rocker:[2,0x272325,0x3c4656,1.04,1],
 office:[3,0xb7cfe0,0x293449,1,1.05],
 shawarma:[4,0xc17b35,0x313442,1,.97],
 grandma:[5,0x774762,0x3c3043,.91,.82],
 dealer:[6,0x254437,0x29272b,1,1.09],
 addict:[7,0x76685a,0x48515a,.98,1.12],
 natasha:[8,0xb09874,0x503c36,1.24,1]
}
const crowdMap=portraitSurface(photo(crowdFaces),true)
const natashaMap=cloth(0xffffff,photo(natashaFace))
function crowdUV(kind,y,u,w){
 if(kind==='alt')return [(96+u*w*896)/192,1-T.MathUtils.clamp((123-(y-.014)*903)/280,.026,.964)]
 if(kind==='natasha')return [(81+u*w*323)/225,1-(70-y*286-u*2)/204]
 const tile=streetTypes[kind][0],v=T.MathUtils.clamp(.42-y*4.45,.025,.974)
 return [(tile%3+.5+u*w*5.05)/3,1-(Math.floor(tile/3)+v)/3]
}
function streetCostume(kind,chest,head,hands){
 if(kind==='alt'){altAccessories(chest,head);return}
 const [tile]=streetTypes[kind]
 const hair=fabric([0x60205c,0xceb885,0x38241e,0x39271f,0x241815,0xaca098,0x241b1b,0x533627,0x62382b][tile])
 const boss=kind==='natasha',granny=kind==='grandma'
 const hand=hands[1],metal=cloth(0xcabda4),black=cloth(0x17181c)
 const length=[.17,.03,.32,.045,.045,.08,.037,.067,.144][tile]
 sections(head,[[-length,.11,.11,-.028],[.018,.105,.118],[.082,.098,.114],[.12,.071,.089],[.144,.003,.004]],hair)
 // Shape the hairline, keeping the longer side locks behind the cheeks.
 const scalp=head.children.at(-1),pos=scalp.geometry.attributes.position
 for(let k=0;k<pos.count;k++){
  const z=pos.getZ(k),x=pos.getX(k),y=pos.getY(k)
  const front=T.MathUtils.smoothstep(z,.019,.082)
  const floor=(boss?.054:.082)+.005*Math.sin(x*271)
  pos.setY(k,y+front*Math.max(0,floor-y))
 }
 scalp.geometry.computeVertexNormals();scalp.material.side=T.DoubleSide
 if(granny)oval(head,hair,0,.082,-.096,.076,.069,.076)
 if(kind==='rocker'||kind==='alt'){
  for(const s of [-1,1])for(let i=0;i<5;i++){
   const k=group(head,s*(.092+.007*Math.sin(i)),.057,.042-.031*i)
   oval(k,hair,0,-length*.52,0,.025,length*.72,.038).rotation.z=s*.11
  }
  sections(chest,[[.558,.133,.119],[.598,.118,.112]],black)
  const chain=make(chest,new T.TorusGeometry(.098,.004,6,24),metal,0,.511,.083)
  chain.scale.y=1.28
  part(chest,0,.379,.165,.035,.054,.009,kind==='alt'?0xdf7ecf:0xd9d3bb)
 }
 if(boss||granny){
  const frames=cloth(boss?0x341311:0x735538)
  for(const s of [-1,1]){
   const ring=make(head,new T.TorusGeometry(.036,.004,7,28),frames,s*.041,.014,.108)
   ring.scale.y=.77;ring.rotation.y=s*.23
   if(boss)oval(head,cloth(0x921e19),s*.041,.014,.108,.035,.027,.006).rotation.y=s*.23
  }
  part(head,0,.023,.113,.023,.005,.006,0x35222a)
  const handbag=group(hands[0],0,0,0)
  make(handbag,new T.TorusGeometry(.073,.008,6,24),black,0,.076,0)
  part(handbag,0,.198,0,.232,.17,.104,boss?0x953731:0x51352c)
  part(handbag,0,.197,-.054,.046,.026,.008,0xe3b752)
  if(boss){
   sections(chest,[[.45,.201,.154],[.568,.163,.124],[.637,.092,.098]],fabric(0xb31e53))
   part(hand,0,-.095,-.018,.008,.18,.008,0xf6e8cd)
   part(hand,0,-.179,-.018,.009,.021,.009,0xe06b39)
  }else{
   sections(chest,[[.488,.219,.149],[.554,.208,.161],[.655,.096,.098]],fabric(0x8974a7))
   part(hand,.04,.02,0,.022,.78,.024,0x6a462c)
  }
 }
 if(kind==='office'){
  sections(chest,[[.09,.025,.012,.144],[.13,.041,.013,.148],[.43,.026,.013,.155],[.54,.017,.013,.13],[.571,.036,.012,.122]],fabric(0x7d263c))
  part(hand,0,-.047,-.034,.095,.189,.016,0x9799a8)
  for(const [x,y] of [[-.028,-.12],[0,-.104],[-.028,-.089]])oval(hand,black,x,y,-.047,.012,.012,.006)
  part(hand,0,-.047,-.025,.089,.178,.004,0x73c7eb)
 }
 if(kind==='vape'){
  part(hand,0,-.039,-.026,.041,.141,.032,0x985aff)
  part(hand,0,-.117,-.026,.024,.027,.02,0x19191c)
  part(hand,0,-.08,-.044,.023,.007,.004,0x75edff)
 }
 if(kind==='shawarma'){
  const wrap=group(hand,0,0,0)
  make(wrap,new T.CylinderGeometry(.047,.063,.307,18),cloth(0xe4b66e),0,-.056,0)
  make(wrap,new T.CylinderGeometry(.051,.061,.159,18),cloth(0xf1e8ce),0,.017,0)
  for(let i=0;i<9;i++)oval(wrap,cloth([0x76903a,0xc54c29,0x82421e][i%3]),.037*Math.sin(i*2.4),-.214,.037*Math.cos(i*2.4),.026,.02,.023)
  sections(chest,[[-.081,.225,.173],[.066,.202,.16],[.27,.188,.146]],fabric(0xe1d6b7))
 }
 if(kind==='dealer'||kind==='addict'||kind==='vape'){
  sections(chest,[[.371,.123,.082,-.098],[.53,.219,.147,-.046],[.641,.156,.141,-.021]],fabric(kind==='vape'?0x375058:0x323132),null,null,.7).rotation.y=Math.PI
  if(kind==='dealer'){
   part(chest,0,.31,.152,.39,.043,.023,0x19191e).rotation.z=.62
   part(chest,-.08,.244,.157,.211,.132,.068,0x202026)
   part(chest,-.08,.267,.193,.18,.007,.005,0xb3a38b)
   part(hand,0,-.057,0,.145,.096,.029,0x899967)
   part(hand,0,-.057,0,.035,.1,.034,0xe2dac0)
  }
  if(kind==='addict')for(const s of [-1,1])part(chest,s*.108,.357,.132,.073,.082,.01,0x484338).rotation.z=s*.21
 }
}

const altPortrait=cloth(0xffefe9,photo(altFace))
altPortrait.bumpMap=null;altPortrait.roughness=.91
const altProfile=[[-.076,.164,.122],[-.045,.173,.13],[.019,.175,.132],[.084,.159,.12],[.15,.128,.097],[.22,.119,.092],[.244,.122,.094],[.248,.135,.105],[.32,.143,.112],[.393,.162,.137],[.458,.169,.124],[.515,.16,.101],[.548,.147,.089],[.592,.068,.07]]
const altTopShader=`
 float h=clothPoint.y;
 if(h>.046+width*.29&&h<.246){
  diffuseColor.rgb=vec3(.76,.49,.42)*(.91+.065*cos((h-.15)*24.));
  if(clothPoint.z>0.)diffuseColor.rgb*=1.-.56*exp(-width*230.-abs(h-.135)*160.);
 }
 if(h<.056+width*.29)diffuseColor.rgb=vec3(.014,.012,.02);
 if(h>.25&&clothPoint.z>.06){
  vec2 q=vec2(width,h-.421);
  float wings=length((q-vec2(.036,.011+q.x*.42))*vec2(.8,1.4));
  float motif=1.-smoothstep(.021,.024,wings);
  motif+=1.-smoothstep(.012,.016,length(q-vec2(.023,-.01)));
  diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.66,.62,.68),motif*(.6+.35*sin(q.x*287.+q.y*160.)));
 }
`
function altLimb(leg){
 const mat=fabric(0x14131a)
 mat.customProgramCacheKey=()=>leg?'stripedSocks':'shortSleeve'
 mat.onBeforeCompile=s=>{
  s.vertexShader='varying vec3 localLimb;\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nlocalLimb=position;')
  s.fragmentShader='varying vec3 localLimb;\n'+s.fragmentShader.replace('#include <map_fragment>',`#include <map_fragment>
  float d=-localLimb.y;
  if(${leg?'d>.097&&d<.445':'d>.109'})diffuseColor.rgb=vec3(.74,.46,.39)*(.94+.05*cos(d*23.));
  ${leg?`
   if(abs(d-.471)<.007||abs(d-.495)<.005)diffuseColor.rgb=vec3(.73,.72,.69);
   vec2 ink=vec2(localLimb.x,d-.235);
   float star=length(ink)-.026-.008*cos(5.*atan(ink.y,ink.x));
   if(localLimb.z>.038&&(abs(star)<.002||abs(d-.319)<.003||abs(d-.33)<.0015))
    diffuseColor.rgb*=.16;
  `:''}`)
 }
 return mat
}
const altLeg=altLimb(true),altArm=altLimb(false)
function platformBoot(ankle){
 const sole=cloth(0x101016)
 const root=ankle.children.at(-1)
 root.scale.set(1.13,1.23,1.055);root.position.y=.018
 sections(ankle,[[-.071,.075,.161,.056],[-.055,.079,.164,.056],[-.018,.079,.164,.056],[-.011,.073,.156,.056]],sole)
 sections(ankle,[[.014,.068,.078],[.09,.064,.067],[.133,.068,.072],[.14,.065,.069]],sole)
 for(let i=0;i<4;i++)part(ankle,0,.063+i*.019,.067,.067,.005,.006,0x66636a).rotation.z=i%2?.13:-.13
}
function altAccessories(chest,head){
 const hair=fabric(0x111017),shine=fabric(0x1d1922)
 hair.side=T.DoubleSide
 sections(head,[[.066,.099,.098],[.094,.097,.113],[.123,.067,.084],[.143,.027,.039],[.146,.001,.002]],hair)
 const back=group(head,0,0,0)
 back.rotation.y=Math.PI
 sections(back,[[-.468,.093,.069,.083],[-.337,.148,.104,.082],[-.154,.121,.109,.037],[.012,.108,.122],[.078,.102,.116]],hair,null,null,.56)
 function lock(points,r,mat){
  const curve=new T.CatmullRomCurve3(points.map(x=>new V(...x)))
  const g=new T.TubeGeometry(curve,22,r,7),p=g.attributes.position
  for(let i=0;i<p.count;i++){
   const t=Math.floor(i/8)/22,c=curve.getPointAt(t)
   const f=1-.97*T.MathUtils.smoothstep(t,.61,1)
   p.setXYZ(i,c.x+(p.getX(i)-c.x)*f,c.y+(p.getY(i)-c.y)*f,c.z+(p.getZ(i)-c.z)*f)
  }
  g.computeVertexNormals();make(head,g,mat)

 }
 for(const s of [-1,1]){
  const ear=group(head,.084*s,.102,-.019)
  ear.rotation.z=-s*.39
  sections(ear,[[-.036,.058,.041],[.018,.05,.034],[.057,.029,.021],[.096,.002,.001]],hair)
  make(ear,new T.ConeGeometry(.035,.089,3),fabric(0x4e3848),0,.017,.024)
  for(let i=0;i<8;i++){
   const k=i*.006
   lock([[s*.055,.105,.05],[s*(.082+k*.45),.039,.061-k],[s*(.085+k*.51),-.071,.062-k],[s*(.101+k),-.195,.113-k],[s*(.081+k*1.3),-.302-k,.138-k],[s*(.081+k),-.378-.014*i,.159-k]],.009+i*.001,i%4?hair:shine)
  }
 }
 for(let i=0;i<7;i++)lock([[-.034+i*.009,.123,.051],[-.025+i*.009,.088,.092],[.001+i*.01,.055,.107],[.033+i*.008,.047,.09]],.007,i%3?hair:shine)
 sections(chest,[[.586,.079,.079,.024],[.616,.076,.077,.024]],hair)
 make(chest,new T.TorusGeometry(.026,.003,6,24),cloth(0xbcbcc2),0,.572,.106)
}
