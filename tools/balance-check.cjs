const {chromium}=require('playwright');
(async()=>{
const browser=await chromium.launch({channel:'chrome',args:['--enable-unsafe-swiftshader','--allow-file-access-from-files']})
try{
const page=await browser.newPage()
page.on('pageerror',e=>console.log(e.message.slice(0,200)))
await page.goto('file://'+process.cwd()+'/maps/center.html',{timeout:90000})
// Fixed-step combat benchmark on the real map.
await page.evaluate(()=>{scene.requestPointerLock=()=>{};window.requestAnimationFrame=()=>0})
for(const mode of (process.argv.slice(2).length?process.argv.slice(2):['move','stand'])){
for(const i of (process.env.SLOTS||'0,1,2,3,4,5').split(',').map(Number))console.log(await page.evaluate(([i,mode])=>{
 let seed=8317+Number(mode.match(/-(\d+)/)?.[1]||0)
 Math.random=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296)
 picker.selectedIndex=heroIds.indexOf(i<3?'nikita':'bogdan');selectHero();choose(i%3);selecting=false;reset()
 const dt=.05,stats=[],p=hero.position,start=p.clone()
 let distance=0
 for(let n=0;n<(runRules.final+80)/dt;n++){
  if(mode.startsWith('move')){
   const theta=n*dt*.61
   const dest=new V(start.x+6*Math.sin(theta),p.y,start.z+6*(Math.cos(theta)-1))
   const delta=dest.sub(p).clampLength(0,dt*3.8)
   const prev=p.clone()
   if(free(p.x+delta.x,p.z))p.x+=delta.x
   if(free(p.x,p.z+delta.z))p.z+=delta.z
   distance+=prev.distanceTo(p);p.y=footHeight(p.x,p.z)
   hero.rotation.y=-Math.atan2(Math.cos(theta),Math.sin(theta))
   if(mode.includes('aim')){
    const target=leader.body.visible?leader:mobs.filter(m=>m.body.visible)
     .sort((a,b)=>a.body.position.distanceToSquared(p)-b.body.position.distanceToSquared(p))[0]
    if(target){
     const q=target.body.position
     hero.rotation.y=Math.atan2(p.x-q.x,p.z-q.z)
    }
   }
  }else hero.rotation.y=-yaw
  combat(dt);battle.render(dt)
  if(n%600===599)stats.push(battle.hp)
  if(battle.paused){
   if(!battle.hp||battle.won)break
   const cards=[...document.querySelectorAll('#reward section>div button')]
   const scores=cards.map(btn=>{
    const title=btn.querySelector('strong').textContent
    const id=Object.keys(arsenal.weapons).find(k=>arsenal.weapons[k][0]===title)
    const owned=battle.items.some(w=>w.id===id)
    const value=owned?6:id?5:['Сила','Стійкість','Точність','Дихання'].includes(title)?4:2
    return value+districtRun.tiers.findIndex(([s])=>btn.innerText.includes(s))*1.6
   })
   cards[scores.indexOf(Math.max(...scores))].click()
  }
 }
 selecting=true
 return [mode,i,classes[subclass],Math.floor(battle.elapsed),battle.won?'WIN':'loss','L'+battle.level,'kills',battle.kills,'m',Math.round(distance),'hp',stats.join('/'),battle.items.map(w=>w.id+w.rank).join(',')].join(' ')
},[i,mode]))
}
}finally{await browser.close()}
})()
