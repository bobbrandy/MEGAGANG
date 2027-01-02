// North is negative Z. Both views use the same metre grid as the simulation.
const atlas=document.createElement('canvas'),pen=atlas.getContext('2d')
atlas.width=atlas.height=2400*atlasScale
pen.scale(2.4*atlasScale,2.4*atlasScale);pen.fillStyle='#f0eee7';pen.fillRect(0,0,1000,1000)
pen.lineCap=pen.lineJoin='round'
for(const [kind,d,,,way] of data){
 if(way===95850098){
  pen.fillStyle='#c8c3bf'
  for(const wall of marketWalls)pen.fill(wall)
  continue
 }
 const path=new Path2D(d)
 if(kind>=3&&kind<=5){
  pen.lineWidth=[0,0,0,2,5,10][kind];pen.strokeStyle='#d5d2c8';pen.stroke(path)
  pen.lineWidth-=1.1;pen.strokeStyle=kind===5?'#ffda82':'white';pen.stroke(path)
 }else{
  pen.fillStyle=['#86cce9','#acdba8','#dededa'][kind]||'#c8c3bf';pen.fill(path)
  if(kind>=6){pen.lineWidth=.55;pen.strokeStyle='#b5afaa';pen.stroke(path)}
 }
}
pen.fillStyle='#86cce9';pen.beginPath();pen.arc(registryPool.x,registryPool.z,registryPool.r,0,Math.PI*2);pen.fill()
pen.fillStyle='#acdba8';pen.beginPath();pen.arc(511,527,24,0,7);pen.fill()
// The weir deck and the open dance floor are walkable.
pen.strokeStyle='#e2daca';pen.lineWidth=2.8
for(const d of millDecks){
 pen.beginPath();pen.moveTo(d.x,d.z);pen.lineTo(d.x+d.dx*d.l,d.z+d.dz*d.l);pen.stroke()
}
pen.fillStyle='#eee4ce';pen.beginPath();pen.arc(326.34,387.18,16.75,0,Math.PI*2);pen.fill()
const places=[[730,683,'Автостанція'],[716,931,'Старий млин'],[326,387,'Танцмайданчик'],[510,527,'Центральна площа'],[510,384,'Парк'],[780,65,'Торгова площа'],[523,138,'Театр'],[722,500,'Собор'],[341,610,'Музей'],[343,699,'Костел'],[309,520,'Палац'],[193,813,'Міст']]
pen.strokeStyle='#ffda82';pen.lineWidth=7;pen.stroke(dynLanePath)
const radar=document.querySelector('#radar'),bigMap=document.querySelector('#bigMap'),route=document.querySelector('#route')
let expanded=false,pin=null,restoreLock=false
const [mapWest,mapNorth,mapEast,mapSouth]=avenueData.bounds
const fullWidth=Math.max(mapEast-mapWest,mapSouth-mapNorth)+320,midX=(mapEast+mapWest)/2,midZ=(mapNorth+mapSouth)/2
let mapWidth=fullWidth,mapX=midX,mapZ=midZ
function renderNav(){
 const canvas=expanded?bigMap:radar,ctx=canvas.getContext('2d'),size=canvas.width
 const p=hero.position,k=size/(expanded?mapWidth:205)
 const X=x=>size/2+(x-(expanded?mapX:p.x))*k,Y=z=>size/2+(z-(expanded?mapZ:p.z))*k
 ctx.fillStyle='#cfdae1';ctx.fillRect(0,0,size,size)
 ctx.drawImage(avenue.atlas,X(mapWest),Y(mapNorth),(mapEast-mapWest)*k,(mapSouth-mapNorth)*k)
 ctx.drawImage(atlas,X(0),Y(0),1000*k,1000*k)
 ctx.textAlign='center';ctx.lineJoin='round'
 function label(str,x,y,sz,color){
  ctx.font='bold '+sz+'px StreetOswald, system-ui';ctx.lineWidth=sz*.23;ctx.strokeStyle='#ffffffed';ctx.strokeText(str,x,y)
  ctx.fillStyle=color;ctx.fillText(str,x,y)
 }
 
 minibus.drawMap(ctx,X,Y,k,label)
 const placed=[]
 if(expanded)for(const [x,z,title] of [...avenue.districts,...avenue.labels]){
  const half=title.length*6+10
  if(placed.some(([u,v,r])=>Math.abs(X(x)-u)<half+r&&Math.abs(Y(z)-v)<29))continue
  placed.push([X(x),Y(z),half])
  if(Math.hypot(p.x-x,p.z-z)<35||Math.abs(X(x)-X(p.x))<190&&Math.abs(Y(z)-Y(p.z)+43)<35)continue
  label(title,X(x),Y(z)+(title==='БК «Росава»'?35:0),22,'#4e5565')
 }
 const x=X(p.x),y=Y(p.z)
 if(!expanded)for(const m of mobs)if(m.body.visible){
  const q=m.body.position
  ctx.beginPath();ctx.arc(X(q.x),Y(q.z),m.boss?10:m.elite?8:5,0,Math.PI*2)
  ctx.fillStyle=m.boss?'#711aba':m.elite?'#ff8b00':'#bc2037';ctx.fill()
 }
 const vegaBoss=vegaRaid.state
 if(vegaBoss?.hp)label('◆ Атлант Шепель · Вега',X(vegaBoss.x),Y(vegaBoss.z),expanded?22:14,'#22578a')
 else if(expanded&&vegaBoss?.remaining)label('Атлант · '+Math.ceil(vegaBoss.remaining/60000)+' хв',X(897),Y(-371),18,'#22578a')
 const marketBoss=marketRaid.state
 if(marketBoss?.hp)label('◆ Наташа',X(marketBoss.x),Y(marketBoss.z),expanded?22:14,'#932454')
 else if(expanded&&marketBoss?.remaining)label('Наташа · '+Math.ceil(marketBoss.remaining/60000)+' хв',X(-1033),Y(-1574),18,'#932454')
 const raid=parkRaid.state
 if(raid?.hp)label('◆ Максимка',X(raid.x),Y(raid.z),expanded?22:14,'#711aba')
 else if(expanded&&raid?.remaining)label('Максимка · '+Math.ceil(raid.remaining/60000)+' хв',X(511),Y(420),18,'#711aba')
 for(const peer of onlineCity.peers){
  const u=X(peer.x),v=Y(peer.z)
  ctx.beginPath();ctx.arc(u,v,expanded?11:7,0,Math.PI*2)
  ctx.fillStyle=onlineCity.tint(peer);ctx.fill()
  ctx.strokeStyle='#fff';ctx.lineWidth=2;ctx.stroke()
  if(expanded)label(picker.options[peer.hero].text+' #'+peer.id+' · '+onlineCity.district(peer),u,v-17,19,'#242334')
 }
 if(pin){
  const u=X(pin.x),v=Y(pin.z)
  ctx.strokeStyle='#994258';ctx.lineWidth=4;ctx.setLineDash([9,7]);ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(u,v);ctx.stroke();ctx.setLineDash([])
  label('♦',u,v+12,44,'#e83354')
  const dist=Math.round(Math.hypot(pin.x-p.x,pin.z-p.z))
  label(dist+' м',expanded?Math.max(64,Math.min(size-64,u)):size/2,expanded?Math.max(42,v-25):size-18,expanded?29:25,'#af2043')
 }
 ctx.save();ctx.translate(x,y);ctx.rotate(yaw)
 ctx.fillStyle='#066aff40';ctx.beginPath();ctx.moveTo(0,0);ctx.arc(0,0,expanded?85:73,-2.16,-.98);ctx.fill()
 ctx.beginPath();ctx.moveTo(0,-26);ctx.lineTo(17,17);ctx.lineTo(0,10);ctx.lineTo(-17,17);ctx.closePath()
 ctx.lineWidth=6;ctx.strokeStyle='white';ctx.stroke();ctx.fillStyle='#116bea';ctx.fill();ctx.restore()
 if(expanded&&x>=0&&x<size&&y>=0&&y<size)label('Ви тут',Math.max(85,Math.min(size-85,x)),y<90?y+63:y-43,31,'#1152b4')
 label('↑ Пн',size-45,43,25,'#222c43')
 const meters=expanded?(mapWidth>4000?500:mapWidth>1400?200:mapWidth>700?100:50):25
 ctx.fillStyle='#263045';ctx.fillRect(20,size-24,meters*k,4)
 label(meters+' м',20+meters*k/2,size-34,21,'#263045')
}
function toggleMap(show){
 if(selecting)return
 if(show)sfx.stop()
 sfx.play('paint',.45,show?1.2:.83)
 if(expanded&&!show)tutorial.mapClosed()
 keys={};expanded=show;route.hidden=!show
 if(show){mapWidth=fullWidth;mapX=midX;mapZ=midZ;restoreLock=!!document.pointerLockElement;document.exitPointerLock?.()}
 else if(restoreLock)lockCamera()
 renderNav()
}
radar.onclick=()=>toggleMap(true)
document.querySelector('#closeMap').onclick=()=>toggleMap(false)
document.querySelector('#clearMarker').onclick=()=>{pin=null;renderNav()}
function mapPoint(e){
 const b=bigMap.getBoundingClientRect()
 return {x:mapX+((e.clientX-b.left)/b.width-.5)*mapWidth,z:mapZ+((e.clientY-b.top)/b.height-.5)*mapWidth}
}
function moveMap(x,z){
 mapX=T.MathUtils.clamp(x,mapWest,mapEast)
 mapZ=T.MathUtils.clamp(z,mapNorth,mapSouth)
 if(mapWidth===fullWidth){mapX=midX;mapZ=midZ}
 renderNav()
}
bigMap.onwheel=e=>{
 e.preventDefault();e.stopPropagation()
 const a=mapPoint(e)
 mapWidth=T.MathUtils.clamp(mapWidth*Math.exp(Math.sign(e.deltaY)*.24),350,fullWidth)
 const b=mapPoint(e)
 moveMap(mapX+a.x-b.x,mapZ+a.z-b.z)
}
let dragOrigin=null
bigMap.style.touchAction='none'
bigMap.onpointerdown=e=>{
 if(e.button!==0)return
 bigMap.setPointerCapture(e.pointerId)
 dragOrigin={...mapPoint(e),u:e.clientX,v:e.clientY,moved:false}
}
bigMap.onpointermove=e=>{
 const a=dragOrigin
 if(!a||(!a.moved&&Math.hypot(e.clientX-a.u,e.clientY-a.v)<4))return
 a.moved=true
 const b=mapPoint(e)
 moveMap(mapX+a.x-b.x,mapZ+a.z-b.z)
}
bigMap.onpointercancel=()=>{dragOrigin=null}
bigMap.onpointerup=e=>{
 const a=dragOrigin
 dragOrigin=null
 if(!a||a.moved)return
 const {x,z}=mapPoint(e)
 if((x<0||x>1000||z<0||z>1000)&&!avenue.covered(x,z))return
 sfx.play('xp')
 pin={x,z}
 renderNav()
}
