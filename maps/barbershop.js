// Blender uses Z up. Keep all baked local transforms in that coordinate system.
function buildBarbershop(scene,face){
 const root=group(scene,0,0,0),objects=new Map(),materials={}
 root.rotation.x=-Math.PI/2
 const {palette,tracks,wall}=salonModel
 for(const [name,[color,metalness]] of Object.entries(palette)){
  materials[name]=new T.MeshStandardMaterial({color:'#'+color,metalness,roughness:metalness ? .36 : .64,side:T.DoubleSide})
 }
 materials['Opal light']=new T.MeshBasicMaterial({color:0xfff3d9})
 materials.Panorama=new T.MeshBasicMaterial({map:photo(wall),side:T.DoubleSide})
 // Portrait shading expects a Y-up head with its nose along positive Z.
 materials.Barber=streetPortrait
 const stripes=document.createElement('canvas')
 stripes.width=64;stripes.height=2
 const ink=stripes.getContext('2d')
 ink.fillStyle='#fff';ink.fillRect(0,0,64,2)
 ink.fillStyle='#85817b';ink.fillRect(0,0,4,2)
 const clothMap=new T.CanvasTexture(stripes)
 clothMap.wrapS=T.RepeatWrapping;clothMap.repeat.x=126
 materials.Pelerine.map=clothMap
 const q=new T.Quaternion(),v=new T.Vector3()
 function pose(o,a,b=a,f=0){
  o.position.fromArray(a).lerp(v.fromArray(b),f)
  o.quaternion.fromArray(a,3).slerp(q.fromArray(b,3),f)
  o.scale.fromArray(a,7).lerp(v.fromArray(b,7),f)
 }
 for(const rec of salonModel.objects){
  if(rec.material==='Yarik')continue
  let o
  if(rec.xyz){
   const geo=new T.BufferGeometry()
   geo.setAttribute('position',new T.Float32BufferAttribute(rec.xyz,3))
   geo.setAttribute('uv',new T.Float32BufferAttribute(rec.uv,2))
   geo.setIndex(rec.index);geo.computeVertexNormals()
   if(rec.material==='Barber'){
    geo.rotateX(-Math.PI/2);geo.rotateY(Math.PI)
    rec.pose.splice(3,4,...new T.Quaternion().setFromEuler(new T.Euler(Math.PI/2,Math.PI,0)).toArray())
   }
   o=new T.Mesh(geo,materials[rec.material])
  }else o=new T.Group()
  o.name=rec.name;pose(o,rec.pose)
  objects.set(rec.name,o)
  ;(objects.get(rec.parent)||root).add(o)
 }
 // The game's portrait carries the current haircut and photographic skin shader.
 objects.get('Client').add(face);face.rotation.x=Math.PI/2
 const keys=Object.entries(tracks).map(([name,frames])=>[objects.get(name),frames])
 const camera=objects.get('Camera'),up=new V(0,1,0)
 return (t,orbit,offset,eye)=>{
  for(const [o,frames] of keys){
   const time=o===camera||o.name==='Walk'?orbit:t
   const frame=time*6%(frames.length-1),i=Math.floor(frame)
   pose(o,frames[i],frames[i+1],frame-i)
  }
  camera.getWorldPosition(eye.position)
  eye.position.applyAxisAngle(up,offset).multiplyScalar(Math.max(1,.68/eye.aspect))
  eye.lookAt(0,-.093,0)
 }
}
