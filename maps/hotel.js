// Soborna 1. Both flights are measured from their outer edges.
let hotelSteps=(x,z,y)=>y
let sobornyiBase
function hotel(){
 const x=439.75,z=527.45
 sobornyiBase=pad
 const flights=[[449.37,454.26,528,4.48],[445.48,449.78,515.23,1.93]]
 hotelSteps=(u,v,y)=>{
  if(u<445.48||u>454.26)return y
  for(const [start,end,mid,w] of flights){
   if(u>=start&&u<=end&&Math.abs(v-mid)<=w)
    return sobornyiBase+.155*Math.min(6,1+Math.floor((end-u)/.46))
  }
  return y
 }
 Object.assign(cityKit,sobornyiSite)
 for(const name of ['sobornyiHouse','sobornyiStairs'])facadePart(name,x,0,z)
 cityAdditions.push(['sobornyiGarden',x,0,z,0,1,1,true])
 const f=parkFrame(x,z,0)
 f.solid(1,-12.22,9.5,6.8)
 for(const [start,end,mid,w] of flights){
  for(const side of [-1,1])f.solid((start+end)/2-x,mid-z+side*(w-.19),end-start,.07)
 }
 for(const [lo,hi] of [[-12,-5.7],[4.65,9.75],[14.64,18.64]])f.solid(16,-(lo+hi)/2,.08,hi-lo)
 f.solid(14.61,9.15,1,6.5)
 const [,name,,,color]=businesses.find(([id])=>id===284503441)
 letters(name,7.99,.9,color,x+12.51,3.98,528,Math.PI/2)
 displayedBusinesses.push([name,x+12.51,528])
 const cv=document.createElement('canvas');cv.width=512;cv.height=1024
 const ctx=cv.getContext('2d')
 const bg=ctx.createLinearGradient(0,0,20,1024);bg.addColorStop(0,'#a4bbc8');bg.addColorStop(.52,'#8294a0');bg.addColorStop(1,'#2e3934')
 ctx.fillStyle=bg;ctx.fillRect(0,0,512,1024)
 for(let i=0;i<500;i++){
  const u=randomTown()*512
  ctx.fillStyle='rgba(28,47,38,.22)';ctx.beginPath();ctx.arc(u,950+randomTown()*220-340*Math.sin(u/194),randomTown()*60,0,7);ctx.fill()
 }
 const glass=new T.CanvasTexture(cv);glass.colorSpace=T.SRGBColorSpace
 const pane=new T.MeshStandardMaterial({map:glass,metalness:.18,roughness:.27,emissiveMap:glass,emissive:0x888888})
 pane.userData.hotelGlass=true
 const [coords,groups]=sobornyiSite.sobornyiWindows
 const geometry=new T.BufferGeometry(),uv=[]
 for(let i=0;i<coords.length;i+=12)uv.push(0,0,1,0,1,1,0,1)
 geometry.setAttribute('position',new T.Float32BufferAttribute(coords,3))
 geometry.setAttribute('uv',new T.Float32BufferAttribute(uv,2))
 geometry.setIndex(Object.values(groups).flat())
 geometry.computeVertexNormals()
 const panes=new T.Mesh(geometry,pane)
 panes.name='sobornyiWindows'
 panes.position.set(x,pad,z)
 world.add(panes)
 const vertical=document.createElement('canvas')
 vertical.width=128;vertical.height=768
 const ink=vertical.getContext('2d')
 ink.fillStyle='#aa3327';ink.font='bold 110px Arial';ink.textAlign='center'
 Array.from('ГОТЕЛЬ').forEach((ch,i)=>ink.fillText(ch,64,i*128+103))
 const marker=new T.CanvasTexture(vertical);marker.colorSpace=T.SRGBColorSpace
 const hotelName=new T.Mesh(new T.PlaneGeometry(.86,5.16),new T.MeshBasicMaterial({map:marker,transparent:true}))
 hotelName.position.set(x+5.96,pad+8.96,z-9.92);hotelName.rotation.y=Math.PI/2;world.add(hotelName)
 const sign=document.createElement('canvas');sign.width=1024;sign.height=128
 const ct=sign.getContext('2d');ct.font='bold 100px Arial';ct.textAlign='center';ct.fillStyle='#902d20';ct.fillText('С О Б О Р Н И Й',512,106,980)
 const label=new T.CanvasTexture(sign);label.colorSpace=T.SRGBColorSpace
 const board=new T.Mesh(new T.PlaneGeometry(7.6,.89),new T.MeshBasicMaterial({map:label,transparent:true}))
 board.position.set(x+11.34,pad+11.21,z+2.25);board.rotation.y=1.37;world.add(board)
 for(let i=0;i<9;i++){
  let X=453.5+Math.sin(i)*1.3,Z=534+i*2.7
  if(i<2||i>7)plantTree(X,Z,2,7+i%3*.39,i*2.35)
 }
 for(const [a,b] of [[455,519],[460,539],[440,561],[435,565],[461,520],[441,500],[453,504],[424,510]])addTree(a,b)
}

// Short end of Soborna 1/1 seen from the roundabout.
function hotelWing({l,boxAt:b},h){
 const cream='#fff4dc',sand='#d89d60',stone='#92877c'
 b(l/2,.055,h/2,l,h,.13,sand)
 b(l/2,.11,1.42,l,2.84,.22,stone)
 b(l/2,.23,h-.23,l,.21,.56,cream)
 b(l/2,.22,3.42,l,.16,.51,cream)
 function windowAt(t,y,w,d){
  b(t,d,y,w,1.91,.094,'#455962')
  for(const k of [-1,0,1])b(t+k*w/2,d+.07,y,.064,1.95,.07,cream)
  b(t,d+.09,y+.59,w,.068,.08,cream)
  b(t,d+.09,y-1,w+.19,.084,.35,cream)
 }
 for(const t of [8.44,11.52,14.61,17.8]){
  for(const y of [5.1,8.35])windowAt(t,y,t===11.52?.97:1.39,.19)
 }
 for(const t of [3.7,10.5,15.9])windowAt(t,1.66,3.17,.29)
 b(3.7,.54,5.03,4.36,3.22,1.16,sand)
 windowAt(3.7,5.1,1.2,1.17)
 b(3.7,.61,8.19,4.17,2.76,1.29,'#697d86')
 for(const t of [2.4,3.7,5])windowAt(t,8.25,1.28,1.32)
 for(const y of [6.69,9.64])b(3.7,.69,y,4.67,.17,1.62,cream)
 for(const t of [7,15]){
  b(t,-3.6,h+1.58,1.36,3.13,.89,stone)
  b(t,-3.6,h+3.18,1.64,.18,1.06,cream)
 }
}
