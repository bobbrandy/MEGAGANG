const assert=require('node:assert/strict')
const exchange=require('./world.cjs')
let now=Date.now()
Date.now=()=>now
function send(key,home,hits=[]){
 now+=300
 let result
 exchange({key,home,mobs:[],hits,runner:{hero:0,style:0,life:1,x:794,z:106,y:0,angle:0}},(status,data)=>{
  assert.equal(status,200)
  result=data
 })
 return result
}
const a=send(null,'center'),b=send(null,'levan')
now+=3100
const shot=(id,weapon,damage)=>({id,slot:-1,weapon,damage})
send(a.key,null,[shot(b.id,'beer',10)])
assert.equal(send(b.key,null,[shot(a.id,'thorns',4)]).hits[0].damage,10)
assert.equal(send(a.key).hits.length,0)
send(b.key,null,[shot(a.id,'thorns',3),shot(a.id,'thorns',3)])
const received=send(a.key,null,[shot(b.id,'thorns',.9)]).hits
assert.equal(received.length,1)
assert.ok(received[0].reflected&&received[0].damage===3)
assert.equal(send(b.key).hits.length,1)
console.log('Reflection limit, replay and loop checks passed')
const {parkPose}=require('../maps/homes.js')
const {park}=require('./park-raid.cjs')
const time=400000
const runner={home:'center',state:{...parkPose(time),hero:0},last:time,pending:[],seq:0}
const raid=(dt,hits)=>park.update(new Map([[1,runner]]),runner,hits,new Map(),time+dt)
const initial=raid(0,[])
const thorns={...runner.pending[0],id:0,weapon:'thorns',damage:10.5}
assert.equal(raid(100,[thorns]).hp,initial.hp-10.5)
assert.equal(raid(200,[thorns]).hp,initial.hp-10.5)
console.log('Raid reflection passed')
