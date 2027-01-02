// One city per server. Each runner simulates their wave, including navigation
// and rewards. Other runners can hit the same spawn until its owner retires it.
const {randomBytes}=require('node:crypto')
const {validHome,rivals,accountInventory}=require('../maps/homes.js')
const players=new Map()
const range=new Map(Object.entries({
 guitar:18,desk:5,iqos:14,cheburek:3.5,revo:10,shawarma:5,jug:6,mud:16,spit:9,
 beer:18,voice:21,camera:5,paint:23
}))
let serial=0
const distance=(a,b)=>Math.hypot(a.x-b.x,a.z-b.z)
const bounded=(n,max)=>Number.isFinite(n)&&Math.abs(n)<=max
const pose=p=>p&&bounded(p.x,20000)&&bounded(p.z,20000)&&bounded(p.y,2000)&&bounded(p.angle,1000000)
const index=(n,count)=>Number.isInteger(n)&&n>=0&&n<count
const actions=new Set([...range.keys(),'phone','coffee','crypto'])
const shots=new Set(['guitar','beer','paint','voice','mud','spit','cheburek'])
function point(v,p,r){
 return Array.isArray(v)&&v.length===3&&v.every(n=>bounded(n,20000))&&Math.hypot(v[0]-p.x,v[1]-p.y,v[2]-p.z)<=r
}
function attack(a,p){
 if(!actions.has(a?.id))return
 if(a.id==='desk')return {id:a.id,angle:bounded(a.angle,10)?a.angle:0}
 if(!Array.isArray(a.pose)||![16,23].includes(a.pose.length)||!a.pose.every(n=>bounded(n,2)))return
 const aim=a.id==='iqos'&&point(a.aim,p,16)?a.aim:undefined
 const burst=!!a.burst&&['camera','jug','shawarma'].includes(a.id)
 const torso=Array.isArray(a.torso)&&a.torso.length===8&&a.torso.every(n=>bounded(n,1))?a.torso:undefined
 return {id:a.id,pose:a.pose,torso,aim,burst}
}
function launches(events,p){
 const result=[]
 if(Array.isArray(events))for(const e of events.slice(-8)){
  if(!shots.has(e?.id)||!Number.isSafeInteger(e.seq)||e.seq<=0||!point(e.from,p,20)||!point(e.to,p,45))continue
  const {id,seq,from,to,color}=e
  if(index(color,id==='voice'?3:16777216))result.push({id,seq,from,to,color})
 }
 return result
}
function expire(){
 const cutoff=Date.now()-8000
 for(const [key,p] of players)if(p.last<cutoff)players.delete(key)
}
setInterval(expire,2000).unref()

module.exports=function exchange(input,send,account,nick){
 const {key,runner,mobs,hits,ack}=input
 let player=players.get(key)
 if(removed.has(key))return send(403,{reason:removed.get(key)})
 if(input.leave){
  if(player&&input.defeat&&input.defeat===player.lastHit?.seq){
   const killer=players.get(player.lastHit.source)
   if(killer&&killer.pending.length<64)
    killer.pending.push({seq:++killer.seq,defeated:player.id,nick:player.nick})
  }
  players.delete(key)
  return send(200,{online:players.size})
 }
 if(!runner)return send(200,{online:players.size})
 if(!pose(runner)||!index(runner.hero,8)||!index(runner.style,3)||!bounded(runner.life,1)||runner.life<=0||
    !Array.isArray(mobs)||mobs.length>11||!Array.isArray(hits)||hits.length>32)return send(400)
 const wave=[]
 for(const m of mobs){
  if(!pose(m)||!index(m.slot,11)||!Number.isSafeInteger(m.spawn)||!bounded(m.hp,100000)||m.hp<=0||distance(runner,m)>65)return send(400)
  const {x,y,z,angle,slot,spawn,hp}=m
  wave.push({x,y,z,angle,slot,spawn,hp,type:index(m.type,10)?m.type:undefined,elite:!!m.elite})
 }
 if(!player){
  if(key)return send(410)
  if(players.size>=256)return send(503)
  player={nick,home:validHome(input.home)?input.home:null,id:++serial,key:randomBytes(24).toString('hex'),pending:[],seq:0,ready:Date.now()+3000,attacks:new Map()}
  player.account=account??player.key
  player.inventory=new Set(accountInventory(input))
  if(input.hasPeak)player.inventory.add('peak')
  players.set(player.key,player)
 }
 if(player.state&&Date.now()-player.last<40)return send(429)
 const atb=runner.atb===true
 if(atb)runner.paused=true
 const {x,y,z,angle,hero,life,style}=runner
 if(bounded(runner.maxHp,1000000)&&runner.maxHp>0){player.maxHp=runner.maxHp;player.hp=Math.round(life*runner.maxHp)}
 const now=Date.now()
 // Only relay unlocked cosmetics. The cut is visual and never awards stats.
 const worn=Array.isArray(runner.worn)?[...player.inventory].filter(id=>runner.worn.includes(id)):[]
 if(worn.includes('atlantChain')&&worn.includes('chain'))worn.splice(worn.indexOf('chain'),1)
 if(worn.includes('peak')&&worn.includes('cap'))worn.splice(worn.indexOf('cap'),1)
 const cut=Array.isArray(runner.cut)?[...new Set(runner.cut.slice(0,15).filter(n=>index(n,15)))]:[]
 player.state={nick:player.nick,atb,worn,cut,home:player.home,id:player.id,x,y,z,angle,hero,life,style,paused:!!runner.paused,safe:now<player.ready}
 player.last=Date.now()
 player.wave=runner.paused?[]:wave
 player.attack=runner.paused?undefined:attack(input.attack,runner)
 player.launches=atb?[]:launches(input.launches,runner)
 if(Number.isSafeInteger(ack))player.pending=player.pending.filter(h=>h.seq>ack)
 const peers=[]
 for(const other of players.values()){
  if(other===player||other.state.atb!==atb)continue
  const near=distance(other.state,runner)<110
  // The previous web client only knows seven models. Use the other guitarist until it reloads.
  const peer=other.state.hero===7&&!Array.isArray(runner.cut)?{...other.state,hero:6}:other.state
  peers.push(near?{...peer,mobs:other.wave,attack:other.attack,launches:other.launches}:peer)
  if(!near||other.pending.length>=64||runner.paused||other.state.paused)continue
  for(const hit of hits){
   if(hit?.id!==other.id||!bounded(hit.damage,1000)||hit.damage<=0)continue
   const reflected=hit.weapon==='thorns'&&hit.slot===-1&&hero===0
   if(reflected){
    const credit=player.reflections?.get(other.id)
    if(!credit||credit.until<now||hit.damage>credit.limit+1e-6)continue
    player.reflections.delete(other.id)
   }
   const reach=reflected?30:range.get(hit.weapon)
   if(!reach||other.pending.length>=64)continue
   if(hit.slot===-1){
    if(exchange.isGod?.(other.account)||!rivals(player.home,other.home))continue
    if(now<other.ready||now<player.ready||distance(runner,other.state)>reach+2||Math.abs(y-other.state.y)>5)continue
    const previous=player.attacks.get(other.id)||0
    if(!reflected&&now-previous<250)continue
    player.attacks.set(other.id,now)
    other.lastHit={seq:other.seq+1,source:player.key}
    const damage=Math.min(35,hit.damage)
    if(other.state.hero===0&&!reflected){
     other.reflections??=new Map()
     for(const [id,r] of other.reflections)if(r.until<now)other.reflections.delete(id)
     other.reflections.set(player.id,{until:now+2000,limit:Math.max(1,damage)*.3})
    }
    other.pending.push({seq:++other.seq,slot:-1,from:player.id,nick:player.nick,damage,reflected})
    continue
   }
   const target=other.wave.find(m=>m.slot===hit.slot&&m.spawn===hit.spawn)
   if(!target||distance(target,runner)>reach+2)continue
   other.pending.push({seq:++other.seq,slot:target.slot,spawn:target.spawn,damage:Math.min(100,hit.damage)})
  }
 }
 const raids=require('./park-raid.cjs')
 const raid=raids.park.update(players,player,hits,range,now)
 const market=raids.market.update(players,player,hits,range,now)
 const vega=raids.vega.update(players,player,hits,range,now)
 return send(200,{raid,market,vega,godMode:!!exchange.isGod?.(player.account),key:player.key,id:player.id,online:players.size,safe:player.state.safe,peers,hits:player.pending})
}

// Only expose public run data to the authenticated dashboard.
module.exports.runs=()=>{
 expire()
 return [...players.values()].map(({account,id,state,hp,maxHp})=>({
  account,id,hp,maxHp,x:state.x,z:state.z,paused:state.paused,life:state.life
 }))
}
const removed=new Map()
module.exports.stop=(account,id,reason)=>{
 let count=0
 for(const [key,p] of players){
  if(p.account!==account||(id!==null&&p.id!==id))continue
  players.delete(key)
  removed.set(key,reason)
  setTimeout(()=>removed.delete(key),60000).unref()
  count++
 }
 return count
}
