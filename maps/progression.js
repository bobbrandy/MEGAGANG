// One entry per 30 seconds. Only street opponents use this budget.
const runRules=(()=>{
 const waves=[
  // count, hp, speed, contact, experience
  [4,3,1.35,8,1],
  [5,4,1.65,9,1],
  [6,5,1.95,10,2],
  [7,6,2.25,11,2],
  [8,8,2.72,12,3],
  [9,10,3.02,13,3]
 ].map(([count,hp,speed,damage,xp])=>({count,hp,speed,damage,xp}))
 const duration=30,minutes=[10,9,8]
 // Thirty-second waves. Later districts start at a higher intensity.
 const surges=[[240,420],[180,360],[150,240]]
 const schedules=minutes.map((minutes,index)=>{
  const count=minutes*60/duration
  return Array.from({length:count},(_,i)=>{
   const ratio=i/(count-1),intensity=index*.85+ratio*(waves.length-1-index*.85)
   const level=Math.floor(intensity),a=waves[level],b=waves[Math.min(level+1,waves.length-1)]
   const mix=k=>a[k]+(b[k]-a[k])*(intensity-level)
   const surge=surges[index].includes(i*duration)
   return {surge,count:Math.min(10,Math.round(mix('count'))+(surge?2:0)),hp:Math.round(mix('hp')),speed:mix('speed')+.09*index,
    damage:Math.round(mix('damage')),xp:Math.round(mix('xp'))}
  })
 })
 function phase(seconds){return Math.min(schedules[battle.stage-1].length-1,Math.floor((seconds+1e-7)/duration))}
 function time(s){return s.elapsed-s.stageStart}
 function format(t){return String(Math.floor(t/60)).padStart(2,'0')+':'+String(Math.floor(t%60)).padStart(2,'0')}
 function required(level){return 2*level+1+Math.floor(.16*Math.max(0,level-4)**2)}
 function boost(){
  if(classes[subclass]==='Класний хлопець')return battle.hp>=.75*battle.maxHp?30:0
  if(classes[subclass]==='Поешник')return Math.min(50,5*battle.level)
  if(classes[subclass]==='Дотер')return Math.min(45,3*battle.kills)
  if(classes[subclass]==='Криптовалютник')return Math.floor(battle.abilityTime/5)%2?40:10
  if(classes[subclass]==='Аналітик')return Math.min(60,10*mobs.filter(m=>m.body.visible).length)
  if(classes[subclass]==='Фотограф')return Math.round((bonus-1)*100)
  if(classes[subclass]==='Художник')return 25
  return 0
 }
 return {waves,duration,phase,boost,format,required,time,stages:minutes.length,
  get schedule(){return schedules[battle.stage-1]},
  get final(){return minutes[battle.stage-1]*60},
  get overtime(){return battle.endless?battle.elapsed-battle.endlessStart:Math.max(0,time(battle)-this.final)}
 }
})()
