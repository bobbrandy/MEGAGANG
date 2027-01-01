// Map data is already aligned to the roads. Keep crossings spanning two cells continuous.
function indexStreets(each,at){
 for(const site of canopySites){
  const [,,x,z,,w,d]=site
  each([x,z],cell=>(cell.canopies??=[]).push(site),Math.hypot(w,d)/2+2)
 }
 for(const stripe of streetSurvey.stripes){
  const [,x,z,,w]=stripe
  each([x,z],cell=>(cell.crossings??=[]).push(stripe),w*.5+3)
 }
 for(const item of [...streetSurvey.fixtures,...streetDetails,...canopySites]){
  const [,name,x,z]=item
  const cell=at(x,z)
  if(cell)(cell.furniture??=[]).push(item)
  if(name==='shelter')each([x,z],near=>(near.shelters??=[]).push(item),3.7)
 }
 for(const anchor of streetSurvey.trees){
  const [,x,z]=anchor,cell=at(x,z)
  if(cell)(cell.mappedTrees??=[]).push(anchor)
 }
}
function streetPaint(cell,ctx){
 for(const [,,x,z,a] of cell.shelters||[]){
  ctx.save()
  ctx.translate(x,z);ctx.rotate(-a)
  ctx.fillStyle='#b9ac9c'
  ctx.fillRect(-2.51,-1.62,5.02,2.73)
  ctx.restore()
 }
 // The asphalt shader interprets the red channel as paint coverage.
 for(const [,x,z,a,w] of cell.crossings||[]){
  ctx.save()
  ctx.translate(x,z);ctx.rotate(-a)
  const n=Math.max(3,Math.floor(w/1.03)),step=(w-.32)/n
  ctx.fillStyle='#595959'
  ctx.fillRect(-1.99,-w*.5+.14,3.98,w-.28)
  ctx.fillStyle='#ff5959'
  for(let i=0;i<n;i++)ctx.fillRect(-1.67,-w*.5+.16+step*(i+.22),3.34,step*.56)
  ctx.restore()
 }
}

// Both sides use the same atlas cell. Share one material across streamed tiles.
let stopLettering
function stopLabels(group,stops){
 if(!stops.some(r=>r[3]))return
 if(!stopLettering){
  const labels=[...new Set(streetSurvey.stops.map(r=>r[4]).filter(Boolean))]
  const rows=Math.ceil(labels.length/4),canvas=document.createElement('canvas')
  canvas.width=2048;canvas.height=rows*80
  const ctx=canvas.getContext('2d')
  ctx.textAlign='center';ctx.textBaseline='middle'
  ctx.font='bold 54px Arial';ctx.fillStyle='#ffffff'
  labels.forEach((name,i)=>ctx.fillText(name,256+512*(i%4),40+80*Math.floor(i/4),488))
  const map=new T.CanvasTexture(canvas)
  map.colorSpace=T.SRGBColorSpace;map.anisotropy=4
  stopLettering={labels,rows,material:new T.MeshBasicMaterial({map,alphaTest:.34})}
 }
 const {labels,rows,material}=stopLettering
 const points=[],uv=[]
 for(const [x,z,a,name] of stops){
  if(!name)continue
  const i=labels.indexOf(name),y=terrainHeight(x,z)+3.36
  for(const angle of [a,a+Math.PI]){
   const c=Math.cos(angle),s=Math.sin(angle)
   for(const [u,v] of [[0,0],[1,0],[1,1],[0,0],[1,1],[0,1]]){
    const t=(u-.5)*2.43
    points.push(x+c*t+s*.052,y+(v-.5)*.367,z-s*t+c*.052)
    uv.push((i%4+u)/4,1-(Math.floor(i/4)+1-v)/rows)
   }
  }
 }
 const geo=new T.BufferGeometry()
 geo.setAttribute('position',new T.Float32BufferAttribute(points,3))
 geo.setAttribute('uv',new T.Float32BufferAttribute(uv,2))
 group.add(new T.Mesh(geo,material))
}

function underCanopy(cell,x,z){
 return cell.canopies?.some(([,,u,v,a,w,d])=>{
  const c=Math.cos(a),s=Math.sin(a)
  return Math.abs((x-u)*c-(z-v)*s)<w/2+1.5 && Math.abs((x-u)*s+(z-v)*c)<d/2+1.5
 })
}
