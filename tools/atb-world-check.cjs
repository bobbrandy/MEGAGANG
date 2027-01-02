const assert=require('node:assert/strict')
const exchange=require('./world.cjs')
const a=Math.atan2(12.8,14.1)
function join(i,shopping){
 const u=i%10-5,d=shopping?5+Math.floor(i/10)*5:-4
 const runner={paused:shopping,x:647.26+u*Math.cos(a)-d*Math.sin(a),
  z:373.07-u*Math.sin(a)-d*Math.cos(a),y:1.69,angle:0,hero:0,style:0,life:1}
 let result
 exchange({runner,mobs:[],hits:[]},(code,data)=>{
  assert.equal(code,200)
  result=data
 })
 return result
}
const outside=join(1,false)
for(let i=0;i<100;i++){
 const {peers,hits}=join(i,true)
 assert.equal(peers.length,i+1)
 assert.equal(hits.length,0)
 assert(peers.some(p=>p.id===outside.id&&!p.paused))
 assert.equal(peers.filter(p=>p.paused&&!p.attack&&!p.mobs.length).length,i)
}
assert.equal(join(2,false).peers.length,101)
console.log('100 visitors and street players share one city')
