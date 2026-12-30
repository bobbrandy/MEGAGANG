// Local landmark based on the mapped outline and an archival street photograph.
let hotelSteps=(x,z,y)=>y
function hotel(){
 const base=pad
 hotelSteps=(x,z,y)=>{
  if(Math.abs(z-528)>3.3||x<450.2||x>454.26)return y
  return base+.155*Math.min(6,1+Math.floor((454.26-x)/.46))
 }
 const x=439.75,z=527.45,stone='#ada698',cream='#efebe2',gold='#d89d60',charcoal='#514e4c'
 function drum(y,r,h,c,top=r){batch(new T.CylinderGeometry(top,r,h,76),c,x,y,z)}
 drum(1.86,11.23,3.72,stone);drum(7.7,11.15,8,gold)
 drum(3.77,11.32,.19,cream);drum(11.62,11.4,.28,cream)
 drum(12.58,11.18,1.73,'#697d86');drum(13.54,11.65,.23,charcoal)
 drum(13.83,11.57,.4,charcoal,5);drum(15.85,3.8,3.92,'#923d32',.03)
 for(const y of [11.77,13.43])drum(y,11.51,.094,cream)
 for(let j=0;j<20;j++){
  const a=j*Math.PI/10
  const rib=new T.CylinderGeometry(.025,.038,5.46,5).rotateX(-.768)
  batch(rib,'#71392f',x+1.91*Math.sin(a),15.85,z+1.91*Math.cos(a),a)
 }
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
 function opening(X,Z,A,w,y,h){
  const m=new T.Mesh(new T.PlaneGeometry(w,h),pane);m.position.set(X,y+pad,Z);m.rotation.y=A;world.add(m)
  for(const s of [-1,1]){
   batch(new T.BoxGeometry(.073,h,.105),cream,X+s*Math.cos(A)*w/2,y,Z-s*Math.sin(A)*w/2,A)
   batch(new T.BoxGeometry(w+.14,.095,.16),cream,X,y+s*h/2,Z,A)
  }
  batch(new T.BoxGeometry(w,.07,.07),cream,X,y+h*.23,Z,A)
  if(w>1.65)batch(new T.BoxGeometry(.065,h,.075),cream,X,y,Z,A)
 }
 for(let i=0;i<26;i++){
  const a=i/26*Math.PI*2,s=Math.sin(a),c=Math.cos(a)
  for(const y of [2,5.63,9.24]){
   if(y===2&&(i===6||i===7))continue
   const width=i%2?.97:2.47
   opening(x+s*11.26,z+c*11.26,a,width,y,2.88)
   batch(new T.BoxGeometry(width+.21,.093,.37),cream,x+s*11.34,y-1.48,z+c*11.34,a)
  }
 }
 for(let i=0;i<52;i++){
  const a=i*Math.PI/26;batch(new T.BoxGeometry(.07,1.79,.11),charcoal,x+11.2*Math.sin(a),12.6,z+11.2*Math.cos(a),a)
 }
 const sign=document.createElement('canvas');sign.width=1024;sign.height=128
 const ct=sign.getContext('2d');ct.font='bold 100px Arial';ct.textAlign='center';ct.fillStyle='#902d20';ct.fillText('С О Б О Р Н И Й',512,106,980)
 const label=new T.CanvasTexture(sign);label.colorSpace=T.SRGBColorSpace
 const board=new T.Mesh(new T.PlaneGeometry(7.6,.89),new T.MeshBasicMaterial({map:label,transparent:true}))
 board.position.set(x+11.17,pad+11.08,z+2.25);board.rotation.y=1.37;world.add(board)
 for(let i=0;i<6;i++)batch(new T.BoxGeometry(4.06-i*.46,.155,6.6),stone,452.23+i*-.23,.08+i*.15,528)
 batch(new T.BoxGeometry(.55,3.2,4.7),charcoal,451,1.74,528)
 for(let s of [-1,1]){
  batch(new T.BoxGeometry(.18,2.28,1.6),'#354957',451.26,2.07,528+s*.86)
  batch(new T.BoxGeometry(.09,.69,.047),cream,451.4,2.02,528+s*.18)
  batch(new T.BoxGeometry(.12,.068,1.61),charcoal,451.37,2.78,528+s*.86)
  for(const k of [0,2,4]){
   batch(new T.CylinderGeometry(.036,.036,.89,8),charcoal,454.02-k*.46,.6+k*.155,528+s*2.88)
  }
  batch(new T.BoxGeometry(2.42,.068,.068).rotateZ(-.325),charcoal,453.06,1.36,528+s*2.88)
 }
 batch(new T.BoxGeometry(3.4,.21,5.6),'#4a5151',452.28,3.36,528)
 for(let i=0;i<9;i++){
  let X=453.5+Math.sin(i)*1.3,Z=534+i*2.7
  if(i<2||i>7)plantTree(X,Z,2,7+i%3*.39,i*2.35)
 }
 for(const [a,b] of [[455,516],[460,539],[440,561],[435,565],[461,520],[441,500],[453,504],[424,510]])addTree(a,b)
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
