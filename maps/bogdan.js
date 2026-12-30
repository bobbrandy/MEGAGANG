// Equipment lives on the same hand rig as the camera.
const bottle=group(right.hand,0,0,0),phone=group(right.hand,0,0,0)
const amberGlass=new T.MeshStandardMaterial({color:0x502305,roughness:.19})
amberGlass.onBeforeCompile=shader=>{
 shader.uniforms.skyReflection={value:sky.material.map}
 shader.fragmentShader='uniform sampler2D skyReflection;\n'+shader.fragmentShader.replace('#include <opaque_fragment>',`
  vec3 r=inverseTransformDirection(reflect(-normalize(vViewPosition),normal),viewMatrix);
  vec2 env=vec2(atan(r.z,r.x)/6.283185+.245,asin(clamp(r.y,-1.,1.))/3.141593+.5);
  float grazing=pow(1.-abs(dot(normalize(vViewPosition),normal)),4.);
  outgoingLight+=texture2D(skyReflection,env).rgb*(.062+.52*grazing);
  outgoingLight+=vec3(.15,.039,.003)*smoothstep(.15,.95,r.y);
  #include <opaque_fragment>`)
}
make(bottle,new T.LatheGeometry([[0,-.128],[.03,-.128],[.034,-.122],[.034,-.115],[.033,-.112],[.033,-.105],[.034,-.102],[.034,.037],[.031,.055],[.016,.087],[.013,.119],[.015,.121],[.015,.124],[.013,.126],[.013,.129],[.015,.14],[0,.14]].map(([r,y])=>new T.Vector2(r,y)),32),amberGlass)
make(bottle,new T.CylinderGeometry(.016,.016,.009,24),cloth(0xe4be59),0,.141,0)
{
 const label=document.createElement('canvas'),ctx=label.getContext('2d')
 label.width=512;label.height=160
 ctx.fillStyle='#efe0ab';ctx.fillRect(0,0,512,160)
 ctx.fillStyle='#7d1c16';ctx.fillRect(0,7,512,146)
 ctx.fillStyle='#ffe9af';ctx.font='bold 92px Georgia';ctx.textAlign='center'
 for(const x of [0,256,512]){
  ctx.fillText('1715',x,108,170)
  ctx.fillRect(x-68,124,136,3)
  ctx.fillRect(x-47,26,94,3)
 }
 const texture=new T.CanvasTexture(label);texture.colorSpace=T.SRGBColorSpace
 make(bottle,new T.CylinderGeometry(.035,.035,.071,32,1,true),cloth(0xffffff,texture),0,-.067,0)
}
const crown=cloth(0xc69b49)
crown.roughness=.29;crown.metalness=.42
const crimp=new T.CylinderGeometry(.016,.017,.007,84)
const rim=crimp.attributes.position
for(let j=0;j<rim.count;j++){
 const x=rim.getX(j),z=rim.getZ(j),k=1+.059*Math.cos(21*Math.atan2(z,x))
 rim.setXYZ(j,x*k,rim.getY(j),z*k)
}
crimp.computeVertexNormals()
make(bottle,crimp,crown,0,.139,0)
const thrown=bottle.clone()
grip(bottle,0,.014,0,.035)
const receiverHand=group(phone,.021,.01,.021)
sections(receiverHand,[[-.055,.009,.017,.007],[-.038,.017,.027,.009],[-.014,.018,.031,.004],[.009,.017,.032],[.029,.015,.029],[.039,.009,.019],[.041,.001,.005]],flesh)
handAnatomy(receiverHand,flesh,1,false,0,true)
world.add(thrown);thrown.visible=false
// Local +X faces out from the ear. Round the corners independently of thickness.
{
 const alloy=new T.MeshStandardMaterial({color:0x858b90,metalness:.64,roughness:.27})
 const enamel=cloth(0x26373e),gasket=cloth(0x101419),optic=cloth(0x101d2c)
 enamel.roughness=.31;optic.roughness=.09;glazing(optic)
 function shell(x,y,z,w,h,d,r,mat){
  const shape=new T.Shape(),a=w/2-r,b=h/2-r
  shape.moveTo(-a,-h/2)
  for(const [u,v,start] of [[a,-b,-1],[a,b,0],[-a,b,1],[-a,-b,2]])
   shape.absarc(u,v,r,start*Math.PI/2,(start+1)*Math.PI/2,false)
  const g=new T.ExtrudeGeometry(shape,{depth:d,curveSegments:5,bevelThickness:.00045,bevelSize:.00045,bevelSegments:2})
  g.translate(0,0,-d/2);g.rotateY(Math.PI/2)
  make(phone,g,mat,x,y,z)
 }
 shell(0,.032,0,.075,.158,.009,.011,alloy)
 shell(.005,.032,0,.073,.156,.001,.01,enamel)
 shell(-.005,.032,0,.073,.156,.001,.01,gasket)
 shell(-.006,.032,0,.068,.146,.0007,.008,optic)
 shell(.0068,.086,-.017,.033,.039,.002,.007,gasket)
 function disc(y,z,x,r,depth,mat){
  make(phone,new T.CylinderGeometry(r,r,depth,32),mat,x,y,z).rotation.z=Math.PI/2
 }
 for(const y of [.077,.095]){
  disc(y,-.021,.009,.0084,.002,alloy)
  disc(y,-.021,.0102,.0075,.001,gasket)
  disc(y,-.021,.011,.0056,.0008,optic)
  disc(y,-.021,.0115,.0029,.0004,gasket)
  oval(phone,optic,.0119,y,-.021,.0007,.0024,.0024)
 }
 disc(.092,-.006,.0086,.0032,.001,cloth(0xffedbe))
 disc(.08,-.006,.0086,.0014,.001,alloy)
 for(const y of [.059,.079])gearBox(phone,alloy,0,y,.038,.003,.014,.0016)
}
function stagger(t){
 const wave=Math.sin(t*1.17)
 return {speed:1+.36*wave,sway:(.36+.13*wave)*Math.sin(t*3.1+.6*Math.sin(t*1.37))}
}
function callDuration(rank){return Math.min(7,3+.5*(rank-1))}
// One reusable batch of curved amber fragments. No gameplay collisions.
const brokenGlass=(()=>{
 const pieces=new T.InstancedMesh(new T.CylinderGeometry(.032,.034,.061,4,1,true,0,1.15),amberGlass,26)
 pieces.visible=false;pieces.frustumCulled=false;world.add(pieces)
 const chips=Array.from({length:pieces.count},()=>({node:new T.Object3D(),v:new V(),spin:new V()}))
 let age=2
 function reset(){age=2;pieces.visible=false}
 function burst(point){
  age=0
  for(const {node,v,spin} of chips){
   const angle=Math.random()*Math.PI*2,speed=.45+Math.random()*2.9
   node.position.copy(point)
   node.rotation.set(angle,angle*3,angle*7)
   node.scale.set(.4+Math.random()*.52,.31+Math.random()*.65,.6)
   v.set(speed*Math.cos(angle),Math.random()*4.6-.9,speed*Math.sin(angle))
   spin.set(Math.random()*25-12,Math.random()*32-16,Math.random()*28-14)
  }
  step(0)
 }
 function step(dt){
  if(age>=1.15)return
  age+=dt
  if(age>=1.15){reset();return}
  pieces.visible=true
  chips.forEach(({node,v,spin},i)=>{
   const p=node.position
   v.y-=9.81*dt;p.addScaledVector(v,dt)
   const ground=footHeight(p.x,p.z)+.012
   if(p.y<ground){
    p.y=ground
    v.y=Math.abs(v.y)*.32;v.x*=.61;v.z*=.61;spin.multiplyScalar(.52)
   }
   node.rotation.x+=spin.x*dt;node.rotation.y+=spin.y*dt;node.rotation.z+=spin.z*dt
   node.updateMatrix()
   node.matrix.scale(new V().setScalar(1-T.MathUtils.smoothstep(age,.86,1.15)))
   pieces.setMatrixAt(i,node.matrix)
  })
  pieces.instanceMatrix.needsUpdate=true
 }
 return {reset,step,burst}
})()
