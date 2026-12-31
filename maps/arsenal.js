// Each character's three entries also define the starting weapon by subclass.
const arsenal={
 evgeniy:['desk'],
 nikita:['voice','camera','paint'],
 bogdan:['beer','camera','phone'],
 bogdanchik:['voice','paint','mud'],
 yoda:['crypto'],
 weapons:{
  desk:['Робоче місце','Зупинись, щоб сісти за стіл. Аура лікує на 3 од. і завдає 4 шкоди ворогам у секторі 126° перед тобою до 5 м щосекунди. Рух вимикає ауру.',4,1,5,'#55ffd1'],
  crypto:['Крипта','Лише ЙОДА. Ставить 1 од. сміття з поточного етапу. Шанси 50/50, виграш +1 або втрата −1.',0,20,0,'#ffd457'],
  coffee:['NESCAFÉ 3 в 1','П’є каву й біжить удвічі швидше. Наприкінці на 0,5 с паморочиться голова й швидкість падає до 40%.',0,14,0,'#ffb466'],
  iqos:['IQOS ILUMA ONE','Після затяжки спрямовує тонкий струмінь пари в одного ворога попереду до 14 м. Шість ударів.',1.2,4.6,14,'#bbe3f5'],
  cheburek:['Чебурек','З’їдає чебурек і залишає купку. Через 2 с вона вибухає та оббризкує ворогів у радіусі 3,5 м.',8,7,3.5,'#ffb632'],
  revo:['REVO','Випиває банку й червоніє. До 4 с сам біжить до найближчих ворогів і б’є кулаками. Отримує на 50% менше шкоди.',4,14,10,'#ff3344'],
  shawarma:['Шаурма','З’їдає шаурму й випускає гази назад. П’ять ударів у секторі 120° позаду до 5 м.',1.4,6,5,'#eec060'],
  jug:['Львівське 3 л','Випиває пиво й 3 с б’є відрижкою в секторі перед собою. Інші здібності на паузі.',1,13,6,'#ddbe62'],
  mud:['Багнюка','Присідає, підбирає грудку мокрої багнюки й кидає у ворога на відстань до 16 м.',5,2.4,16,'#bd8b64'],
  spit:['Плювок','Швидкий плювок у найближчого ворога в радіусі 9 м.',1.5,.85,9,'#94ddcf'],
  beer:['Львівське 1715','Кидок пляшки в найближчого ворога в радіусі 18 м.',4,1.35,18,'#e3ae49'],
  phone:['Дзвінок','Якщо ворог у радіусі 4 м, захищає від ударів.',0,12,4,'#67d6a5'],
  voice:['Крик','Слово летить у найближчого ворога в радіусі 21 м.',1.5,1.1,21,'#e2c296'],
  camera:['Фотоапарат','Сектор 100° перед собою, дальність 5 м. Проти ватажка +50% шкоди.',3,1.65,5,'#a0c9cd'],
  paint:['Пензлик','Змах спрямовує фарбу в найближчу ціль на відстані до 23 м.',1,.9,23,'#db9f8d'],

 }
}
const battle=(()=>{
 const hud=document.createElement('div'),dialog=document.createElement('div')
 hud.id='combatHud';dialog.id='reward';dialog.hidden=true
 document.body.append(hud,dialog)
 const state={paused:false,icon,cooldown,preview,key,reset,update,kill,contact}
 let personal=arsenal.nikita
 const name=id=>arsenal.weapons[id][0]
 function cooldown(id){
  const shopBonus=tutorial.active||state.demo?0:career.discount(career.data.upgrades[id])
  return arsenal.weapons[id][3]*(1-.02*state.mastery[id]-shopBonus/100)
 }
 function preview(i){
  personal=startingWeapons()
  bottle.visible=personal[i]==='beer'
  phone.visible=personal[i]==='phone'
  document.querySelector('#caption small').textContent=name(personal[i]).toUpperCase()
  brush.visible=personal[i]==='paint'
  handCamera.visible=personal[i]==='camera'
 }
 function equip(id){
  const w=state.items.find(x=>x.id===id)
  if(w)w.rank++
  else state.items.push({id,rank:1,time:0,equippedAt:state.kills})
 }
 function reset(next=false){
  ui('.bossMarker').hidden=true
  ui('.xpGain').hidden=true
  numbers.length=0;ui('.hits').replaceChildren()
  if(!next)Object.assign(state,{elapsed:0,abilityTime:0,gainTime:0,gain:0,wave:runRules.waves[0],won:false,totalXp:0,items:[],hp:100,level:1,xp:0,need:3,kills:0,call:0,immune:0,paused:false})
  dialog.hidden=true;hud.classList.remove('hurt')
  districtRun.setup(state,next)
  if(tutorial.active){state.wave={...state.wave,count:0};state.immune=Infinity}
  if(next){draw();return}
  preview(subclass);equip(personal[subclass])
  if(personal[subclass]==='phone'||personal[subclass]==='crypto')equip('camera')
  if(personal[subclass]==='crypto')equip('spit')
  draw()
 }
 const icons={
  desk:'<rect x="3" y="6" width="42" height="29" rx="4" fill="#163445"/><path d="M17 14l-7 6 7 6m14-12 7 6-7 6M26 12l-4 16" stroke="#55ffd1" fill="none"/><path d="M24 35v7m-11 0h22" stroke="#fff" stroke-width="4"/>',
  crypto:'<rect x="2" y="7" width="44" height="34" rx="5" fill="#435169"/><rect x="5" y="10" width="38" height="27" rx="3" fill="#0c1525"/><path d="M8 31l9-10 7 6 13-12" fill="none" stroke="#43efae" stroke-width="4"/><circle cx="37" cy="15" r="4" fill="#ffd457"/>',
  revo:'<g transform="rotate(15 24 24)"><rect x="13" y="4" width="22" height="40" rx="5" fill="#ed2339"/><path stroke="#eee" stroke-width="3" d="M15 5h18M15 43h18"/><path fill="#241324" d="M13 17l22-6v17l-22 8z"/><path fill="#ffefcb" d="M26 10L16 26h7l-2 12 11-18h-8z"/></g>',
  coffee:'<path fill="#cb3929" d="M8 13h32l-5 31H13Z"/><path fill="#fff3d3" d="M6 9h36v7H6Z"/><path stroke="#fff1cb" d="M17 23h6l-4 5q7 6-2 7m13-12v12"/><path stroke="#ffdda6" d="M15 5l-2-3m11 3-2-3m11 3-2-3"/>',
  iqos:'<g transform="rotate(32 24 24)"><rect x="17" y="15" width="13" height="30" rx="5" fill="#435871"/><path fill="#fff3d4" d="M20 6h7v10h-7z"/><path stroke="#bcefff" d="M18 19h11m-8 19h5M31 11q10-2 2-9m5 11q8-2 5-8"/></g>',
  cheburek:'<g transform="rotate(-32 24 24)"><path fill="#ed9b33" stroke="#a34c1b" stroke-width="3" d="M3 16h42a21 21 0 0 1-42 0Z"/><path fill="none" stroke="#ffda79" stroke-width="4" stroke-dasharray="3 2" d="M7 17a17 17 0 0 0 34 0"/><circle fill="#b65b20" cx="21" cy="23" r="3"/><circle fill="#ffda79" cx="30" cy="26" r="3"/></g>',
  shawarma:'<g transform="rotate(21 24 24)"><path fill="#edb86b" d="M12 9h24l-4 34H16Z"/><path fill="#94be43" d="M12 10l2-6 7 2 4-4 5 4 5-1 1 6Z"/><path fill="#fff5db" d="M14 21l21-4-3 26H16Z"/><path stroke="#db4b32" stroke-width="4" d="M16 28l17-4M17 35l15-3"/></g>',
  jug:'<path fill="#9d5121" d="M19 3h10v9l11 9v22H8V21l11-9Z"/><path fill="#efcb71" d="M8 23h32v14H8z"/>',
  mud:'<path fill="#a16b46" d="M4 35l8-18 10-5 11 4 11 19-16 5Z"/><circle fill="#cf9963" cx="30" cy="7" r="4"/>',
  spit:'<path fill="#b9f4dc" d="M5 39Q8 23 25 10a11 11 0 1 1 12 18Z"/><circle fill="#fff" cx="30" cy="16" r="4"/>',
  beer:'<path fill="#527726" d="M19 3h10v12l6 8v21H13V23l6-8Z"/><path fill="#ffd46c" d="M13 25h22v12H13z"/>',
  phone:'<rect x="11" y="3" width="26" height="42" rx="5" fill="#68d5ac"/><path d="M20 39h8"/>',
  voice:'<path fill="#fff" d="M5 18h10L32 7v32L15 29H5z"/><path fill="#fcb52a" d="M14 18v11l3 12H9L7 29V18zM32 7v32l-7-4V12z"/><path stroke="#ffd248" stroke-width="4" d="M38 15l4-4m-3 12h6m-7 8 4 4"/>',
  camera:'<path fill="#eafcff" d="M3 13h11l3-6h14l3 6h11v25H3z"/><path fill="#4093bc" d="M3 19h42v16H3z"/><circle cx="24" cy="25" r="11" fill="#acebff"/><circle cx="24" cy="25" r="7" fill="#284077"/><circle cx="22" cy="22" r="3" fill="white" stroke="none"/><path stroke="#fff" d="M37 16h4"/>',
  paint:'<g transform="rotate(39 24 24)"><path fill="#ffb356" d="M17 18h14l-4 23q-3 7-6 0z"/><path fill="#fff1bc" d="M13 4h22v18H13z"/><path fill="#ff5099" d="M13 4h22v9l-6-3-6 6-4-5-6 3z"/><path fill="#c1e0f7" d="M13 19h22v6H13z"/></g>',
  skull:'<path fill="#fff" d="M8 25C-3-4 51-4 40 25l-1 7-7 1-1 8H17l-1-8-7-1z"/><path d="M21 36v5m6-5v5"/><g fill="#211935"><circle cx="16" cy="22" r="4"/><circle cx="32" cy="22" r="4"/></g>',
  heart:'<path fill="#ff4264" d="M24 43 5 24C-6 9 13-3 24 12 35-3 54 9 43 24z"/><path stroke="white" stroke-width="4" d="M10 17q0-5 5-5"/>'
 }
 function icon(id){
  return '<svg aria-hidden="true" viewBox="0 0 48 48" stroke="#181328" stroke-linejoin="round" stroke-linecap="round" stroke-width="2.6">'+icons[id]+'</svg>'
 }
 hud.innerHTML=`
  <div class="xpTrack"><i></i><span></span></div>
  <div class="level"></div>
  <div class="runClock"><time></time><div>${icon('skull')}<span></span></div></div>
  <div class="waveStatus"></div><div class="bossMarker" hidden></div>
  <div class="xpGain" hidden></div><div class="goal">Здолай ватажків трьох районів<br>Досвід за перемоги над ворогами</div><div class="loadout"></div>
  <div class="vitals"><div class="passive"><span></span><strong></strong></div>
  <div class="healthTrack"><i></i><span></span>${icon('heart')}</div></div>
  <div class="hits"></div>`
 const nodes=Object.create(null),ui=selector=>nodes[selector]??=hud.querySelector(selector)
 const numbers=[]
 function damageAt(point,amount,color){
  const node=document.createElement('span')
  node.textContent=String(Math.round(amount*100)/100).replace('.',',')
  node.style.color='#'+color.getHexString()
  ui('.hits').append(node)
  const nearby=numbers.filter(n=>n.p.distanceTo(point)<1.5).length
  numbers.push({node,p:point.clone(),life:.75,offset:nearby?((nearby%2?1:-1)*46):0})
 }
 function render(dt){
  const marker=ui('.bossMarker')
  marker.hidden=!leader.body.visible
  if(!marker.hidden){
   const q=leader.body.position
   const dir=q.clone().sub(hero.position)
   const pos=q.clone();pos.y+=1.75;pos.project(camera)
   const behind=pos.z>1||pos.z< -1
   const side=behind?Math.sign(dir.x*Math.cos(yaw)+dir.z*Math.sin(yaw))||1:pos.x
   marker.style.left=(50+T.MathUtils.clamp(side,-.85,.85)*50)+'%'
   marker.style.top=(behind?52:T.MathUtils.clamp(50-pos.y*50,26,82))+'%'
   marker.textContent=(side<-.85?'◀ ':side>.85?'▶ ':'▼ ')+Math.round(dir.length())+' м'
  }
  for(let i=numbers.length-1;i>=0;i--){
   const hit=numbers[i]
   hit.life-=dt
   if(hit.life<=0){hit.node.remove();numbers.splice(i,1);continue}
   const pos=hit.p.clone()
   pos.y+=1.2+(.75-hit.life)*1.6
   pos.project(camera)
   hit.node.hidden=Math.abs(pos.z)>1
   hit.node.style.transform='translate(-50%,-50%) translateX('+hit.offset+'px) translate('+(pos.x+1)*50+'vw,'+(1-pos.y)*50+'vh)'
   hit.node.style.opacity=Math.min(1,hit.life*5)
  }
 }
 state.damageAt=damageAt;state.render=render
 function draw(){
  ui('.level').textContent='РІВ. '+state.level
  ui('.xpTrack i').style.width=Math.min(100,100*state.xp/state.need)+'%'
  ui('.xpTrack span').textContent=state.xp+' / '+state.need
  ui('.healthTrack i').style.width=100*state.hp/state.maxHp+'%'
  ui('.healthTrack span').textContent=state.hp+' / '+state.maxHp
  ui('.runClock span').textContent=state.kills
  ui('.passive span').textContent=heroName+' · '+classes[subclass]
  ui('.loadout').innerHTML=Array.from({length:3},(_,i)=>{
   const w=state.items[i]
   if(!w)return '<div class="vacant">+</div>'
   return '<div style="--accent:'+arsenal.weapons[w.id][5]+'">'+icon(w.id)+'<strong>'+w.rank+'</strong><i></i><span>'+name(w.id)+'</span></div>'
  }).join('')
  state.items.forEach((w,i)=>w.bar=ui('.loadout').children[i].querySelector('i'))
  tick()
 }
 function tick(){
  const t=Math.floor(state.elapsed)
  const local=runRules.time(state)
  const remaining=Math.ceil(Math.max(0,runRules.final-local-1e-7))
  const clock=state.endless||!remaining?'+'+runRules.format(runRules.overtime):runRules.format(remaining)
  if(ui('time').textContent!==clock)ui('time').textContent=clock
  const boost=runRules.boost()
  const status=ui('.waveStatus')
  ui('.goal').hidden=t>=7||state.totalXp>0
  const phase=runRules.phase(local)
  const boss=!state.endless&&!remaining
  const text=transport.locked?'Бій на паузі':state.endless?'Нескінченний натиск':
   boss?'Наташа Клиника · '+Math.max(0,Math.ceil(leader.hp??leader.maxHp))+' / '+leader.maxHp+(!remaining?' · Натиск':''):
   (state.wave.surge?'Навала ':'Хвиля ')+(phase+1)+' / '+runRules.schedule.length+'　·　'+(runRules.duration-Math.floor(local+1e-7)%runRules.duration)+' с'
  if(status.textContent!==text)status.textContent=text
  status.classList.toggle('boss',boss)
  if(boss)status.style.setProperty('--life',Math.max(0,leader.hp??leader.maxHp)/leader.maxHp*100+'%')
  const action=casting.current
  const label=deskMode.seated?'Аура · +3 ЗД':revo.active?'REVO · −50% шкоди · '+(action.duration-action.time).toFixed(1)+' с':state.coffee>.5?'Кава ×2 · '+(state.coffee-.5).toFixed(1)+' с':state.coffee>0?'Запаморочення':action?.id==='iqos'?(action.time<action.wind?'Затяжка':'Струмінь пари'):action?.id==='shawarma'?(action.time<action.wind?'Їсть шаурму':'Гази позаду'):action?.id==='jug'?(action.time<action.wind?'П’є пиво':'Відрижка '+(action.duration-action.time).toFixed(1)+' с'):state.call>0?'Захист '+state.call.toFixed(1)+' с':action?name(action.id):classes[subclass]==='Синій'?'Швидкість '+Math.round(stagger(state.abilityTime).speed*100)+'%':'Шкода +'+boost+'%'
  if(ui('.passive strong').textContent!==label)ui('.passive strong').textContent=label
  for(const w of state.items)w.bar.style.transform='scaleX('+(1-Math.max(0,w.time)/cooldown(w.id))+')'
 }
 function kill(m){
  state.kills++
  if(tutorial.active)return
  districtRun.onKill(m)
  if(m.boss)state.won=true
  else state.pendingXp+=m.xp||2
  ui('.runClock span').textContent=state.kills
 }
 function contact(damage=10){
  if(state.immune>0||state.call>0)return
  const armored=Math.max(1,Math.round(damage*(1-Math.min(.6,.08*districtRun.stat('armor')))))
  const reduced=revo.active?armored/2:armored
  const absorbed=Math.min(state.shield,reduced)
  sfx.play(absorbed?'shield':'hurt')
  state.shield-=absorbed;state.hp=Math.max(0,state.hp-reduced+absorbed);state.immune=1
  hud.classList.add('hurt');draw()
 }
 function pause(title,subtitle,automatic=false){
  if(!automatic){keys={};document.exitPointerLock?.()}
  state.paused=true
  dialog.hidden=false
  dialog.innerHTML='<section><small>'+subtitle+'</small><h2>'+title+'</h2><div></div><p>R · Заново　　 P · Меню</p></section>'
 }
 function offer(){
  sfx.play('level')
  state.xp-=state.need;state.level++;state.need=runRules.required(state.level)
  state.hp=Math.min(state.maxHp,state.hp+7)
  choices()
 }
 function choices(exclude=[]){
  const D=districtRun
  const automatic=autoChoice.checked&&!state.paused
  pause('Вибери поліпшення','РІВЕНЬ '+state.level+'　 /　 ЗБРОЯ '+state.items.length+'/3　 /　 НАВИЧКИ '+Object.keys(state.traits).length+'/'+state.slots,automatic)
  const weaponLimit=12+4*state.stage
  const available=(state.items.length<3?Object.keys(arsenal.weapons):state.items.map(w=>w.id))
   .filter(id=>id!=='crypto'&&(id!=='desk'||state.heroId==='evgeniy'))
   .filter(id=>(state.items.find(w=>w.id===id)?.rank||0)<(id==='phone'?9:id==='coffee'?9:weaponLimit))
  const traits=Object.keys(D.skills).filter(id=>(state.traits[id]||Object.keys(state.traits).length<state.slots)&&
   D.stat(id)<D.limit(id))
  const allowed=a=>a.filter(id=>!state.banished.includes(id))
  const pool=allowed([...available,...traits])
  function pick(list){
   const all=list.filter(id=>pool.includes(id))
   const fresh=all.filter(id=>!exclude.includes(id))
   const ids=fresh.length?fresh:all
   if(!ids.length)return
   const id=ids[Math.floor(Math.random()*ids.length)]
   pool.splice(pool.indexOf(id),1);return id
  }
  // A short-range start should always have a way to reach distant opponents.
  const short=state.items.length<3&&state.items.every(w=>arsenal.weapons[w.id][4]<10)
  const ranged=available.filter(id=>arsenal.weapons[id][4]>=16)
  const ids=[(short&&pick(ranged))||pick(available),pick(traits)].filter(Boolean)
  while(ids.length<3)ids.push((state.items.length<3&&pick(available))||pick(pool)||'aid')
  const row=dialog.querySelector('section div')
  let ban=false
  ids.forEach((id,index)=>{
   const skill=D.skills[id],aid=id==='aid'
   const rank=skill?state.traits[id]||0:state.items.find(w=>w.id===id)?.rank||0
   const tier=aid?0:D.rarity()
   const gain=Math.min(1+tier,(skill?D.limit(id):id==='phone'?9:id==='coffee'?9:weaponLimit)-(skill?D.stat(id):rank))
   const [label,desc,damage]=skill||arsenal.weapons[id]||['Перепочинок','+30 здоров’я та 5 секунд захисту']
   const interval=skill||aid?0:Math.round(cooldown(id)*100)/100
   const [quality,color]=D.tiers[tier]
   const stats=aid?'Лікування':skill?'Ранг '+rank+' → '+(rank+gain):id==='coffee'?'Біг ×2 · '+coffeeDuration(rank+gain)+' с / '+interval+' с':id==='phone'?'Захист '+callDuration(rank+gain)+' с':
     (id==='revo'?'Шкода за удар ':id==='iqos'?'Шкода за 1,2 с ':id==='shawarma'?'Шкода за 1,5 с ':'Шкода ')+Math.round((id==='jug'?12:id==='iqos'?6:id==='shawarma'?5:1)*power(damage,rank+gain)*100)/100+' · '+interval+' с'
   const btn=document.createElement('button')
   btn.dataset.weight=aid?0:gain*10+(short&&ranged.includes(id)?50:0)+(rank?2:1)
   btn.style.setProperty('--accent',color)
   btn.innerHTML='<small>'+(index+1)+'　'+(skill?'НАВИЧКА':aid?'ДОПОМОГА':'ЗБРОЯ')+'</small>'+
    (skill?'<span class="traitGlyph">'+['✹','◷','➤','⬡','◎','✎','✦','♧','✚','♥'][Object.keys(D.skills).indexOf(id)]+'</span>':icon(aid?'heart':id))+
    '<strong>'+label+'</strong><em>'+quality+(aid?'':' · Рів. '+(rank+gain))+'</em><span>'+(skill?D.describeGain(id,gain):desc)+'</span><span>'+stats+'</span>'
   btn.onclick=()=>{
    if(ban){
     if(aid)return
     state.banished.push(id);state.bans--;choices([id]);return
    }
    if(skill)D.addSkill(id,gain)
    else if(aid){state.hp=Math.min(state.maxHp,state.hp+30);state.immune=5}
    else for(let j=0;j<gain;j++)equip(id)
    if(automatic)D.say('Автовибір · '+label+' +'+gain)
    resume()
   }
   row.append(btn)
  })
  if(automatic){
   const best=[...row.children].sort((a,b)=>Number(b.dataset.weight)-Number(a.dataset.weight))[0]
   best.click();return
  }
  const controls=document.createElement('nav');row.after(controls)
  function action(text,count,fn){
   const b=document.createElement('button')
   b.disabled=!count;b.textContent=text+' · '+count;b.onclick=fn;controls.append(b);return b
  }
  action('Замінити',state.rerolls,()=>{state.rerolls--;choices(ids)})
  const remove=action('Вилучити',state.bans,()=>{
   ban=!ban;remove.textContent=ban?'Скасувати':'Вилучити · '+state.bans
   dialog.querySelector('h2').textContent=ban?'Вилучити до кінця забігу':'Вибери поліпшення'
  })
  action('Пропустити й відновити до 8 од. здоров’я',state.skips,()=>{state.skips--;state.hp=Math.min(state.maxHp,state.hp+8);resume()})
  draw()
 }
 function resume(){
  if(state.xp>=state.need){state.paused=false;offer();return}
  state.immune=Math.max(.6,state.immune)
  draw();state.paused=false;dialog.hidden=true
  if(!document.pointerLockElement)lockCamera()
 }
 function power(base,rank){
  const n=rank-1
  return Math.round(base*(1+.4*Math.min(n,4)+.22*Math.min(5,Math.max(0,n-4))+.12*Math.max(0,n-9))*100)/100
 }
 state.power=power
 function update(dt){
  if(tutorial.active||transport.locked){tick();return}
  const previous=state.wave
  state.elapsed+=dt
  const local=state.elapsed-state.stageStart
  state.wave=state.endless?runRules.schedule.at(-1):runRules.schedule[runRules.phase(local)]
  if(previous!==state.wave)state.shield=8*districtRun.stat('shield')
  districtRun.step(dt)
  const baseXp=state.pendingXp
  state.pendingXp=0
  state.extraXp+=baseXp*12*districtRun.stat('study')
  // Catch up a defensive build that fell well behind this district's pace.
  const target=10*(state.stage-1)+Math.floor(Math.min(1,local/runRules.final)*16)
  if(state.level<target)state.extraXp+=baseXp*Math.min(60,10*(target-state.level))
  const gained=baseXp+Math.floor(state.extraXp/100)
  state.extraXp%=100
  ui('.healthTrack i').style.width=100*state.hp/state.maxHp+'%'
  const health=state.hp+' / '+state.maxHp
  if(ui('.healthTrack span').textContent!==health)ui('.healthTrack span').textContent=health
  state.gainTime-=dt
  ui('.xpGain').hidden=state.gainTime<=0
  if(gained){
   if(state.gainTime<.97)sfx.play('xp',.65)
   state.gain=(state.gainTime>0?state.gain:0)+gained
   state.gainTime=1.2
   ui('.xpGain').hidden=false
   ui('.xpGain').textContent='+'+state.gain+' ДОСВІДУ'
   state.totalXp+=gained;state.xp+=gained
   ui('.xpTrack i').style.width=Math.min(100,100*state.xp/state.need)+'%'
   ui('.xpTrack span').textContent=state.xp+' / '+state.need
  }
  tick()
  state.immune-=dt
  if(state.immune<.7)hud.classList.remove('hurt')
  if(!state.hp&&state.revives){
   sfx.play('level',1,.78)
   state.revives--;state.hp=Math.ceil(state.maxHp/2);state.immune=4
   districtRun.say('Відродження · захист на 4 с');draw()
  }
  if(!state.hp||state.won){
   if(casting.current?.id==='revo')casting.reset()
   sfx.stop()
   sfx.play(state.won&&state.hp?'level':'loss',1.25,.84)
   career.settle(state)
   pause(state.endless?'Натиск завершено':state.won&&state.hp?(state.stage===runRules.stages?'Місто пройдено!':'Перемога!'):'Забіг завершено',
    runRules.format(state.elapsed)+(state.endless?'　 /　 НАТИСК '+runRules.format(runRules.overtime):'')+'　 /　 РІВЕНЬ '+state.level+'　 /　 ДОСВІД '+state.totalXp+'　 /　 ЗДОЛАНО '+state.kills+'　 /　 СМІТТЯ +'+state.payout)
   const report=document.createElement('p')
   report.textContent=districtRun.damageReport()
   dialog.querySelector('h2').after(report)
   if(state.won&&state.hp){
    const next=document.createElement('button')
    const final=state.stage===runRules.stages
    next.textContent=final?'Нескінченний натиск':'Наступний район · Етап '+(state.stage+1)
    next.onclick=()=>{
     if(final){
      state.endless=true;state.endlessStart=state.elapsed;state.won=false
      state.previousKills=state.kills;state.settled=false
      state.wave=runRules.schedule.at(-1);state.hp=state.maxHp;state.immune=3
      state.shield=8*districtRun.stat('shield');resume();return
     }
     const [x,z,heading]=nextStart()
     hero.position.set(x,footHeight(x,z),z);yaw=heading;pitch=-.125
     resetFacing();period=attacks=0;bonus=1;cameraReach=Infinity
     combatFX.reset(true);lockCamera()
    }
    dialog.querySelector('section div').append(next)
   }
   const restart=document.createElement('button')
   restart.textContent='Ще раз';restart.onclick=()=>menu(false)
   dialog.querySelector('section div').append(restart)
   const leave=document.createElement('button')
   leave.textContent='До меню';leave.onclick=()=>menu(true);restart.after(leave)
  }else if(state.xp>=state.need)offer()
 }
 function key(e){
  if(e.repeat)return
  if(e.code==='KeyP')state.won||!state.hp?menu(true):pauseRun()
  else if(e.code==='KeyR')state.won||!state.hp?menu(false):pauseRun('restart')
  else if(/^[123]$/.test(e.key))dialog.querySelectorAll('button')[Number(e.key)-1]?.click()
 }
 return state
})()
