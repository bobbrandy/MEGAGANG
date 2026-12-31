// Partition after facade UVs and vertex shading are baked. Keep complete triangles
// and use their actual bounds so that long roofs at cell boundaries never disappear.
function partitionCity(){
 const materials=new Map(),parts=[],cells=new Map()
 const counts={before:0,after:0}
 function register(geo,material,cast){
  if(!geo.boundingSphere)geo.computeBoundingSphere()
  const mesh=new T.Mesh(geo,material)
  mesh.receiveShadow=true;mesh.castShadow=cast;mesh.matrixAutoUpdate=false
  world.add(mesh);parts.push(mesh)
  counts.after+=(geo.index?.count??geo.attributes.position.count)/3
 }
 for(const source of solids){
  const mat=source.material,{position,normal,uv,color}=source.geometry.attributes
  const family=(mat.map?.uuid??(mat.userData.roadPaint?'paint':mat.userData.cafe?'cafe':mat.userData.glass?'glass':mat.userData.reflective?'reflective':'flat'))+(color?'-lime':'')
  if(!materials.has(family)){
   const shared=mat.clone()
   shared.onBeforeCompile=mat.onBeforeCompile
   if(mat.userData.glass||mat.userData.reflective)glazing(shared)
   if(!mat.userData.roadPaint)citySunlight(shared)
   shared.color.setRGB(1,1,1);shared.vertexColors=true
   materials.set(family,shared)
  }
  const p=position.array,size=mat.map?88:52
  counts.before+=position.count/3
  const groups=new Map()
  for(let i=0;i<p.length;i+=9){
   const code=Math.floor((p[i]+p[i+3]+p[i+6])/(3*size))+64*Math.floor((p[i+2]+p[i+5]+p[i+8])/(3*size))
   let list=groups.get(code)
   if(!list){list=[];groups.set(code,list)}
   list.push(i)
  }
  for(const [code,list] of groups){
   const key=family+':'+code
   if(!cells.has(key))cells.set(key,{family,n:0,items:[]})
   const cell=cells.get(key)
   cell.n+=list.length*9
   cell.items.push({p,ao:source.geometry.userData.ao,n:normal.array,uv:uv?.array,c:color?.array,tint:mat.color.toArray(),list})
  }
  world.remove(source)
 }
 solids.length=0
 for(const [key,cell] of cells){
  const geo=new T.BufferGeometry(),mat=materials.get(cell.family)
  const positions=new Float32Array(cell.n),normals=new Int8Array(cell.n)
  const packed=!mat.map&&cell.items.every(({tint,c})=>!c&&Math.max(...tint)<=1)
  const shades=packed?new Uint8Array(cell.n):new Float32Array(cell.n),uvs=mat.map?new Float32Array(cell.n/3*2):null
  let cursor=0
  for(const {p,n,c,uv,tint,list,ao} of cell.items)for(const start of list){
   if(uvs){
    const from=start/3*2
    for(let k=0;k<6;k++)uvs[cursor/3*2+k]=uv[from+k]
   }
   for(let j=start;j<start+9;j+=3){
    const v=j/3
    const shade=ao&&v<ao.length*4?(ao.charCodeAt(v>>2)>>((v&3)*2))&3:0
    const light=(1-.105*shade)*(packed?255:1)
    for(let k=0;k<3;k++){
     positions[cursor]=p[j+k]
     normals[cursor]=Math.round(127*n[j+k])
     shades[cursor++]=tint[k]*light*(c?c[j+k]:1)+(packed?.5:0)
    }
   }
  }
  geo.setAttribute('position',new T.BufferAttribute(positions,3))
  // Static geometry is flat shaded. Normalised bytes save 9 bytes per vertex.
  geo.setAttribute('normal',new T.BufferAttribute(normals,3,true))
  geo.setAttribute('color',new T.BufferAttribute(shades,3,packed))
  if(uvs)geo.setAttribute('uv',new T.BufferAttribute(uvs,2))
  if(mat.userData.patina){
   const grade=new Float32Array(positions.length/3)
   for(let j=0;j<positions.length;j+=3)
    grade[j/3]=positions[j+1]-elevation(positions[j],positions[j+2])
   geo.setAttribute('wallHeight',new T.BufferAttribute(grade,1))
  }
  if(mat.userData.glass){
   // Sector boundaries can split a quad. Each triangle on an upright
   // rectangular pane still spans its full height, independent of ordering.
   const windowSpan=new Float32Array(positions.length)
   const paneLayout=new Float32Array(positions.length)
   for(let j=0;j<positions.length;j+=9){
    const bottom=Math.min(positions[j+1],positions[j+4],positions[j+7])
    const top=Math.max(positions[j+1],positions[j+4],positions[j+7])
    // Encode the centre and span of each upright rectangle. Both triangles
    // have the same extrema, even if they land in separate render cells.
    const x0=Math.min(positions[j],positions[j+3],positions[j+6])
    const z0=Math.min(positions[j+2],positions[j+5],positions[j+8])
    const dx=Math.max(positions[j],positions[j+3],positions[j+6])-x0
    const dz=Math.max(positions[j+2],positions[j+5],positions[j+8])-z0
    const cx=x0+dx/2,cz=z0+dz/2
    const width=Math.hypot(dx,dz),grade=elevation(cx,cz)
    for(let k=j;k<j+9;k+=3){
     paneLayout[k]=cx;paneLayout[k+1]=cz;paneLayout[k+2]=width
     windowSpan[k]=bottom;windowSpan[k+1]=top-bottom;windowSpan[k+2]=bottom-grade
    }
   }
   geo.setAttribute('paneLayout',new T.BufferAttribute(paneLayout,3))
   geo.setAttribute('windowSpan',new T.BufferAttribute(windowSpan,3))
  }
  register(geo,mat,true)
  cells.delete(key)
 }
 // Terrain shares the same position, normal and UV buffers across all tiles.
 ground.updateMatrix()
 const terrain=ground.geometry
 terrain.applyMatrix4(ground.matrix)
 const indices=terrain.index.array
 counts.before+=indices.length/3
 world.remove(ground)
 for(let row=0;row<500;row+=50)for(let col=0;col<500;col+=50){
  const geo=new T.BufferGeometry(),subset=new Uint32Array(50*50*6)
  for(const [key,value] of Object.entries(terrain.attributes))geo.setAttribute(key,value)
  let bottom=Infinity,top=-Infinity
  for(let j=0;j<=50;j++){
   const off=((row+j)*500+col)*6
   if(j<50)subset.set(indices.subarray(off,off+300),j*300)
   for(let k=0;k<=50;k++){
    const y=terrain.attributes.position.getY((row+j)*501+col+k)
    bottom=Math.min(bottom,y);top=Math.max(top,y)
   }
  }
  geo.setIndex(new T.BufferAttribute(subset,1))
  geo.boundingSphere=new T.Sphere(new T.Vector3(col*2+50,(bottom+top)/2,row*2+50),Math.hypot(50,50,(top-bottom)/2)+.01)
  register(geo,ground.material,false)
 }
 if(counts.before!==counts.after)throw Error('Missing triangles in static city geometry')
 // Cull only at optical depths where remaining contrast is below 1/1000.
 const view=new T.Frustum(),clip=new T.Matrix4()
 const forward=new T.Vector3(),delta=new T.Vector3()
 world.onBeforeRender=(_renderer,_scene,eye)=>{
  eye.getWorldDirection(forward)
  const limit=world.fog?.density?Math.sqrt(Math.log(1000))/world.fog.density:Infinity
  view.setFromProjectionMatrix(clip.multiplyMatrices(eye.projectionMatrix,eye.matrixWorldInverse))
  for(const filter of groundBatches)filter(view,eye.position,limit)
  for(const m of parts){
   const {center,radius}=m.geometry.boundingSphere
   m.visible=delta.subVectors(center,eye.position).dot(forward)-radius<limit
  }
 }
 return counts
}
// Continue directional shadows on city meshes beyond the moving shadow map.
// Coordinates are baked in world space by partitionCity. Only direct light
// is attenuated so glass reflections and ambient skylight remain visible.
function citySunlight(material){
 const compile=material.onBeforeCompile,key=material.customProgramCacheKey()
 material.customProgramCacheKey=()=>key+'-citySunlight'
 material.onBeforeCompile=function(shader,renderer){
  compile.call(this,shader,renderer)
  shader.uniforms.cityRoofs={value:roofField}
  shader.vertexShader='varying vec3 citySurface;\n'+shader.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\n citySurface=position;')
  shader.fragmentShader='varying vec3 citySurface; uniform sampler2D cityRoofs;\n'+shader.fragmentShader.replace('#include <lights_fragment_end>',`#include <lights_fragment_end>
   #if defined(USE_SHADOWMAP) && NUM_DIR_LIGHT_SHADOWS > 0
    vec2 edgeCity=abs(vDirectionalShadowCoord[0].xy-.5);
    float fadeCity=smoothstep(.455,.5,max(edgeCity.x,edgeCity.y))*(1.-smoothstep(100.,168.,length(vViewPosition)));
    if(fadeCity>0. && dot(reflectedLight.directDiffuse,vec3(1.))>.001){
     float occluded=0.;
     for(int i=0;i<9;i++){
      float k=float(i);
      float rise=1.65+k*(1.04+.29*k);
      vec3 probe=citySurface+vec3(-39.,37.,28.)*(rise/37.);
      vec4 roof=texture2D(cityRoofs,probe.xz*.001);
      float covered=smoothstep(.36,.9,roof.a)*smoothstep(-.4,.75,roof.r*63.75-16.-probe.y);
      occluded=max(occluded,covered);
      if(occluded>.995)break;
     }
     float transmission=1.-.91*occluded*fadeCity;
     reflectedLight.directDiffuse*=transmission;
     reflectedLight.directSpecular*=transmission;
    }
   #endif`)
 }
}
