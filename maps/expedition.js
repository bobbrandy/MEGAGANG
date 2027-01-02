// Save character progress at each boss and on death.
const heroIds=['evgeniy','nikita','bogdan','bogdanchik','yoda','yarik','maksim','guitarist']
const career=(()=>{
 try{localStorage.removeItem('megagang.career.1')}catch{}
 const count=n=>Number.isSafeInteger(n)&&n>=0?n:0
 let data,saved,store
 function load(prior,write,initial=false){
  store=write
  // Retain legacy purchase fields so loading a profile does not erase its history.
  data={inventory:accountInventory(prior),home:validHome(prior?.home)?prior.home:null,silver:count(prior?.silver),kopecks:count(prior?.kopecks),kills:count(prior?.kills),bosses:count(prior?.bosses),best:count(prior?.best),
   bought:Array.isArray(prior?.bought)?prior.bought.filter(Number.isInteger):[],heroes:{},upgrades:{}}
  for(const id of Object.keys(arsenal.weapons))data.upgrades[id]=Math.min(5,count(prior?.upgrades?.[id]))
  for(const id of heroIds){
   const h=prior?.heroes?.[id]
   const hero=data.heroes[id]={kills:count(h?.kills),best:count(h?.best),bestWave:count(h?.bestWave),bosses:count(h?.bosses),weapons:{}}
   hero.worn=equipmentRoom.restore(data.inventory,h?.worn)
   hero.talents=talents.validate(h?.talents,hero.kills)
   for(const weapon of Object.keys(arsenal.weapons))hero.weapons[weapon]=count(h?.weapons?.[weapon])
  }
  saved=true
  if(initial)return
  const index=picker.selectedIndex
  equipmentRoom.wear(data.heroes[heroIds[index]])
  showHeroStats()
 }
 function guest(){load(null,null)}
 function save(){
  try{store?.(data);saved=true}catch{saved=false}
 }
 function settle(s,won=false){
  if(tutorial.active||s.settled)return
  s.settled=true
  data.kills+=s.kills-s.previousKills
  data.best=Math.max(s.level,data.best);if(won)data.bosses++
  const hero=data.heroes[s.heroId],kills=s.kills-s.previousKills
  hero.kills+=kills
  hero.best=Math.max(s.level,hero.best)
  if(won)hero.bosses++
  save()
 }
 load(null,null,true)
 function balance(){
  return Math.floor(data.kopecks/100)+','+String(data.kopecks%100).padStart(2,'0')+' ₴'
 }
 return {balance,save,settle,load,guest,get isGuest(){return !store},get data(){return data},get saved(){return saved}}
})()

const districtRun=(()=>{
 const tiers=[['Звичайне','#dbd9c8'],['Рідкісне','#77d8fb'],['Епічне','#d4a0ff'],['Легендарне','#ffcc63']]
 const hud=document.createElement('aside')
 hud.id='runInventory'
 hud.innerHTML='<div></div><p></p><span></span>'
 document.querySelector('#combatHud').append(hud)
 const prompt=document.createElement('div')
 prompt.id='streetPrompt';document.querySelector('#combatHud').append(prompt)
 const details=document.createElement('section')
 details.id='runStats';document.querySelector('#resumeRun').before(details)
 function setup(s){
  s.heroId=heroIds[picker.selectedIndex]
  const hero=career.data.heroes[s.heroId]
  s.heroLevel=tutorial.active?1:talents.progress(hero.kills).level
  s.gear=tutorial.active?{hp:0,power:0,guard:0}:equipmentRoom.stats(hero)
  const hp=equipmentRoom.maxHealth(s.heroLevel,s.gear)
  Object.assign(s,{stage:1,bosses:0,nextBoss:runRules.bossInterval,damageByWeapon:{},maxHp:hp,hp,
   banished:[],rerolls:2,skips:1,bans:1,previousKills:0,
   running:false,coffee:0,pendingXp:0,blockReady:0,settled:false,notice:'',noticeTime:0,dash:0,dashCd:0,air:0,jumps:0,vy:0})
  s.trash=0
  s.wave=runRules.waveAt(0)
  leader.maxHp=150
  prompt.textContent='';display(s)
 }
 function rarity(){
  const roll=Math.random()*1.998
  return roll<.048?3:roll<.198?2:roll<.498?1:0
 }
 function say(text){battle.notice=text;battle.noticeTime=3}
 function display(s){
  const summary='Ватажки '+s.bosses+(s.heroId==='yoda'?'　·　Сміття '+s.trash:'')
  if(hud.firstChild.textContent!==summary)hud.firstChild.textContent=summary
  const line='Рівень героя '+s.heroLevel
  if(hud.children[1].textContent!==line)hud.children[1].textContent=line
  const dash=s.dashCd>0?'Ривок '+Math.ceil(s.dashCd)+' с':'Q · Ривок'
  if(hud.lastChild.textContent!==dash){
   hud.lastChild.textContent=dash
   if(touchMode){
    const button=document.getElementById('touchDash')
    if(button)button.textContent=s.dashCd>0?Math.ceil(s.dashCd)+' с':'Ривок'
   }
  }
 }
 function damageReport(){
  const rows=Object.entries(battle.damageByWeapon).sort((a,b)=>b[1]-a[1])
  return 'Шкода за забіг · '+(rows.map(([id,n])=>({bro:'Братки',thorns:'Шипи'}[id]||arsenal.weapons[id][0])+' '+Math.round(n)).join('  /  ')||'поки немає')
 }
 function describe(){
  const s=battle
  details.hidden=!!pendingRunAction
  details.textContent=[
   'Час '+runRules.format(s.elapsed)+' · Ватажки '+s.bosses,
   'Рівень героя '+s.heroLevel+' · Здоров’я '+s.maxHp+' · Шкода +'+runRules.boost()+'% · Захист '+s.gear.guard+'%',
   damageReport(),
   'Вилучено · '+(s.banished.map(id=>arsenal.weapons[id][0]).join(', ')||'нічого'),
   touchMode?'Джойстик до краю · біг　 Двічі натисни «Стрибок» для подвійного стрибка':'Пробіл · подвійний стрибок　 Q · ривок'
  ].join('\n')
 }
 function input(code){
  if(transport.locked)return
  if(code==='KeyQ'&&battle.dashCd<=0){
   sfx.play('dash')
   battle.dash=.18;battle.dashCd=battle.dashInterval;battle.immune=Math.max(.24,battle.immune)
  }
  if(code==='Space'&&battle.jumps<2){sfx.play('jump',1,1+battle.jumps*.2);battle.vy=5.8;battle.jumps++}
 }
 function motion(dt){
  const s=battle
  if(transport.locked){s.coffee=s.air=s.vy=s.jumps=s.dash=0;return 1}
  // Integrate both phases across frame boundaries, including the final half second.
  const fast=Math.min(dt,Math.max(0,s.coffee-.5))
  const slow=Math.min(dt-fast,Math.min(.5,s.coffee))
  s.coffee=Math.max(0,s.coffee-dt)
  if(s.coffee<1e-8)s.coffee=0
  s.dash=Math.max(0,s.dash-dt);s.dashCd=Math.max(0,s.dashCd-dt)
  s.vy-=17*dt;s.air+=s.vy*dt
  if(s.air<=0&&s.jumps)sfx.play('step',1,.72)
  if(s.air<=0)s.air=s.vy=s.jumps=0
  return dt?1+(fast-.6*slow)/dt:1
 }
 function step(dt){
  const s=battle
  s.noticeTime-=dt
  const text=s.noticeTime>0?s.notice:''
  if(prompt.textContent!==text)prompt.textContent=text
  display(s)
 }
 return {setup,damageReport,rarity,tiers,step,say,describe,input,motion}
})()
