const assert=require('node:assert/strict')
const {DatabaseSync}=require('node:sqlite')
const db=new DatabaseSync(':memory:')
db.exec(`CREATE TABLE players(id TEXT PRIMARY KEY,name TEXT);
 CREATE TABLE sessions(player TEXT);
 INSERT INTO players VALUES('owner','Owner'),('alice','Alice'),('bob','Bob');
 INSERT INTO sessions VALUES('alice'),('bob')`)
process.env.MEGAGANG_ADMIN='Owner'
const world=require('./world.cjs')
let support=require('./support.cjs')(db,world)
function call(actor,action,params={},status=200,admin=actor==='owner'){
 let result
 support.handle(admin?'/api/admin':'/api/support',{action,...params},actor,(code,data)=>{
  assert.equal(code,status)
  result=data||{}
 })
 assert(result)
 return result
}
const alice={target:'alice'}
call('bob','list',{},403,true)
const enable={...alice,enabled:true}
call('bob','godMode',enable,403,true)
call('bob','godMode',enable,400)
call('owner','godMode',alice,400)
call('owner','godMode',{target:'missing',enabled:true},404)
call('owner','godMode',enable)
call('owner','godMode',enable)
assert.deepEqual(call('owner','list').players.filter(p=>p.godMode).map(p=>p.id),['alice'])
support=require('./support.cjs')(db,world)
assert(world.isGod('alice'))
assert(!world.isGod('bob'))
call('bob','ban',alice,400)
call('owner','ban',{target:'owner'},403)
call('alice','send',{text:'hello',target:'bob',staff:1})
assert.equal(call('bob','read',alice).messages.length,0)
assert.equal(call('owner','list').players.find(p=>p.id==='alice').unread,1)
assert.equal(call('owner','read',alice).messages[0].staff,0)
call('owner','send',{...alice,text:'reply'})
assert.equal(call('alice','ping').unread,1)
assert.equal(call('alice','read').messages.at(-1).body,'reply')
assert.equal(call('alice','ping').unread,0)
call('owner','close')
assert(support.closed())
call('owner','open')
assert(!support.closed())
const runner={hero:0,style:0,x:1,y:0,z:2,life:.5,maxHp:150,angle:0}
let run
world({runner,mobs:[],hits:[]},(code,data)=>{assert.equal(code,200);run=data},'alice')
assert.equal(world.runs()[0].hp,75)
assert.equal(run.godMode,true)
call('owner','godMode',{...alice,enabled:false})
assert(!world.isGod('alice'))
const clock=Date.now
Date.now=()=>clock()+200
world({key:run.key,runner,mobs:[],hits:[],godMode:true},(code,data)=>{
 assert.equal(code,200)
 assert.equal(data.godMode,false)
})
Date.now=clock
call('owner','kill',{...alice,run:run.id+1},409)
call('owner','kill',{...alice,run:run.id})
assert.equal(world.runs().length,0)
world({key:run.key},(code,data)=>{assert.equal(code,403);assert.equal(data.reason,'kill')})
call('owner','ban',alice)
assert(support.banned('alice'))
assert.deepEqual(db.prepare('SELECT player FROM sessions').all().map(row=>row.player),['bob'])
call('owner','unban',alice)
assert(!support.banned('alice'))
console.log('Support isolation, replies, controls, run removal and bans passed')
