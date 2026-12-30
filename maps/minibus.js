// One shared vehicle at the nearest platform. Distances along the polyline
// let both directions use the same stops, including on short curved streets.
const minibus=(()=>{
 const [locations,raw]=minibusData,p=hero.position
 const stops=locations.map(([name,x,z])=>({name,x,z,trips:[]}))
 const colors={7:'#007d83',19:'#a54487',22:'#ce5b14'}
 const lines=Object.entries(raw).map(([number,[ids,indices,path]])=>{
  const meters=[0]
  for(let i=1;i<path.length;i++){
   const [x,z]=path[i-1]
   meters.push(meters[i-1]+Math.hypot(path[i][0]-x,path[i][1]-z))
  }
  const line={number,path,meters,stations:ids.map(i=>stops[i]),at:indices.map(i=>meters[i])}
  line.stations.forEach((s,i)=>{
   for(const dir of [1,-1])if(line.stations[i+dir]){
    s.trips.push({line,i,dir,end:line.stations.at(dir>0?-1:0).name})
   }
  })
  return line
 })
 const hud=document.createElement('div')
 hud.id='busNotice';document.querySelector('#combatHud').append(hud)
 function notice(text){
  if(hud.textContent!==text)hud.textContent=text
  if(!touchMode)return
  const actions=document.getElementById('busActions')
  if(!actions)return
  const available=riding||!!near&&Math.hypot(near.x-p.x,near.z-p.z)<=10
  if(actions.hidden===available)actions.hidden=!available
  const label=riding?'Вийти':'Сісти'
  if(actions.firstElementChild.textContent!==label)actions.firstElementChild.textContent=label
  const hide=riding||!near||near.trips.length<2
  if(actions.lastElementChild.hidden!==hide)actions.lastElementChild.hidden=hide
 }
 function board(w,h){
  const c=document.createElement('canvas')
  c.width=w;c.height=h
  const map=new T.CanvasTexture(c);map.colorSpace=T.SRGBColorSpace
  return {ctx:c.getContext('2d'),map}
 }
 const bus=group(world,0,0,0),wheels=[],yellow=0xffb620,black=0x202c33
 const box=(...args)=>part(bus,...args)
 bus.visible=false
 box(0,.81,0,2.1,1.02,5.85,yellow)
 box(0,1.81,-.12,2.06,1.06,5.52,0x263e50)
 box(0,2.42,-.12,2.12,.2,5.63,yellow)
 box(0,1.61,2.76,2.02,.87,.08,0x334f60).rotation.x=-.26
 box(0,1,2.96,1.12,.32,.06,black)
 // Rear window trim, hatch, wiper, brake light and bumper reflectors.
 box(0,1.77,-2.889,.035,.61,.024,black)
 box(0,1.4,-2.9,1.91,.06,.028,black)
 box(0,1.58,-2.914,.75,.029,.025,black).rotation.z=.34
 box(0,2.4,-2.945,.58,.06,.03,0xdd2718)
 box(0,.97,-2.94,.37,.075,.045,black)
 box(0,.69,-2.942,.82,.22,.038,black)
 for(const side of [-1,1]){
  box(side*.88,.87,-2.99,.18,.1,.02,0xffdba8)
  box(side*.82,.44,-3.04,.21,.046,.02,0xde3321)
 }
 const display=board(768,128)
 for(const side of [-1,1]){
  box(0,.44,side*2.96,2.12,.24,.14,black)
  box(0,.67,side*2.96,.56,.14,.03,0xffeac3)
  box(side*1.058,1.12,0,.026,.13,5.79,black)
  for(const z of [-2.84,-1.62,-.26,1.08,2.58])box(side*1.036,1.81,z,.065,1.06,.092,black)
  box(side*1.15,1.76,2.4,.21,.34,.15,black)
  box(side*.84,1,2.95,.32,.23,.06,0xfff8d7)
  box(side*.88,.87,-2.95,.2,.44,.06,0xd53524)
  for(const z of [-1.88,1.88]){
   const wheel=group(bus,side*1,.4,z);wheels.push(wheel)
   for(const [radius,width,color] of [[.4,.24,0x191c20],[.23,.26,0xa3a9aa],[.1,.28,black]])
    mesh(new T.CylinderGeometry(radius,radius,width,24),color,0,0,0,wheel).rotation.z=Math.PI/2
   part(wheel,0,.15,0,.29,.06,.06,black)
  }
  const panel=new T.Mesh(new T.PlaneGeometry(1.98,.33),new T.MeshBasicMaterial({map:display.map}))
  panel.position.set(0,2.23,side>0?2.71:-2.9);panel.rotation.y=side>0?0:Math.PI;bus.add(panel)
 }
 for(const s of stops){
  if(!s.trips.length)continue
  const sign=board(320,156),c=sign.ctx
  c.fillStyle='#135798';c.fillRect(0,0,320,156)
  c.fillStyle='white';c.font='bold 44px system-ui';c.textAlign='center'
  c.fillText('МАРШРУТКА',160,52,290);c.fillStyle='#ffcf55';c.font='bold 76px system-ui'
  c.fillText([...new Set(s.trips.map(t=>t.line.number))].join(' · '),160,132,296)
  s.post=group(world,s.x,footHeight(s.x,s.z),s.z)
  part(s.post,0,1.62,0,.08,3.24,.08,0x374858)
  const sprite=new T.Sprite(new T.SpriteMaterial({map:sign.map}))
  sprite.scale.set(2.2,1.07,1);sprite.position.y=3.45;s.post.add(sprite)
  s.post.visible=false
 }
 let near,trip,choice,dist,next,dwell,speed,riding,filter
 function reset(){
  near=trip=null;choice=0;riding=false;bus.visible=false;notice('')
  for(const s of stops)if(s.post)s.post.visible=false
 }
 function sample(d){
  const {path,meters}=trip.line
  d=T.MathUtils.clamp(d,0,meters.at(-1))
  let lo=0,hi=meters.length-1
  while(hi-lo>1){
   const m=(lo+hi)>>1
   if(meters[m]<=d)lo=m
   else hi=m
  }
  const f=(d-meters[lo])/(meters[hi]-meters[lo])
  return path[lo].map((v,i)=>v+(path[hi][i]-v)*f)
 }
 function place(){
  const [x,z]=sample(dist),[a,b]=sample(dist-3*trip.dir),[u,v]=sample(dist+3*trip.dir)
  bus.position.set(x,footHeight(x,z),z)
  bus.rotation.y=Math.atan2(u-a,v-b)
 }
 function select(){
  trip=near.trips[choice];dist=trip.line.at[trip.i];next=trip.i+trip.dir
  const c=display.ctx
  c.fillStyle='#101d22';c.fillRect(0,0,768,128)
  c.fillStyle='#ffcf55';c.font='bold 96px system-ui';c.fillText(trip.line.number,18,98)
  c.fillStyle='white';c.font='bold 72px system-ui';c.fillText(trip.end,164,92,580)
  display.map.needsUpdate=true
  place();bus.visible=true
 }
 function leave(){
  sfx.play('door')
  const {x,z}=bus.position,angle=bus.rotation.y
  let u=x,v=z
  // Prefer a clear shoulder, then the opposite side or the road itself.
  for(const r of [-4,4,-3,3,-2,2,0]){
   const a=x+r*Math.cos(angle),b=z-r*Math.sin(angle)
   if(free(a,b)&&Math.abs(footHeight(a,b)-bus.position.y)<1&&clearPath(bus.position,new T.Vector3(a,bus.position.y,b))){
    u=a;v=b;break
   }
  }
  p.set(u,footHeight(u,v),v);battle.immune=Math.max(battle.immune,1.5)
  reset()
 }
 function input(code){
  if(code!=='KeyF'&&code!=='KeyG')return false
  if(riding){if(code==='KeyF')leave();return true}
  if(!near||Math.hypot(near.x-p.x,near.z-p.z)>10)return false
  if(code==='KeyG'){sfx.play('click');choice=(choice+1)%near.trips.length;select()}
  else{
   sfx.play('door')
   riding=true;speed=0;dwell=.45;keys={};cameraReach=Infinity
   p.copy(bus.position);yaw=-bus.rotation.y-Math.PI
  }
  return true
 }
 function step(dt){
  let closest=null,range=45
  for(const s of stops){
   if(!s.post)continue
   const d=Math.hypot(p.x-s.x,p.z-s.z)
   s.post.visible=d<155
   if(d<range){closest=s;range=d}
  }
  if(!riding){
   if(near!==closest){
    near=closest;choice=0
    if(near)select()
    else{trip=null;bus.visible=false}
   }
   if(!near)notice('')
   else if(range>10)notice('Зупинка «'+near.name+'»  ·  '+Math.ceil(range)+' м')
   else notice(near.name+'   /   № '+trip.line.number+' → '+trip.end+(touchMode?'':'\nF  Сісти'+(near.trips.length>1?'     G  Змінити рейс  '+(choice+1)+'/'+near.trips.length:'')))
   return false
  }
  const {line,dir,end}=trip
  const remaining=Math.abs(line.at[next]-dist)
  dwell=Math.max(0,dwell-dt)
  if(!dwell){
   speed=Math.min(23,speed+dt*6,Math.sqrt(12*remaining))
   const delta=Math.min(remaining,speed*dt*(keys.ShiftLeft||keys.ShiftRight?4:1))
   dist+=delta*dir
   for(const w of wheels)w.rotation.x+=delta/.4
   place();p.copy(bus.position)
   if(delta>=remaining){
    speed=0;dwell=2
    if(!line.stations[next+dir]){leave();return true}
    sfx.play('shield',.58,1.4)
    next+=dir
   }
  }
  const turn=yaw+bus.rotation.y+Math.PI
  yaw-=Math.atan2(Math.sin(turn),Math.cos(turn))*Math.min(1,dt*4)
  const info=dwell?'Зупинка «'+line.stations[next-dir].name+'»':line.stations[next].name+'  ·  '+Math.ceil(Math.abs(line.at[next]-dist))+' м'
  notice('№ '+line.number+' → '+end+(touchMode?'  ·  Джойстик до краю ×4':'     F  Вийти   ·   Shift  ×4')+'\n'+info)
  return true
 }
 const nearest=document.querySelector('#nearestBus')
 nearest.onclick=()=>{
  const distance=s=>Math.hypot(s.x-p.x,s.z-p.z)
  const choices=filter?filter.stations:stops.filter(s=>s.trips.length)
  const s=choices.reduce((a,b)=>distance(a)<distance(b)?a:b)
  pin={x:s.x,z:s.z};mapWidth=Math.min(fullWidth,Math.max(500,distance(s)*1.5))
  legend.textContent=s.name+'  ·  '+Math.round(distance(s))+(touchMode?' м':' м  ·  F — сісти, G — змінити рейс')
  moveMap((s.x+p.x)/2,(s.z+p.z)/2)
 }
 const legend=document.querySelector('#busLegend'),buttons=document.querySelector('#busFilter')
 for(const line of [null,...lines]){
  const button=document.createElement('button')
  button.textContent=line?'№ '+line.number:'Усі'
  button.onclick=()=>{
   filter=line
   for(const b of buttons.children)b.setAttribute('aria-pressed',String(b===button))
   legend.textContent=line?line.stations[0].name+' ↔ '+line.stations.at(-1).name:touchMode?'Торкнися мапи, щоб поставити позначку':'Коліщатко — масштаб. Клацання — позначка.'
   renderNav()
  }
  button.setAttribute('aria-pressed',String(!line));buttons.append(button)
 }
 function drawMap(ctx,X,Y,k,label){
  const active=expanded?filter:riding?trip.line:null
  ctx.save()
  for(const line of lines){
   if(active?active!==line:!expanded)continue
   ctx.beginPath()
   for(const [x,z] of line.path)ctx.lineTo(X(x),Y(z))
   ctx.lineWidth=active?8:5;ctx.strokeStyle=colors[line.number];ctx.stroke()
  }
  for(const s of active?active.stations:stops){
   if(!s.post)continue
   const x=X(s.x),y=Y(s.z),r=expanded&&k<.32?7:15
   if(x<0||y<0||x>ctx.canvas.width||y>ctx.canvas.height)continue
   ctx.fillStyle=active?colors[active.number]:'#125392'
   ctx.strokeStyle='white';ctx.lineWidth=3
   ctx.fillRect(x-r,y-r,2*r,2*r);ctx.strokeRect(x-r,y-r,2*r,2*r)
   if(r>7){
    ctx.fillStyle='white';ctx.font='bold 22px system-ui';ctx.fillText('М',x,y+8)
    if(expanded&&k>.85)label(s.name,x,y-23,21,'#123b60')
   }
  }
  ctx.restore()
 }
 return {reset,input,step,drawMap,get riding(){return riding}}
})()
