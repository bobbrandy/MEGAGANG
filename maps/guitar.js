// Blender meshes use metres in the same local frame as the player's spine.
const guitar=(()=>{
 function mesh(parent,batches){
  const root=group(parent,0,0,0)
  for(const [hex,[positions,indices]] of Object.entries(batches)){
   const geo=new T.BufferGeometry()
   geo.setAttribute('position',new T.Float32BufferAttribute(positions,3))
   geo.setIndex(indices);geo.computeVertexNormals()
   const chrome=hex==='d9e7ef'
   const mat=new T.MeshStandardMaterial({color:'#'+hex,side:T.DoubleSide,
    roughness:chrome?.26:.54,metalness:chrome?.4:0,flatShading:batches!==musicianModel.curls})
   make(root,geo,mat)
  }
  return root
 }
 const instrument=mesh(spine,musicianModel.instrument)
 instrument.position.set(.115,.22,-.225)
 instrument.rotation.z=-.29
 const wave=group(world,0,0,0),color=new T.Color(0x57e5ff)
 wave.visible=instrument.visible=false
 for(let i=0;i<4;i++){
  const mat=new T.MeshBasicMaterial({color:i===0?0xffffff:i===3?0xab80ff:color,
   transparent:true,opacity:1-i*.15,depthWrite:false})
  make(wave,new T.TorusGeometry(.14+i*.085,.018,6,48),mat,0,0,-i*.128)
 }
 function stroke(){
  const a=casting.current,t=a?.id==='guitar'?a.time:0
  const ease=(l,r)=>T.MathUtils.smoothstep(t,l,r)
  const offset=.075*ease(0,.18)-.205*ease(.18,.36)+.13*ease(.37,.68)
  return new V(.025+offset*.22,.027+offset,-.079)
 }
 function pose(){
  const local=v=>v.applyQuaternion(instrument.quaternion).add(instrument.position)
  reachWrist(arm,right,1,local(stroke()))
  reachWrist(idleArm,left,-1,local(new V(-.415,-.018,-.04)))
 }
 return {mesh,instrument,stroke,pose,wave,color}
})()
