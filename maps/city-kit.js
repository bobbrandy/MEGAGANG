// Coordinates in cityKit are already Y-up. Keep the separately baked building
// batches first so a change of street furniture cannot invalidate their AO.
const cityAdditions=[]
function facadePart(name,x,y,z,angle=0,width=1,height=1){
 cityAdditions.push([name,x,pad+y,z,angle,width,height])
}
function cityGround(x,z){
 return x<0||x>1000||z<0||z>1000 ? rosBridge.walk(x,z,avenueHeight(x,z)) : elevation(x,z)
}
function cityPart(name,x,y,z,angle=0,width=1,height=1,conform=false,depth=1){
 const [p,groups]=cityKit[name],c=Math.cos(angle),s=Math.sin(angle)
 for(const [color,indices] of Object.entries(groups)){
  const buffer=cityBuffer(color,indices.length*3),out=buffer.array
  let k=buffer.length-indices.length*3
  for(const i of indices){
   const u=p[i*3]*width,v=p[i*3+2]*depth,X=x+c*u+s*v,Z=z-s*u+c*v
   out[k++]=X;out[k++]=y+height*p[i*3+1]+(conform?cityGround(X,Z):0);out[k++]=Z
  }
 }
}
function bakedSky(color,p){
 const record=cityShade[color]
 if(!record)return
 const [count,a,b,c,data]=record
 if(p.length<count*3)return
 let x=0,y=0,z=0
 for(let i=0;i<count*3;i+=3){x+=p[i];y+=p[i+1];z+=p[i+2]}
 if(Math.max(Math.abs(x-a),Math.abs(y-b),Math.abs(z-c))>.02)return
 return atob(data)
}
function squarePlanting(){
 for(let j=0;j<64;j++){
  const a=j*Math.PI/32,r=9.57+.12*Math.sin(a*8)
  const x=511+r*Math.cos(a),z=527+r*Math.sin(a)
  cityPart('flowers',x,elevation(x,z)+.1,z,a*7,.88,1.14+.24*Math.cos(j))
 }
 // Low granite coping, with joints aligned to radial flower beds.
 for(let i=0;i<96;i++){
  const angle=i*Math.PI/48,x=511+11.91*Math.sin(angle),z=527+11.91*Math.cos(angle)
  batch(new T.BoxGeometry(.765,.146,.245),['#aaa499','#c4bcb0','#b6ad9e'][i%3],x,.11,z,angle)
 }
 // Cloth only. The existing mast stays at its original position.
 const cloth=new T.PlaneGeometry(5.4,3.6,32,12),pos=cloth.attributes.position
 for(let i=0;i<pos.count;i++){
  const u=pos.getX(i)+2.7,v=pos.getY(i)
  pos.setXYZ(i,u+.12,v-u*.105+.046*u*Math.cos(2.9*u+v*.45),.12*u*Math.sin(2.1*u+v*.31))
 }
 cloth.computeVertexNormals()
 const material=new T.MeshLambertMaterial({side:T.DoubleSide})
 material.onBeforeCompile=s=>{
  s.uniforms.clothTime=breezeTime
  s.vertexShader='uniform float clothTime; varying float clothV;\n'+s.vertexShader.replace('#include <begin_vertex>',`
   #include <begin_vertex>
   clothV=uv.y;
   transformed.z+=uv.x*(.46*sin(position.x*1.71-clothTime*2.7)+.16*sin(position.x*3.1-clothTime*4.3+uv.y));`)
  s.fragmentShader='varying float clothV;\n'+s.fragmentShader.replace('#include <color_fragment>',`
   diffuseColor.rgb=mix(vec3(.94,.59,.018),vec3(.008,.144,.49),step(.5,clothV));`)
 }
 const flag=new T.Mesh(cloth,material)
 flag.position.set(511,elevation(511,527)+12,527);flag.rotation.y=.35
 world.add(flag)
}
function squareFlowers(x,z){
 const [p,groups]=cityKit.petunia,positions=[],colors=[]
 for(const [key,indices] of Object.entries(groups)){
  const shade=new T.Color(key==='#822936'?'#9c1830':key==='#fff4dc'?'#f23652':key)
  for(const i of indices){
   positions.push(p[3*i],p[3*i+1],p[3*i+2])
   colors.push(shade.r,shade.g,shade.b)
  }
 }
 const geo=new T.BufferGeometry()
 geo.setAttribute('position',new T.Float32BufferAttribute(positions,3))
 geo.setAttribute('color',new T.Float32BufferAttribute(colors,3))
 geo.computeVertexNormals()
 const bed=new T.InstancedMesh(geo,new T.MeshLambertMaterial({vertexColors:true,side:T.DoubleSide}),600)
 const obj=new T.Object3D(),tone=new T.Color()
 for(let i=0;i<1200;i++){
  // Preserve the two random draws of the original flower bed.
  const a=i*2.399963+randomTown()*.019,r=Math.sqrt((i+randomTown())/1200)*8.8
  if(i%2)continue
  const u=x+r*Math.cos(a),v=z+r*Math.sin(a)
  obj.position.set(u,elevation(u,v)+.135,v)
  obj.rotation.y=a
  obj.scale.set(1.67,.73+.27*Math.sin(i*75)**2,1.67)
  obj.updateMatrix()
  bed.setMatrixAt(i/2,obj.matrix)
  bed.setColorAt(i/2,tone.setRGB(.86+.14*Math.sin(i),.75+.25*Math.cos(i),.81+.17*Math.sin(a)))
 }
 // Beyond the roundabout use a low-poly flower head in the same draw call.
 const head=new T.IcosahedronGeometry(.17).scale(1,.48,1).translate(0,.2,0)
 const red=new T.Color('#bf2840'),count=head.attributes.position.count
 head.setAttribute('color',new T.Float32BufferAttribute(Array(count).fill(red.toArray()).flat(),3))
 groundBatches.push((view,eye)=>{
  bed.geometry=Math.hypot(eye.x-x,eye.z-z)<34?geo:head
 })
 bed.receiveShadow=true
 world.add(bed)
}
