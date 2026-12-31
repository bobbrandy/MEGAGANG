// Permanent unlocks are awarded once at the end of each district.
const heroIds=['evgeniy','nikita','bogdan','bogdanchik','yoda']
const career=(()=>{
 const guestKey='megagang.career.1'
 const count=n=>Number.isSafeInteger(n)&&n>=0?n:0
 const tier=x=>Math.min(5,Math.floor(x/25))
 const prices=[4,8,12,16,20]
 const discount=level=>3*level
 function upgrade(id){
  const level=data.upgrades[id],price=prices[level]
  if(!Object.hasOwn(data.upgrades,id)||price===undefined||data.silver<price)return
  data.silver-=price
  data.upgrades[id]++
  save()
 }
 let data,saved,store
 function load(prior,write){
  store=write
  data={silver:count(prior?.silver),kills:count(prior?.kills),bosses:count(prior?.bosses),best:count(prior?.best),
   bought:Array.isArray(prior?.bought)?prior.bought.filter(Number.isInteger):[],heroes:{},upgrades:{}}
  for(const id of Object.keys(arsenal.weapons))data.upgrades[id]=Math.min(prices.length,count(prior?.upgrades?.[id]))
  for(const id of heroIds){
   const h=prior?.heroes?.[id]
   const hero=data.heroes[id]={kills:count(h?.kills),best:count(h?.best),bosses:count(h?.bosses),weapons:{}}
   for(const weapon of Object.keys(arsenal.weapons))hero.weapons[weapon]=count(h?.weapons?.[weapon])
  }
  saved=true
  refresh()
 }
 function local(key=guestKey){
  try{load(JSON.parse(localStorage.getItem(key)),value=>localStorage.setItem(key,JSON.stringify(value)))}
  catch{load(null,null);saved=false;refresh()}
 }
 const stock=[
  ['Запасний вибір','kills',20,8,'Здолати 20 ворогів','+1 заміна карток'],
  ['Зв’язки','kills',40,8,'Здолати 40 ворогів','+1 пропуск карток'],
  ['Польовий набір','best',5,15,'Досягти 5-го рівня','+15 здоров’я на старті'],
  ['Дублер','bosses',1,25,'Здолати ватажка','Одне відродження за забіг'],
  ['Велика кишеня','best',10,35,'Досягти 10-го рівня','Четверта комірка для навички']
 ]
 const has=i=>data.bought.includes(i)
 const shop=document.createElement('dialog'),open=document.createElement('button')
 shop.id='career';open.id='careerOpen'
 document.body.append(shop);document.querySelector('#start').before(open)
 function refresh(){
  open.textContent='Завдання'
  shop.innerHTML='<small>СМІТТЯ　'+data.silver+'　 /　 РЕКОРД　'+data.best+' РІВ.</small><h2>Завдання району</h2><p>Урни час від часу з’являються на мінімапі. Збирай банки для покупок і додаткової удачі в забігу. За кожні 8 перемог — 1 од. (до 10 за етап), за ватажка — ще 10. Усе зберігається після перемоги або поразки.</p>'
  for(const [i,[name,stat,goal,price,task,effect]] of stock.entries()){
   const btn=document.createElement('button')
   btn.disabled=has(i)||data[stat]<goal||data.silver<price
   btn.innerHTML='<strong>'+name+' · '+(has(i)?'Куплено':price+' од. сміття')+'</strong><span>'+task+'　'+Math.min(goal,data[stat])+'/'+goal+'</span><span>'+effect+'</span>'
   btn.onclick=()=>{if(!btn.disabled&&!has(i)&&data.silver>=price){data.silver-=price;data.bought.push(i);save()}}
   shop.append(btn)
  }
  if(!saved)shop.insertAdjacentHTML('beforeend','<p>Збереження недоступне. Прогрес діє до закриття сторінки.</p>')
  const close=document.createElement('button');close.textContent='Назад';close.onclick=()=>shop.close();shop.append(close)
 }
 function save(){
  try{store(data);saved=true}catch{saved=false}
  refresh()
 }
 function settle(s){
  if(tutorial.active)return 0
  if(s.settled)return s.payout
  s.settled=true
  const won=s.hp>0&&s.won
  s.payout=s.trash+Math.min(10,Math.floor((s.kills-s.previousKills)/8))+(won?10:0)
  data.silver+=s.payout;data.kills+=s.kills-s.previousKills
  data.best=Math.max(s.level,data.best);if(won)data.bosses++
  const hero=data.heroes[s.heroId],kills=s.kills-s.previousKills
  hero.kills+=kills
  hero.best=Math.max(s.level,hero.best)
  if(won)hero.bosses++
  for(const w of s.items)hero.weapons[w.id]+=s.kills-Math.max(s.previousKills,w.equippedAt??0)
  save();return s.payout
 }
 open.onclick=()=>shop.showModal();local()
 return {prices,discount,upgrade,has,settle,load,local,tier,stock,get data(){return data},get saved(){return saved}}
})()

const districtRun=(()=>{
 const skills={
  force:['Сила','+12% до шкоди'],tempo:['Ритм','+9% до швидкості перезаряджання'],
  stride:['Крок','+6% до швидкості руху'],armor:['Стійкість','+8% до захисту'],
  precision:['Точність','+6 п. п. до шансу подвійної шкоди'],study:['Практика','+12% до досвіду'],
  luck:['Удача','+8% до удачі для карток і речей'],
  recovery:['Дихання','+1 здоров’я кожні 3 с'],vigor:['Запас сил','+15 до поточного й максимального здоров’я']
 }
 const relics=[
  ['Устілки','stride',1],['Пластина','armor',1],['Червона стрічка','force',1],
  ['Секундомер','tempo',1],['Лупа','study',1],
  ['Щасливий квиток','luck',1],['Приціл','precision',1],['Термос','recovery',1],
  ['Акумулятор','shield',1],['Аптечний талон','leech',1],['Пружина','bounce',1]
 ]
 const effects={shield:'Щит на 8 шкоди на початку хвилі',leech:'Відновлення 2 од. здоров’я за 5 перемог',bounce:'Додатковий стрибок'}
 function describeGain(id,gain){
  if(effects[id])return effects[id]
  return skills[id][1].replace(/\d+/,n=>String(Number(n)*gain))
 }
 const tiers=[['Звичайне','#dbd9c8'],['Рідкісне','#77d8fb'],['Епічне','#d4a0ff'],['Легендарне','#ffcc63']]
 const hud=document.createElement('aside')
 hud.id='runInventory'
 hud.innerHTML='<div></div><p></p><span></span>'
 document.querySelector('#combatHud').append(hud)
 const prompt=document.createElement('div')
 prompt.id='streetPrompt';document.querySelector('#combatHud').append(prompt)
 const details=document.createElement('section')
 details.id='runStats';document.querySelector('#resumeRun').before(details)
 function setup(s,next){
  if(!next){
   s.heroId=heroIds[picker.selectedIndex]
   const hero=career.data.heroes[s.heroId]
   const hp=(career.has(2)?115:100)+(tutorial.active?0:5*career.tier(hero.kills))
   s.mastery=Object.fromEntries(Object.entries(hero.weapons).map(([id,x])=>[id,tutorial.active?0:career.tier(x)]))
   Object.assign(s,{stage:1,stageStart:0,endless:false,endlessStart:0,damageByWeapon:{},maxHp:hp,hp,revives:career.has(3)?1:0,
    traits:{},loot:{},bonuses:{},slots:career.has(4)?4:3,banished:[],extraXp:0,regen:0,
    rerolls:career.has(0)?3:2,skips:career.has(1)?2:1,bans:1,binLuck:0,lastLoot:null,previousKills:0})
  }else{
   s.stage++;s.gainTime=0;s.gain=0;s.stageStart=s.elapsed;s.previousKills=s.kills;s.rerolls++;s.skips++;s.bans++
   s.hp=s.maxHp;s.immune=3;s.won=false;s.paused=false;s.wave=runRules.waves[0];s.call=0
   for(const w of s.items)w.time=0
  }
  Object.assign(s,{running:false,coffee:0,pendingXp:0,blockReady:0,settled:false,payout:0,shield:8*(s.bonuses.shield||0),notice:'',noticeTime:0,dash:0,dashCd:0,air:0,jumps:0,vy:0})
  streetBins.reset()
  s.trash=0
  s.wave=runRules.schedule[0]
  leader.maxHp=[150,280,430][s.stage-1]
  prompt.textContent='';display(s)
 }
 const limits={force:10,tempo:8,stride:8,armor:7,precision:12,study:6,luck:5,recovery:4,vigor:6,shield:4,leech:3,bounce:2}
 const limit=id=>limits[id]??Infinity
 function stat(id){return Math.min(limit(id),(battle.traits[id]||0)+(battle.bonuses[id]||0))}
 // Four integer ranks. Fold the top two card weights into the last rank.
 const cards=[1.5,.3,.15,.0485],items=[70,15,6,1.5]
 function luck(){return 8*stat('luck')+battle.binLuck}
 function rarity(weights=cards){
  const f=(1+luck()/100)**.61
  const [common,rare,epic,legendary]=weights
  const top=legendary*f**3,high=top+epic*f*f,mid=high+rare*f
  const roll=Math.random()*(mid+common)
  return roll<top?3:roll<high?2:roll<mid?1:0
 }
 function addSkill(id,n){
  battle.traits[id]=(battle.traits[id]||0)+n
  if(id==='vigor'){battle.maxHp+=15*n;battle.hp+=15*n}
 }
 function say(text){battle.notice=text;battle.noticeTime=3}
 function loot(){
  sfx.play('shield',.9,1.4)
  const options=relics.filter(([,id])=>stat(id)<limit(id))
  if(!options.length){if(battle.hp>0)battle.hp=Math.min(battle.maxHp,battle.hp+10);say('Усі предмети зібрано · до +10 здоров’я');return}
  const [name,id]=options[Math.floor(Math.random()*options.length)]
  const value=Math.min(limit(id)-stat(id),1+rarity(items))
  battle.loot[name]=(battle.loot[name]||0)+value
  battle.bonuses[id]=(battle.bonuses[id]||0)+value
  if(id==='shield')battle.shield+=8*value
  say(name+' ×'+value+' · '+describeGain(id,1)+' за шт.')
 }
 function onKill(m){
  if(battle.hp>0&&battle.kills%5===0)battle.hp=Math.min(battle.maxHp,battle.hp+2*stat('leech'))
  // Guarantee the first elite, then restore drop chance over two waves.
  if(m.elite&&(battle.lastLoot===null||Math.random()<.5*Math.min(1,(battle.elapsed-battle.lastLoot)/60))){
   battle.lastLoot=battle.elapsed
   loot()
  }
  if(Math.random()<.025&&battle.hp>0)battle.hp=Math.min(battle.maxHp,battle.hp+6)
 }
 function display(s){
  const names=Object.entries(s.traits).map(([id,n])=>skills[id][0]+' '+n)
  const count=Object.values(s.loot).reduce((a,b)=>a+b,0)
  const summary='Етап '+s.stage+'/3'+'　·　Речі '+count+'　·　Сміття '+s.trash+(s.shield?'　◈ '+s.shield:'')
  if(hud.firstChild.textContent!==summary)hud.firstChild.textContent=summary
  const line=names.join(' · ')
  if(hud.children[1].textContent!==line)hud.children[1].textContent=line
  const dash=s.dashCd>0?'Ривок '+s.dashCd.toFixed(1)+' с':'Q · Ривок'
  if(hud.lastChild.textContent!==dash){
   hud.lastChild.textContent=dash
   if(touchMode){
    const button=document.getElementById('touchDash')
    if(button)button.textContent=s.dashCd>0?s.dashCd.toFixed(1)+' с':'Ривок'
   }
  }
 }
 function damageReport(){
  const rows=Object.entries(battle.damageByWeapon).sort((a,b)=>b[1]-a[1])
  return 'Шкода за забіг · '+(rows.map(([id,n])=>arsenal.weapons[id][0]+' '+Math.round(n)).join('  /  ')||'поки немає')
 }
 function describe(){
  const s=battle
  details.hidden=!!pendingRunAction
  details.textContent=[
   'Час '+runRules.format(s.elapsed)+' · Етап '+s.stage+'/3 · Відродження '+s.revives,
   'Шкода +'+Math.round(100*((1+runRules.boost()/100)*(1+.12*stat('force'))-1))+'% · Крит '+Math.min(100,6*stat('precision'))+'% · Захист '+Math.min(60,8*stat('armor'))+'%',
   'Перезаряджання +'+9*stat('tempo')+'% · Досвід +'+12*stat('study')+'% · Удача +'+Number(luck().toFixed(3))+'%',
   damageReport(),
   'Речі · '+(Object.entries(s.loot).map(([k,v])=>k+' ×'+v).join(', ')||'поки немає'),
   'Вилучено · '+(s.banished.map(id=>skills[id]?.[0]||arsenal.weapons[id][0]).join(', ')||'нічого'),
   touchMode?'Джойстик до краю · біг　 Двічі натисни «Стрибок» для подвійного стрибка':'Пробіл · подвійний стрибок　 Q · ривок'
  ].join('\n')
 }
 function input(code){
  if(transport.locked)return
  if(code==='KeyQ'&&battle.dashCd<=0){
   sfx.play('dash')
   battle.dash=.18;battle.dashCd=3;battle.immune=Math.max(.24,battle.immune)
  }
  if(code==='Space'&&battle.jumps<2+stat('bounce')){sfx.play('jump',1,1+battle.jumps*.2);battle.vy=5.8;battle.jumps++}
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
  streetBins.step(s,dt)
  s.regen+=dt
  if(s.regen>=3){s.regen-=3;if(s.hp>0)s.hp=Math.min(s.maxHp,s.hp+stat('recovery'))}
  s.noticeTime-=dt
  const text=s.noticeTime>0?s.notice:''
  if(prompt.textContent!==text)prompt.textContent=text
  display(s)
 }
 return {setup,damageReport,stat,limit,describeGain,rarity,tiers,skills,addSkill,onKill,step,say,describe,input,motion}
})()
