const assert=require('node:assert/strict')
const exchange=require('./world.cjs')
function join(i,atb){
 const runner={atb,x:i%10*5-25,z:Math.floor(i/10)*7-35,y:0,angle:0,hero:0,style:0,life:1}
 let result
 exchange({runner,mobs:[{...runner,slot:1,hp:10,spawn:1}],hits:[]},(code,data)=>{
  assert.equal(code,200)
  result=data
 })
 return result
}
join(1,false)
for(let i=0;i<100;i++){
 const {peers,hits}=join(i,true)
 assert.equal(peers.length,i)
 assert.equal(hits.length,0)
 assert(peers.every(p=>p.atb&&p.paused&&!p.attack&&!p.mobs.length))
}
assert.equal(join(2,false).peers.length,1)
console.log('100 visitors isolated from street')
