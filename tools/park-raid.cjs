const {parkPose,marketPose,vegaPose}=require('../maps/homes.js')
const fs=require('node:fs')
const {randomInt}=require('node:crypto')
const maxHp=60000,delay=30*60*1000
function createRaid(pose,slot,reward,filename){
 let hp=maxHp,next=0,file,spawn=Date.now()
 function persist(directory){
  file=require('node:path').join(directory,filename)
  if(fs.existsSync(file))next=JSON.parse(fs.readFileSync(file,'utf8')).next
 }
 const distance=(a,b)=>Math.hypot(a.x-b.x,a.z-b.z)
 function update(players,p,hits,range,now){
  if(now<next)return {remaining:next-now}
  if(!hp){hp=maxHp;spawn=now}
  const pos=pose(now)
  const active=q=>!!q.home&&!q.state.paused&&now-q.last<2500&&distance(q.state,pos)<=35
  const team=new Map()
  for(const q of players.values())if(active(q))team.set(q.account,q)
  const ready=active(p)
  if(ready){
   team.set(p.account,p)
   for(const h of hits){
    if(h?.id!==0||h.slot!==slot||h.spawn!==spawn||!(h.damage>0&&Number.isFinite(h.damage)))continue
    if(h.weapon==='thorns'){
     if(p.state.hero!==0||p.stompSlot!==slot||now-p.stomp>2000||h.damage>10.5)continue
     p.stompSlot=null
    }else{
     const reach=range.get(h.weapon)
     if(!reach||distance(p.state,pos)>reach+4||now-(p.raidHit||0)<180)continue
     p.raidHit=now
    }
    p.raidSpawn=spawn;p.raidSlot=slot
    const fighters=[...team.values()].filter(q=>q.raidSpawn===spawn&&q.raidSlot===slot)
    hp=Math.max(0,hp-Math.min(100,h.damage))
    if(!hp){
     next=now+delay
     if(file){
      fs.writeFileSync(file+'.tmp',JSON.stringify({next}))
      fs.renameSync(file+'.tmp',file)
     }
     const candidates=fighters.filter(q=>!q.inventory.has(reward))
     const winner=candidates.length?candidates[randomInt(candidates.length)]:null
     if(winner)winner.inventory.add(reward)
     for(const q of fighters)q.pending.push({seq:++q.seq,raidWin:true,reward,winner:winner?.id,nick:winner?.nick,loot:q===winner})
     return {remaining:delay}
    }
    break
   }
   // Stomp every four seconds, with a windup visible on all clients.
   if(distance(p.state,pos)<9&&now%4000<550&&now-(p.stomp||0)>2000){
    p.stomp=now;p.stompSlot=slot;p.pending.push({seq:++p.seq,stomp:35,slot,spawn})
   }
  }
  return {...pos,hp,maxHp,spawn,ready:!!ready,count:team.size,phase:now%4000}
 }
 return {update,persist}
}
const park=createRaid(parkPose,-2,'peak','park-respawn.json')
const market=createRaid(marketPose,-3,'shades','market-respawn.json')
const vega=createRaid(vegaPose,-4,'atlantChain','vega-respawn.json')
module.exports={park,market,vega,persist(directory){park.persist(directory);market.persist(directory);vega.persist(directory)}}
