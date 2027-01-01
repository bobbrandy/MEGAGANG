// Mesh data is shared across streamed tiles. Only transforms belong to a tile.
const districtGeometry=new Map()
const bandery207Site={x:-1490.31,z:-40.97,a:Math.atan2(-7.6,6.35)}
function bandery207Point(u,v){
 const {x,z,a}=bandery207Site,c=Math.cos(a),s=Math.sin(a)
 return [x+c*u-s*v,z-s*u-c*v]
}
// Glass swatches in the Blender palettes. The mask is constant on a triangle.
const districtGlass=new Set(['#426076','#57707c','#294962','#354c55','#3e515e',
 '#32495a','#475d6b','#3e515b','#406778','#415d6b','#416478','#375363','#526b7a','#495d62','#698796'])
function districtMesh(name,material,count){
 if(!districtGeometry.has(name)){
  const [xyz,groups]=districtKit[name]||brumGallerySite[name]||germesKit[name]||vegaKit[name]||vegaTowerKit[name],positions=[],colors=[],panes=[],color=new T.Color()
  for(const [hex,indices] of Object.entries(groups)){
   color.set(hex)
   const tile=(name.startsWith('bc64_')||name.startsWith('pr')&&name.length===3)&&['#c6b8a7','#baaf98','#89705e','#d0c3ad'].includes(hex)
   const brick=(name==='bandery207'&&hex==='#a8bbce')||(name==='haiok224'&&hex==='#ac6448')||(/^pr[JLMNQT]$/.test(name)&&(hex==='#dfb978'||hex==='#784533'))||(name==='prK'||name.startsWith('lr'))&&(hex==='#a45740'||hex==='#cebf9e')
   const glass=brick?3:tile?2:districtGlass.has(hex)?1:0
   for(const i of indices){
    positions.push(xyz[i*3],xyz[i*3+1],xyz[i*3+2])
    colors.push(color.r,color.g,color.b)
    panes.push(glass)
   }
  }
  const geo=new T.BufferGeometry()
  geo.setAttribute('position',new T.Float32BufferAttribute(positions,3))
  geo.setAttribute('color',new T.Float32BufferAttribute(colors,3))
  geo.setAttribute('paneMask',new T.Uint8BufferAttribute(panes,1))
  geo.computeVertexNormals()
  districtGeometry.set(name,geo)
 }
 const mesh=new T.InstancedMesh(districtGeometry.get(name),material,count)
 mesh.receiveShadow=true
 return mesh
}
// Distant façades retain large front-facing surfaces and share the vertex buffers.
function prospectGeometry(name,source){
 const key=name+'-far'
 if(!districtGeometry.has(key)){
  const reduced=new T.BufferGeometry(),indices=[]
  for(const [key,attr] of Object.entries(source.attributes))reduced.setAttribute(key,attr)
  const p=source.attributes.position
  for(let i=0;i<p.count;i+=3){
   const area=(p.getX(i+1)-p.getX(i))*(p.getY(i+2)-p.getY(i))
             -(p.getX(i+2)-p.getX(i))*(p.getY(i+1)-p.getY(i))
   if(area<-.055)indices.push(i,i+1,i+2)
  }
  reduced.setIndex(indices)
  districtGeometry.set(key,reduced)
 }
 return districtGeometry.get(key)
}
function installSurvey(){
 const material=new T.MeshLambertMaterial({vertexColors:true,side:T.DoubleSide})
 const batches=new Map(),m=new T.Matrix4()
 function add(name){
  if(!batches.has(name))batches.set(name,[])
  m.toArray(batches.get(name),batches.get(name).length)
 }
 // A thin layer of the existing leaf atlas softens the clipped silhouettes.
 const leaves=new T.InstancedMesh(shrubs.geometry,shrubs.material,512)
 leaves.count=0
 leaves.receiveShadow=true
 const tint=new T.Color(.49,.65,.41),dark=new T.Color(.33,.51,.31)
 // Ground the BRUM garden only after loading both sides of the tile edge.
 for(const [name,x,,z,a] of brumGallerySiteLayout){
  if(!marketGardenParts.has(name))continue
  const X=776+x,Z=56+z,c=Math.cos(a),s=Math.sin(a)
  const h=terrainHeight(X,Z)
  m.makeRotationY(a).setPosition(X,h,Z)
  if(name==='brumThuja'){
   for(let j=0;j<7;j++)for(let i=0;i<6;i++){
    const r=.54-.23*(j/6)**3,t=i*Math.PI/3+j*.78
    plantCard(leaves,X+r*Math.sin(t),h+.22+j*.69,Z+r*Math.cos(t),r*1.76,1.25,t,dark)
   }
  }else{
   for(const side of [-1,1]){
    const u=X+side*s*.44,v=Z+side*c*.44
    plantCard(leaves,u,terrainHeight(u,v)-.04,v,1.4,1.14,a,tint)
   }
   for(let i=0;i<3;i++)plantCard(leaves,X,h+.42,Z,1.19,.72,a+i*Math.PI/3,tint)
   m.elements[1]=terrainHeight(X+c*.5,Z-s*.5)-terrainHeight(X-c*.5,Z+s*.5)
   m.elements[9]=terrainHeight(X+s*.5,Z+c*.5)-terrainHeight(X-s*.5,Z-c*.5)
  }
  add(name)
 }
 groundBatch(leaves,16,6)()
 world.add(leaves)
 // Shear the section with the slope. Posts stay vertical on both ends.
 for(const [id,name,h,parts] of districtSurvey.lines)for(const p of parts){
  if(id===1071092612)continue // linked hedge modules from the BRUM scene
  // Museum railings replace these generic concrete panels. Keep the
  // separate sections beyond the stairs and the bridge untouched.
  if((id===498237784&&p[0]===348.86)||(id===498237785&&p[0]===389.22))continue
  for(let i=2;i<p.length;i+=2){
   const x=p[i-2],z=p[i-1],dx=p[i]-x,dz=p[i+1]-z,l=Math.hypot(dx,dz)
   if(l<.05)continue
   const n=Math.ceil(l/3.2)
   let y=terrainHeight(x,z)
   for(let j=1;j<=n;j++){
    const u=x+dx*j/n,v=z+dz*j/n,b=terrainHeight(u,v)
    m.set(dx/(3*n),0,-dz/l,u-dx/(2*n),(b-y)/3,h,0,(y+b)/2,dz/(3*n),0,dx/l,v-dz/(2*n),0,0,0,1)
    add(name);y=b
   }
  }
 }
 for(const [,x,z] of districtSurvey.posts){
  m.makeTranslation(x,terrainHeight(x,z),z);add('gatepost')
 }
 for(const [,x,z,name,angle] of districtSurvey.markers){
  m.makeRotationY(angle).setPosition(x,terrainHeight(x,z),z);add(name)
 }
 for(const [name,values] of batches){
  const mesh=districtMesh(name,material,values.length/16)
  mesh.instanceMatrix.array.set(values)
  mesh.frustumCulled=false
  groundBatch(mesh,48,name==='plane'?22:name==='column'?15:5)()
  world.add(mesh)
 }
}
function districtTile(group,material){
 const items=new Map(),m=new T.Matrix4()
 function put(name,x,y,z,a,w=1,h=1,d=1,tint,slope=0,tilt=0){
  if(!items.has(name))items.set(name,[])
  m.makeRotationY(a).scale(new T.Vector3(w,h,d)).setPosition(x,y,z)
  m.elements[1]=slope
  if(tilt)m.multiply(new T.Matrix4().makeRotationZ(tilt))
  items.get(name).push([m.clone(),tint])
 }
 function sign(text,x,y,z,a,off,w,h,ink,compact=false){
  const canvas=document.createElement('canvas')
  canvas.width=compact?192:1024;canvas.height=96
  const ctx=canvas.getContext('2d')
  ctx.textAlign='center';ctx.textBaseline='middle';ctx.font='bold 86px Arial'
  if(compact){ctx.fillStyle='#21519a';ctx.fillRect(0,0,192,96)}
  ctx.fillStyle=ink;ctx.fillText(text,canvas.width/2,50,canvas.width-24)
  const map=new T.CanvasTexture(canvas);map.colorSpace=T.SRGBColorSpace
  const panel=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({map,alphaTest:.47}))
  panel.userData.districtSign=true
  panel.rotation.y=a+Math.PI
  panel.position.set(x-Math.sin(a)*off,y,z-Math.cos(a)*off)
  group.add(panel)
 }
 function landmark(id,y){
  if(id===223584623){
   put('vegaTowerHouse',860,y,-302,0)
   put('vegaTowerSite',860,y,-302,0)
   return true
  }
  if(id===223584625){
   put('vegaHouse',860,y,-375,0)
   put('vegaSite',860,y,-375,0)
   const a=-Math.PI/2+.042
   sign('ВЕГА',886,y+24.47,-370,a,.18,21,2.4,'#c53732')
   sign('Сільпо',874.6,y+19.89,-409,a,.27,20,2.7,'#ef832b')
   return true
  }
  if(id===91230519){
   for(const [name,u,h,v,angle] of germesKitLayout){
    const x=1227+u,z=-45+v
    put(name,x,(name==='germesCycles'||name==='germesGate'?terrainHeight(x,z):y)+h,z,angle)
   }
   const a=Math.atan2(48.1,51.2)
   sign('Гермес',1191.54,y+19.81,-63.7,a,.49,29,3.54,'#b32641')
   sign('ТОРГОВО-РОЗВАЖАЛЬНИЙ ЦЕНТР',1191.54,y+16.9,-63.7,a,.42,26,1.14,'#932640')
   sign('Сільпо',1207.6,y+5.88,-78.86,a,.47,15,2.1,'#ff9944')
   return true
  }
  if(id===281028373){
   const {x,z,a}=bandery207Site
   put('bandery207',x,y,z,a)
   return true
  }
  if(cottages[id]){
   const [x,z]=cottages[id]
   put('cottage'+id,x,y,z,0)
   return true
  }
  if(id===192912485){
   const angle=Math.atan2(-.75,.66),c=Math.cos(angle),s=Math.sin(angle)
   put('haiok224',-4385.38,y,-891.02,angle)
   function garden(name,u,v){
    const x=-4385.38+u*c-v*s,z=-891.02-u*s-v*c
    const rise=(terrainHeight(x+c,z-s)-terrainHeight(x-c,z+s))*.5
    put(name,x,terrainHeight(x,z),z,angle,1,1,1,null,0,Math.atan(rise))
   }
   for(const u of [-38,-20,1,18,34])garden('haiokBed',u,13)
   // Leave three breaks for access and keep the path next to the wall clear.
   for(let u=-40;u<=38;u+=2){
    if(u===-26||u===0||u===26)continue
    garden('haiokRail',u,18)
    if(u%8!==0)garden('haiokHedge',u,17.1)
   }
   return true
  }
  if(id===293218157){
   put('cornerShop',-1965.7,y,-2259.6,0)
   const a=Math.atan2(-49.7,-53.9)
   sign('ПРОДУКТИ',-1965.7+5.8*Math.cos(a),y+3.55,-2259.6-5.8*Math.sin(a),a,.58,8.2,.64,'#702d24')
   sign('ПРОДУКТИ',-1967.2,y+3.55,-2261.05,Math.atan2(-2.9,3),.58,3.65,.53,'#702d24')
   sign('АПТЕКА',-1981.3,y+3.55,-2275.85,Math.atan2(-10.1,9.6),.58,6,.58,'#314333')
   return true
  }
  if(id===128911417){
   for(const [name,x,z,h,a] of house64){
    put(name,x,name==='bc64_bench'?terrainHeight(x,z):y+h,z,a)
    if(name==='bc64_entry')sign('ПЕРУКАРНЯ',x-2.01*Math.cos(a),y+3.29,z+2.01*Math.sin(a),a,2.44,2.47,.36,'#fff')
   }
   return true
  }
  if(id===223327715){put('magdalene',695.9,y,1308.82,2.7);return true}
  if(id===294722469){put('panteleimon',1243.21,y,-2261.34,1.88);return true}
  if(id===97245652){
   put('board',6300,y+15.41,1608.63,-.342)
   sign('ROSAVA',6300,y+16.58,1608.63,-.342,.284,23,2.24,'#1d558c')
  }
  if(id===1070814821){put('shukhov',937.12,y,-823.55,0);return true}
  if(id===660357919){put('ruins',-2347,y,-1397,.428);return true}
  if(id===95943974){
   const a=Math.atan2(.468,-.885)
   put('station',330.9,y,-1598.35,a)
   for(const u of [-19.05,-11.7,7.1,14.6]){
    const v=u<0?18.4:19.2
    const x=330.9+.884*u+.468*v,z=-1598.35+.468*u-.884*v
    put('stationBed',x,terrainHeight(x,z),z,a)
   }
   sign('ВОКЗАЛ',330.9,y+9.62,-1598.35,a,12.76,4.64,.72,'#fff6d8')
   sign('БІЛА ЦЕРКВА',330.9,y+9.62,-1598.35,a+Math.PI,12.87,6.2,.65,'#fff6d8')
   return true
  }
  if(id===95842995){
   const a=Math.atan2(.132,-.991)
   put('rosava',3487.7,y,1201,a)
   sign('РОСАВА',3487.7,y+11.85,1201,a,4.6,22,1.37,'#723525')
   return [1]
  }
  if(id===98661541){
   const a=Math.atan2(.4,-.916)
   put('market',-1023.5,y,-1590.5,a)
   sign('КРИТИЙ РИНОК',-1023.5,y+3.99,-1590.5,a,3.23,18,1.14,'#ffffff')
   return [1,2]
  }
  if(id===257353551){
   const a=Math.atan2(-.998,-.061)
   put('arena',4559,y,1324,a)
   sign('ЛЬОДОВА АРЕНА',4559,y+8.32,1324,a,1.33,22,1.4,'#12437c')
   return [2,3]
  }
  if(id===108634077){
   const a=Math.atan2(.497,-.868)
   for(const [x,z] of [[-178.6,-1144.3],[-226.6,-1171.7]])for(let i=0;i<10;i++){
    const t=2.2+i*4.4
    put('storeBay',x-.868*t-.07,y,z-.497*t+.12,a)
   }
   put('ridge',-217.9,y+4.34,-1175,a,100,2.44,15.2)
   return [6,10]
  }
 }
 function frontage(id,use,n,h,base,j,entry,a,b,c,s,l,signum){
  const turn=-Math.atan2(s,c)+(signum<0?Math.PI:0)
  const X=t=>a+c*t+s*signum*.09,Z=t=>b+s*t-c*signum*.09
  const centre=l/2,x=X(centre),z=Z(centre)
  if(id===283851620&&(j===0||j===2)){
   // The photographed end has a single window stack, with the rest left solid.
   const t=l*.64,step=(h-.68)/n
   for(let floor=0;floor<n;floor++)
    put('lrH0',a+c*t,base+.49+floor*step,b+s*t,turn,1,step/3)
   return true
  }
  const rows=lowrise[id]?.[j]
  if(rows){
   const bay=l/rows.length,step=(h-.68)/n
   for(let k=0;k<rows.length;k++){
    const t=(k+.5)*bay
    if(id===283851620&&rows[k].startsWith('H5')&&k===10)
     sign('219',a+c*(t+3.1),base+3.34,b+s*(t+3.1),turn,.13,.63,.315,'#ffffff',true)
    for(let level=0;level<=n;level++){
     const code=rows[k].slice(level*2,level*2+2)
     put('lr'+code,a+c*t,base+.49+level*step,b+s*t,turn,bay/3.4,level===n?1:step/3)
    }
   }
   return true
  }
  const columns=prospect[id]?.[j]
  if(columns&&n===9){
   const bay=l/columns.length,step=(h-1.36)/9
   for(let k=0;k<columns.length;k++){
    const t=(k+.5)*bay
    if(columns[k][0]==='z'||columns[k][0]==='y'){
     const side=k===0?-1:1,at=t-side*bay
     sign(columns[k][0]==='z'?'38':'51',a+c*at,base+3.26,b+s*at,turn,.15,.65,.325,'#fff',true)
    }
    for(let level=0;level<10;level++){
     put('pr'+columns[k][level],a+c*t,base+.54+level*step,b+s*t,turn,bay/3.4,level===9?1:step/3)
    }
   }
   return true
  }
  const shop=[95828208,108729262,132078179,132220659,135188689,813465591,900354517,1070725846].includes(id)
  const vel=id===87370654
  if(j===entry&&l>=8.25&&(vel||shop||use==='retail'||use==='commercial')){
   const count=Math.ceil(l/4.15),bay=l/count
   const scale=Math.min(1,h/4)
   for(let k=0;k<count;k++){
    const t=(k+.5)*bay
    put(vel?'blueShop':'storefront',X(t),base,Z(t),turn,bay/4,scale)
   }
   if(h>6.2&&!vel){
    const layers=Math.max(1,n-1)
    for(let i=0;i<count;i++){
     const t=(i+.5)*bay
     for(let k=0;k<layers;k++){
      put('office',X(t),base+4.08+k*(h-4.08)/layers,Z(t),turn,bay/3.6,(h-4.08)/layers/3.56)
     }
    }
   }
   put(vel?'velmart':'sliding',x,base,z,turn,1,scale)
   if(vel){
    put('board',x,base+4.41,z,turn,1.26,1.32)
    sign('ВЕЛМАРТ',x,base+5.88,z,turn,.28,27,2.66,'#cc292b')
    sign('ГІПЕРМАРКЕТ',x,base+3.51,z,turn,2.32,7,.64,'#ffffff')
   }else if(shop)sign('АТБ  МАРКЕТ',x,base+3.53*scale,z,turn,2.32,7.44,.81*scale,'#ffffff')
   return true
  }
  if(id===97245652&&l>1.8){
   const count=Math.max(1,Math.round(l/3.5))
   for(let i=0;i<count;i++){
    const t=l*(i+.5)/count
    for(let k=0;k<n;k++)put('office',X(t),base+k*h/n,Z(t),turn,l/count/3.6,h/n/3.56)
   }
   if(j===entry)put('velmart',x,base,z,turn,.68)
   return true
  }
  if(!['industrial','warehouse','hangar'].includes(use)||n>1||h<5||l<6)return false
  const count=Math.max(1,Math.round(l/6.1)),bay=l/count
  for(let i=0;i<count;i++){
   const t=bay*(i+.5)
   put('industrial',X(t),base,Z(t),turn,bay/6,h/8)
   if(j===entry&&(i===Math.floor(count*.5)||i%8===1&&count>5)){
    put('shutter',X(t)+s*signum*.44,base,Z(t)-c*signum*.44,turn,bay/6,Math.min(1,h/6))
   }
   if(j===entry&&i%4===0){
    put('extractor',X(t)-s*signum*2,base+h+.34,Z(t)+c*signum*2,turn)
   }
  }
  return true
 }
 function finish(){
  const color=new T.Color()
  for(const [name,list] of items){
   const mesh=districtMesh(name,material,list.length)
   list.forEach(([matrix,tint],i)=>{
    mesh.setMatrixAt(i,matrix)
    if(tint)mesh.setColorAt(i,color.set(tint))
   })
   if(/^(pr.|lr..)$/.test(name)){
    mesh.userData.facades=[mesh.geometry,prospectGeometry(name,mesh.geometry)]
   }
   mesh.castShadow=!['drain','garage','garageHood','garagePlain','casing','privet','pier','stake'].includes(name)
   group.add(mesh)
  }
 }
 return {landmark,put,finish,frontage}
}
