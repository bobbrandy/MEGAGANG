// Run in a separate process. Advance server time without waiting half an hour.
const assert=require('node:assert/strict')
const {parkPose,marketPose,vegaPose,accountInventory}=require('../maps/homes.js')
let now=100000
Date.now=()=>now
const exchange=require('./world.cjs')
const a={},b={},c={},enemy={},guest={},duplicate={}
function poll(p,home='center',hits=[],paused=false,route=parkPose){
 const runner={...route(now),y:1,life:1,hero:5,style:0,paused}
 let result
 exchange({runner,inventory:p.inventory,key:p.key,home,hits,mobs:[],ack:p.ack},(status,data)=>{
  assert.equal(status,200)
  result=data
  p.key=data.key;p.id=data.id;p.ack=data.hits.at(-1)?.seq??p.ack
 },p===duplicate?a:p)
 return result
}
const first=poll(a).raid
const blow={id:0,slot:-2,spawn:first.spawn,weapon:'desk',damage:100}
assert(first.ready)
now+=200
assert.equal(poll(a,'center',[blow]).raid.hp,59900)
poll(b);poll(duplicate);poll(enemy,'levan');poll(guest,null)
now+=3100
const hit=q=>({id:q.id,slot:-1,damage:12,weapon:'desk'})
poll(a,'levan',[hit(b),hit(enemy),hit(guest)])
assert.equal(poll(b).hits.length,0)
assert.equal(poll(guest,null,[blow]).raid.ready,false)
const rival=poll(enemy,'levan',[blow])
assert.equal(rival.hits[0].slot,-1)
assert.equal(rival.raid.hp,59800)
assert.equal(poll(duplicate).raid.count,3)
now+=200
assert.equal(poll(b,'center',[blow],true).raid.hp,59800)
for(let i=0;i<298;i++){
 now+=200
 poll(a,'center',[blow])
 poll(enemy,'levan',[blow])
}
now+=200
assert.equal(poll(a,'center',[blow]).raid.hp,100)
const won=poll(enemy,'levan',[blow])
assert.equal(won.raid.remaining,1800000)
now+=200
const awards=[won,poll(a)].map(r=>r.hits.find(h=>h.raidWin))
assert.equal(awards.filter(h=>h.loot).length,1)
assert.equal(new Set(awards.map(h=>h.winner)).size,1)
assert.equal(awards[0].winner,[enemy,a][awards.findIndex(h=>h.loot)].id)
assert(!poll(b).hits.some(h=>h.raidWin))
now+=1799799
assert.equal(poll(c).raid.remaining,1)
now+=100
const next=poll(a).raid
assert.equal(next.hp,60000)
assert.notEqual(next.spawn,first.spawn)
now+=3000
for(let i=0;i<600;i++){
 now+=200
 const r=poll(a,'center',[{...blow,spawn:next.spawn}])
 if(i===599)assert(r.hits.some(h=>h.raidWin))
}
console.log('District PvP, solo attack and kill, mixed raid, shared HP, single drop and respawn passed')

assert.deepEqual(accountInventory({heroes:{nikita:{peak:true}},inventory:['shades','shades']}),['cap','chain','belt','peak','shades'])
function market(hits=[]){
 now+=200
 return poll(a,'center',hits,false,marketPose)
}
const m=market()
assert(m.raid.remaining>0)
assert.equal(m.market.hp,60000)
assert.equal(market([{...blow,spawn:m.market.spawn}]).market.hp,60000)
for(let i=0;i<600;i++){
 const r=market([{...blow,slot:-3,spawn:m.market.spawn}])
 if(i===599)assert(r.hits.some(h=>h.raidWin&&h.reward==='shades'&&h.loot))
}
now+=1790000
const after=market()
assert.equal(after.raid.hp,60000)
assert(after.market.remaining>0)
console.log('Shared inventory and independent market raid passed')

function vega(hits=[]){
 now+=200
 return poll(a,'center',hits,false,vegaPose)
}
const titan=vega().vega
assert.equal(titan.hp,60000)
assert.equal(vega([{...blow,spawn:titan.spawn}]).vega.hp,60000)
for(let i=0;i<600;i++){
 const r=vega([{...blow,slot:-4,spawn:titan.spawn}])
 if(i===599){
  assert(r.hits.some(h=>h.raidWin&&h.reward==='atlantChain'&&h.loot))
  assert.equal(r.vega.remaining,1800000)
  assert.equal(r.market.hp,60000)
 }
}
now+=1800000
assert.notEqual(vega().vega.spawn,titan.spawn)
assert.equal(accountInventory({inventory:['atlantChain','atlantChain']}).filter(x=>x==='atlantChain').length,1)
a.inventory=['atlantChain']
a.key=undefined
const secondVega=vega().vega
for(let i=0;i<600;i++){
 const r=vega([{...blow,slot:-4,spawn:secondVega.spawn}])
 if(i===599)assert(r.hits.some(h=>h.raidWin&&!h.loot))
}
console.log('Vega raid passed')
now+=1800000
const pair=[{},{}]
const attack={...blow,slot:-4,spawn:vega().vega.spawn}
for(let i=0;i<600;i++){
 now+=200
 const r=poll(pair[i%2],'center',[attack],false,vegaPose)
 if(i===599){
  const winners=[r,poll(pair[0],'center',[],false,vegaPose)].flatMap(x=>x.hits.filter(h=>h.raidWin))
  assert.equal(winners.length,2)
  assert(winners.every(h=>h.reward==='atlantChain'))
  assert.equal(winners.filter(h=>h.loot).length,1)
 }
}

// An authenticated account gets lethal hits only while the admin flag is set.
now+=1800001
exchange.isGod=id=>id===a
for(const [route,slot,name] of [[parkPose,-2,'raid'],[marketPose,-3,'market'],[vegaPose,-4,'vega']]){
 now+=300
 const boss=poll(a,'center',[],false,route)[name]
 const strike={...blow,damage:1,slot,spawn:boss.spawn}
 now+=300
 const result=poll(a,'center',[strike],false,route)
 assert.equal(result[name].remaining,1800000)
 assert(result.hits.some(h=>h.raidWin))
}
now+=300
poll(enemy,'levan')
poll(a,'center',[hit(enemy)])
assert(pollAfterDelay(enemy,'levan').hits.some(h=>h.lethal))
function pollAfterDelay(p,home){
 now+=300
 return poll(p,home)
}
exchange.isGod=()=>false
poll(a,'center',[{...hit(enemy),lethal:true}])
assert(pollAfterDelay(enemy,'levan').hits.some(h=>h.slot===-1&&!h.lethal))
console.log('God mode raids and PvP passed')
