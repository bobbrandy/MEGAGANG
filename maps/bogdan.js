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
const greenGlass=amberGlass.clone()
greenGlass.color.setHex(0x355c0e)
greenGlass.onBeforeCompile=amberGlass.onBeforeCompile
mountWeapon(bottle,'beer',{'Green glass':greenGlass})
make(bottle,new T.CylinderGeometry(.016,.016,.009,24),cloth(0xe4be59),0,.141,0)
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
grip(bottle,0,-.013,0,.034)
const receiverHand=group(phone,.021,.01,.021)
sections(receiverHand,[[-.055,.009,.017,.007],[-.038,.017,.027,.009],[-.014,.018,.031,.004],[.009,.017,.032],[.029,.015,.029],[.039,.009,.019],[.041,.001,.005]],flesh)
handAnatomy(receiverHand,flesh,1,false,0,true)
world.add(thrown);thrown.visible=false
mountWeapon(phone,'phone')
function stagger(t){
 const wave=Math.sin(t*1.17)
 return {speed:1+.36*wave,sway:(.36+.13*wave)*Math.sin(t*3.1+.6*Math.sin(t*1.37))}
}
function callDuration(rank){return Math.min(7,3+.5*(rank-1))}
// One reusable batch of curved amber fragments. No gameplay collisions.
const brokenGlass=(()=>{
 const pieces=new T.InstancedMesh(new T.CylinderGeometry(.032,.034,.061,4,1,true,0,1.15),greenGlass,26)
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
