// Run in a separate process. Advance server time without waiting half an hour.
const assert=require('node:assert/strict')
const {parkPose}=require('../maps/homes.js')
let now=100000
Date.now=()=>now
const exchange=require('./world.cjs')
const a={},b={},c={},enemy={},guest={},duplicate={}
function poll(p,home='center',hits=[],paused=false){
 const runner={...parkPose(now),y:1,life:1,hero:5,style:0,paused}
 let result
 exchange({runner,key:p.key,home,hits,mobs:[],ack:p.ack},(status,data)=>{
  assert.equal(status,200)
  result=data
  p.key=data.key;p.id=data.id;p.ack=data.hits.at(-1)?.seq??p.ack
 },p===duplicate?a:p)
 return result
}
const first=poll(a).raid
const blow={id:0,slot:-2,spawn:first.spawn,weapon:'desk',damage:100}
poll(b);poll(duplicate);poll(enemy,'levan');poll(guest,null)
now+=3100
const hit=q=>({id:q.id,slot:-1,damage:12,weapon:'desk'})
assert.equal(poll(a,'levan',[blow,hit(b),hit(enemy),hit(guest)]).raid.hp,first.hp)
assert.equal(poll(b).hits.length,0)
assert.equal(poll(guest).hits.length,0)
assert.equal(poll(enemy).hits[0].slot,-1)
poll(duplicate,'center',[],true)
assert.equal(poll(c).raid.ready,true)
now+=200
assert.equal(poll(a,'center',[blow]).raid.hp,11900)
poll(b,'center',[blow])
poll(c,'center',[],true)
now+=200
assert.equal(poll(a,'center',[blow]).raid.hp,11800)
poll(c)
let last
for(let i=0;i<60;i++){
 now+=200
 last=poll(a,'center',[blow])
 poll(b,'center',[blow]);poll(c)
}
assert.equal(last.raid.hp,1)
now+=200
const won=poll(c,'center',[blow])
assert.equal(won.raid.remaining,1800000)
const awards=[won,poll(a),poll(b)].map(r=>r.hits.find(h=>h.raidWin))
assert.equal(awards.filter(h=>h.loot).length,1)
assert.equal(new Set(awards.map(h=>h.winner)).size,1)
assert.equal(awards[0].winner,[c,a,b][awards.findIndex(h=>h.loot)].id)
now+=1799999
assert.equal(poll(c).raid.remaining,1)
now+=100
const next=poll(a).raid
assert.equal(next.hp,12000)
assert.notEqual(next.spawn,first.spawn)
assert.equal(poll(b).raid.spawn,next.spawn)
console.log('District PvP, friendly fire, duplicate accounts, quorum, shared HP, loot and respawn passed')
