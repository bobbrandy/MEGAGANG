// Mlynova, 37. The east wall faces the water. Measurements above the
// surveyed outline and the extent of the timber infill are estimates.
function oldMill(edges,h,roof){
 const granite='#796d63',brick='#885848',cap='#514843',iron='#373838'
 millIvy(edges)
 pitchedRoof(284909396,h,roof,edges)
 for(const e of edges){
  const {boxAt:b,l}=e,river=e.dz>.94,short=l<20
  const n=short?3:6,w=l/n
  b(l/2,.095,.46,l+.2,.94,.33,'#544e49')
  for(const [y,height,depth,col] of [[4.13,.14,.26,brick],[h-.53,.28,.32,brick],[h-.3,.14,.49,cap],[h-.12,.2,.6,brick],[h+.11,.13,.83,cap]])
   b(l/2,.12,y,l+.3,height,depth,col)
  for(const t of [.29,l-.29])b(t,.08,h/2,.55,h,.23,brick)
  for(let i=0;i<n;i++){
   const t=w*(i+.5)
   for(let j=0;j<2;j++){
    const y=j?6.24:2.41,blind=!j&&(river||short||i%3===0)
    b(t,.08,y,1.96,2.1,.16,brick)
    b(t,.18,y,1.58,1.83,.08,blind?granite:'#272727')
    b(t,.18,y-1.01,2.08,.16,.41,cap)
    for(let k=-5;k<=5;k++){
     const g=new T.BoxGeometry(.185,.36,.25)
     g.rotateZ(-k*.05)
     const [x,z]=e.at(t+.19*k,.15)
     batch(g,k%2?'#965e45':brick,x,y+1.15-.005*k*k,z,e.A)
    }
    if(!blind){
     const panes=['#354340','#434748','#313a3c','#444d4d','#39454a']
     for(let row=0;row<3;row++)for(let col=-2;col<=2;col++){
      const code=17*i+row*5+col+2+(river?8:0)
      if(code%11===3)continue
      const frame=new T.BoxGeometry(.265,.574,.018).rotateY(.038*Math.sin(code*11))
      const [x,z]=e.at(t+.29*col,.236)
      batch(frame,panes[(code*7+row)%5],x,y+.588*row-.591,z,e.A)
     }
     if((i+Number(short))%4===2){
      for(const sign of [-1,1]){
       const [x,z]=e.at(t,.344)
       batch(new T.BoxGeometry(1.91,.158,.052).rotateZ(sign*.24),sign===1?'#594b3d':'#504239',x,y+sign*.31,z,e.A)
       for(const end of [-1,1])b(t+end*.855,.38,y+sign*(.31+.21*end),.034,.036,.027,iron)
      }
     }
     for(let k=-2;k<=2;k++)b(t+k*.29,.265,y,.048,1.83,.057,iron)
     for(const v of [-.39,.33])b(t,.28,y+v,1.64,.053,.063,'#665a4d')
    }
   }
   if(!short&&i>0){
    const u=i*w
    b(u,.38,3.54,.87,7.08,.94,granite)
    b(u,.55,.69,1.13,1.4,1.31,granite)
    b(u,.47,1.57,1.01,.36,1.13,'#6d6053')
    b(u,.38,7.13,.98,.18,1.09,cap)
    if(river){
     const f=parkFrame(...e.at(u,.51),e.A)
     f.solid(0,0,1.12,1.33)
    }
   }
  }
  if(e.dx>.9){
   b(l/2,.24,1.63,3.12,3.26,.51,brick)
   for(let i=-6;i<=6;i++)b(l/2+i*.203,.53,1.49,.192,2.98,.14,i%3?'#504239':'#594b3d')
   for(const v of [.55,2.41])b(l/2,.62,v,2.74,.083,.061,iron)
  }
 }
}
// A raised walk at the mill and the full weir footbridge.
const millDecks=[]
function millHeight(x,z){
 for(const d of millDecks){
  const t=(x-d.x)*d.dx+(z-d.z)*d.dz
  const r=(x-d.x)*d.dz-(z-d.z)*d.dx
  if(t>=-.12&&t<=d.l+.12&&Math.abs(r)<d.width/2+.12)
   return d.y+(d.crossing ? .68*Math.max(0,t-48)/(d.l-48):0)
 }
 return null
}
function millWalks(){
 const saved=pad
 function deck(x,z,u,v,width,y,rails,crossing=false){
  const l=Math.hypot(u-x,v-z),dx=(u-x)/l,dz=(v-z)/l
  const f=parkFrame(x,z,-Math.atan2(dz,dx))
  millDecks.push({x,z,dx,dz,width,y,l,crossing})
  const path=new Path2D();path.moveTo(x,z);path.lineTo(u,v);bridges.push([path,width])
  if(crossing){
   Object.assign(cityKit,millCrossingSite)
   for(const name of ['millCrossing','millHandrails'])cityPart(name,x,y,z,-Math.atan2(dz,dx))
   for(const sign of rails)f.solid(l/2,sign*(width/2-.075),l,.12)
   return
  }
  pad=y
  f.box(l/2,-.18,0,l+.22,.36,width,'#847e73')
  const n=Math.ceil(l/2.48)
  for(let j=0;j<n;j++){
   const t=(j+.5)*l/n
   if(j%2===0)f.box(t,-1.37,0,.61,2.33,width-.51,'#696561')
   f.box(t,.006,0,.024,.014,width,'#575451')
  }
  for(const sign of rails){
   const r=sign*(width/2-.075)
   f.box(l/2,.036,r,l,.072,.178,'#726e63')
   for(let j=0;j<=n;j++){
    const t=j*l/n
    f.box(t,.55,r,.083,1.1,.085,'#655848')
    f.box(t,.086,r,.213,.036,.164,'#403e39')
    f.box(t,.164,r,.114,.139,.111,'#534f47')
    for(const d of [-1,1])f.box(t+d*.084,.112,r,.023,.023,.025,'#9b9285')
   }
   for(const h of [.37,.71,1.11])f.box(l/2,h,r,l,.072,.077,'#acaa99')
   f.solid(l/2,r,l,.12)
  }
 }
 deck(704.1,952.1,718.49,1080.43,2.66,-11.14,[-1,1],true)
 deck(709.3,950.25,730.35,947.1,2.92,-11.06,[1])
 deck(730.1,947.14,727.74,924.25,3.16,-11.06,[1])
 pad=saved
}

// Tileable rubble stone with irregular courses. A separate relief map keeps
// the joints visible when sunlight runs along the buttresses.
function millStone(){
 const canvas=document.createElement('canvas'),reliefMap=document.createElement('canvas')
 canvas.width=canvas.height=reliefMap.width=reliefMap.height=768
 const c=canvas.getContext('2d'),b=reliefMap.getContext('2d')
 c.fillStyle='#86796c';c.fillRect(0,0,768,768)
 b.fillStyle='#393939';b.fillRect(0,0,768,768)
 let state=284909396
 const random=()=> (state=state*16807%2147483647)/2147483647
 for(let row=0;row<16;row++){
  const n=7+Math.floor(random()*6),step=768/n,offset=random()*step
  let left=offset
  for(let j=0;j<n;j++){
   const right=offset+(j+1)*step+(j===n-1?0:(random()-.5)*step*.52)
   const top=row*48+1,low=top+45
   const path=new Path2D()
   path.moveTo(left+7,top+random()*5)
   path.lineTo(right-8,top+random()*4)
   path.lineTo(right-1,top+9)
   path.lineTo(right-2,low-6)
   path.lineTo(right-6,low)
   path.lineTo(left+5,low-random()*5)
   path.lineTo(left+1,low-8);path.lineTo(left+2,top+8);path.closePath()
   const tone=['#77695b','#867364','#655a54','#9b826b','#675f59','#875d4b','#736761','#756660'][Math.floor(random()*8)]
   for(const ctx of [c,b]){
    ctx.fillStyle=ctx===c?tone:'#b5b5b5'
    ctx.strokeStyle=ctx===c?'#544b45':'#767676'
    ctx.lineWidth=2.2
    for(const x of [0,-768]){
     ctx.save();ctx.translate(x,0);ctx.fill(path);ctx.stroke(path);ctx.restore()
    }
   }
   left=right
  }
 }
 for(const ctx of [c,b]){
  const pixels=ctx.getImageData(0,0,768,768)
  for(let i=0;i<pixels.data.length;i+=4){
   const a=(random()-.5)*(ctx===c?51:20)
   for(let j=0;j<3;j++)pixels.data[i+j]+=a
  }
  ctx.putImageData(pixels,0,0)
 }
 const map=new T.CanvasTexture(canvas),bumpMap=new T.CanvasTexture(reliefMap)
 map.colorSpace=T.SRGBColorSpace
 for(const t of [map,bumpMap]){t.wrapS=t.wrapT=T.RepeatWrapping;t.anisotropy=4}
 for(const m of solids){
  if(m.material.color.getHexString()==='847e73'){
   // Share the bank's world-aligned joint grid across the projecting deck.
   const {position:p,normal:n}=m.geometry.attributes,uv=[]
   for(let j=0;j<p.count;j++){
    const x=p.getX(j),z=p.getZ(j)
    if(Math.abs(n.getY(j))>.6)uv.push(x*.4,(1000-z)*.345)
    else uv.push((x*n.getZ(j)-z*n.getX(j))*.4,p.getY(j)*.345)
   }
   m.geometry.setAttribute('uv',new T.Float32BufferAttribute(uv,2))
   m.material=new T.MeshStandardMaterial({map:surfaces.flags,bumpMap:surfaces.flags,bumpScale:.025,roughness:.81,color:new T.Color(1.05,1.03,1.01)})
   continue
  }
  if(!['796d63','544e49'].includes(m.material.color.getHexString()))continue
  const {position:p,normal:n}=m.geometry.attributes,uv=[]
  for(let i=0;i<p.count;i++){
   const x=p.getX(i),z=p.getZ(i)
   uv.push((x*n.getZ(i)-z*n.getX(i)+x*Math.abs(n.getY(i)))/5.7,(Math.abs(n.getY(i))>.6?z:p.getY(i))/5.7)
  }
  m.geometry.setAttribute('uv',new T.Float32BufferAttribute(uv,2))
  m.material=new T.MeshStandardMaterial({map,bumpMap,bumpScale:.043,roughness:.93})
  m.material.onBeforeCompile=s=>{
   s.uniforms.seepage={value:surfaces.drain}
   s.uniforms.lichen={value:surfaces.turf}
   s.uniforms.joints={value:bumpMap}
   s.vertexShader='varying vec3 millPos;\n'+s.vertexShader.replace('#include <begin_vertex>',`#include <begin_vertex>
    millPos=position;`)
   s.fragmentShader='varying vec3 millPos; uniform sampler2D seepage,lichen,joints;\n'+s.fragmentShader.replace('#include <map_fragment>',`#include <map_fragment>
    vec2 place=millPos.xz+vec2(.34,.81)*millPos.y;
    float wash=texture2D(seepage,place*.19).r;
    float run=texture2D(seepage,vMapUv*vec2(2.4,.31)).r;
    float cracks=1.-texture2D(joints,vMapUv).r;
    vec3 growth=texture2D(lichen,vMapUv*2.6).rgb;
    float foot=1.-smoothstep(.21,2.21,millPos.y+10.73+2.55*(wash-.5)+1.2*(run-.5));
    float moisture=.56*wash+.38*run+.23*cracks+.22*foot-.069;
    float moss=smoothstep(.704,.86,moisture+.35*growth.g);
    diffuseColor.rgb*=clamp(.65+.74*wash+.33*run-.43*foot,.34,1.34);
    diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.019,.028,.009)+growth*vec3(.34,.55,.21),moss*.87);
   `)
  }
 }
}

// Remains on Zamkova and the unfinished L-shaped block north of the mill.
// The outlines follow the map. Broken parapets and slab heights are estimates.
function millQuarter(id,edges,h,roof){
 const steel='#645548',cement='#a8a095'
 if(id===284906178){
  for(const {boxAt:b,l,at} of edges){
   const n=Math.ceil(l/1.8),w=l/n
   for(let j=0;j<n;j++){
    const t=w*(j+.5),[x,z]=at(t,-.6)
    const high=1.5+1.12*Math.sin(x*.43+z*.26)+.48*Math.sin(j*23)
    b(t,-.27,high/2+.24,w+.012,high+.48,.53,j%4?'#796d63':'#885848')
    if(j%5===0)b(t,-.52,1.77,.67,3.54,.99,'#885848')
    if(j%3===0)bush(x,z,2.1+.63*Math.cos(t),3.24)
   }
  }
  for(const x of [646,651,657,666,673]){
   for(let z=862;z<927;z+=8){
    if(x>657&&z>870&&z<910)continue
    for(const s of [-1,1])batch(new T.BoxGeometry(.37,1.23,.37),'#776e62',x+s*1.12,1.03,z)
    if((x+z)%3===0)plantTree(x,z,0,6.8+1.21*Math.sin(z),x)
    else bush(x,z,2.8,4.1)
   }
  }
  return
 }
 if(id===284913878){
  for(const {boxAt:b,l} of edges){
   const n=Math.ceil(l/4.7)
   for(let i=0;i<n;i++){
    const t=l*i/n
    b(t,-.32,h*.5,.48,h,.54,cement)
    b(t,-4.18,h*.5,.44,h,.44,cement)
    for(const s of [-1,1])b(t+.1*s,-.32,h+.51,.041,1.31,.04,steel)
    if(i%3===2)b(t+l/n*.5,-.27,1.22,l/n-.48,2.44,.32,'#c69879')
   }
   for(const y of [3.53,h])b(l/2,-.18,y,l,.41,.58,cement)
   b(l/2,.01,1.02,l,2.04,.12,'#637979')
   for(let j=.24;j<l;j+=2.52)b(j,.11,1.12,.1,2.22,.13,steel)
  }
  return
 }
 pitchedRoof(id,h,roof,edges)
 const shop=id===284909394
 for(const e of edges){
  const {boxAt:b,l}=e
  b(l/2,.15,.29,l,.58,.32,'#7c7265')
  b(l/2,.18,h-.23,l,.21,.4,cement)
  const front=shop?e.dx<-.8:e.dz>.8
  if(l<6)continue
  if(!shop){
   b(l/2,.15,3.54,l,.13,.34,'#e0cba6')
   for(const t of [.39,l-.39])for(let k=0;k<15;k++)
    b(t,.1,.79+.41*k,k%2?.52:.83,.36,.25,'#cba582')
  }
  const n=Math.round(l/(shop?4.4:3.37))
  for(let j=0;j<n;j++){
   const t=l*(j+.5)/n,door=front&&j===Math.floor(n/2)
   boulevardPane(b,t,.08,door?1.39:1.82,shop?2.45:1.65,door?2.65:1.72,shop?steel:'#f1e8dc',3)
   if(door){
    b(t,.71,2.89,3.15,.14,1.61,steel)
    b(t,.67,.085,2.84,.17,1.38,cement)
   }
   if(!shop)boulevardPane(b,t,.08,5.26,1.65,1.81,'#efe6d9',3)
  }
  if(shop&&front){
   const [x,z]=e.at(l*.28,.41)
   b(l*.28,.25,3.12,5.65,.85,.25,steel)
   letters('Укр-Пак',5.51,.79,'#32505b',x,3.12,z,e.A+Math.PI)
  }
 }
}
// Climbing stems anchor to the face of the stone rather than the ground.
// Place the dense patches between openings so the window heads stay visible.
function millIvy(edges){
 const c=document.createElement('canvas'),g=c.getContext('2d')
 c.width=c.height=128
 const blade=new Path2D('M64 113 Q52 99 24 105 L30 81 L4 61 Q36 63 42 46 L64 3 Q80 41 86 48 Q97 60 124 59 L96 81 L102 107 Q79 98 64 113Z')
 const grad=g.createLinearGradient(10,95,107,17)
 grad.addColorStop(0,'#526538');grad.addColorStop(.51,'#adc183');grad.addColorStop(1,'#798753')
 g.fillStyle=grad;g.fill(blade);g.clip(blade)
 g.strokeStyle='#e2dba38a';g.lineWidth=1.6
 for(const x of [10,24,64,102,118]){
  g.beginPath();g.moveTo(64,112);g.quadraticCurveTo(64,86,x,x===64?6:x===24||x===102?101:61);g.stroke()
 }
 for(let i=0;i<6;i++)for(const s of [-1,1]){
  g.lineWidth=.8;g.beginPath();g.moveTo(64,88-10*i)
  g.lineTo(64+s*(29-i*3),65-10*i);g.stroke()
 }
 const map=new T.CanvasTexture(c);map.colorSpace=T.SRGBColorSpace;map.anisotropy=4
 const geo=new T.PlaneGeometry(1,1,2,2),p=geo.attributes.position
 for(let j=0;j<p.count;j++)p.setZ(j,.14*Math.abs(p.getX(j))-.26*p.getY(j)**2)
 geo.translate(0,.37,0);geo.computeVertexNormals()
 let seed=87395
 const rnd=()=> (seed=seed*16807%2147483647)/2147483647
 const leaves=[],obj=new T.Object3D()
 for(const e of edges){
  const n=e.l<20?3:6
  for(let j=0;j<=n;j++){
   if(j>0&&j<n&&rnd()<.29)continue
   const pier=n===6&&j>0&&j<n
   const t=j===0?.37:j===n?e.l-.37:e.l*j/n
   const rise=1.8+rnd()*4.9
   for(let stem=0;stem<7;stem++){
    const length=rise*(.42+.58*rnd()),drift=(rnd()-.5)*(pier?.49:1.55)
    const phase=rnd()*6.28,points=[]
    for(let k=0;k<=Math.ceil(length*8);k++){
     const f=k/Math.ceil(length*8),y=.04+length*f
     const offset=drift*(.46+f*.54)+.123*Math.sin(t*23+y*1.76)+.091*Math.sin(phase+y*2.7)+.043*Math.sin(phase*3+y*5.7)
     const depth=pier?1.26-.36*T.MathUtils.smoothstep(y,1.36,1.82):(y<.94?.297:Math.abs(offset+t-e.l*.5)<1.02&&n===3&&e.dx>.9?.63:.142)+.04*Math.cos(y+phase)
     const [x,z]=e.at(t+offset,depth)
     points.push(new T.Vector3(x-e.x,y,z-e.z))
     for(const side of [-1,1]){
      const [u,v]=e.at(t+offset+side*rnd()*.086,depth+.025+.063*rnd())
      obj.position.set(u,pad+y,v)
      obj.rotation.set(-.15-rnd()*.77,e.A+Math.PI+(rnd()-.5)*1.24,side*(.4+rnd()*2.38),'YXZ')
      const r=(.14+rnd()*.18)*(1-.48*f)
      obj.scale.set(r,r*1.14,r);obj.updateMatrix()
      const tint=new T.Color().setHSL(.19+.067*rnd(),.35+.3*rnd(),.235+.22*rnd()+.05*f,T.SRGBColorSpace)
      leaves.push([obj.matrix.clone(),tint])
     }
    }
    batch(new T.TubeGeometry(new T.CatmullRomCurve3(points),points.length,.013,4),'#443e27',e.x,0,e.z)
   }
  }
 }
 const mesh=new T.InstancedMesh(geo,new T.MeshStandardMaterial({map,side:T.DoubleSide,roughness:.65,alphaTest:.39}),leaves.length)
 leaves.forEach(([matrix,tint],i)=>{mesh.setMatrixAt(i,matrix);mesh.setColorAt(i,tint)})
 mesh.receiveShadow=mesh.castShadow=true
 world.add(mesh)
}
