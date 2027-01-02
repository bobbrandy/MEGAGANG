"""Exercise cast order, cooldown suspension, damage and wall occlusion in Centre."""
from pathlib import Path
import tempfile,subprocess,os,shutil,re,json
root=Path(__file__).resolve().parents[1]
chrome=os.environ.get('CHROME') or shutil.which('chromium') or '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
code="""
scene.requestPointerLock=()=>{}
document.querySelector('#enterGuest').click()
if(heroName!=='Бидло'||startingWeapon()!=='beer')throw Error('first hero')
picker.selectedIndex=heroIds.indexOf('evgeniy');picker.onchange()
document.querySelector('#arsenalOpen').click()
renderer.setSize(480,300)
const list=document.querySelector('#weaponList')
if([...list.options].some(o=>o.value==='crypto'))throw Error('personal weapon leaked')
if(list.value!=='desk'||heroName!=='Мамка'||picker.selectedIndex!==0)throw Error('desk selection')
for(let k=0;k<36;k++)showroom.advance(k*50,.05)
if(!deskMode.seated||battle.damageByWeapon.desk!==4)throw Error('desk demo')
// Target the two sector boundaries and the area immediately outside them.
for(const angle of [62,-62,63,-63,64,-64,90,180]){
 const a=angle*Math.PI/180,p=hero.position,m=mobs[0],before=battle.damageByWeapon.desk
 m.body.position.set(p.x+2*Math.sin(a),p.y+.9,p.z-2*Math.cos(a))
 for(let k=0;k<20;k++)showroom.advance(1800+k*50,.05)
 if(battle.damageByWeapon.desk-before!==(Math.abs(angle)<=63?4:0))throw Error('desk angle '+angle)
}
showroom.step(1810,.01)
showroom.key({code:'KeyV'});showroom.step(1820,.01)
document.querySelector('#closeArsenal').click()
menu(false)
{
 const advance=n=>{for(let k=0;k<n;k++)simulateRun(k*50,.05,false,false)}
 if(deskMode.active||battle.heroId!=='evgeniy')throw Error('desk reset')
 for(const m of mobs){m.body.visible=false;m.delay=999}
 const p=hero.position
 yaw=0;battle.hp=80;battle.immune=10
 for(const [i,m] of mobs.slice(0,4).entries()){
  m.body.visible=true;m.hp=100
  m.body.position.set(p.x+(i===1?-1:1),p.y+.9,p.z+(i===2?-14:i===3?2:-2))
 }
 advance(12)
 if(deskMode.seated||battle.hp!==80)throw Error('early aura')
 advance(22)
 if(!deskMode.seated||battle.hp!==83||battle.damageByWeapon.desk!==8||mobs[2].hp!==100||mobs[3].hp!==100)throw Error('desk pulse')
 yaw=Math.PI
 battle.hp=battle.maxHp-1;advance(20)
 if(mobs[3].hp!==96||battle.damageByWeapon.desk!==12)throw Error('wrong facing after turn')
 if(battle.hp!==battle.maxHp)throw Error('overheal')
 keys.KeyW=1;advance(1)
 if(deskMode.active)throw Error('desk while running')
 keys={};advance(15)
 if(!deskMode.seated)throw Error('desk after stop')
 districtRun.input('Space');advance(1)
 if(deskMode.active)throw Error('desk while jumping')
}
menu(true)
picker.selectedIndex=heroIds.indexOf('maksim');picker.onchange()
document.querySelector('#arsenalOpen').click()
if(list.value!=='guitar')throw Error('guitar selection')
{
 let high=-1,low=1,flight=false
 for(let k=0;k<23;k++){
  showroom.advance(k*50,.05)
  const hand=guitar.stroke().y
  high=Math.max(high,hand);low=Math.min(low,hand)
  if(guitar.wave.visible){
   if(!casting.current?.fired||battle.damageByWeapon.guitar)throw Error('early guitar hit')
   flight=true
  }
  if(k===8){document.querySelector('#changeView').click();showroom.step(k*50,0)}
 }
 if(!flight||high-low<.16||battle.damageByWeapon.guitar!==4)throw Error('strum or wave')
}
document.querySelector('#closeArsenal').click()
picker.selectedIndex=heroIds.indexOf('yoda');picker.onchange()
document.querySelector('#arsenalOpen').click()
if(!list.querySelector('[value=desk]')||list.querySelector('[value=guitar]'))throw Error('weapon access')
if(list.value!=='crypto')throw Error('wrong Yoda preview')
for(const {value:id} of list.options){
 if(id==="desk")continue // Tested above with its own aura and furniture.
 list.value=id;list.onchange()
 if(id!=="revo"){
 const asset=weaponModels.items[id]
 if(!asset||!Object.keys(asset.mesh).length||asset.frames.length<2)throw Error('missing model '+id)
 if(!asset.body.some(key=>key.slice(1).some(v=>Math.abs(v)>.01)))throw Error('missing gesture '+id)
 for(const track of [asset.frames,asset.body]){
  if(track.some((key,i)=>!key.every(Number.isFinite)||(i&&track[i-1][0]>=key[0])))throw Error('invalid keys '+id)
 }
 }
 let started=false
 for(let k=0;k<100;k++){
  showroom.advance(k*50,.05)
  if(casting.current?.id===id&&!started){
   started=true
   showroom.step(k*50,.01)
   showroom.key({code:'KeyV'})
   showroom.step(k*50+10,.05)
   showroom.key({code:'KeyV'})
  }
  if(!Number.isFinite(arm.rotation.x+head.rotation.x+spine.rotation.y+idleArm.rotation.z))throw Error('invalid pose '+id)
 }
 if(id==='revo'){
  if(!revo.active)throw Error('missing showcase rage')
  for(let k=0;k<28;k++)showroom.advance(5000+k*50,.05)
  if(!revo.can.visible||revo.active)throw Error('showcase repeat')
 }
 if(!started||battle.elapsed||battle.totalXp||battle.trash)throw Error('showcase '+id)
 if(arsenal.weapons[id][2]&&!battle.damageByWeapon[id])throw Error('missed dummy '+id)
}
// The trap stays where it landed even if the hero runs away.
list.value='cheburek';list.onchange()
{
 const p=hero.position,targets=mobs.slice(0,3)
 for(let i=0;i<29;i++){
  showroom.advance(i*50,.05)
  if(i===12){if(!pastry.visible)throw Error('missing pastry');createViewHand()(650,.05,0)}
  if(i<28&&pastryTrap.active)throw Error('early placement')
 }
 if(!pastryTrap.active||pastry.visible)throw Error('trap placement')
 targets.forEach((m,i)=>{
  m.body.visible=true;m.hp=100
  m.body.position.set(p.x,p.y+.9,p.z+[2.5,-2,4.7][i])
 })
 p.x+=6
 for(let i=0;i<39;i++)showroom.advance(1500+i*50,.05)
 if(!pastryTrap.active||targets.some(m=>m.hp!==100))throw Error('early explosion')
 showroom.advance(3450,.05)
 if(pastryTrap.active||targets[0].hp>=100||targets[1].hp!==targets[0].hp||targets[2].hp!==100)throw Error('blast radius')
 const hp=targets[0].hp
 showroom.advance(3500,.05)
 if(targets[0].hp!==hp)throw Error('repeat blast')
 pastryTrap.place(8)
}
document.querySelector('#closeArsenal').click()
if(pastryTrap.active)throw Error('trap survived reset')
if(battle.demo||lobby.hidden||battle.items[0].id!=='crypto'||casting.current)throw Error('showcase reset')
menu(false)
if(battle.heroId!=='yoda'||battle.items.map(w=>w.id).join(',')!=='crypto,camera,spit')throw Error('Yoda loadout')
const savedBalance=career.data.silver
for(const m of mobs){m.body.visible=false;m.delay=999}
combat(.05)
if(casting.current)throw Error('empty wallet')
for(const delta of [1,-1,-1]){
 battle.items[0].time=0
 const before=delta>0?1:battle.trash
 battle.trash=before
 for(let k=0;k<27;k++)combat(.05)
 if(!trading.tablet.visible||battle.trash!==before)throw Error('premature result')
 const random=Math.random
 try{Math.random=()=>delta>0?.25:.75;combat(.05)}finally{Math.random=random}
 for(let k=0;k<19;k++)combat(.05)
 if(battle.trash!==before+delta||career.data.silver!==savedBalance||trading.tablet.visible)throw Error('trade accounting')
}
menu(true);picker.selectedIndex=heroIds.indexOf('nikita');picker.onchange()
document.querySelector('#start').click();document.querySelector('#weaponPicker [data-weapon]').click()
window.requestAnimationFrame=()=>0

renderer.setSize(480,300)

// Test real movement, controls and protection independently of the showroom.
{
 menu(true);menu(false,false)
 const p=hero.position,origin=p.clone(),[near,far]=mobs
 for(const m of mobs){m.body.visible=false;m.delay=999}
 battle.items=[{id:'revo',rank:1,time:0,bar:document.createElement('i')}]
 yaw=0
 const loss=damage=>{
  battle.immune=0;battle.hp=100
  battle.contact(damage)
  battle.immune=99
  return 100-battle.hp
 }
 const setup=()=>{
  near.body.visible=far.body.visible=true
  near.hp=far.hp=1000
  near.body.position.set(p.x,p.y+.9,p.z-4)
  far.body.position.set(p.x+6,p.y+.9,p.z)
 }
 setup()
 const original=wardrobe[0].coat.material
 const before=loss(11)
 const frame=i=>simulateRun(i*50,.05,false,true)
 frame(0)
 if(revo.active||!revo.can.visible||loss(10)!==10)throw Error('drink protected')
 for(let i=1;i<=17;i++)frame(i)
 if(!revo.active||revo.can.visible||wardrobe[0].coat.material===original)throw Error('rage missing')
 if(loss(10)!==5||loss(11)!==before/2)throw Error('REVO reduction')
 const angle=yaw
 onmousemove({buttons:1,movementX:150,movementY:85})
 onkeydown({code:'Space'});onkeydown({code:'KeyQ'})
 if(yaw!==angle||battle.dash||battle.jumps)throw Error('manual control during rage')
 keys.KeyS=1
 for(let i=18;i<=30;i++)frame(i)
 if(p.z>=origin.z||near.hp>=1000||far.hp!==1000)throw Error('nearest '+[p.z,origin.z,near.hp,far.hp])
 near.body.visible=false;near.delay=999
 for(let i=31;i<=70;i++)frame(i)
 if(far.hp>=1000||!revo.active)throw Error('retarget')
 for(let i=71;i<=99;i++)frame(i)
 if(revo.active||wardrobe[0].coat.material!==original||loss(10)!==10)throw Error('rage expired')
 onkeydown({code:'Space'})
 if(!battle.jumps)throw Error('controls not restored')
 keys={}
 setup();battle.items[0].time=0
 for(let i=0;i<19;i++)frame(i)
 if(!revo.active)throw Error('rage restart')
 near.body.visible=far.body.visible=false;near.delay=far.delay=999
 frame(20)
 if(revo.active||casting.current||wardrobe[0].coat.material!==original)throw Error('empty chase')
}
const audit=[]
for(const [j,ids] of [['jug','phone','spit'],['mud','beer','camera'],['paint','voice','spit']].entries()){
 menu(true);picker.selectedIndex=heroIds.indexOf(j%2?'bogdan':'nikita');picker.onchange();menu(false)
 const p=hero.position,m=mobs[0],row=[]
 for(const other of mobs){other.body.visible=false;other.delay=999}
 hero.rotation.y=0;m.body.visible=true;m.hp=1000;battle.immune=99
 const items=ids.map(id=>({id,time:0,rank:1,bar:document.createElement('i')}))
 battle.items=items
 if(j===0)items[1].time=.1
 let prev=null
 for(let k=0;k<175;k++){
  m.body.position.set(p.x,p.y+.9,p.z-3)
  combat(.05);animateStyle(50*k,false,.05,0)
  const a=casting.current
  if(a&&prev!==a){row.push([a.id,k,Math.round((1000-m.hp)*100)/100]);prev=a}
  if(j===0&&a?.id==='jug'&&(items[1].time!==.1||battle.call))throw Error('cooldown')
  if(k===10){renderer.render(world,camera);createViewHand()(500,.05,0)}
 }
 audit.push(row)
}
// Check mouth origin and single-target damage for ordinary spit.
menu(true);picker.selectedIndex=heroIds.indexOf('nikita');picker.onchange();menu(false,false)
for(const m of mobs){m.body.visible=false;m.delay=999}
const base=hero.position,near=mobs.slice(0,3)
battle.immune=99
battle.items=['spit'].map(id=>({id,time:0,rank:1,bar:document.createElement('i')}))
for(const m of near){m.body.visible=true;m.hp=100}
let launched=false
for(let k=0;k<72;k++){
 near.forEach((m,j)=>m.body.position.set(base.x+[0,1.3,3.8][j],base.y+.9,base.z-3))
 combat(.05);animateStyle(k*50,false,.05,0)
 if(spitBall.visible&&!launched){
  const origin=head.localToWorld(new V(0,-.067,-.116))
  if(spitBall.start.distanceTo(origin)>.32)throw Error('mouth origin')
  launched=true
 }
 if(k===16)renderer.render(world,camera)
}
if(!launched||!battle.damageByWeapon.spit||near[1].hp!==100||near[2].hp!==100)throw Error('spit should hit one target')
// The snack winds up only when chased. Damage stays behind the hero.
reset()
for(const m of mobs){m.body.visible=false;m.delay=999}
const front=mobs[0],back=mobs[1],h=hero.position
battle.items=[{id:'shawarma',rank:1,time:0,bar:document.createElement('i')}]
battle.immune=99;hero.rotation.y=0
front.body.visible=true;front.hp=back.hp=100
let sounds=0
const originalSound=sfx.play
sfx.play=id=>{if(id==='gas')sounds++}
for(let k=0;k<64;k++){
 front.body.position.set(h.x,h.y+.9,h.z-2)
 back.body.position.set(h.x,h.y+.9,h.z+2)
 if(k===6)back.body.visible=true
 combat(.05);animateStyle(k*50,false,.05,0)
 if(k<6&&casting.current)throw Error('snack triggered from front')
 if(k===15){
  if(!wrapMeal.visible||rearGas.visible||back.hp!==100)throw Error('bite timing')
  createViewHand()(750,.05,0)
 }
 if(k===32){
  if(wrapMeal.visible||!rearGas.visible)throw Error('rear emission timing')
  renderer.render(world,camera)
 }
}
sfx.play=originalSound
if(sounds!==1||front.hp!==100||Math.abs(back.hp-93)>.001||rearGas.visible)throw Error('rear pulses '+[sounds,front.hp,back.hp])
// Coffee requires movement and has an exact half-second recovery.
reset()
for(const m of mobs){m.body.visible=false;m.delay=999}
battle.items=[{id:'coffee',rank:1,time:0,bar:document.createElement('i')}]
combat(.05)
{
 if(casting.current)throw Error('idle coffee')
 battle.running=true
 for(let k=0;k<14;k++){
  combat(.05);animateStyle(k*50,false,.05,0)
  if(k===8){if(!coffeeCup.visible)throw Error('missing cup');createViewHand()(400,.05,0)}
 }
 if(battle.coffee!==3.5)throw Error('coffee duration')
 let distance=0
 for(let k=0;k<100;k++)distance+=districtRun.motion(.037)*.037
 if(Math.abs(distance-6.4)>1e-6||battle.coffee!==0||districtRun.motion(.05)!==1)throw Error('coffee speed '+distance)
}
reset()
for(const m of mobs){m.body.visible=false;m.delay=999}
const vaporTarget=mobs[0],other=mobs[1]
vaporTarget.body.visible=other.body.visible=true
vaporTarget.hp=other.hp=100;hero.rotation.y=0
battle.items=[{id:'iqos',rank:1,time:0,bar:document.createElement('i')}]
for(let k=0;k<46;k++){
 vaporTarget.body.position.set(h.x+.6*Math.sin(k*.2),h.y+.9,h.z-4)
 other.body.position.set(h.x,h.y+.9,h.z-(k<9?6:2))
 combat(.05);animateStyle(k*50,false,.05,0)
 if(k===9){if(!heatStick.visible||thinJet.visible)throw Error('inhale');createViewHand()(450,.05,0)}
 if(k===24){if(!thinJet.visible||heatStick.visible)throw Error('exhale');renderer.render(world,camera)}
}
if(Math.abs(vaporTarget.hp-92.8)>.001||other.hp!==100||thinJet.visible)throw Error('jet targeting '+[vaporTarget.hp,other.hp])
// Place a temporary wall between the character and the target after drinking.
reset()
for(const m of mobs){m.body.visible=false;m.delay=999}
const target=mobs[0],pos=hero.position
target.body.visible=true;target.hp=100;hero.rotation.y=0
battle.items=[{id:'jug',rank:1,time:0,bar:document.createElement('i')}]
for(let k=0;k<82;k++){
 target.body.position.set(pos.x,pos.y+.9,pos.z-3)
 if(k===10){
  const wall=new Path2D()
  wall.rect(pos.x-1,pos.z-2,2,.8)
  indexWall(wall,[[pos.x-1,pos.z-2],[pos.x+1,pos.z-1.2]])
 }
 combat(.05)
}
audit.push([target.hp,casting.current?.pulses])
casting.reset()
battle.items=[{id:'iqos',rank:1,time:0,bar:document.createElement('i')}]
for(let k=0;k<45;k++){
 target.body.position.set(pos.x,pos.y+.9,pos.z-3)
 combat(.05)
}
if(target.hp!==100)throw Error('jet crossed wall')
pastryTrap.place(8)
pastryTrap.step(2,m=>{if(m===target)throw Error('blast crossed wall')})
document.body.setAttribute('data-audit',JSON.stringify(audit))
"""
source=(root/'maps/center.html').read_text()
with tempfile.TemporaryDirectory() as prof,tempfile.NamedTemporaryFile(mode='w',suffix='.html',dir=root/'maps') as f:
 f.write(source.replace('loop(0)',"try{"+code+"}catch(e){document.body.setAttribute('data-failure',e.stack)}"));f.flush()
 dom=subprocess.check_output([chrome,'--headless','--enable-unsafe-swiftshader','--user-data-dir='+prof,'--virtual-time-budget=1000','--dump-dom',Path(f.name).as_uri()],stderr=subprocess.DEVNULL,timeout=100)
 error=re.search(b'data-failure="([^"]+)"',dom)
 if error:raise RuntimeError(error[1].decode())
 results=json.loads(re.search(b'data-audit="([^"]+)"',dom)[1].replace(b'&quot;',b'"'))
 print(results)


 assert results[0][:2]==[['jug',0,0],['spit',82,12]]
 assert results[0][2][0]=='phone'
 assert [r[0] for r in results[1][:3]]==['mud','beer','camera']
 assert [r[0] for r in results[2][:3]]==['paint','voice','spit']
 assert results[3]==[100,12]
