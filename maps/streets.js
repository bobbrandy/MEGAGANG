// Map data is already aligned to the roads. Keep crossings spanning two cells continuous.
function indexStreets(each,at){
 for(const stripe of streetSurvey.stripes){
  const [,x,z,,w]=stripe
  each([x,z],cell=>(cell.crossings??=[]).push(stripe),w*.5+3)
 }
 for(const item of streetSurvey.fixtures){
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
