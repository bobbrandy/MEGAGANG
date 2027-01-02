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
 const duration=30,bossInterval=20*duration
 const phase=seconds=>Math.floor((seconds+1e-7)/duration)
 function waveAt(i){
  const intensity=Math.min(1,i/19)*(waves.length-1)
  const level=Math.floor(intensity),a=waves[level],b=waves[Math.min(level+1,waves.length-1)]
  const mix=k=>a[k]+(b[k]-a[k])*(intensity-level)
  const surge=i>=8&&(i-8)%6===0
  // Keep the crowd bounded. After wave 20 increase individual strength indefinitely.
  const extra=Math.max(0,i-19)
  return {index:i,surge,count:Math.min(10,Math.round(mix('count'))+(surge?2:0)),
   hp:Math.round(mix('hp')+extra*.65),speed:mix('speed')+Math.min(5,extra*.065),
   damage:Math.round(mix('damage')+extra*.5),xp:Math.round(mix('xp'))}
 }
 function format(t){return String(Math.floor(t/60)).padStart(2,'0')+':'+String(Math.floor(t%60)).padStart(2,'0')}
 function required(level){return 2*level+1+Math.floor(.16*Math.max(0,level-4)**2)}
 function boost(){return (battle.gear?.power||0)+roles.boost()}
 return {waveAt,duration,phase,boost,format,required,bossInterval}
})()
