"""Load an offline copy in headless Chromium and compare indexed collisions to all paths."""
from pathlib import Path
import tempfile,subprocess,os,shutil,re,json
root=Path(__file__).resolve().parents[1]
chrome=os.environ.get('CHROME') or shutil.which('chromium') or '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
code="""
const test={walls:walls.length,positions:0,candidates:0,differences:0,bridge:[]}
g.lineWidth=1.2
function checkPoint(x,z){
 const paths=wallsAt(x,z)
 test.candidates+=paths.length
 test.positions++
 const full=walls.some(p=>g.isPointInPath(p,x,z))
 const stroke=p=>g.isPointInStroke(p,x,z)
 if(full!==insideWall(x,z)||(!full&&walls.some(stroke)!==paths.some(stroke)))test.differences++
}
for(let j=0;j<3200;j++)checkPoint((j*29.183)%1000,(j*339.21)%1000)
for(const [k,d] of data)if(k>=6){
 const [x,z]=d.slice(1).split(' ')[0].split(',').map(Number)
 checkPoint(x,z);checkPoint(x-.48,z+.23)
}
for(const [x,z] of [[776,56],[549,429],[466,698],[346,698],[340,618]]){
 for(let j=0;j<160;j++)checkPoint(x+41*Math.sin(j),z+29*Math.sin(j*1.35))
}
for(const r of [-4.25,0,4.25,-5.56,5.56]){
 let mismatch=0,maxDelta=0,last=null
 const route=Math.abs(r)<5
 for(let j=-15;j<=1300;j++){
  const t=j/10,[x,z]=rosBridge.point(t,r),h=footHeight(x,z)
  if((route||t>=0&&t<=rosBridge.length)&&free(x,z)!==route)mismatch++
  if(last!==null)maxDelta=Math.max(maxDelta,Math.abs(last-h))
  last=h
 }
 test.bridge.push({r,mismatch,maxDelta:+maxDelta.toFixed(4)})
}
test.deckJoins=[0,rosBridge.length].map(t=>{
 const [x,z]=rosBridge.point(t,0)
 const roads=data.filter(([k])=>k===5).map(([,d,,bridge])=>{
  const q=d.slice(1).split(' ').map(pair=>pair.split(',').map(Number))
  if(Math.hypot(q[0][0]-x,q[0][1]-z)>.01)q.reverse()
  return {bridge,q}
 }).filter(({q})=>Math.hypot(q[0][0]-x,q[0][1]-z)<.01)
 return roads.some(r=>r.bridge)&&roads.some(r=>!r.bridge)&&roads.every(({q,bridge})=>
  Math.abs(rosBridge.across(...q[1]))<.01&&
  (rosBridge.along(...q[1])-t)*(t?-1:1)*(bridge?1:-1)>6)
})
test.approaches=[-4.25,0,4.25].flatMap(r=>[0,rosBridge.length].map(end=>{
 const samples=Array.from({length:401},(_,i)=>footHeight(...rosBridge.point(end+(end?1:-1)*i*.1,r)))
 return Math.max(...samples.slice(1).map((v,i)=>Math.abs(v-samples[i])))
}))
test.channel=rosBridge.springings[0]<26&&rosBridge.springings[1]>95&&
 [28,42,60,79,92].every(t=>water.some(p=>g.isPointInPath(p,...rosBridge.point(t,0))))
scene.requestPointerLock=()=>{}
document.querySelector('#start').click();document.querySelector('#weaponPicker [data-weapon]').click()
const waveReady=()=>mobs.filter(m=>m.body.visible).length===battle.wave.count&&mobs.every(m=>{
 const expected=!m.boss&&m.slot<battle.wave.count
 return expected===m.body.visible&&(!expected||free(m.body.position.x,m.body.position.z))
})
test.waveStart=waveReady()
const southwest=parkFrame(776,56,-Math.PI/4)
// Compare all tread tops from the exported Blender mesh with collision heights.
const [stairVertices,stairGroups]=brumGallerySite.brumStair
const stairPose=brumGallerySiteLayout.find(([name])=>name==='brumStair')
const stairFrame=parkFrame(776+stairPose[1],56+stairPose[3],stairPose[4])
const tops=new Map()
for(const i of stairGroups['#bbad98']){
 const y=stairVertices[3*i+1],d=stairVertices[3*i+2]
 if(!tops.has(y))tops.set(y,new Set())
 tops.get(y).add(d)
}
test.stairTreads=Array.from({length:13},(_,i)=>{
 const h=+(.17*(i+1)).toFixed(2),edges=tops.get(h)
 if(!edges||edges.size!==2)return false
 const d=(Math.min(...edges)+Math.max(...edges))/2
 return [-1.4,0,1.4].every(t=>{
  const p=stairFrame.at(t,d)
  return free(...p)&&Math.abs(footHeight(...p)-marketBase-h-stairPose[2])<.001
 })
})
test.annex=[-5,3].every(t=>!free(...southwest.at(t,40))&&free(...southwest.at(t,43)))
test.stairRoutes=[-1.4,0,1.4].every(t=>{
 const walk=Array.from({length:561},(_,i)=>southwest.at(t,15+i*.05))
 const heights=walk.map(p=>footHeight(...p))
 return walk.every(p=>free(...p))&&Math.abs(Math.max(...heights)-marketBase-2.21)<.01&&
  heights.slice(1).every((h,i)=>Math.abs(h-heights[i])<.185)
})
test.beds=[-5,2].every(t=>Array.from({length:65},(_,i)=>free(...southwest.at(t,43+i*.5))).every(Boolean))
const gardenFrame=parkFrame(776,56,5*Math.PI/4)
const gardenPlants=brumGallerySiteLayout.filter(([name])=>marketGardenParts.has(name))
test.marketGarden={
 hedge: gardenPlants.filter(([name])=>name.startsWith('brumHedge')).length,
 trees: gardenPlants.filter(([name])=>name==='brumThuja').length,
 paths: [-7.3,7.3].map(t=>Array.from({length:161},(_,i)=>{
  const [x,z]=gardenFrame.at(t,44+i*.2)
  return free(x,z)&&gardenPlants.every(([,u,,v])=>Math.hypot(x-776-u,z-56-v)>1.2)
 }).every(Boolean))
}
test.pool=!free(776,56)&&Array.from({length:96},(_,i)=>{
 const point=r=>free(776+r*Math.cos(i*Math.PI/48),56+r*Math.sin(i*Math.PI/48))
 return !point(2.1)&&point(3.1)&&point(6)
}).every(Boolean)
test.terraces=Array.from({length:4},(_,i)=>{
 const f=parkFrame(776,56,Math.PI/4+i*Math.PI/2)
 return [7.95,12.28].every(x=>!free(...f.at(x,11.64))&&free(...f.at(x,13.7)))
}).every(Boolean)
test.cafeDeck=[0,1].every(axis=>{
 const f=parkFrame(776,56,-Math.PI/4)
 const point=i=>axis?f.at(10.115,5+i*.1):f.at(5+i*.1,9.64)
 const path=Array.from({length:101},(_,i)=>point(i))
 return path.every((p,i)=>free(...p)&&(!i||Math.abs(footHeight(...p)-footHeight(...path[i-1]))<.1))&&
  Math.abs(footHeight(...point(50))-marketBase-.076)<.001&&
  [7.95,12.28].every(x=>!free(...f.at(x,7.64)))
})
const marketCafeFrame=parkFrame(776,56,7*Math.PI/4)
const marketCafeTables=brumGallerySiteLayout.filter(([name])=>name==='brCafe')
test.galleryCafe=marketCafeTables.length===4&&marketCafeTables.every(([,x,y,z])=>
 !free(776+x,56+z)&&Math.abs(y-2.222)<.001)&&
 Array.from({length:4},(_,j)=>-7.18-j*5.36).every(t=>
  !free(...marketCafeFrame.at(t,33.44))&&free(...marketCafeFrame.at(t,32.25)))
test.gallery=[]
for(const [side,sign] of [[0,1],[1,-1],[1,1],[2,-1]]){
 const f=parkFrame(776,56,Math.PI/4+side*Math.PI/2)
 const path=Array.from({length:270},(_,j)=>f.at(sign*(5.4+j*.1),32.31))
 const clear=path.every(p=>free(...p)&&Math.abs(footHeight(...p)-marketBase-2.22)<.015)
 const bays=Array.from({length:5},(_,j)=>[6.1,7.18,8.25].every(u=>{
  const t=sign*(u+5.36*j)
  return Array.from({length:35},(_,i)=>free(...f.at(t,32.31+i*.1))).every(Boolean)
 }))
 test.gallery.push({clear,bays})
}
// Follow the centre of both legs round each corner and test the protective rail
// independently of the five open bays on the high side.
test.galleryTurns=[]
for(let side=0;side<4;side++){
 const f=parkFrame(776,56,Math.PI/4+side*Math.PI/2)
 const next=parkFrame(776,56,Math.PI/4+((side+1)%4)*Math.PI/2)
 const walk=[]
 for(let j=0;j<=270;j++){
  walk.push(f.at(32.31-j*.1,32.31))
  walk.unshift(next.at(-32.31+j*.1,32.31))
 }
 if(Math.hypot(walk[270][0]-walk[271][0],walk[270][1]-walk[271][1])>.001)throw Error("gallery corner")
 const clear=walk.every(p=>free(...p)&&Math.abs(footHeight(...p)-marketBase-2.22)<.015)
 const piers=[-1,1].every(s=>[30.7,34.1].every(d=>!free(...f.at(4*s,d))))
 const passage=[31.92,32.31,32.65].every(d=>{
  let prev=marketBase+2.22
  for(let i=-54;i<=54;i++){
   const pt=f.at(i*.1,d),h=footHeight(...pt)
   if(!free(...pt)||Math.abs(h-prev)>.16)return false
   prev=h
  }
  return true
 })
 const rails=[-1,1].every(s=>[0,1,2,3,4,5].every(j=>{
   const highDrop=side===3||j>=1&&(side===0&&s<0||side===2&&s>0)
   const t=s*(4.5+5.36*j+(j===5?1.4:2.68))
   return !highDrop||!free(...f.at(t,33.92))
 }))
 test.galleryTurns.push({clear,piers,passage,rails})
}
const oneFront=parkFrame(780.46,226.685,-Math.atan2(37.71,35.5))
const oneSide=parkFrame(798.21,245.54,-Math.atan2(14.01,-15))
const oneScale=buildingScales.find(b=>b.id===96713005)
test.squareOne={
 floors:oneScale.count===4&&Math.abs(oneScale.wall-14.08)<.001,
 entries:[-3,0,3].every(n=>Array.from({length:61},(_,i)=>free(...oneFront.at(n*Math.hypot(35.5,37.71)/13,-.94-i*.1))).every(Boolean)),
 bench:!free(...oneSide.at(2.28,-.82)),
 footway147565159:Array.from({length:101},(_,i)=>free(...oneSide.at(.1*i,-1.55))).every(Boolean),
 pavement:Array.from({length:201},(_,i)=>free(...oneSide.at(.1*i,-2.62))).every(Boolean),
 gap:Array.from({length:56},(_,i)=>free(...oneSide.at(9.4,-1-.1*i))).every(Boolean),
 rail:[1,4,7,12,16,19].every(t=>{
   const p=oneSide.at(t,-4.52)
   return !free(...p)&&Math.abs(footHeight(...p)-squareOneDatum+.404-.006*t)<.075
 })
}
const twoFrame=parkFrame(723.71,164.375,-Math.atan2(36.91,35.8))
const coffeeStep=Math.hypot(35.8,36.91)/15
test.squareTwo={
 doors:[-5,0,4].every(n=>Array.from({length:61},(_,i)=>free(...twoFrame.at(n*coffeeStep,-.95-i*.1))).every(Boolean)),
 rail:!free(...twoFrame.at(-24.4,-2.75)),
 parapet:[-4,4].every(t=>!free(...twoFrame.at(-5*coffeeStep+t,-4))),
 pavement:Array.from({length:201},(_,i)=>free(...twoFrame.at(-25+.25*i,-5.5))).every(Boolean)
}
const kyivTest=parkFrame(670.61,106.565,kyivAngle)
const kurbasaSide=parkFrame(688.61,125.12,-Math.atan2(19,-19.7))
test.kyivHotel={
 approach:[-.55,0,.55].every(t=>Array.from({length:60},(_,j)=>{
  const d=3.62-j*.05,p=kyivTest.at(t,-d)
  const rise=d>2.865?null:d>2.555?.13:d>2.245?.26:.39
  return free(...p)&&(rise===null||Math.abs(footHeight(...p)-kyivDatum-rise)<.001)
 }).every(Boolean)),
 columns:[-5.78,-2.04,2.04,5.78].every(t=>!free(...kyivTest.at(t,-1.43))),
 side:Array.from({length:101},(_,j)=>4.5+j*.2).every(t=>
  !free(...kurbasaSide.at(t,-2.22))&&free(...kurbasaSide.at(t,-3.65))),
 walk:Array.from({length:201},(_,j)=>free(...kyivTest.at(-24+j*.24,-3.83))).every(Boolean)
}
test.marketGrade=[0,1,2].map(side=>{
 const f=parkFrame(776,56,Math.PI/4+side*Math.PI/2)
 const samples=Array.from({length:471},(_,i)=>footHeight(...f.at(0,14+i*.1)))
 return {rise:+(samples[208]-samples[0]).toFixed(2),maxSlope:+Math.max(...samples.slice(1).map((v,i)=>10*Math.abs(v-samples[i]))).toFixed(3)}
})
const poetTest=parkFrame(858.98,351.84,poetAngle)
test.memorial=[0,1,2,3].every(i=>{
 const at=d=>poetTest.at(Math.cos(i*Math.PI/2)*d,Math.sin(i*Math.PI/2)*d)
 return !free(...at(.68))&&[[1.55,.44],[1.75,.31],[2.5,.18],[3.5,.18]].every(([r,y])=>
  free(...at(r))&&Math.abs(footHeight(...at(r))-poetBase-y)<.001)
})
const fourFront=parkFrame(831.71,345.07,-Math.atan2(32.7,-9.4))
test.fourWalk=Array.from({length:131},(_,i)=>free(...fourFront.at(.7+i*.25,-2.36))).every(Boolean)
// Trace the actual door normal from just outside the 0.6 m wall collision radius.
const salonWall=parkFrame(815.01,340.36,-Math.atan2(4.71,16.7))
const salonCentre=((819-815.01)*16.7+(344-340.36)*4.71)/Math.hypot(16.7,4.71)
test.salonWalk=!free(...salonWall.at(salonCentre,-.55))&&[-.45,0,.45].every(delta=>
 Array.from({length:29},(_,i)=>free(...salonWall.at(salonCentre+delta,-.65-i*.23))).every(Boolean))
const bankTest=bankFrame()
test.bankWalk=[-1.6,-2.3,-10].every(d=>Array.from({length:121},(_,i)=>free(...bankTest.at(1+i*.5,d))).every(Boolean))
test.bankCrossings=[4.4,17.3,27.7,37.2,51.9].map(t=>[-.27,0,.27].every(offset=>
 Array.from({length:41},(_,i)=>free(...bankTest.at(t+offset,-1-i*.25))).every(Boolean)))
test.bankBeds=[12.4,22.8,32.5,42.6].every(t=>!free(...bankTest.at(t,-5.95)))
const garden=parkFrame(866.17,318.51,Math.atan2(10.4,11.6))
test.gardenBeds=[-1,1].every(s=>!free(...garden.at(0,s*5.68))&&[-4.88,4.88].every(t=>!free(...garden.at(t,s*2.65))))
test.gardenWalk=Array.from({length:101},(_,i)=>i*.2-10).every(t=>
 free(...garden.at(t,0))&&free(...garden.at(t,4.16))&&free(...garden.at(t,-4.16))&&
 (Math.abs(t)>4.1||free(...garden.at(0,t))))
test.squareBeds=[[835,267],[841.4,275],[849.1,284],[856,291.5]].every(([x,z])=>!free(x,z))
test.squareWalk=[[838.2,271],[845.25,279.5],[852.55,287.75]].every(([x,z])=>
 Array.from({length:61},(_,i)=>free(x+(i-30)*.16,z-(i-30)*.145)).every(Boolean))
test.eastCourt=[[[979,139],[996,158]],[[980,140],[996,125]],[[974,142],[983,133]]].map(([[x,z],[u,v]])=>{
 const count=100,step=Math.hypot(u-x,v-z)/count
 let last=footHeight(x,z),grade=0,clear=true
 for(let i=0;i<=count;i++){
  const a=x+(u-x)*i/count,b=z+(v-z)*i/count,y=footHeight(a,b)
  clear=clear&&free(a,b)
  grade=Math.max(grade,Math.abs(y-last)/step)
  last=y
 }
 return {clear,grade:+grade.toFixed(3)}
})
test.georgeRoute=[-.65,0,.65].map(offset=>{
 const path=Array.from({length:268},(_,i)=>georgeFrame.at(-.3+17.5*i/267+offset*.754,16.7+20.1*i/267-offset*.657))
 const y=path.map(p=>footHeight(...p))
 return {free:path.every(p=>free(...p)),slope:Math.max(...y.slice(1).map((v,i)=>Math.abs(v-y[i])*10))}
})
test.georgeGate=[-.7,0,.7].every(t=>Array.from({length:55},(_,i)=>georgeFrame.at(t,10.95+i*.1)).every(p=>free(...p)))
test.monument=Array.from({length:32},(_,i)=>{
 const t=Math.cos(i*Math.PI/16),d=Math.sin(i*Math.PI/16)
 const m=Math.max(Math.abs(t),Math.abs(d))
 const at=r=>georgeFrame.at(-14.4+t*r/m,25.4+d*r/m)
 const p=at(3.1)
 return free(...p)&&Math.abs(footHeight(...p)-statueBase)<.095&&
  [2.61,2.23,1.85].every((r,k)=>free(...at(r))&&Math.abs(footHeight(...at(r))-statueBase-.144*(k+1))<.001)
}).every(Boolean)&&!free(...georgeFrame.at(-14.4,25.4))
test.museumEntry=[27.24,28.74,30.24].map(t=>{
 const p=Array.from({length:173},(_,i)=>museumFrame.at(t,1.58+.1*i))
 return p.every(q=>free(...q))&&!free(...museumFrame.at(t,1))&&Math.abs(footHeight(...p[0])-museumFloor(...p[0]))<.01
})
test.museumStreet=[11.86,12.3,12.91].map(d=>{
 const p=Array.from({length:211},(_,i)=>museumFrame.at(-7+i*.1,d))
 const y=p.map(q=>footHeight(...q))
 return {clear:p.every(q=>free(...q)),step:Math.max(...y.slice(1).map((v,i)=>Math.abs(v-y[i])))}
})
test.museumWalls=[[12.28,10.5],[33.65,11.912],[35.19,1.48]].every(q=>!free(...museumFrame.at(...q)))
test.organApproach=[-1,1].map(side=>{
 const way=[[.34+side*4.8,22],[.34+side*4.8,12.2],[0,6],[0,-7],[-.65,-11.8]]
 let step=0,last=null,clear=true
 for(let j=1;j<way.length;j++){
  const [t,d]=way[j-1],[u,v]=way[j]
  for(let i=0;i<=120;i++){
   const p=organApproach.at(t+(u-t)*i/120,d+(v-d)*i/120),y=footHeight(...p)
   if(last!==null)step=Math.max(step,Math.abs(y-last))
   if(!free(...p))clear=false
   last=y
  }
 }
 return {step,clear}
})
test.organFence=[[-2.08,0],[2.08,0],[.34,16.5],[6,0],[-13,0]].every(p=>!free(...organApproach.at(...p)))
test.hallSteps=[154,157.32,160].every(z=>Array.from({length:6},(_,j)=>{
 const x=936.68+.36*j
 return free(x,z)&&Math.abs(footHeight(x,z)-hallBase-.15*(j+1))<.001
}).every(Boolean)&&free(939.2,z)&&!free(940.8,z))
const dining=parkFrame(...calypsoFrame.at(calypsoOffset,0),calypsoAngle)
test.diningSteps=[-2.65,0,2.65].every(t=>Array.from({length:5},(_,i)=>{
 const p=dining.at(t,3.22-.36*i)
 return free(...p)&&Math.abs(footHeight(...p)-calypsoBase-.155*(i+1))<.001
}).every(Boolean)&&free(...dining.at(t,1.35))&&!free(...dining.at(t,-.4)))
test.basinWalk=Array.from({length:72},(_,i)=>{
 const {x,z,r}=registryPool
 const pt=d=>[x+d*Math.cos(i*Math.PI/36),z+d*Math.sin(i*Math.PI/36)]
 return !free(...pt(r-.1))&&free(...pt(r+.95))&&Math.abs(elevation(...pt(r))-elevation(x,z))<.035
}).every(Boolean)
test.diningRoute=Array.from({length:65},(_,i)=>free(...dining.at(0,1.4+.34*i))).every(Boolean)
test.hallRails=[152.83,161.81].every(z=>!free(938,z))
test.marketPassages=[]
for(let side=0;side<4;side++){
 const a=Math.PI/4+side*Math.PI/2
 const through=(u,d)=>free(776+u*Math.cos(a)+d*Math.sin(a),56-u*Math.sin(a)+d*Math.cos(a))
 test.marketPassages.push([-1.4,0,1.4].every(u=>Array.from({length:271},(_,j)=>through(u,11+j*.1)).every(Boolean)))
}
test.start=free(794,106)&&hero.position.x===794&&hero.position.z===106
// Exercise the real movement loop without rendering thousands of frames or spawning attacks.
renderView() // initialise the shadow texture before suppressing subsequent draws
const councilAngle=-Math.atan2(34.61,32.2)
const councilFree=(t,d)=>free(574.2+t*Math.cos(councilAngle)+d*Math.sin(councilAngle),495.7-t*Math.sin(councilAngle)+d*Math.cos(councilAngle))
test.councilDoor=!councilFree(.46,1.95)&&!councilFree(6.34,1.95)&&Array.from({length:18},(_,i)=>councilFree(3.4,.84+i*.2)).every(Boolean)
const hotelRise=Array.from({length:6},(_,i)=>footHeight(454.03-i*.46,528))
test.hotelStairs=hotelRise.every((y,i)=>free(454.03-i*.46,528)&&Math.abs(y-hotelRise[0]-i*.155)<.001)
const terracePoint=(u,d)=>[626.51+(-8.8*u+8.51*d)/Math.hypot(8.8,8.51),394.08+(8.51*u+8.8*d)/Math.hypot(8.8,8.51)]
test.terrace=Array.from({length:6},(_,i)=>[1.6,4.07].every(d=>!free(...terracePoint(1.65+i*2.35,d)))).every(Boolean)
test.parkPairDoors=[[1571745906,5,4.1],[1571745905,3,6.74]].map(([id,i,h])=>{
 const pts=data.find(r=>r[4]===id)[1].slice(1).split(' ').map(pair=>pair.split(',').map(Number))
 const [x,z]=pts[i+1],[u,v]=pts[i],f=parkFrame(x,z,-Math.atan2(v-z,u-x)),m=Math.hypot(u-x,v-z)/2
 return Math.abs(buildingScales.find(b=>b.id===id).wall-h)<.01&&
  [-.55,0,.55].every(s=>[1,2,3,4,5].every(d=>free(...f.at(m+s,-d))))
})
test.terraceWalk=Array.from({length:61},(_,i)=>free(...terracePoint(i*.25,6))).every(Boolean)
const yardPitch=parkFrame(655.53,266.07,-.8)
test.yardPitch=Array.from({length:39},(_,i)=>free(...yardPitch.at(0,i*.5-9.5))).every(Boolean)
test.yardNets=[-1,1].every(s=>!free(...yardPitch.at(s*13.16,4.7))&&!free(...yardPitch.at(s*12.2,1.52)))
test.clinicAccess=[[4,15.6],[0,6.5],[1,12],[1,35]].map(([i,t])=>{
 const points=data.find(r=>r[4]===108639471)[1].slice(1).split(' ').map(pair=>pair.split(',').map(Number))
 const [x,z]=points[i],[u,v]=points[i+1],f=parkFrame(x,z,-Math.atan2(v-z,u-x))
 return [-.35,0,.35].every(s=>[1,2,3,4].every(d=>free(...f.at(t+s,-d))))
})
const arcadeFrame=parkFrame(647.26,373.07,Math.atan2(12.8,14.1))
test.crystalFront=[-1,0,1].every(t=>[1,2,3,4,5].every(d=>free(...arcadeFrame.at(t,d))))&&
 [-2.3,2.3].every(t=>!free(...arcadeFrame.at(t,2.7)))
test.marketBays=[[1058021525,2,22,19],[1058021525,4,24,24],[1058021527,2,9,9]].map(([id,i,n,doors])=>{
 const pts=data.find(r=>r[4]===id)[1].slice(1).split(' ').map(pair=>pair.split(',').map(Number))
 const [x,z]=pts[i],[u,v]=pts[i+1],dx=u-x,dz=v-z,l=Math.hypot(dx,dz)
 const blocked=[]
 for(let j=0;j<n;j++){
  const t=(j+.5)/n
  for(const d of [1,1.8])if(Boolean(free(x+dx*t+dz*d/l,z+dz*t-dx*d/l))!==(j<doors))blocked.push([j,d])
 }
 return [id,i,blocked,buildingScales.find(s=>s.id==id).wall]
})
test.garageLane=Array.from({length:61},(_,i)=>free(708+i*.51,225+i*.55)).every(Boolean)
test.obstructed=Array.from({length:151},(_,i)=>[911.22+40.6*i/150,346.57+41.6*i/150]).filter(([x,z])=>!free(x,z)).map(a=>a.map(Math.round))
test.eastStreets=[[937.02,322.26,994,381.86],[937.02,322.26,988.92,288.85],[943,237,988.92,288.85],[911.22,346.57,951.82,388.17]].map(([x,z,u,v])=>Array.from({length:151},(_,i)=>free(x+(u-x)*i/150,z+(v-z)*i/150)).every(Boolean))
// The two storeys below the tower cut back from the mapped corner.
test.dynCourtEntry=[11.64,12.5,13.42].map(d=>{
 const route=Array.from({length:31},(_,i)=>dynCourt.at(-3+i*.2,d))
 const heights=route.map(p=>footHeight(...p))
 return {free:route.every(p=>free(...p)),step:Math.max(...heights.slice(1).map((v,i)=>Math.abs(v-heights[i])))}
})
test.dynMat=[11,21.8,34,39.6].every(t=>Array.from({length:45},(_,i)=>10+i*.22).every(d=>{
 const p=dynCourt.at(t,d)
 return free(...p)&&Math.abs(footHeight(...p)-dynDeck-(d>=11.41&&t<=38.5?.048:0))<.001
}))
test.dynFixtures=[[15,14.4],[20,17],[24,16],[28,15],[30,18],[40.54,10]].every(p=>!free(...dynCourt.at(...p)))
test.dynCourtFence=[10,15,17,19].every(d=>!free(...dynCourt.at(0,d)))
test.dynCourtLobby=Array.from({length:59},(_,i)=>dynCourt.at(3+i*.15,12.5-i*.19))
 .every(p=>free(...p)&&Math.abs(footHeight(...p)-dynDeck)<.001)
test.dynWalks=dynWalks.map(([t,d,side])=>[-1,0,1].every(offset=>
 Array.from({length:45},(_,i)=>i*.22-4.84).every(v=>free(...dynStreet(t+(side?v:offset),d+(side?offset:v))))))
test.dynPavement=Array.from({length:211},(_,i)=>free(...dynStreet(i*.25,2.7))).every(Boolean)
test.dynastiaCorner=free(960.32,229.64)&&free(961.35,229.64)&&!free(962.73,229.64)
test.dynastiaArcade=Array.from({length:29},(_,i)=>free(960.8,226.8+i*.2)).every(Boolean)
const dynFront=parkFrame(1001.82,192.13,-Math.atan2(37.51,-41.50))
test.dynastiaDoors=[9.5,10.5].every(n=>Array.from({length:20},(_,i)=>free(...dynFront.at(n*Math.hypot(41.5,37.51)/16,.8+i*.2))).every(Boolean))
const bakeryWalk=parkFrame(864.02,223.94,-Math.atan2(26,25.5))
test.bakeryFront=Array.from({length:136},(_,i)=>free(...bakeryWalk.at(1+i*.25,-2.16))).every(Boolean)
test.halOdd=(()=>{
 const sites=yardApproaches.filter(({id})=>halOdd[id])
 return sites.length===10&&sites.every(({front:e,id,uDoor,walk})=>{
  const d=halOdd[id][2]
  for(let t=.5;t<e.l;t+=.2){
   const fenced=id===284291882?Math.abs(t-uDoor)>1.42:uDoor<3?t>uDoor+1.42:t<uDoor-1.42
   if(fenced&&free(...e.at(t,d)))return false
   if(!free(...e.at(t,d+1.23)))return false
  }
  for(const s of [-.54,0,.54])for(let b=.83;b<=walk;b+=.11)if(!free(...e.at(uDoor+s,b)))return false
  return true
 })
})()
test.halNine=(()=>{
 const site=yardApproaches.find(({id})=>id===284291879)
 if(!site||!buildingScales.some(s=>s.id===site.id&&s.custom&&s.count===2&&Math.abs(s.wall-6.26)<.01))return false
 const {front:e,walk,uDoor}=site
 for(const s of [-.54,0,.54])for(let b=.83;b<=walk;b+=.11)if(!free(...e.at(uDoor+s,b)))return false
 for(const t of [0,2,7,9])if(free(...e.at(t,-10.65))||free(...e.at(t,11.76)))return false
 for(let t=0;t<10;t+=.25)if(!free(...e.at(t,-8.4)))return false
 return true
})()
test.miniailaVerge=(()=>{
 const trunks=miniailaTrees.map(([t,s])=>miniailaPoint(t,s*2.99))
 if(miniailaPoles.length!==4||trunks.length!==11)return false
 if(!trunks.every(([x,z])=>treeSites.some(([u,v])=>Math.hypot(u-x,v-z)<.01)))return false
 const sites=yardApproaches.filter(({id})=>minNorth[id]||id===284303713||id===284291887)
 const points=[...miniailaPoles,...trunks]
 return points.every(([x,z],i)=>{
  if(!free(x,z)||points.some(([u,v],j)=>j!==i&&Math.hypot(x-u,z-v)<3.5))return false
  for(const {front:e,walk,uDoor} of sites){
   for(let d=0;d<=walk+.1;d+=.1){
    const [u,v]=e.at(uDoor,d)
    if(Math.hypot(u-x,v-z)<1.5)return false
   }
  }
  return true
 })
})()
test.miniailaLane=(()=>{
 const sites=yardApproaches.filter(({id})=>minNorth[id]||id===284303713||id===284291887)
 if(sites.length!==8||!data.some(([k,d])=>k===5&&d===miniailaPath))return false
 for(const {front:e,uDoor,walk} of sites){
  const [x,z]=e.at(uDoor,walk)
  const distance=Math.min(...[[59.2,81.42],[-32.9,-29.3]].map(([u,v])=>{
   const t=Math.max(0,Math.min(1,((x-15.08)*u+(z-71.1)*v)/(u*u+v*v)))
   return Math.hypot(x-15.08-t*u,z-71.1-t*v)
  }))
  if(!free(x,z)||walk<1.42||Math.abs(distance-3.94)>.02)return false
 }
 return true
})()
test.minNorth=(()=>{
 const sites=yardApproaches.filter(({id})=>minNorth[id])
 return sites.length===6&&sites.every(({front:e,id,uDoor,walk})=>{
  if(id===284303715){
   for(const t of [-10.3,-7.4,-4.5])for(const y of [-.9,.8,2.55])if(free(...e.at(t,y)))return false
   for(const t of [-4.2,-2.31,-.4])if(free(...e.at(t,3.51)))return false
   for(let t=-11.6;t<1;t+=.16)if(!free(...e.at(t,4.84)))return false
   for(let y=-2;y<2.5;y+=.16)if(!free(...e.at(-2,y)))return false
  }
  const d=minNorth[id][2]
  for(let t=.5;t<e.l;t+=.2){
   const fenced=uDoor<3?t>uDoor+1.42:t<uDoor-1.42
   if(fenced&&free(...e.at(t,d)))return false
   if(!free(...e.at(t,d+1.23)))return false
  }
  for(const s of [-.54,0,.54])for(let b=.83;b<=walk;b+=.11)if(!free(...e.at(uDoor+s,b)))return false
  return true
 })
})()
test.miniaila=(()=>{
 if(!buildingScales.some(s=>s.id===284291887&&s.count===2&&Math.abs(s.wall-6.37)<.01))return false
 const sites=yardApproaches.filter(({id})=>id===284303713||id===284291887)
 return sites.length===2&&sites.every(({front:e,id,uDoor,walk})=>{
  if(id===284291887&&free(...e.at(e.l-.35,1.34)))return false
  const d=id===284303713?3.62:3.14
  for(let t=.5;t<e.l;t+=.2){
   if(t<uDoor-1.42&&free(...e.at(t,d)))return false
   if(!free(...e.at(t,d+1.23)))return false
  }
  for(const s of [-.54,0,.54])for(let b=.83;b<=walk;b+=.11)if(!free(...e.at(uDoor+s,b)))return false
  return true
 })
})()
test.groCourt=(()=>{
 const sites=yardApproaches.filter(({id})=>id===284275899||id===284275901)
 return sites.length===2&&sites.every(({front:e,id,uDoor,walk})=>{
  const small=id===284275899,d=small?2.91:3.25
  if(free(...e.at(small?4.7:1.75,d))||(!small&&free(...e.at(8.56,d))))return false
  for(let t=.5;t<e.l;t+=.2)if(!free(...e.at(t,d+1.23)))return false
  for(const s of [-.54,0,.54])for(let b=.83;b<=walk;b+=.11)if(!free(...e.at(uDoor+s,b)))return false
  const path=small?[[126.1,54.7],[128.64,57.96],[128.1,61.16]]:[[111.4,64.72],[119.23,62.7]]
  for(let i=1;i<path.length;i++){
   const [x,z]=path[i-1],[u,v]=path[i]
   for(let j=0;j<=60;j++)if(!free(x+(u-x)*j/60,z+(v-z)*j/60))return false
  }
  return true
 })
})()
test.yardTurns=(()=>{
 const line=[[5.33,253.18],[10.1,249.8],[2.4,238.7],[-5.6,228.5],[-12,222]]
 for(let j=1;j<line.length;j++){
  const [x,z]=line[j-1],[u,v]=line[j]
  for(let k=0;k<=100;k++)if(!free(x+(u-x)*k/100,z+(v-z)*k/100))return false
 }
 return true
})()
test.groGardens=(()=>{
 const sites=yardApproaches.filter(({id})=>[284464261,284464256,284464260].includes(id))
 return sites.length===3&&sites.every(({front:e,id,uDoor,walk,porch})=>{
  const [garage,d,gate]=id===284464261?[11.16,18.55,1]:id===284464256?[-.28,17.84,3.41]:[-17.2,4.26,1]
  if(free(...e.at(garage,d-.7))||!free(...e.at(garage,d+1.24))||free(...e.at(gate,d)))return false
  if(porch&&free(...e.at(uDoor,1)))return false
  for(const s of [-.54,0,.54])for(let b=porch+.83;b<=walk;b+=.11)if(!free(...e.at(uDoor+s,b)))return false
  return true
 })
})()
test.groTen=(()=>{
 const site=yardApproaches.find(({id})=>id===284275898)
 if(!site)return false
 const {front:e,uDoor,walk}=site
 if(free(...e.at(3,4.35))||free(...e.at(11,4.35))||free(...e.at(e.l+.49,2)))return false
 if(free(...e.at(e.l-1,-19)))return false
 for(let d=-22;d<6;d+=.15)if(!free(...e.at(e.l+1.86,d)))return false
 for(let t=.5;t<e.l;t+=.2)if(!free(...e.at(t,5.63)))return false
 for(const s of [-.54,0,.54])for(let b=.83;b<=walk;b+=.11)if(!free(...e.at(uDoor+s,b)))return false
 return true
})()
test.groWest=(()=>{
 const sites=yardApproaches.filter(({id})=>id===284303712||id===284303749)
 return sites.length===2&&sites.every(({front:e,id,uDoor,walk})=>{
  if(id===284303712){
   if(free(...e.at(8,6))||free(...e.at(18.9,3)))return false
   for(let d=4.94;d<9;d+=.1)if(!free(...e.at(18.9,d)))return false
   for(let t=0;t<23;t+=.2)if(!free(...e.at(t,7.21)))return false
  }else{
   if(free(...e.at(6,3.03))||free(...e.at(-2,3.03)))return false
   if(free(...e.at(16,2))||free(...e.at(20,2)))return false
   for(let t=-3;t<22.5;t+=.2)if(!free(...e.at(t,4.27)))return false
  }
  for(const s of [-.54,0,.54])for(let b=.83;b<=walk;b+=.11)if(!free(...e.at(uDoor+s,b)))return false
  return true
 })
})()
test.groBend=(()=>{
 const sites=yardApproaches.filter(({id})=>id===284291885||id===284464255)
 return sites.length===2&&sites.every(({front:e,id,uDoor,walk})=>{
  if(id===284291885){
   if(free(...e.at(e.l+1.16,1))||free(...e.at(0,3.46)))return false
   for(let d=-7;d<3;d+=.2)if(!free(...e.at(e.l+2.55,d)))return false
  }else{
   if(free(...e.at(3,2.16))||free(...e.at(11.12,1.16)))return false
   for(let t=.5;t<e.l;t+=.2)if(!free(...e.at(t,3.23)))return false
  }
  for(const s of [-.54,0,.54])for(let b=.83;b<=walk;b+=.11)if(!free(...e.at(uDoor+s,b)))return false
  return true
 })
})()
test.groRow=(()=>{
 const sites=yardApproaches.filter(({id})=>id===284464253||id===284464254)
 return sites.length===2&&sites.every(({front:e,id,uDoor,walk})=>{
  const high=id===284464253
  if(high){
   if(free(...e.at(3,1.83))||free(...e.at(13,1.83)))return false
   for(let t=20;t<=23.5;t+=.25)if(!free(...e.at(t,1.42)))return false
  }else if(free(...e.at(1,1.56))||free(...e.at(12,1.56))||free(...e.at(20,.9)))return false
  for(let t=.6;t<e.l-.5;t+=.15)if(!free(...e.at(t,high?3.12:2.72)))return false
  for(const s of [-.54,0,.54])for(let b=.83;b<=walk;b+=.11)if(!free(...e.at(uDoor+s,b)))return false
  return true
 })
})()
test.groCottages=(()=>{
 const sites=yardApproaches.filter(({id})=>id===284464251||id===284291884)
 return sites.length===2&&sites.every(({front:e,id,uDoor,walk})=>{
  const old=id===284464251,d=old?1.04:2.89
  if(free(...e.at(2,d))||!free(...e.at(2,d+1.1)))return false
  if(old&&(free(...e.at(-3,.7))||!free(...e.at(-3,3.8))||free(...e.at(8,d))))return false
  if(old)for(let t=-5.4;t<9.3;t+=.1)if(!free(...e.at(t,2.23)))return false
  if(!old&&free(...e.at(-.68,1.4)))return false
  for(const s of [-.54,0,.54])for(let b=.83;b<=walk;b+=.11)if(!free(...e.at(uDoor+s,b)))return false
  return true
 })
})()
test.hrodzynsky=(()=>{
 const doors=squareStairs.filter(({e})=>e.x===145.08&&e.z===111.41||e.x===153.38&&e.z===84.81)
 return doors.length===2&&doors.every(({e,centre})=>{
  const large=e.x===145.08,d=large?3.12:4.12
  if([2,e.l-2].some(t=>free(...e.at(t,d))))return false
  for(const s of [-.54,0,.54])for(let t=large?.83:2.06;t<d+1.3;t+=.1)if(!free(...e.at(centre+s,t)))return false
  return large||!free(...e.at(8,1))
 })
})()
test.sotni47=(()=>{
 const doors=squareStairs.filter(({e})=>e.x===202.79&&e.z===91.41)
 if(doors.length!==2)return false
 const e=doors[0].e
 if([5,12,22,30].some(t=>free(...e.at(t,2.28))||!free(...e.at(t,4.87))))return false
 for(let t=0;t<=33;t+=.2)if(!free(...e.at(t,3.61)))return false
 if(free(...e.at(25,1.63)))return false
 return doors.every(({centre,d,base})=>[-.52,0,.52].every(s=>{
  for(let b=d-.48;b<6;b+=.11){
   const p=e.at(centre+s,b)
   if(!free(...p)||b<d&&Math.abs(footHeight(...p)-base-.115)>.001)return false
  }
  return true
 }))
})()
test.hetmanEdge=(()=>{
 const sites=yardApproaches.filter(({id})=>[284275891,431573713,284255056].includes(id))
 return sites.length===3&&sites.every(({front:e,id,uDoor,walk})=>{
  const [d,posts]=id===284275891?[3.09,[1,6,11]]:id===431573713?[1.89,[1,3]]:[1.14,[1,4]]
  if(posts.some(t=>free(...e.at(t,d))||!free(...e.at(t,d+1.24))))return false
  if(id===284255056&&(free(...e.at(11.87,1))||!free(...e.at(11.87,2.1))))return false
  for(const s of [-.54,0,.54])for(let b=.83;b<=walk;b+=.11)if(!free(...e.at(uDoor+s,b)))return false
  return true
 })
})()
test.hetmanOdd=(()=>{
 const sites=yardApproaches.filter(({id})=>[284275892,284275893,284275894].includes(id))
 return sites.length===3&&sites.every(({front:e,id,uDoor,walk})=>{
  const [d,posts]=id===284275894?[4.2,[1,9,22]]:id===284275892?[2.13,[1,5,11]]:[3.54,[4,8,11]]
  if(posts.some(t=>free(...e.at(t,d))||!free(...e.at(t,d+1.24))))return false
  for(const s of [-.54,0,.54])for(let b=.83;b<=walk;b+=.11)if(!free(...e.at(uDoor+s,b)))return false
  return true
 })
})()
test.vegaTowerAccess=(()=>{
 for(const k of [1,5])for(const offset of [-.54,0,.54]){
  const x=872.8-22.4*k/6-.679*offset,z=-300.9+24.2*k/6+.734*offset
  if(free(x,z))return false
  for(let d=.85;d<=17;d+=.15)if(!free(x+.734*d,z+.679*d))return false
 }
 return true
})()
test.vegaAccess=(()=>{
 for(const [x,z] of [[877,-357],[875,-390],[886.36,-363],[886.36,-373]]){
  if(free(x,z))return false
 }
 for(const offset of [-.54,0,.54]){
  for(let x=886.85;x<=935;x+=.2)if(!free(x,-368+offset))return false
 }
 return true
})()
test.germesAccess=(()=>{
 const gate=germesKitLayout.find(([name])=>name==='germesGate')
 if(!gate||free(1227+gate[1],-45+gate[3]))return false
 // Sample a clear corridor through the barrier, independently of the export.
 for(const u of [-.85,0,.85])for(let d=-4;d<=4;d+=.1){
  if(!free(1234.65+.378*u+.926*d,-100.77-.926*u+.378*d))return false
 }
 if(germesSupports.length!==4||!germesSupports.every(([x,z])=>!free(x,z)))return false
 for(const t of [-2,0,2]){
  if(free(1184+.73*t,-62.7-.684*t))return false
  if(!free(1184+.73*t-1.1,-62.7-.684*t-1.17))return false
 }
 for(const [x,z,c,s] of [[1203,-74.4,.73,-.684],[1200.6,-21.7,-.678,-.735]]){
  for(const u of [-.65,0,.65])for(let d=1;d<8;d+=.15){
   if(!free(x+u*c+d*s,z+u*s-d*c))return false
  }
 }
 return true
})()
test.hetmanNorth=(()=>{
 const yard=yardApproaches.find(({id})=>id===284255053)
 if(!yard)return false
 for(const t of [1,3,4.5,8,10]){
  if(free(...yard.front.at(t,6.37))||!free(...yard.front.at(t,7.61)))return false
 }
 for(const s of [-.54,0,.54])for(let b=.83;b<=yard.walk;b+=.11){
  if(!free(...yard.front.at(yard.uDoor+s,b)))return false
 }
 const doors=squareStairs.filter(({e})=>e.x===199.59&&e.z===43.4||e.x===174.49&&e.z===32.49)
 if(doors.length!==2)return false
 const f=parkFrame(209.19,70.9,-Math.atan2(-18.3,-18.7))
 if(!free(189.14,57.69)||![2,8,16,24].every(t=>!free(...f.at(t,-2.93))&&free(...f.at(t,-5.51))))return false
 return doors.every(({e,centre})=>[-.52,0,.52].every(s=>{
  for(let j=0;j<=32;j++)if(!free(...e.at(centre+s,.85+j*.1)))return false
  return true
 }))
})()
test.hetmanCorner=(()=>{
 const doors=squareStairs.filter(({e})=>e.x===258.69||e.x===226.59)
 return doors.length===2&&doors.every(({e,centre})=>{
  const villa=e.x===226.59,d=villa?5:3.04
  for(let i=0;i<=10;i++)for(let j=0;j<=54;j++){
   if(!free(...e.at(centre+(i-5)*.11,.85+j*.1)))return false
  }
  return (villa?[1,4,9,11]:[-6,0,6,14]).every(t=>!free(...e.at(t,d))&&free(...e.at(t,d+1.5)))
 })
})()
test.sotni72=(()=>{
 const door=squareStairs.find(({e})=>e.x===290.29&&e.z===100.51)
 if(!door)return false
 const {e,centre}=door
 return [-.6,0,.6].every(s=>Array.from({length:31},(_,i)=>free(...e.at(centre+s,.85+i*.1))).every(Boolean))
  &&[-1,-3,-5,-7].every(t=>!free(...e.at(t,.16))&&free(...e.at(t,1.9)))
})()
test.brigadeRow=(()=>{
 const stairs=squareStairs.filter(({e})=>[329.49,327.19,315.09].includes(e.x))
 if(stairs.length!==4)return false
 return stairs.every(({e,centre,base})=>[-.65,0,.65].every(s=>{
  let prev=null
  for(let j=0;j<=60;j++){
   const p=e.at(centre+s,.85+j*.05),h=footHeight(...p)
   if(!free(...p)||prev!==null&&Math.abs(h-prev)>.171)return false
   if(j===0&&Math.abs(h-base-.3)>.001)return false
   prev=h
  }
  return true
 }))
})()
test.brigadeEight=(()=>{
 const stairs=squareStairs.filter(({e})=>e.x===378.39||e.x===371.19)
 if(stairs.length!==2)return false
 const stop=parkFrame(359.7,49.5,stairs.find(({e})=>e.x===371.19).e.A)
 if([-1.5,-.5,.5,1.5].some(k=>free(...stop.at(k*3.16,0))))return false
 if([-1,0,1].some(k=>free(...stop.at(k*3.16,.34))))return false
 for(let k=-55;k<=55;k++)if(!free(...stop.at(k*.1,-1.34)))return false
 return stairs.every(({e,centre,base})=>[-.65,0,.65].every(s=>{
  let prev=null
  for(let j=0;j<=81;j++){
   const p=e.at(centre+s,.85+j*.05),h=footHeight(...p)
   if(!free(...p)||prev!==null&&Math.abs(h-prev)>.171)return false
   if(j===0&&Math.abs(h-base-.56)>.001)return false
   prev=h
  }
  return true
 }))
})()
test.sotni68=(()=>{
 const stairs=squareStairs.filter(({e})=>e.x===384.09&&e.z===91.01||e.x===361.29&&e.z===71.9)
 if(stairs.length!==2)return false
 const rear=stairs.find(({e})=>e.x===361.29).e
 if([[17.02,1.16],[8.14,1.67],[12.72,1.67]].some(p=>free(...rear.at(...p))))return false
 return stairs.every(({e,centre,base,d})=>[-.65,0,.65].every(s=>{
  let prev=null
  for(let j=0;j<=81;j++){
   const p=e.at(centre+s,.85+j*.04),h=footHeight(...p)
   if(!free(...p)||prev!==null&&Math.abs(h-prev)>.171)return false
   if(j===0&&Math.abs(h-base-1.02)>.001)return false
   prev=h
  }
  return true
 }))
})()
function checkLotAccess(lots){return Object.entries(lots).map(([id,[num,i,j,h,levels,wall,roof,door,d]])=>{
 const pts=data.find(r=>r[4]==id)[1].slice(1).split(' ').map(pair=>pair.split(',').map(Number))
 const [x,z]=pts[i],[u,v]=pts[j],f=parkFrame(x,z,-Math.atan2(v-z,u-x))
 const scale=buildingScales.find(s=>s.id==id)
 const blocked=[]
 for(const s of [-.35,0,.35])for(let b=.8;b<=d+1.6;b+=.15)if(!free(...f.at(door+s,-b)))blocked.push([s,b])
 const gate=!d||!free(...f.at(door-1.42,-d))&&!free(...f.at(door+1.42,-d))
 return [num,blocked.length,gate,scale.count===levels&&Math.abs(scale.wall-h)<.01]
})
}
test.smoliana=checkLotAccess(smoliana)
test.coffeeRow=Object.entries(coffeeRow).map(([id,[i,j,h,levels,doors]])=>{
 const pts=data.find(r=>r[4]==id)[1].slice(1).split(' ').map(pair=>pair.split(',').map(Number))
 const [x,z]=pts[i],[u,v]=pts[j],f=parkFrame(x,z,-Math.atan2(v-z,u-x))
 const scale=buildingScales.find(s=>s.id==id)
 let blocked=0
 for(const t of doors)for(const s of [-.35,0,.35])for(let b=.8;b<4.4;b+=.15)
  if(!free(...f.at(t+s,-b)))blocked++
 return [id,blocked,scale.count===levels&&Math.abs(scale.wall-h)<.01,id!=='1058021526'||!free(...f.at(-4,-.23))]
})
test.squareCorners=[96712815,96712880].every(id=>{
 const bank=id===96712815
 const [x,z,u,v]=bank?[799.31,282.65,842.41,328.66]:[861.92,242.84,846.82,257.55]
 const l=Math.hypot(u-x,v-z),f=parkFrame(x,z,-Math.atan2(v-z,u-x))
 if(!buildingScales.some(s=>s.id===id&&s.custom&&Math.abs(s.wall-(bank?12.95:9.95))<.01))return false
 if(!bank&&[-4,4].some(s=>free(...f.at(l/2+s,-4.35))))return false
 for(const t of bank?[1,7,14].map(k=>(k+.5)*l/17):[l/2])
  for(const s of [-.35,0,.35])for(let d=.86;d<8.8;d+=.16)
   if(!free(...f.at(t+s,-d)))return false
 return true
})
test.sholomRow=checkLotAccess(sholomRow)
test.mlynova=checkLotAccess(mlynova)
test.shevRow=checkLotAccess(shevRow)
test.hotelCourt=(()=>{
 const f=parkFrame(926.32,301.06,-Math.atan2(10.8,-11.3))
 if([[9.09,4.2],[17.99,3.55],[20.25,10]].some(([t,d])=>free(...f.at(t,-d))))return false
 for(const t of [17,18,19])for(let d=4.5;d<=23;d+=.2)if(!free(...f.at(t,-d)))return false
 const door=squareStairs.find(({e})=>e.x===913.52)
 if(!door)return false
 for(let d=1.3;d<6;d+=.12)if(!free(...door.e.at(door.centre,d)))return false
 return true
})()
test.squareShopsOpen=squareStairs.filter(({e})=>e.x===867.82||e.x===895.92).map(({e,centre,d})=>{
 for(const s of [-.48,0,.48])for(let t=.8;t<d+2.6;t+=.1)if(!free(...e.at(centre+s,t)))return false
 return true
})
test.squareDoors=squareStairs.map(({e,centre,base,d,n,rise})=>Array.from({length:n},(_,i)=>{
 const [x,z]=e.at(centre,d-.16-.32*i)
 return free(x,z)&&Math.abs(footHeight(x,z)-base-rise*(i+1))<.001
}).every(Boolean))
test.hotelPassage=Array.from({length:41},(_,i)=>free(423+i*.19,522+i*.36)).every(Boolean)
test.socialFront=!free(440.35+0.65,570.815+.76)&&free(440.35+1.95,570.815+2.28)
renderer.render=()=>{};window.requestAnimationFrame=()=>0;combat=()=>{};renderNav=()=>{}
test.traversals=[]
keys={KeyW:1,ShiftLeft:1}
test.galleryLoops=[]
for(const dir of [-1,1]){
 const corners=Array.from({length:5},(_,i)=>parkFrame(776,56,Math.PI/4+dir*i*Math.PI/2).at(32.31,32.31))
 const [x,z]=corners.shift(), pos=hero.position
 pos.set(x,footHeight(x,z),z)
 let distance=0, step=0, reached=0
 for(const [u,v] of corners){
  for(let i=0;i<220&&Math.hypot(u-pos.x,v-pos.z)>.18;i++){
   yaw=Math.atan2(u-pos.x,pos.z-v)
   const {x,y,z}=pos
   simulateRun(last+50*i,.05,false,false)
   distance+=Math.hypot(pos.x-x,pos.z-z)
   step=Math.max(step,Math.abs(pos.y-y))
  }
  if(Math.hypot(u-pos.x,v-pos.z)>.18) break
  reached++
 }
 test.galleryLoops.push({distance,step,reached})
}
test.workshopRuns=[]
for(const dir of [1,-1]){
 const [x,z]=workshopAxis.at(dir>0?-41.33:-31.89,1.43)
 hero.position.set(x,footHeight(x,z),z)
 yaw=dir*Math.PI/2-workshopAngle
 let step=0
 for(let i=0;i<28;i++){
  const y=hero.position.y
  loop(last+50)
  step=Math.max(step,Math.abs(hero.position.y-y))
 }
 test.workshopRuns.push([+Math.hypot(hero.position.x-x,hero.position.z-z).toFixed(2),+(hero.position.y-workshopBase).toFixed(3),+step.toFixed(3)])
}
test.workshopTreads=Array.from({length:26},(_,j)=>{
 const p=workshopAxis.at(-40.57+(j+.5)*.29,1.43)
 return free(...p)&&Math.abs(footHeight(...p)-workshopBase-.173*(j+1))<.001
}).every(Boolean)
test.workshopEntry=Array.from({length:6},(_,j)=>{
 const p=workshopAxis.at(-29.14,3.2-.31*j)
 return free(...p)&&Math.abs(footHeight(...p)-workshopBase-.16*(j+1))<.001
}).every(Boolean)
test.marketRuns=[]
for(const dir of [1,-1]){
 const [x,z]=southwest.at(0,dir>0?12:46)
 hero.position.set(x,footHeight(x,z),z)
 yaw=dir>0?-3*Math.PI/4:Math.PI/4
 let high=-Infinity
 for(let i=0;i<100;i++){loop(last+50);high=Math.max(high,hero.position.y-marketBase)}
 test.marketRuns.push([+Math.hypot(hero.position.x-x,hero.position.z-z).toFixed(2),+high.toFixed(2)])
}
for(const r of [-4.16,0,4.16])for(const direction of [1,-1]){
 const [x,z]=rosBridge.point(direction===1?-1:rosBridge.length+1,r)
 hero.position.set(x,elevation(x,z),z)
 yaw=Math.atan2(rosBridge.c*direction,rosBridge.s*direction)
 for(let i=0;i<388;i++)loop(last+50)
 test.traversals.push(+(direction*(rosBridge.along(hero.position.x,hero.position.z)-rosBridge.along(x,z))).toFixed(2))
}
test.stageEntries=[2,20].every(i=>{
 const a=1.73+(i+.5)*(3.18-1.73)/24
 const f=parkFrame(326.34,387.18,Math.PI/2-a)
 return [-.45,0,.45].every(t=>!free(...f.at(t,29.8))&&
  Array.from({length:16},(_,j)=>free(...f.at(t,30.9+j*.1))).every(Boolean))
})
test.danceFloor=Array.from({length:42},(_,i)=>free(326.34,387.18-i*.5)&&free(326.34+i*.5,387.18)).every(Boolean)
test.danceBoundary=!free(326.34,404.18)&&!free(311.34,402.18)


const roseDoor=parkFrame(235.998,297.339,-Math.atan2(3.4,-10.7))
test.exchangeAccess=[-4.55,4.55].every(offset=>
 Array.from({length:84},(_,j)=>free(301.7+j*.5,169.5+offset-j*.0097)).every(Boolean))
test.exchangeWalk=[[316.74,160.61,316.78,163.78],[316.89,174.54,317.92,176.73]].every(([x,z,u,v])=>
 Array.from({length:21},(_,j)=>free(x+(u-x)*j/20,z+(v-z)*j/20)).every(Boolean))
test.exchangePosts=[-3,0,3].every(s=>!free(340.68,168.75+s))
const eastLanding=roseEvenAccess.find(row=>row.id===284493410)
test.nwLink=[3.15,3.5,3.85].every(d=>Array.from({length:51},(_,j)=>free(...eastLanding.front.at(eastLanding.uDoor+j*.1,d))).every(Boolean))
test.roseEvenAccess=roseEvenAccess.map(({id,front,uDoor,walk})=>{
 const gaps=[-.35,0,.35].map(s=>Array.from({length:41},(_,j)=>front.at(uDoor+s,.8+j*(walk-.8)/40)).filter(p=>!free(...p)).length)
 return [id,...gaps]
})
test.roseOddAccess=yardApproaches.filter(a=>roseOddRows[a.id]).map(({id,front,uDoor,walk})=>{
 const at=(u,d)=>free(...front.at(u,d))
 const access=[-.35,0,.35].every(s=>Array.from({length:41},(_,j)=>at(uDoor+s,.8+j*(walk-.8)/40)).every(Boolean))
 const clear=id!==284493442||Array.from({length:61},(_,j)=>at(front.l*j/60,1.86)).every(Boolean)
 return [id,access,clear]
})
test.roseRails=[-1.59,1.59].every(t=>!free(...roseDoor.at(t,-1)))
test.roseva=[-.79,0,.79].map(t=>{
 const walk=Array.from({length:78},(_,i)=>roseDoor.at(t,-.8-i*.1))
 const heights=walk.map(p=>footHeight(...p))
 return [walk.every(p=>free(...p)),Math.max(...heights.slice(1).map((v,i)=>Math.abs(v-heights[i]))),heights[0],heights.at(-1)]
})
test.rosePaths=[...rosePaths,nwHallDrive].map(path=>{
 let blocked=0,trees=0,samples=0
 let step=0
 for(let i=1;i<path.length;i++){
  const [x,z]=path[i-1],[u,v]=path[i],l=Math.hypot(u-x,v-z),n=Math.ceil(l*10)
  for(const side of (path===nwHallDrive?[-1.62,-.81,0,.81,1.62]:[-.42,0,.42])){
   let prev=null
   for(let j=0;j<=n;j++){
    const a=x+(u-x)*j/n+side*(v-z)/l,b=z+(v-z)*j/n-side*(u-x)/l
    samples++
    if(!free(a,b))blocked++
    if(treeSites.some(([X,Z])=>Math.hypot(X-a,Z-b)<1))trees++
    const y=footHeight(a,b)
    if(prev!==null)step=Math.max(step,Math.abs(y-prev))
    prev=y
   }
  }
 }
 return {samples,blocked,trees,step}
})
const palaceFront=parkFrame(palace.x,palace.z,palace.a)
test.palaceDrive=[-1,0,1].map(side=>{
 const path=Array.from({length:291},(_,i)=>{
  const d=42.3-i*.1
  return palaceFront.at(side+Math.max(0,Math.min(5.5,(d-16)*.64))+Math.max(0,d-24.6)*3/17.7,d)
 })
 return path.filter(([x,z])=>!free(x,z)||treeSites.some(([u,v])=>Math.hypot(u-x,v-z)<.85)).length
})
test.palaceGarden=[[2.7,28.1],[10.7,25.7],[9.6,11.91]].every(([t,d])=>
 !free(...palaceFront.at(t,d))&&free(...palaceFront.at(t,d+1.9)))
// A late addition can have collisions even though its geometry was never batched.
test.palaceGlass=palaceGlass
test.palaceLights=[-1,1].map(s=>!free(...palaceFront.at(6.62+s*2.35,31.2-s*.39)))
test.palaceRear=[[6.48,-8.57],[0,-8.57],[-12.96,-8.57],[18.34,-5.24]].map(([t,d],j)=>{
 const route=Array.from({length:44},(_,i)=>{
  const dist=.79+.1*i
  return palaceFront.at(t+(j===3?dist:0),d-(j===3?0:dist))
 })
 const ys=route.map(p=>footHeight(...p))
 return [route.every(p=>free(...p)),ys[0],Math.max(...ys.slice(1).map((v,i)=>Math.abs(v-ys[i])))]
})
test.palacePaths=[-3.46,0,3.46].map(t=>{
 const walk=Array.from({length:211},(_,i)=>palaceFront.at(t,9.5+i*.05))
 const y=walk.map(p=>footHeight(...p))
 return [walk.every(p=>free(...p)),Math.max(...y.slice(1).map((v,i)=>Math.abs(v-y[i]))),y[0],y.at(-1)]
})
test.palacePosts=[-5.2,-1.74,1.74,5.2].map(t=>!free(...palaceFront.at(t,11.87)))
test.palaceHedges=[-1,1].map(s=>!free(...palaceFront.at(s*10,12.69))&&free(...palaceFront.at(s*10,14.2)))
const orbitalClear=(x,z)=>free(x,z)&&treeSites.every(([u,v])=>Math.hypot(u-x,v-z)>1)
test.orbitRing=[2.36,2.79,3.23].map(r=>Array.from({length:180},(_,i)=>{
 const a=i*Math.PI/90,x=271.25+r*Math.sin(a),z=417.9+r*Math.cos(a)
 return orbitalClear(x,z)
}).every(Boolean))
test.orbitStone=!free(271.25,417.9)&&!free(272.35,417.9)
test.orbitSpokes=[[[270.09,420.48],[270.09,424.58],[269.49,429.28],[269.79,433.89]],[[273.99,417.58],[279.19,416.68],[287.09,415.78],[295.89,414.48]],[[271.79,415.18],[275.09,411.28],[280.19,405.38],[284.99,400.58],[287.19,396.68]]].map(path=>{
 let clear=true
 for(let i=1;i<path.length;i++){
  const [x,z]=path[i-1],[u,v]=path[i],l=Math.hypot(u-x,v-z)
  for(const s of [-.42,0,.42])for(let j=0;j<=60;j++){
   const X=x+(u-x)*j/60+s*(v-z)/l,Z=z+(v-z)*j/60-s*(u-x)/l
   if(!orbitalClear(X,Z))clear=false
  }
 }
 return clear
})
const house17=parkFrame(300.94,356.52,Math.atan2(-11.3,-29.7))
test.house17=[-.95,0,.95].every(t=>!free(...house17.at(t,.8))&&
 Array.from({length:31},(_,i)=>free(...house17.at(t,-.85-i*.1))).every(Boolean))
test.parkYardDoors=parkYardDoors.map(({e,t})=>{
 const samples=Array.from({length:31},(_,i)=>e.at(t,.78+.1*i))
 const ys=samples.map(p=>footHeight(...p))
 return [samples.every(p=>free(...p)),Math.max(...ys.slice(1).map((v,i)=>Math.abs(v-ys[i])))]
})
test.parkYardGap=[-.64,0,.64].map(offset=>{
 const path=offset<0?[...roseParkWalk].reverse():roseParkWalk
 let blocked=0,trees=0,samples=0
 for(let i=1;i<path.length;i++){
  const [x,z]=path[i-1],[u,v]=path[i],n=Math.ceil(Math.hypot(u-x,v-z)*10)
  for(let j=0;j<=n;j++){
   const l=Math.hypot(u-x,v-z),side=offset<0?-offset:offset
   const a=x+(u-x)*j/n+side*(v-z)/l,b=z+(v-z)*j/n-side*(u-x)/l
   samples++
   if(!free(a,b))blocked++
   if(treeSites.some(([X,Z])=>Math.hypot(a-X,b-Z)<1))trees++
  }
 }
 return {samples,blocked,trees}
})
test.roseYards=roseEntrances.map(({id,front,uDoor,setback,edges})=>{
 const doors=[-.35,0,.35].map(side=>{
  const path=Array.from({length:61},(_,i)=>front.at(uDoor+side,.8+i*(setback-.8)/60))
  const y=path.map(p=>footHeight(...p))
  return [path.filter(p=>!free(...p)).length,Math.max(...y.slice(1).map((v,i)=>Math.abs(v-y[i])))]
 })
 const wings=roseWings[id].map(([i,t,w,d])=>{
  const e=edges[i],u=t-w*.23
  return [!free(...e.at(t,d-.2)),free(...e.at(u,d+.88)),free(...e.at(u,d+1.6))]
 })
 return {id,doors,wings}
})
const roseEight=parkFrame(199.59,273.35,-Math.atan2(-17.71,-6.5))
test.roseEight=[-.38,0,.38].map(t=>Array.from({length:61},(_,i)=>free(...roseEight.at(Math.hypot(17.71,6.5)*11/12+t,-.8-i*.1))).every(Boolean))
test.stageArc=Array.from({length:145},(_,i)=>{
 const a=1.74+i*.0098
 const open=r=>free(326.34+r*Math.cos(a),387.18+r*Math.sin(a))
 return open(15.85)&&!open(17.2)
}).every(Boolean)
const track=parkFrame(475.4,288.85,-.076)
const chaletGate=parkFrame(248.12,458.34,.65)
test.shoreEntries=[[201.39,493.7,30.8,24.31],[251.09,518.2,19.1,13.7]].every(([x,z,w,d])=>{
 const f=parkFrame(x,z,Math.atan2(d,w)),m=Math.hypot(w,d)/2
 return [-.8,0,.8].every(t=>!free(...f.at(m+t,1))&&
  Array.from({length:34},(_,i)=>free(...f.at(m+t,-.86-i*.1))).every(Boolean))
})
const chaletFrame=parkFrame(229.04,430.89,Math.atan2(13.71,19.7))
test.chaletBench=!free(...chaletFrame.at(-18.7,1.5))&&
 [-1,0,1].every(d=>free(...chaletFrame.at(-17.23,1.5+d)))
test.chaletTerrace=[-3,0,3].every(d=>!free(...chaletFrame.at(-13,d))&&free(...chaletFrame.at(-15.2,d)))&&
 !free(...chaletFrame.at(-13.13,-5.62))&&[-5.35,5.35].every(t=>!free(...chaletFrame.at(t,10.04)))&&
 [-1,0,1].every(t=>Array.from({length:51},(_,j)=>free(...chaletFrame.at(t,10.14+j*.15))).every(Boolean))
test.chaletBoundary=[!free(...chaletGate.at(3.12,0)),!free(...chaletGate.at(-6,0)),!free(229.88,454.27)]
test.chaletWalks=[
 [[203.1,467.4],[211.3,461.2],[214.6,457.9],[215.6,456.6],[218.5,453.1],[223.2,449.1],[235.4,440.9],[242.7,450.9],[246.1,455.4],[248.12,458.34],[251,462]],
 [[260.6,445.2],[246.1,455.4],[244.2,456.7],[203.6,486.6]]
].map(path=>path.slice(1).every(([x,z],i)=>{
 const [u,v]=path[i],n=Math.ceil(Math.hypot(x-u,z-v)*5)
 return Array.from({length:n+1},(_,j)=>free(u+(x-u)*j/n,v+(z-v)*j/n)).every(Boolean)
}))
const beachBooth=parkFrame(...shoreYard79Entry)
test.boothWalk=[-1.11,1.11].every(t=>[-.41,0,.41].every(u=>
 Array.from({length:31},(_,i)=>free(...beachBooth.at(t+u,-.78-i*.1))).every(Boolean)))
test.chaletDoors=westDoorChecks.map(([id,x,z])=>[id,free(x,z)])
test.chaletPath=Array.from({length:40},(_,i)=>{
 const d=10.14+i*.55
 return free(229.04+d*.571,430.89+d*.821)
}).every(Boolean)
test.zamAccess=zamAccess.map(({front,uDoor,length})=>length>15&&length<35&&Array.from({length:100},(_,j)=>free(...front.at(uDoor,.84+(length-.84)*j/99))).every(Boolean))
// At 19.15 m the player overlaps the curved wall (18.68 m + 0.60 m radius).
test.arcEntrance=Array.from({length:18},(_,j)=>{
 const theta=-1.689,r=19.15+j*.24,x=466.52+r*Math.sin(theta),z=698.03+r*Math.cos(theta)
 return free(x,z)===(j>0)&&Number.isFinite(campusSteps(x,z,elevation(x,z)))
}).every(Boolean)
test.campusRing=!free(570.29,635.96)&&Array.from({length:96},(_,j)=>free(570.29+4.88*Math.cos(j*Math.PI/48),635.96+4.88*Math.sin(j*Math.PI/48))).every(Boolean)
test.campusPaths=[[[575,635.53],[582.6,632.03]],[[572.4,640.4],[577,647],[586.8,647.2],[587.3,648.1]]].map(path=>path.slice(1).every(([x,z],i)=>{
 const [u,v]=path[i]
 return Array.from({length:51},(_,j)=>free(u+(x-u)*j/50,v+(z-v)*j/50)).every(Boolean)
}))
test.southCourt=[]
for(const path of [[[505,791],[529,785],[551,779],[556,792],[574,792],[594,789]],[[530,799],[587,794],[589,790],[594,789]]]){
 let step=0,blocked=0
 for(let i=1;i<path.length;i++){
  const [x,z]=path[i-1],[u,v]=path[i],n=Math.ceil(Math.hypot(u-x,v-z)*5)
  let prev=footHeight(x,z)
  for(let j=1;j<=n;j++){
   const X=x+(u-x)*j/n,Z=z+(v-z)*j/n,y=footHeight(X,Z)
   if(!free(X,Z))blocked++
   step=Math.max(step,Math.abs(y-prev));prev=y
  }
 }
 test.southCourt.push({blocked,step})
}
test.linkSides=[!free(511,662),free(512.7,665.6),free(508,658.8)]
test.annexPath=[[453.6,796.97],[453,798],[453,801],[451,803],[448,808]].map(([x,z],i,path)=>{
 if(!i)return free(x,z)
 const [u,v]=path[i-1]
 return Array.from({length:51},(_,j)=>free(u+(x-u)*j/50,v+(z-v)*j/50)).every(Boolean)
})
const pitchFrame=parkFrame(267.53,592.69,.615)
test.pitchRun=Array.from({length:161},(_,i)=>{
 const [x,z]=pitchFrame.at(2+i*.23,9)
 return free(x,z)&&Math.abs(footHeight(x,z)-(-1.78+.012*(2+i*.23)))<.035
}).every(Boolean)
test.pitchPosts=pitchPosts.map(([x,z])=>!free(x,z))
test.hallLanding=Array.from({length:36},(_,i)=>{
 const d=1+i*.1,x=240.89-.817*d,z=634.73+.577*d
 return free(x,z)&&Math.abs(footHeight(x,z)+3.2)<.27
}).every(Boolean)
const yardClear=(x,z)=>free(x,z)&&treeSites.every(([u,v])=>Math.hypot(u-x,v-z)>1)
test.museumYardGates=Array.from({length:9},(_,j)=>{
 const t=(j+.5)/9
 return yardClear(356.69+26.4*t+.72,580.42-18.51*t+1.03)
})
test.museumYardPaths=[[[368,582],[373,580],[385,565],[381,555],[375,548]],[[388,593.35],[398,607],[404,611]]].map(path=>path.slice(1).every(([x,z],i)=>{
 const [u,v]=path[i]
 return Array.from({length:91},(_,j)=>yardClear(u+(x-u)*j/90,v+(z-v)*j/90)).every(Boolean)
}))
const cafeFrame=parkFrame(511.5,280.35,-Math.atan2(13.7,-19.1))
test.catDoor=[-.45,0,.45].every(s=>[1,2,3,4,5,6].every(d=>yardClear(...cafeFrame.at(3.8+s,-d))))&&
 [8,11,15,20].every(t=>!free(...cafeFrame.at(t,-2.01)))
test.pavilionAccess=[.1,.9].map(k=>Array.from({length:36},(_,j)=>{
 const d=1+.19*j
 return yardClear(525.1-2.3*k-.99*d,368.87+16.3*k-.14*d)
}).every(Boolean))
test.northWalks=brigadeNorthDoors.map(([e,t])=>[-.45,0,.45].every(s=>
 Array.from({length:42},(_,j)=>free(...e.at(t+s,1+j*.1))).every(Boolean)))
test.brigadeWalks=brigadeDoors.map(([e,t])=>[
 [t,1,t,5],[t,5,e.l+3,5],[e.l+3,5,e.l+3,-19]
].every(([a,b,c,d])=>Array.from({length:181},(_,j)=>yardClear(...e.at(a+(c-a)*j/180,b+(d-b)*j/180))).every(Boolean)))
test.brigadeBankDoors=[4.04,18.08].map(t=>{
 const {e}=brigadeLanding
 const path=Array.from({length:61},(_,i)=>e.at(t,.8+i*.07))
 const y=path.map(p=>footHeight(...p))
 return [path.every(p=>free(...p)),[-1,1].every(s=>!free(...e.at(t+s*1.49,1.46))&&!free(...e.at(t+s*2.35,1.61))),Math.max(...y.slice(1).map((v,i)=>Math.abs(v-y[i])))]
})
// From the street through the entire link into the courtyard, both directions.
test.dormSteps=dormSixEntries.map(e=>{
 const levels=Array.from({length:6},(_,i)=>footHeight(...e.at(e.l/2,3.89-i*.32)))
 return levels.every((y,i)=>Math.abs(y-levels[0]-i*.16)<.001)
})
test.dormSix=dormSixEntries.map(e=>[-.65,0,.65].every(s=>
 Array.from({length:47},(_,j)=>yardClear(...e.at(e.l/2+s,2+j*.1))).every(Boolean)))
test.sixGate=[-1.6,0,1.6].every(s=>Array.from({length:46},(_,j)=>yardClear(...sixStoreGate.at(sixStoreGate.l/2+s,.9+j*.1))).every(Boolean))
test.sotniArches=[-4.44,0,4.44].map(offset=>[-.35,0,.35].every(s=>
 Array.from({length:81},(_,i)=>yardClear(...sotniArchesFront.at(sotniArchesFront.l/2+s+offset*Math.max(0,1-Math.max(0,i-12)/17),.84+i*.1))).every(Boolean)))
test.sotniFences=sotniArchesRails.every(([t,d])=>!free(...sotniArchesFront.at(t,d)))
test.preobWalk=preobFronts.map(({id,front,west})=>
 (id!==96712813||[1,4,8].every(t=>!free(...west.at(t,.68))))&&
 [1.73,2.38].every(d=>Array.from({length:75},(_,j)=>yardClear(...front.at(.84+(front.l-1.68)*j/74,d))).every(Boolean)))
test.cathedralGate=(()=>{
 const site=parkFrame(...transfigurationPlacement)
 const x=cathedralRails[0][0]
 return cathedralRails.every(([u,v])=>!free(...site.at(u,v)))&&
  [-2,0,2].every(t=>Array.from({length:41},(_,j)=>free(...site.at(x-2+.1*j,t))).every(Boolean))
})()
test.cathedral=cathedralFronts.map(([x,z,a,w,columns,run])=>{
 const f=parkFrame(x,z,a)
 const clear=[-.39,0,.39].every(t=>Array.from({length:48},(_,j)=>free(...f.at(t,.84+j*(run+.38)/47))).every(Boolean))
 const posts=columns.every(t=>!free(...f.at(t,3.15)))
 const steps=Array.from({length:7},(_,i)=>Math.abs(footHeight(...f.at(0,run-.155-.315*i))-cathedralBase-.16*(i+1))<.001).every(Boolean)
 return [clear,posts,steps]
})
test.nicholasEntries=nicholasEntries.map(([f,t])=>[-.34,0,.34].every(s=>
 Array.from({length:24},(_,j)=>free(...f.at(t+s,-.83-j*.1))).every(Boolean)))
test.millEightDoors=millEightDoors.map(([e,t,b,d])=>
 !free(...e.at(t,b*.72))&&[-.39,0,.39].every(s=>Array.from({length:24},(_,j)=>
 free(...e.at(t+s,b+.63+(d+1.1-b)*j/23))).every(Boolean)))
test.millBarriers=millBarriers.map(([x,z])=>!free(x,z))
test.simGarage=sotniCourtAccess.filter(a=>a.id===288048019).map(({e})=>
 [7.6,10.67,13.7].every(t=>!free(...e.at(t,6.45)))&&free(...e.at(5.3,6.45)))
test.frankGarage=sotniCourtAccess.filter(a=>a.id===284913885).map(({e})=>
 [-.62,0,.62].every(offset=>Array.from({length:32},(_,j)=>yardClear(...e.at(e.l/6+offset,1+j*.1))).every(Boolean)))
test.pekGarages=sotniCourtAccess.filter(a=>[288074889,288074896].includes(a.id)).map(({id,e})=>{
 const t=id===288074889?-2.47:e.l/2
 return (id!==288074889||!free(...e.at(t,-2)))&&[-.75,0,.75].every(offset=>
  Array.from({length:26},(_,j)=>yardClear(...e.at(t+offset,1.42+j*.1))).every(Boolean))
})
test.holubWorks=sotniCourtAccess.filter(a=>a.id===132197980).map(({e})=>
 [2.78,5.1,10.33,13.43].every(t=>!free(...e.at(t,.32)))&&
 [6.8,7.7,8.6].every(t=>Array.from({length:30},(_,j)=>yardClear(...e.at(t,.86+j*.1))).every(Boolean)))
test.holub19=sotniCourtAccess.filter(a=>a.id===287953616).map(({e,doors})=>
 [2,e.l-2].every(t=>!free(...e.at(t,8)))&&
 [-.4,0,.4].every(s=>Array.from({length:54},(_,j)=>yardClear(...e.at(doors[0]+s,4+j*.1))).every(Boolean)))
const druShop=sotniCourtAccess.find(row=>row.id===280631133)
test.druColumns=[.11,druShop.e.l-.11].every(t=>!free(...druShop.e.at(t,1.27)))&&
 [1,2,3,4].every(d=>yardClear(...druShop.e.at(druShop.doors[0],d)))
const zalPorch=sotniCourtAccess.find(row=>row.id===279875336)
test.zalPorch=[.1,.25,.4].every(f=>!free(...zalPorch.e.at(zalPorch.e.l*f,1.3)))&&
 [1,2,3,4,5].every(d=>yardClear(...zalPorch.e.at(zalPorch.doors[0],d)))
const kotTwin=sotniCourtAccess.find(row=>row.id===279437491).e
test.kotTwin=[-2,0,2].every(o=>[1,2,3.1,4,5].every(d=>yardClear(...kotTwin.at(kotTwin.l/3+o,d))))
const kotFlight=sotniCourtAccess.find(row=>row.id===279437493)
test.kotFlight=!free(...kotFlight.e.at(3.2,1.14))&&free(...kotFlight.e.at(kotFlight.doors[0],1.14))
const kotGarage=sotniCourtAccess.find(row=>row.id===279382369).e
test.kotGarage=[-1.42,0,1.42].every(offset=>{
 const t=kotGarage.l*.67+offset
 return !free(...kotGarage.at(t,1.4))&&[3,5,7,9].every(d=>free(...kotGarage.at(t,d)))
})
test.retailFront=sotniCourtAccess.some(({id,e,doors})=>{
 if(id!==1075662280)return false
 const [x,z]=e.at(doors[0],0)
 return Math.hypot(x-614.755,z-677.64)<.03
})
test.sotniCourts=sotniCourtAccess.map(({e,doors})=>doors.every(t=>[-.28,0,.28].every(s=>
 Array.from({length:36},(_,j)=>yardClear(...e.at(t+s,.93+j*.1))).every(Boolean))))
test.central15Doors=central15Front.map(e=>[-.35,0,.35].every(s=>
 Array.from({length:43},(_,j)=>yardClear(...e.at(e.l/2+s,.86+j*.1))).every(Boolean)))
test.central15Trees=[1.13,central15Front[1].l-1.13].every(t=>!free(...central15Front[1].at(t,2.28)))
test.centralPassage=[-1,1].map(dir=>{
 const walk=Array.from({length:241},(_,i)=>{
  const x=dir<0?330-i*.1:306+i*.1
  const z=232.89+Math.max(-14,Math.min(x-327,0))*.067+dir*.1
  return [free(x,z),footHeight(x,z)]
 })
 return [walk.every(p=>p[0]),Math.max(...walk.slice(1).map((p,i)=>Math.abs(p[1]-walk[i][1])))]
})
test.hotelSprint=[-1,1].map(dir=>{
 const start=dir<0?330:306
 const line=x=>232.89+Math.max(-14,Math.min(x-327,0))*.067
 hero.position.set(start,footHeight(start,line(start)),line(start))
 for(let i=0;i<71;i++){
  const p=hero.position
  yaw=Math.atan2(dir,p.z-line(p.x+dir))
  simulateRun(i*50,.05,false,true)
 }
 return Math.abs(hero.position.x-start)
})
test.centralHotel=[[330.19,223.84,327.79,226.14],[324.19,215.94,330.19,223.84]].map(([x,z,u,v])=>{
 const l=Math.hypot(u-x,v-z)
 const walk=Array.from({length:31},(_,i)=>[(x+u)/2+(.8+i*.1)*(v-z)/l,(z+v)/2-(.8+i*.1)*(u-x)/l])
 const y=walk.map(p=>footHeight(...p))
 return [walk.every(p=>free(...p)),Math.max(...y.slice(1).map((v,i)=>Math.abs(v-y[i])))]
})
test.railLoop=railCentre.filter(([x,z])=>!yardClear(x,z)).length
test.railSamples=railCentre.length
const bore=parkFrame(445.465,324.405,.155)
const kazkaEdge=parkFrame(376.39,257.65,Math.atan2(-13.5,.9))
const greenThree=parkFrame(409.7,465.79,Math.atan2(-29.31,25.4))
test.brigadeThree=[21.7,22.3,22.9].every(t=>Array.from({length:42},(_,j)=>{
 const [x,z]=greenThree.at(t,-1-j*.2)
 return free(x,z)&&treeSites.every(([u,v])=>Math.hypot(x-u,z-v)>1)
}).every(Boolean))
test.brigadeWest=[1,4,8,12,16].every(t=>!free(...kazkaEdge.at(t,2.45))&&free(...kazkaEdge.at(t,4.2)))
test.brigadeGap=Array.from({length:31},(_,i)=>free(370+i,253-(i*.07))).every(Boolean)
test.railBore=[-1,1].every(s=>!free(...bore.at(0,s*1.17))&&Array.from({length:151},(_,j)=>free(...bore.at(j*.1-7.5,s*.4))).every(Boolean))
const cpOutline=data.find(r=>r[4]===1058017112)[1].slice(1).split(' ').map(pair=>pair.split(',').map(Number))
test.central8=central8Doors.map(([i,t])=>{
 const [x,z]=cpOutline[i],[u,v]=cpOutline[i+1],f=parkFrame(x,z,-Math.atan2(v-z,u-x))
 const clear=[-.48,0,.48].every(s=>[1,2,3,4].every(d=>yardClear(...f.at(t+s,-d))))
 return clear&&(i!==8||[-1,1].every(s=>!free(...f.at(t+3.47*s,-2.72))))
})
const cpPath=[[497.54,219.95],[502.03,225.18],[499.1,230.78]]
test.cpWalk=cpPath.slice(1).every(([x,z],i)=>{
 const [u,v]=cpPath[i]
 return Array.from({length:31},(_,j)=>yardClear(u+(x-u)*j/30,v+(z-v)*j/30)).every(Boolean)
})
test.central8Scale=buildingScales.some(s=>s.id===1058017112&&s.count===6&&Math.abs(s.wall-18.95)<.01)
test.kurbasaSix=Array.from({length:12},(_,i)=>{
 const d=.79+i*.24
 return free(583.7+5.45*.722+d*.692,224.94-5.45*.692+d*.722)
}).every(Boolean)
test.canopyWalk=Array.from({length:48},(_,i)=>free(490.78+7*Math.sin(i*Math.PI/24),272.1+7*Math.cos(i*Math.PI/24))).every(Boolean)
 && !free(490.78,272.1) && free(494.75,282.45) && free(502.7,288.15)
test.trackPaths=[-1,1].every(side=>Array.from({length:33},(_,i)=>free(...track.at(side*.95,i*.5-8))).every(Boolean)
 && !free(...track.at(6,side*5.82)) && !free(...track.at(side*11.85,0)))
test.theatreTrees=theatreTrees.map(p=>free(...p))
test.theatreEntries=[[933.52,-2.815,.732,-.681,6],[901.82,-33.27,.718,-.697,13]].map(([x,z,dx,dz,l])=>
 [-.55,0,.55].every(t=>Array.from({length:10*l-7},(_,i)=>{
  const d=.8+i*.1,u=x+dx*d-dz*t,v=z+dz*d+dx*t
  return free(u,v)&&theatreTrees.every(([a,b])=>Math.hypot(u-a,v-b)>1)
 }).every(Boolean)))
test.theatreFour=[-.8,0,.8].map(t=>Array.from({length:133},(_,i)=>{
 const d=.8+i*.1
 return free(958.32-.684*t-.729*d,-4.165-.729*t+.684*d)
}).every(Boolean))
test.choralSteps=[-3.5,0,3.5].map(t=>{
 const {e}=choralLanding
 let prev,jump=0,blocked=0
 for(let j=8;j<=176;j++){
  const [x,z]=e.at(e.l/2+t,j/10),y=footHeight(x,z)
  if(!free(x,z))blocked++
  if(prev!=null)jump=Math.max(jump,Math.abs(y-prev))
  prev=y
 }
 return {jump,blocked}
})
test.tradeEast=tradeEastDoors.map(([e,t])=>Array.from({length:21},(_,j)=>free(...e.at(t,.8+j*.1))).every(Boolean))
const [rear18,t18]=tradeEastDoors.find(([e])=>e.x===891.52)
const route18=[[t18,.8],[t18,2.4],[-2,2.4],[-2,-14],[4,-14]]
test.walk18=route18.slice(1).map(([x,z],i)=>{
 const [u,v]=route18[i],n=Math.ceil(10*Math.hypot(x-u,z-v))
 return Array.from({length:n+1},(_,j)=>free(...rear18.at(u+(x-u)*j/n,v+(z-v)*j/n))).every(Boolean)
})
test.torhovaFour={
 span:tradeFlatDoors.length===4&&Math.hypot(tradeFlatDoors[3][0]-tradeFlatDoors[0][0],tradeFlatDoors[3][1]-tradeFlatDoors[0][1])>51,
 walk:[3.38,7.53].every(d=>Array.from({length:341},(_,i)=>free(...torhovaFourFrame.at(-34+.2*i,-d))).every(Boolean)),
 doors:[-29.45,-16.5,-3,10.66,17.5,29.95].every(t=>Array.from({length:49},(_,i)=>free(...torhovaFourFrame.at(t,-1.34-i*.1))).every(Boolean)),
 awning:[8.96,12.36].every(t=>!free(...torhovaFourFrame.at(t,-2.29))),
 bike:!free(...torhovaFourFrame.at(4.72,-1.92))
}
test.flatDoors=tradeFlatDoors.map(([x,z])=>Array.from({length:48},(_,i)=>{
 const d=.8+i*.1
 return free(x-.718*d,z+.696*d)
}).every(Boolean))
test.cornerSeven=cornerSevenSteps.map(({e,t,n})=>{
 let jump=0,blocked=0,prev
 for(let j=8;j<=17+n*4;j++){
  const [x,z]=e.at(t,j/10),y=footHeight(x,z)
  if(!free(x,z))blocked++
  if(prev!=null)jump=Math.max(jump,Math.abs(y-prev))
  prev=y
 }
 return {jump,blocked}
})
test.squareSix={
 steps:[-.64,0,.64].every(t=>[1,-1].every(dir=>{
  let previous=null
  for(let i=0;i<=40;i++){
   const d=.83+(dir===1?i:40-i)*.04,p=squareSixFrame.at(t+1.12,-d)
   const level=footHeight(...p)
   const expected=d<=.96?.39:d<=1.30?.26:d<=1.64?.13:0
   if(!free(...p)||Math.abs(level-squareSixBase-expected)>.025||
      previous!==null&&Math.abs(level-previous)>.145)return false
   previous=level
  }
  return true
 })),
 pavement:Array.from({length:241},(_,j)=>free(...squareSixFrame.at(j*.1-12,-3.12))).every(Boolean),
 basket:!free(...squareSixFrame.at(-.73,-4.97)),
 tree:treeSites.some(([x,z])=>Math.hypot(x-squareSixFrame.at(-6.19,-4.87)[0],z-squareSixFrame.at(-6.19,-4.87)[1])<.1)
}
test.squareFive={
 gate:[-1,0,1].every(s=>Array.from({length:151},(_,i)=>free(...torhovaFiveFrame.at(-15.55+s,-4+i*.1))).every(Boolean)),
 piers:[-1,1].every(s=>!free(...torhovaFiveFrame.at(-15.55+2.86*s,.34))),
 pavement:Array.from({length:301},(_,i)=>free(...torhovaFiveFrame.at(-20+i*.1,-2.61))).every(Boolean),
 trees:[-8.01,.18,5.25].every(t=>!free(...torhovaFiveFrame.at(t,-4.24)))
}
test.northSquareDoors=[[651.91,30.69,636.91,45.30,[-3.68,12.92,5.22]],[677.51,7.09,659.41,23.59,[13.37]]].flatMap(([x,z,u,v,doors])=>{
 const l=Math.hypot(u-x,v-z),dx=(u-x)/l,dz=(v-z)/l
 return doors.map(t=>{
  if(t<0)t+=l
  return [-.32,0,.32].every(s=>Array.from({length:42},(_,i)=>{
   const d=.8+i*.1
   return free(x+dx*(t+s)+dz*d,z+dz*(t+s)-dx*d)
  }).every(Boolean))
 })
})
const bayEdge=hotelYardDoors.find(a=>a.id===1058005749).e
test.hotelParking=kyivBayPlot[1].length===2&&kyivBayPlot[1].every(([t,d])=>
 !free(...bayEdge.at(t,d))&&[-.8,0,.8].every(s=>[1.6,2.6,3.6,4.6,5.6].every(r=>yardClear(...bayEdge.at(t+s,r)))))
test.serviceAprons=sotniCourtAccess.filter(a=>[1058013869,1058015868].includes(a.id)).map(({e,doors})=>
 doors.every(t=>[-1,0,1].every(s=>Array.from({length:36},(_,j)=>{
  const [x,z]=e.at(t+s,.93+.1*j)
  return yardClear(x,z)&&bushSites.every(([u,v])=>Math.hypot(u-x,v-z)>.6)
 }).every(Boolean))))
test.hotelDoors=hotelYardDoors.map(({id,e})=>[id,[.8,1.1,1.4].every(d=>free(...e.at(e.l/2,d)))])
test.dachaSite={
 entrance:[-.55,0,.55].every(t=>Array.from({length:41},(_,i)=>{
  const d=.85+i*.05,p=dachaFrame.at(t,-d)
  return free(...p)&&(d>2.445||Math.abs(footHeight(...p)-dachaDeck)<.001)
 }).every(Boolean)),
 seating:[-1,1].every(s=>[.75,.8].every(d=>Array.from({length:122},(_,i)=>{
   const p=dachaFrame.at(s*i*.05,-d)
   return free(...p)&&Math.abs(footHeight(...p)-dachaDeck)<.001
 }).every(Boolean))),
 tables:[-6.05,-3.39,3.39,6.05].every(t=>!free(...dachaFrame.at(t,-1.76))),
 walk:Array.from({length:151},(_,i)=>free(...dachaFrame.at(-7.5+i*.1,-3.18))).every(Boolean)
}
test.dacha=[-.55,0,.55].map(t=>Array.from({length:42},(_,i)=>{
 const d=.8+i*.1
 return free(647.21+.693*t+.721*d,82.705+.721*t-.693*d)
}).every(Boolean))
test.tradePaths=[.5,12.5/15].map(t=>Array.from({length:64},(_,i)=>{
 const d=.8+i*.1
 return free(705.81+35.8*t+.718*d,145.92+36.91*t-.696*d)
}).every(Boolean))
test.tradeRing=!free(708.6,181.5)&&Array.from({length:72},(_,i)=>
 free(708.6+4.15*Math.cos(i*Math.PI/36),181.5+4.15*Math.sin(i*Math.PI/36))).every(Boolean)
test.kurbasaSixSite=k6Entries.map(([u,v,a,doors])=>{
 const f=parkFrame(u,v,a)
 return {
  steps:doors.every(t=>[-.39,0,.39].every(s=>[1,-1].every(dir=>{
   let prev=null
   for(let j=0;j<=60;j++){
    const d=.87+.05*(dir>0?j:60-j),p=f.at(t+s,-d),y=footHeight(...p)
    if(!free(...p)||prev!==null&&Math.abs(y-prev)>.17)return false
    if(d<1.23&&Math.abs(y-k6Base-.484)>.002)return false
    prev=y
   }
   return true
  }))),
  edges:doors.every(t=>[-1.13,1.13].every(s=>!free(...f.at(t+s,-.95)))),
  lamp:u===605||!free(...f.at(16.72,-2.54)),
  walk:Array.from({length:251},(_,i)=>free(...f.at(1+i*.1,-3.66))).every(Boolean)
 }
})
test.kurbasaAnnex={
 lane:[-1.1,-2,-3].every(t=>Array.from({length:211},(_,i)=>free(...kaFrame.at(t,-3+.1*i))).every(Boolean)),
 fence:[.56,4.7,8.92].every(d=>!free(...kaFrame.at(-.29,d))),
 steps:[.86,1.24,1.62].every(t=>[1,-1].every(dir=>{
  let prev=null
  for(let i=0;i<=36;i++){
   const d=.77+.05*(dir>0?i:36-i),p=kaFrame.at(t,-d),y=footHeight(...p)
   if(!free(...p)||prev!==null&&Math.abs(y-prev)>.17)return false
   if(d<.98&&Math.abs(y-kaBase-.28)>.002)return false
   prev=y
  }
  return true
 }))
}
test.kurbasaSeven=k7Entries.map(([u,v,a,doors,n,h,l,b,w])=>{
 const f=parkFrame(u,v,a)
 return doors.map((t,i)=>{
  const start=doors.length===3&&!i?1.29:1.04
  const stairs=[-.61,0,.61].every(s=>[1,-1].every(dir=>{
   let prev=null
   for(let j=0;j<=60;j++){
    const d=start+(4.42-start)*(dir>0?j:60-j)/60,p=f.at(t+s,-d),y=footHeight(...p)
    if(!free(...p)||prev!==null&&Math.abs(y-prev)>.17)return false
    if(d<l-b*(n-1)&&Math.abs(y-k7Base-n*h)>.002)return false
    prev=y
   }
   return true
  }))
  const rails=[-w,w].every(s=>!free(...f.at(t+s,doors.length===3?-1.33:-1.12)))
  const glass=doors.length!==3||i!==0||!free(...f.at(t,-.98))
  const walk=Array.from({length:61},(_,j)=>free(...f.at(t-3+j*.1,doors.length===3?-2.63:-4.42))).every(Boolean)
  return {stairs,rails,glass,walk}
 })
})
test.saksahansky=(()=>{
 const f=hallFrame
 function traverse(a,b,d,limit){
  const n=Math.ceil(Math.abs(b-a)/.05)
  let prev=null
  for(let i=0;i<=n;i++){
   const p=f.at(a+(b-a)*i/n,-d),y=footHeight(...p)
   if(!free(...p)||prev!==null&&Math.abs(y-prev)>limit)return false
   prev=y
  }
  return true
 }
 const top=footHeight(...f.at(38,-1))
 return {
  ramp:[.86,1,1.15].every(d=>traverse(25,38,d,.06)&&traverse(38,25,d,.06)),
  rise:Math.abs(top-footHeight(...f.at(26,-1))-1.09)<.05,
  stairs:[-1,1].every(s=>[2.81,3.15,3.48].every(d=>traverse(42+s*3.65,42+s*7.61,d,.17)&&traverse(42+s*7.61,42+s*3.65,d,.17))),
  entry:[38,46].every(t=>Array.from({length:51},(_,j)=>{const p=f.at(t,-.91-j*.05);return free(...p)&&Math.abs(footHeight(...p)-top)<.01}).every(Boolean)),
  barriers:[31,33,35].every(t=>!free(...f.at(t,-1.88)))&&!free(...f.at(42,-4)),
  walk:traverse(31,56,4.99,.17)
 }
})()
test.sotniWest=Object.entries(sotniWestSites).every(([key,[x,z,u,v,door,kit,trees]])=>{
 if(yardApproaches.filter(a=>a.id===Number(key)).length!==1)return false
 const f=parkFrame(x,z,-Math.atan2(v,u))
 if(key!=='288204931'&&[door-1.22,door+1.22].some(t=>free(...f.at(t,-3.1))))return false
 for(const t of trees){
  const [X,Z]=f.at(t,-2.36)
  if(!treeSites.some(([a,b])=>Math.hypot(X-a,Z-b)<.08))return false
 }
 for(const s of [-.29,0,.29]){
  let last=null
  for(let i=0;i<80;i++){
   const p=f.at(door+s,-.87-.05*i),h=footHeight(...p)
   if(!free(...p)||last!==null&&Math.abs(h-last)>.17)return false
   last=h
  }
 }
 return Array.from({length:92},(_,i)=>free(...f.at(.3+.1*i,-4.41))).every(Boolean)
})
test.sotniCrossing=(()=>{
 const f=sotni50Frame,g=sotni52Frame
 return {
  rails:[.85,3.69].every(t=>!free(...f.at(t,-1.47))),
  kiosk:[2.1,7.34,10.75,14.6].every(t=>!free(...g.at(t,-1.76))),
  gate:[4.28,12.48].every(t=>!free(...g.at(t,-2.49))),
  entrance:[1.99,2.1,2.41,14.27,14.6,14.92].every(t=>free(...g.at(t,-2.79))),
  steps:[1.66,2.27,2.88].every(t=>[1,-1].every(dir=>{
   let prev=null
   for(let j=0;j<=65;j++){
    const d=.87+.05*(dir>0?j:65-j),p=f.at(t,-d),y=footHeight(...p)
    if(!free(...p)||prev!==null&&Math.abs(y-prev)>.17)return false
    if(d<1.6&&Math.abs(y-sotni50Base-.408)>.002)return false
    prev=y
   }
   return true
  })),
  walk:Array.from({length:157},(_,i)=>free(...g.at(.6+.1*i,-4.04))).every(Boolean)
 }
})()
test.sotniShops=(()=>{
 const f=sotni58Frame,g=sotni56Frame
 return {
  gate:!free(513.95,60.1)&&!free(502.75,66.8),
  locker:!free(...f.at(5.1,-.8)),
  posts:[10.33,13.99].every(t=>!free(...f.at(t,-1.47))),
  entrance:[4.3,4.63,4.98].every(t=>Array.from({length:31},(_,i)=>free(...g.at(t,-.85-i*.1))).every(Boolean)),
  steps:[11.51,12.16,12.81].every(t=>[1,-1].every(dir=>{
   let prev=null
   for(let j=0;j<=65;j++){
    const d=.87+.05*(dir>0?j:65-j),p=f.at(t,-d),y=footHeight(...p)
    if(!free(...p)||prev!==null&&Math.abs(y-prev)>.17)return false
    if(d<1.63&&Math.abs(y-sotni58Base-.36)>.002)return false
    prev=y
   }
   return true
  })),
  walk:Array.from({length:231},(_,i)=>free(...f.at(.6+.1*i,-3.32))).every(Boolean)
 }
})()
test.sotni54=(()=>{
 const f=sotni54Frame,mid=Math.hypot(18.8,15.6)/2
 return {
  trees:[8,16.3].every(t=>{const [x,z]=f.at(t,-1.18);return treeSites.some(([u,v])=>Math.hypot(x-u,z-v)<.1)}),
  entry:[-.6,0,.6].every(t=>Array.from({length:34},(_,i)=>free(...f.at(mid+t,-.86-i*.1))).every(Boolean)),
  walk:Array.from({length:227},(_,i)=>free(...f.at(.8+.1*i,-3.53))).every(Boolean)
 }
})()
test.sotni29=(()=>{
 const f=sotni29Frame
 return {
  steps:[-.57,0,.57].every(t=>[1,-1].every(dir=>{
   let prev=null
   for(let j=0;j<=65;j++){
    const d=.87+.05*(dir>0?j:65-j),p=f.at(8.37+t,-d),y=footHeight(...p)
    if(!free(...p)||prev!==null&&Math.abs(y-prev)>.17)return false
    if(d<1.6&&Math.abs(y-sotni29Base-.402)>.002)return false
    prev=y
   }
   return true
  })),
  posts:[-1,1].every(s=>!free(...f.at(8.37+s*1.34,-2.91))),
  walk:Array.from({length:191},(_,i)=>free(...f.at(.8+.1*i,-4.21))).every(Boolean)
 }
})()
test.sotni31=(()=>{
 const f=sotni31Frame
 return {
  door:[-.87,0,.87].every(t=>Array.from({length:64},(_,i)=>free(...f.at(15.2+t,-.86-.05*i))).every(Boolean)),
  posts:[-1,1].every(s=>!free(...f.at(15.2+s*1.79,-1.69))),
  walk:Array.from({length:291},(_,i)=>free(...f.at(.8+.1*i,-3.22))).every(Boolean),
  side:Array.from({length:61},(_,i)=>free(...parkFrame(528.7,76.5,-Math.atan2(17.91,15.8)).at(5.91,-.9-.04*i))).every(Boolean)
 }
})()
test.clubDorm=dormTwoFaces.map(({f,mid})=>({
 steps:[-.68,0,.68].every(s=>[1,-1].every(dir=>{
  let prev=null
  for(let i=0;i<=60;i++){
   const d=.87+.05*(dir>0?i:60-i),p=f.at(mid+s,-d),y=footHeight(...p)
   if(!free(...p)||prev!==null&&Math.abs(y-prev)>.17)return false
   if(d<1.36&&Math.abs(y-dormTwoBase-.39)>.002)return false
   prev=y
  }
  return true
 })),
 sides:[-1.46,1.46].every(s=>!free(...f.at(mid+s,-1.2))),
 pavement:Array.from({length:Math.floor(20*mid)-10},(_,i)=>free(...f.at(.5+i*.1,-2.91))).every(Boolean)
}))
test.clubThreeSite={
 stairs:[-.88,0,.88].every(t=>[1,-1].every(dir=>{
  let prev=null
  for(let i=0;i<=72;i++){
   const d=.94+.05*(dir>0?i:72-i),p=cl3Frame.at(13.45+t,-d),y=footHeight(...p)
   if(!free(...p)||prev!==null&&Math.abs(y-prev)>.17)return false
   if(d<1.62&&Math.abs(y-cl3Base-1.036)>.002)return false
   prev=y
  }
  return true
 })),
 veranda:!free(...cl3Frame.at(4.5,-1.89)),
 rails:[-1.63,1.63].every(t=>!free(...cl3Frame.at(13.45+t,-2))),
 walk:Array.from({length:241},(_,i)=>free(...cl3Frame.at(1+.1*i,-4.25))).every(Boolean)
}
test.kurbasaFiveSite={
 stairs:[-2.47,0,2.47].every(t=>[1,-1].every(dir=>{
  let prev=null
  for(let i=0;i<=72;i++){
   const d=.94+.05*(dir>0?i:72-i),p=k5Frame.at(k5Mid+t,-d),y=footHeight(...p)
   if(!free(...p)||prev!==null&&Math.abs(y-prev)>.17)return false
   if(d<2.1&&Math.abs(y-k5Base-.6)>.002)return false
   prev=y
  }
  return true
 })),
 rails:[-3.26,3.26].every(t=>!free(...k5Frame.at(k5Mid+t,-2))),
 walk:Array.from({length:541},(_,i)=>free(...k5Frame.at(1+.1*i,-4.1))).every(Boolean)
}
const pressEntry=sotniCourtAccess.find(a=>a.id===223252124)
test.pressDock=pressYardPlot[1].every(([t,d])=>!free(...pressEntry.e.at(t,d)))&&
 pressEntry.doors.every((t,k)=>[-1,0,1].every(s=>Array.from({length:51},(_,j)=>
 yardClear(...pressEntry.e.at(t+s*(k ? .56:1.55),.95+j*.1))).every(Boolean)))
test.kurbasaFourSite={
 stairs:[-1.14,0,1.14].every(t=>[1,-1].every(dir=>{
  let prev=null
  for(let i=0;i<=72;i++){
   const d=.94+.05*(dir>0?i:72-i),p=k4Frame.at(57.3+t,-d),y=footHeight(...p)
   if(!free(...p)||prev!==null&&Math.abs(y-prev)>.17)return false
   if(d<1.77&&Math.abs(y-k4Base-.75)>.002)return false
   prev=y
  }
  return true
 })),
 rails:[-2.09,2.09].every(t=>!free(...k4Frame.at(57.3+t,-2))),
 walk:Array.from({length:721},(_,i)=>free(...k4Frame.at(1+.1*i,-5.45))).every(Boolean)
}
test.kurbasaThreeSite={
 stairs:[-1.37,0,1.37].every(t=>[1,-1].every(dir=>{
  let prev=null
  for(let i=0;i<=72;i++){
   const d=.94+.05*(dir>0?i:72-i),p=k3Frame.at(t,-d),y=footHeight(...p)
   if(!free(...p)||prev!==null&&Math.abs(y-prev)>.17)return false
   if(d<1.77&&Math.abs(y-k3Base-.888)>.002)return false
   prev=y
  }
  return true
 })),
 rails:[-4.34,4.34].every(t=>!free(...k3Frame.at(t,-2))),
 walk:Array.from({length:251},(_,i)=>free(...k3Frame.at(-12.5+.1*i,-4.55))).every(Boolean),
 service:Array.from({length:51},(_,i)=>free(682.346+.725*(.85+i*.1),182.687-.689*(.85+i*.1))).every(Boolean)
}
test.kurbasaThree=[[667.06,185.03,-.684,-.73,12],[683.35,183.75,.725,-.689,8]].map(([x,z,dx,dz,length])=>
 Array.from({length:10*length-7},(_,i)=>free(x+dx*(i+8)/10,z+dz*(i+8)/10)).every(Boolean))
test.printDoors=[4.5,14.5].map(bay=>{
 const x=663.91-55.21*bay/19,z=149.72+51.41*bay/19
 return Array.from({length:36},(_,j)=>free(x+.681*(.8+j*.1),z+.732*(.8+j*.1))).every(Boolean)
})
test.holubynaWalks=[[992.52,752.055,-.499,.867,6],[974.37,701.795,-.866,-.501,5]]
 .map(([x,z,dx,dz,n])=>Array.from({length:n*10-7},(_,i)=>
  free(x+dx*(i+8)/10,z+dz*(i+8)/10)).every(Boolean))
test.laneDoors=yardApproaches.filter(a=>laneGables.has(a.id)||a.id===279652080)
 .map(({id,front,uDoor})=>[id,[.8,1,1.2].every(d=>free(...front.at(uDoor,d)))])
test.westGates={clear:0,blocked:[]}
test.zamkovaEast=yardApproaches.filter(a=>[284906175,284906177].includes(a.id)).map(a=>a.id).sort()
test.castleGates={clear:0,blocked:[]}
test.riverGates={clear:0,blocked:[]}
test.clubGates={clear:0,blocked:[]}
test.southEastGates={clear:0,blocked:[]}
for(const {id,front,uDoor,setback,porch=0} of yardApproaches){
 const gates=front.z>550?(front.x<235?test.riverGates:front.x<600?test.castleGates:test.southEastGates):front.x>390?test.clubGates:test.westGates
 let state='clear'
 // No. 8 has a 1.34 m enclosed porch in front of the mapped wall.
 for(let d=id===284275897?2.06:porch+.8;d<=Math.max(1.3,Math.min(5.3,setback-1));d+=.25){
  const [x,z]=front.at(uDoor,d)
  if(!free(x,z)){state='blocked';break}
 }
 if(state==='clear')gates.clear++
 else gates[state].push(id)
}
test.crossingEnds=millDecks.filter(d=>d.crossing).map(d=>{
 const at=t=>[d.x+t*d.dx,d.z+t*d.dz]
 return d.l>129&&[-.25,d.l+.25].every(t=>{
  const edge=t<0?0:d.l
  return free(...at(t))&&Math.abs(footHeight(...at(t))-footHeight(...at(edge)))<.17
 })&&[-1,1].every(s=>!free(at(78)[0]+s*1.25*d.dz,at(78)[1]-s*1.25*d.dx))
})
test.millWalks=millDecks.map(d=>{
 let delta=0,blocked=0,prev=d.y
 for(let i=1;i<d.l*10;i++){
  const x=d.x+i*.1*d.dx,z=d.z+i*.1*d.dz
  if(d.crossing&&(!free(x+.44*d.dz,z-.44*d.dx)||!free(x-.44*d.dz,z+.44*d.dx)))blocked++
  if(!free(x,z))blocked++
  const y=footHeight(x,z)
  delta=Math.max(delta,Math.abs(y-prev));prev=y
 }
 return {blocked,delta}
})
{
 const frame=parkFrame(772.31,610.62,Math.atan2(25.70,8.7))
 const length=Math.hypot(25.70,8.7)
 test.mlynovaFence=[.22,.78].every(f=>!free(...frame.at(f*length,-1.56)))
 test.mlynovaGap=Array.from({length:10},(_,i)=>free(...frame.at(length/2,-.81-i*.3))).every(Boolean)
}
test.stationGaps=[5.495,11.105].map(t=>Array.from({length:22},(_,j)=>free(...stationEdge.at(t,.85+j*.17))).every(Boolean))
test.stationRails=[2.69,8.30,13.91].map(t=>!free(...stationEdge.at(t,2.36)))
test.shelter=Array.from({length:61},(_,i)=>{
 const t=i*.25-7.5,c=Math.cos(-.292),s=Math.sin(-.292)
 const x=58.03+t*c,z=427.38-t*s
 return free(x,z)&&!free(x-3.62*s,z-3.62*c)
}).every(Boolean)
const gate=parkFrame(532.7,295.36,-.861)
test.arches=[-5.365,0,5.365].map(u=>Array.from({length:31},(_,i)=>free(...gate.at(u,(i-15)*.2))).every(Boolean))
test.gateBins=[-7.93,7.93].every(t=>!free(...gate.at(t,1.49)))
test.gatePosts=[-7.93,-2.8,2.8,7.93].every(t=>!free(...gate.at(t,0)))
reset()
test.waveReset=waveReady()
test.reset=hero.position.x===794&&hero.position.z===106
const spawnSite=document.getElementById('spawnSite')
spawnSite.value='random'
reset()
test.randomStart=free(hero.position.x,hero.position.z)&&Math.hypot(hero.position.x-794,hero.position.z-106)>.01
spawnSite.value='market'
reset()
test.returnMarket=hero.position.x===794&&hero.position.z===106
test.avgPaths=+(test.candidates/test.positions).toFixed(2)
document.body.setAttribute('data-audit',JSON.stringify(test))
"""
source=(root/'maps/center.html').read_text()
flush='for(const args of cityAdditions)cityPart(...args)'
assert source.count(flush)==1
source=source.replace(flush,flush+'''
const palaceGlass=[-1,1].map(side=>{
 const [x,z]=parkFrame(palace.x,palace.z,palace.a).at(6.62+side*2.35,31.2-side*.39)
 const glass=batches.get('#e5d9bb')
 let vertices=0
 for(let i=0;i<(glass?.length||0);i+=3){
  const u=glass.array[i],v=glass.array[i+2]
  if(Math.abs(x-u)>.84||Math.abs(z-v)>.84)continue
  const h=glass.array[i+1]-elevation(u,v)
  if(h>2.75&&h<3.48)vertices++
 }
 return vertices
})
''')
with tempfile.TemporaryDirectory() as prof,tempfile.NamedTemporaryFile(mode='w',suffix='.html',dir=root/'maps') as f:
 f.write(source.replace('<meta charset=utf-8>', '<meta charset=utf-8><script>window.onerror=(msg,url,line)=>document.body?.setAttribute("data-error",msg+" @ "+url+" "+line)</script>').replace('loop(0)','try{'+code+'}catch(err){document.body.setAttribute("data-error",err.stack)}'));f.flush()
 dom=subprocess.check_output([chrome,'--headless','--enable-unsafe-swiftshader','--user-data-dir='+prof,'--virtual-time-budget=1000','--dump-dom',Path(f.name).as_uri()],stderr=subprocess.DEVNULL,timeout=300)
 if b'data-audit="' not in dom:raise RuntimeError(re.findall(b'data-error="([^"]*)"',dom))
 results=json.loads(re.search(b'data-audit="([^"]+)"',dom)[1].replace(b'&quot;',b'"'))
 print(results)
 assert results["georgeGate"] and results["monument"] and all(w["free"] and w["slope"]<.29 for w in results["georgeRoute"])
 assert all(results["museumEntry"]) and results["museumWalls"] and all(w["clear"] and w["step"]<.21 for w in results["museumStreet"])
 assert results["organFence"] and all(w["clear"] and w["step"]<.2 for w in results["organApproach"])
 assert results["pool"] and results["terraces"] and results["cafeDeck"]
 assert results["workshopEntry"] and results["workshopTreads"]
 up,down=results["workshopRuns"]
 assert up[0]>9 and down[0]>9 and abs(up[1]-4.498)<.01 and abs(down[1])<.1 and max(up[2],down[2])<.35
 assert all(d>32 and abs(h-2.21)<.01 for d,h in results["marketRuns"])
 assert all(results["stairTreads"]) and len(results["stairTreads"])==13
 assert all(results["squareOne"].values()),results["squareOne"]
 assert all(results["squareTwo"].values()),results["squareTwo"]
 assert all(results["kyivHotel"].values()),results["kyivHotel"]
 assert results["marketGarden"]=={"hedge":70,"trees":3,"paths":[True,True]}
 assert results["stairRoutes"] and results["annex"] and results["beds"]
 assert all(abs(w["rise"]-2.12)<.02 and w["maxSlope"]<.26 for w in results["marketGrade"])
 assert len(results["galleryLoops"])==2 and all(r["reached"]==4 and 258<r["distance"]<259 and r["step"]<.16 for r in results["galleryLoops"])
 assert len(results["galleryTurns"])==4 and all(all(w.values()) for w in results["galleryTurns"])
 assert results["galleryCafe"]
 assert all(w["clear"] and all(w["bays"]) for w in results["gallery"])
 assert results["randomStart"] and results["returnMarket"]
 assert results["basinWalk"] and results["diningSteps"] and results["diningRoute"]
 assert results["memorial"]
 assert results["fourWalk"] and results["salonWalk"]
 assert results["bankWalk"] and all(results["bankCrossings"]) and results["bankBeds"]
 assert results["gardenBeds"] and results["gardenWalk"]
 assert results["squareBeds"] and results["squareWalk"]
 assert all(r["clear"] and r["grade"]<.16 for r in results["eastCourt"]),results["eastCourt"]
 assert results["hallSteps"] and results["hallRails"]
 assert results["waveStart"] and results["waveReset"] and results["marketPassages"]==[True,True,True,True]
 assert results['start'] and results['reset'] and results['shelter'] and not results['differences']
 assert results["castleGates"]=={"clear":31,"blocked":[]}
 assert results["riverGates"]=={"clear":42,"blocked":[]}
 assert results["clubGates"]=={"clear":26,"blocked":[]}
 assert results["shoreEntries"]
 assert results['chaletBench'] and results["chaletTerrace"]
 assert all(results["chaletBoundary"]) and all(results["chaletWalks"])
 assert results["chaletPath"] and results["boothWalk"] and len(results["chaletDoors"])==8 and all(ok for _,ok in results["chaletDoors"])
 assert results["zamAccess"]==[True,True]
 assert results["arcEntrance"]
 assert results["campusRing"] and all(results["campusPaths"])
 assert len(results["southCourt"])==2 and all(r["blocked"]==0 and r["step"]<.08 for r in results["southCourt"])
 assert all(results["linkSides"]) and all(results["annexPath"])
 assert results["pitchRun"] and results["hallLanding"] and results["pitchPosts"]==[True]*4
 assert all(results["museumYardGates"]) and all(results["museumYardPaths"])
 assert results["catDoor"]
 assert results["pavilionAccess"]==[True,True]
 assert results["northWalks"]==[True,True]
 assert results["brigadeWalks"]==[True,True]
 assert all(clear and solid and step<.19 for clear,solid,step in results["brigadeBankDoors"])
 assert all(clear and step<.19 for clear,step in results["centralPassage"])
 assert results["dormSteps"]==[True,True] and results["dormSix"]==[True,True] and results["sixGate"]
 assert results["sotniArches"]==[True,True,True] and results["sotniFences"]
 assert results["preobWalk"]==[True,True]
 assert results["cathedralGate"]
 assert results["cathedral"]==[[True]*3]*3
 assert results["nicholasEntries"]==[True,True]
 assert results["millEightDoors"]==[True]*3
 assert results["millBarriers"]==[True,True]
 assert results["simGarage"]==[True]
 assert results["frankGarage"]==[True]
 assert results["pekGarages"]==[True,True]
 assert results["holubWorks"]==[True]
 assert results["holub19"]==[True]
 assert results["druColumns"]
 assert results["zalPorch"]
 assert results["kotTwin"] and results["kotFlight"]
 assert results["kotGarage"]
 assert results["retailFront"]
 assert results["sotniCourts"]==[True]*261
 assert results["central15Doors"]==[True,True] and results["central15Trees"]
 assert len(results["hotelSprint"])==2 and all(24<d<24.15 for d in results["hotelSprint"])
 assert all(clear and step<.19 for clear,step in results["centralHotel"])
 assert results["brigadeThree"]
 assert results["brigadeWest"] and results["brigadeGap"]
 assert results["railSamples"]>150 and results["railLoop"]==0 and results["railBore"]
 assert results["cpWalk"]
 assert results["central8Scale"] and results["central8"]==[True]*5,results["central8"]
 assert results["kurbasaSix"] and results["canopyWalk"] and results["trackPaths"]
 assert len(results["theatreTrees"])==4 and all(results["theatreTrees"]) and all(results["theatreEntries"])
 assert all(results["theatreFour"])
 assert all(not a["blocked"] and a["jump"]<.19 for a in results["choralSteps"])
 assert len(results["tradeEast"])==6 and all(results["tradeEast"]) and all(results["walk18"])
 assert all(results["torhovaFour"].values()),results["torhovaFour"]
 assert len(results["flatDoors"])==4 and all(results["flatDoors"])
 assert len(results["cornerSeven"])==4 and all(not a["blocked"] and a["jump"]<.19 for a in results["cornerSeven"])
 assert all(results["squareSix"].values()),results["squareSix"]
 assert all(results["squareFive"].values()),results["squareFive"]
 assert all(results["northSquareDoors"])
 assert all(results["dachaSite"].values()),results["dachaSite"]
 assert results["serviceAprons"]==[True,True]
 assert results["hotelParking"]
 assert len(results["hotelDoors"])==6 and all(ok for _,ok in results["hotelDoors"]) and all(results["dacha"])
 assert all(results["tradePaths"]) and results["tradeRing"]
 assert all(all(side.values()) for side in results["kurbasaSixSite"]),results["kurbasaSixSite"]
 assert all(results["kurbasaAnnex"].values()),results["kurbasaAnnex"]
 assert all(all(entry.values()) for side in results["kurbasaSeven"] for entry in side),results["kurbasaSeven"]
 assert all(results["saksahansky"].values()),results["saksahansky"]
 assert results["sotniWest"]
 assert all(results["sotniCrossing"].values()),results["sotniCrossing"]
 assert all(results["sotniShops"].values()),results["sotniShops"]
 assert all(results["sotni54"].values()),results["sotni54"]
 assert all(results["sotni29"].values()),results["sotni29"]
 assert all(results["sotni31"].values()),results["sotni31"]
 assert all(all(side.values()) for side in results["clubDorm"]),results["clubDorm"]
 assert all(results["clubThreeSite"].values()),results["clubThreeSite"]
 assert all(results["kurbasaFiveSite"].values()),results["kurbasaFiveSite"]
 assert results["pressDock"]
 assert all(results["kurbasaFourSite"].values()),results["kurbasaFourSite"]
 assert all(results["kurbasaThreeSite"].values()),results["kurbasaThreeSite"]
 assert all(results["kurbasaThree"])
 assert all(results["printDoors"])
 assert all(results["holubynaWalks"])
 assert len(results["laneDoors"])==5 and all(ok for _,ok in results["laneDoors"])
 assert results["westGates"]=={"clear":58,"blocked":[]}
 assert results["zamkovaEast"]==[284906175,284906177]
 assert results["southEastGates"]=={"clear":73,"blocked":[]}
 assert results["crossingEnds"]==[True]
 assert len(results["millWalks"])==3 and all(not d["blocked"] and d["delta"]<.07 for d in results["millWalks"])
 assert results['palaceGarden']
 # Three lanterns, each with four glass quads expanded to six vertices.
 assert results['palaceGlass']==[72,72],results['palaceGlass']
 assert results['palaceDrive']==[0,0,0] and results['palaceLights']==[True,True]
 assert len(results['palaceRear'])==4 and all(ok and abs(y+3.61)<.04 and step<.06 for ok,y,step in results['palaceRear'])
 assert len(results['palacePaths'])==3 and all(ok and step<.16 for ok,step,_,_ in results['palacePaths'])
 assert results['palacePosts']==[True]*4 and results['palaceHedges']==[True]*2
 assert results['orbitStone'] and results['orbitRing']==[True]*3 and results['orbitSpokes']==[True]*3
 assert results['house17']
 assert len(results['parkYardDoors'])==15 and all(ok and step<.05 for ok,step in results['parkYardDoors'])
 assert len(results['parkYardGap'])==3 and all(r['samples']>900 and not r['blocked'] and not r['trees'] for r in results['parkYardGap'])
 assert len(results['rosePaths'])==4
 assert all(r['samples']>900 and not r['blocked'] and not r['trees'] and r['step']<.05 for r in results['rosePaths'])
 assert {r['id'] for r in results['roseYards']}=={284496632,284496634,284493404}
 assert sum(len(r['wings']) for r in results['roseYards'])==6
 for r in results['roseYards']:
  assert all(not blocked and step<.05 for blocked,step in r['doors'])
  assert all(all(w) for w in r['wings'])
 assert results["nwLink"]
 assert results["exchangeAccess"] and results["exchangePosts"] and results["exchangeWalk"]
 assert len(results["roseEvenAccess"])==21 and {1057999252,1057999253,1057999254,284255044,284255045,284135118,284135119,284135120,132151445,132151676,284493410,284493418}.issubset({row[0] for row in results["roseEvenAccess"]}) and all(not any(row[1:]) for row in results["roseEvenAccess"])
 assert len(results["roseOddAccess"])==4 and all(access and clear for _,access,clear in results["roseOddAccess"])
 assert results["roseRails"] and all(abs(start-.865)<.01 for _,_,start,_ in results["roseva"])
 assert all(results["roseEight"]) and all(ok and step<.05 for ok,step,_,_ in results["roseva"])
 assert results["stageEntries"]
 assert results["danceFloor"] and results["danceBoundary"] and results["stageArc"]
 assert all(results["arches"]) and results["gatePosts"] and results["gateBins"]
 assert results["mlynovaFence"] and results["mlynovaGap"]
 assert results["stationGaps"]==[True,True] and results["stationRails"]==[True]*3
 assert all(a["free"] and a["step"]<.045 for a in results["dynCourtEntry"])
 assert results["dynMat"] and results["dynFixtures"]
 assert results["dynCourtFence"] and results["dynCourtLobby"]
 assert all(results["dynWalks"]) and results["dynPavement"]
 assert results["dynastiaCorner"] and results["dynastiaArcade"] and results["dynastiaDoors"]
 assert results["bakeryFront"]
 assert results["halOdd"]
 assert results["halNine"]
 assert results["miniailaVerge"]
 assert results["miniailaLane"]
 assert results["minNorth"]
 assert results["miniaila"]
 assert results["groCourt"]
 assert results["yardTurns"] and results["groGardens"]
 assert results["groTen"]
 assert results["groWest"]
 assert results["groBend"]
 assert results["groRow"]
 assert results["groCottages"]
 assert results["hrodzynsky"]
 assert results["sotni47"]
 assert results["hetmanEdge"]
 assert results["hetmanOdd"]
 assert results["vegaTowerAccess"]
 assert results["vegaAccess"]
 assert results["germesAccess"]
 assert results["hetmanNorth"]
 assert results["hetmanCorner"]
 assert results["sotni72"]
 assert results["brigadeRow"]
 assert results["brigadeEight"]
 assert results["sotni68"]
 assert len(results["coffeeRow"])==4 and all(r[1:]==[0,True,True] for r in results["coffeeRow"]),results["coffeeRow"]
 assert results["squareCorners"]
 assert sorted(results["sholomRow"])==[[i,0,True,True] for i in [4,6,7,8,10]]
 assert results["mlynova"]==[[3,0,True,True]]
 assert sorted(results["shevRow"])==[[i,0,True,True] for i in [4,6,8,9,11,12,13,14,15,16,17]]
 assert sorted(results["smoliana"])==[[i,0,True,True] for i in [1,2,3,4,5,6,7,9]]
 assert results["hotelCourt"]
 assert results["squareShopsOpen"]==[True]*3
 assert results["squareDoors"]==[True]*305
 assert all(results["eastStreets"])
 assert all(results["clinicAccess"]) and results["crystalFront"],(results["clinicAccess"],results["crystalFront"])
 assert all(not b and abs(h-3.1)<.01 for _,_,b,h in results["marketBays"]),results["marketBays"]
 assert results["yardPitch"] and results["yardNets"] and results["garageLane"]
 assert all(results["parkPairDoors"]),results["parkPairDoors"]
 assert results["terrace"] and results["terraceWalk"]
 assert results["hotelStairs"] and results["councilDoor"] and results["hotelPassage"] and results["socialFront"]
 assert all(130 < d < 133 for d in results["traversals"])
 assert all(results["deckJoins"])
 assert results["channel"] and max(results["approaches"])<.06
 assert all(not a['mismatch'] and a['maxDelta']<.06 for a in results['bridge'])
 (root/'review/route-check.json').write_text(json.dumps(results,indent=2)+'\n')
