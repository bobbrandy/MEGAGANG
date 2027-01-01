// The screen is shared by the world model and its first-person clone.
const trading=(()=>{
 const tablet=group(right.hand,0,0,0)
 mountWeapon(tablet,'crypto')
 grip(tablet,.118,-.038,-.014,.016)
 const canvas=document.createElement('canvas')
 canvas.width=640;canvas.height=400
 const ctx=canvas.getContext('2d'),texture=new T.CanvasTexture(canvas)
 texture.colorSpace=T.SRGBColorSpace
 texture.generateMipmaps=false;texture.minFilter=T.LinearFilter
 make(tablet,new T.PlaneGeometry(.242,.149),new T.MeshBasicMaterial({map:texture,toneMapped:false}),0,0,.008)
 const tap=group(tablet,0,0,0)
 tap.name='Bet hand'
 oval(tap,flesh,-.048,-.061,.044,.038,.045,.026)
 oval(tap,flesh,-.012,-.018,.014,.011,.033,.011).rotation.set(-.56,0,-.55)
 for(let i=0;i<3;i++)oval(tap,flesh,-.044-i*.013,-.03-i*.009,.032,.01,.024,.012).rotation.z=-.42
 oval(tap,flesh,-.016,-.062,.039,.013,.024,.012).rotation.z=-.55
 const green='#43efae',red='#ff647a',gold='#ffd457'
 function draw(a){
  const tick=Math.floor(a.time*20)
  if(a.tick===tick)return
  a.tick=tick
  const result=a.delta,placed=a.time>=.82
  const accent=result?(result>0?green:red):gold
  ctx.fillStyle='#0c1525';ctx.fillRect(0,0,640,400)
  function label(text,x,y,size,color){
   ctx.font='bold '+size+'px Arial';ctx.fillStyle=color;ctx.fillText(text,x,y)
  }
  label('МЕГА / КРИПТА',26,51,34,'#ffffff')
  label('50 / 50',480,51,30,gold)
  ctx.fillStyle='#223447'
  for(let i=0;i<5;i++)ctx.fillRect(26,82+i*45,588,2)
  let prev=190
  for(let i=0;i<23;i++){
   const y=170+29*Math.sin(i*.72)+15*Math.sin(i*2.7+tick*.19)-(result||0)*Math.max(0,i-15)*11
   ctx.fillStyle=y<prev?green:red
   ctx.fillRect(38+i*26,Math.min(y,prev)-10,3,Math.abs(y-prev)+20)
   ctx.fillRect(32+i*26,Math.min(y,prev),15,Math.max(4,Math.abs(y-prev)))
   prev=y
  }
  ctx.fillStyle=accent;ctx.fillRect(25,286,590,92)
  ctx.textAlign='center'
  label(result?(result>0?'ВИГРАШ  +1':'ПРОГРАШ  −1'):placed?'СТАВКУ ПРИЙНЯТО':'СТАВКА  1',320,347,40,'#0c1525')
  ctx.textAlign='left';texture.needsUpdate=true
 }
 function settle(a){
  if(a.delta!==undefined)return
  a.delta=Math.random()<.5?1:-1
  sfx.play('trade',.75,a.delta>0?1.2:.68)
  if(battle.demo)return
  battle.trash+=a.delta
  districtRun.say('Крипта '+(a.delta>0?'+1':'−1')+'  ·  Сміття '+battle.trash)
 }
 function pose(a,ease){
  const up=ease(0,.42)-ease(1.93,2.25)
  const press=ease(.53,.82)-ease(.86,1.12)
  const rot=new T.Quaternion().setFromAxisAngle(new V(1,0,0),-.38-.24*up)
  const center=new V(.027,.21+.27*up,-.335-.085*up)
  tap.position.set(-.116+.063*press,-.086+.038*press,.064-.046*press)
  reachWrist(arm,right,1,new V(.134,-.044,.02).applyQuaternion(rot).add(center))
  reachWrist(idleArm,left,-1,new V(-.066,-.087,.049).add(tap.position).applyQuaternion(rot).add(center))
  tablet.quaternion.copy(arm.quaternion).multiply(right.elbow.quaternion).invert().multiply(rot)
  right.hand.worldToLocal(tablet.position.copy(spine.localToWorld(center)))
  draw(a)
 }
 tablet.visible=false
 return {tablet,tap,settle,pose,preview:()=>draw({time:0})}
})()
