const lobby=document.getElementById('lobby')
let subclass=0,selecting=true,period=0,attacks=0,bonus=1
const picker=document.querySelector('#character')
let classes,skills,heroName
const photographer='Що рідше ти атакуєш протягом 3 секунд, то більше шкоди завдаєш у наступні 3 секунди.'
const roster=[
 {weapons:arsenal.evgeniy,colors:['#55FFD1'],classes:['Вайбкодер'],
  skills:['Зупинись. Поки гортаєш телефон за столом, аура щосекунди лікує на 3 ЗД і завдає 4 шкоди у секторі 126° до 5 м.']},
 {weapons:arsenal.nikita,colors:['#23E6CE','#FFBC42','#FF568D'],classes:['Аналітик','Фотограф','Художник'],
  skills:['Що більше мобів на мапі, то сильніший кожен удар. Максимум +60%.',photographer,'Усі атаки завдають на 25% більше шкоди.']},
 {weapons:arsenal.bogdan,colors:['#499BFF','#B174FF','#FF734B'],classes:['Синій','Фотограф','Батя'],order:[1,0,2],
  skills:['Богдан то прискорюється, то сповільнюється. Його хитає, а у ворогів летять пляшки «1715».',photographer,'Коли ворог поруч, дзвінок на 3 секунди захищає від ударів. Перезаряджання триває 12 секунд. У бою допомагає фотоапарат.']},
 {weapons:arsenal.bogdanchik,colors:['#39CFFF','#FF5C69','#92E467'],classes:['Класний хлопець','Поешник','Дотер'],
  skills:['Крик. Поки здоров’я не нижче 75%, усі атаки завдають на 30% більше шкоди.',
   'Пензлик. Кожен рівень дає +5% до шкоди, максимум +50%.',
   'Багнюка. Кожен здоланий ворог дає +3% до шкоди, максимум +45%.']},
 {weapons:arsenal.yoda,colors:['#FFD342'],classes:['Криптовалютник'],
  skills:['Фотоапарат і плювок. Крипта ставить 1 од. сміття з етапу, шанси 50/50. Бонус до шкоди змінюється кожні 5 с між +10% і +40%.']},
 {weapons:arsenal.yarik,colors:['#FFDE23'],classes:['Стрімер'],
  skills:['Пляшка «1715». Кожні 2 секунди ефіру без втрати здоров’я дають +5% до шкоди, до +40%. Втрачаєш здоров’я — бонус зникає.']},
 {weapons:arsenal.maksim,colors:['#57E5FF'],classes:['Музикант'],
  skills:['Б’є по струнах електрогітари. Звукова хвиля летить у ворога на відстані до 18 м.']},
 {weapons:arsenal.guitarist,colors:['#E0A569'],classes:['Музикант'],
  skills:['Грає акорд на гітарі. Звукова хвиля вражає ворога на відстані до 18 м.']}
]
function startingWeapons(){return roster[picker.selectedIndex].weapons}
function highlightClass(i){
 const color=roster[picker.selectedIndex].colors[i]
 lobby.style.setProperty('--tone',color)
 menuPortrait.tint(color)
}
function choose(i){
 highlightClass(i)
 const id=heroIds[picker.selectedIndex]
 subclass=i;outfit(i);bogdanLook(id==='bogdan',i);friendLook(id,i)
 equipmentRoom.wear(career.data.heroes[id])
 lightActor(hero);battle.preview(i)
 document.querySelectorAll('#choices button').forEach(el=>el.setAttribute('aria-pressed',Number(el.dataset.slot)===i))
 document.querySelector('#skill').textContent=skills[i]
 document.querySelector('header small').textContent=classes[i].toUpperCase()+' · ЦЕНТР'
}
const classIcons={
 'Музикант':'M9 17V5l12-3v12M9 9l12-3M9 17a3.5 3 0 1 1-7 0 3.5 3 0 1 1 7 0M21 14a3.5 3 0 1 1-7 0 3.5 3 0 1 1 7 0',
 'Стрімер':'M3 5h12v14H3z M15 10l6-4v12l-6-4Z M7 9l4 3-4 3z',
 'Вайбкодер':'M2 4h20v13H2z M8 21h8m-4-4v4M9 8l-3 3 3 3m6-6 3 3-3 3',
 'Класний хлопець':'M2 8h20M3 8l1 7q4 4 7-1l1-5 1 5q3 5 7 1l1-7',
 'Поешник':'M2 9l5-6h10l5 6-10 12z M2 9h20M8 9l4 12 4-12-4-6z',
 'Дотер':'M3 3l18 18M21 3L3 21M3 8V3h5m8 0h5v5M3 16v5h5m8 0h5v-5',
 'Криптовалютник':'M2 17l7-7 4 4 9-10m-7 0h7v7',
 'Аналітик':'M4 20v-6m5 6V9m5 11V5m5 15V2',
 'Фотограф':'M2 7h5l2-3h6l2 3h5v13H2z M16 13a4 4 0 1 1-8 0 4 4 0 0 1 8 0',
 'Художник':'M8 14 20 2l2 2-11 13M8 14q-4 0-5 7 8 0 8-4Z',
 'Синій':'M3 16l8-8 4-1 5-5 2 2-5 5-1 4-8 8z M7 12l5 5',
 'Батя':'M12 2l9 4q0 12-9 16Q3 18 3 6Z M8 12l3 3 5-6'
}
function selectHero(){
 const character=roster[picker.selectedIndex]
 menuPortrait.enter()
 heroName=picker.value
 classes=character.classes
 skills=character.skills
 document.querySelector('#caption').firstChild.data=heroName.toUpperCase()
 const footer=document.querySelector('footer')
 footer.textContent=heroName+footer.textContent.slice(footer.textContent.indexOf('　'))
 const choices=document.querySelector('#choices')
 choices.replaceChildren()
 const slots=character.order||classes.map((_,i)=>i)
 for(const i of slots){
  const btn=document.createElement('button')
  btn.dataset.slot=i;btn.textContent=classes[i];btn.onclick=()=>choose(i)
  btn.insertAdjacentHTML('afterbegin','<svg aria-hidden="true" viewBox="0 0 24 24"><path d="'+classIcons[classes[i]]+'"/></svg>')
  btn.style.setProperty('--color',roster[picker.selectedIndex].colors[i])
  btn.onpointerenter=()=>highlightClass(i)
  btn.onpointerleave=()=>highlightClass(subclass)
  btn.onkeydown=e=>{
   if(!['ArrowLeft','ArrowRight'].includes(e.key))return
   e.preventDefault()
   const next=choices.children[(slots.indexOf(i)+(e.key==='ArrowLeft'?slots.length-1:1))%slots.length]
   next.focus();next.click()
  }
  choices.append(btn)
 }
 choose(slots[0])
}
picker.onchange=selectHero
selectHero()
function menu(open,training=tutorial.active){
 career.flushKills()
 if(open&&career.isGuest)career.guest()
 onlineCity.restart()
 tutorial.reset(!open&&training)
 if(open)document.getElementById('spawnSite').value='market' 
 selecting=open;lobby.hidden=!open;document.body.classList.toggle('selecting',open)
 keys={};hero.rotation.z=0;reset();hero.visible=true;arm.rotation.set(0,0,0,'XYZ');brush.rotation.z=-.42;brush.rotation.x=-.25
 if(open){
  menuPortrait.enter()
  document.exitPointerLock?.()
  for(const raid of cityRaids)raid.sync(null)
  mobs.forEach(m=>m.body.visible=false)
 }else{
  menuPortrait.release()
  sfx.play('shield',.7,.77)
  document.activeElement.blur()
  lockCamera()
 }
}
lobby.onpointermove=e=>{
 const x=e.clientX/innerWidth*2-1,y=e.clientY/innerHeight*2-1
 menuPortrait.target.set(x,y)
 lobby.style.setProperty('--dx',x*6+'px')
 lobby.style.setProperty('--dy',y*6+'px')
}
lobby.onpointerleave=()=>menuPortrait.target.set(0,0)
function preview(t){if(!document.querySelector('#salon[open]'))menuPortrait.draw(t)}
function prepareRun(ready){
 picker.disabled=ready
 lobby.classList.toggle('ready',ready)
 document.querySelector(ready?'#start':'#pickHero').focus({preventScroll:true})
}
document.querySelector('#pickHero').onclick=()=>prepareRun(true)
document.querySelector('#backHero').onclick=()=>prepareRun(false)
document.querySelector('#trainingStart').onclick=()=>menu(false,true)
document.querySelector('#start').onclick=()=>menu(false,false)
mode.onclick=()=>pauseRun()
menu(true)

function cycleHero(delta){
 picker.selectedIndex=(picker.selectedIndex+delta+picker.length)%picker.length
 selectHero()
}
document.querySelector('#heroPrev').onclick=()=>cycleHero(-1)
document.querySelector('#heroNext').onclick=()=>cycleHero(1)
const menuKeys=document.querySelector('#menuKeys')
document.querySelector('#showKeys').onclick=()=>menuKeys.showModal()
document.querySelector('#fullMenu').onclick=async()=>{
 if(document.fullscreenElement)await document.exitFullscreen()
 else await document.documentElement.requestFullscreen()
}
window.addEventListener('keydown',e=>{
 if(lobby.hidden||document.getElementById('entry')||e.defaultPrevented||e.metaKey||e.ctrlKey||e.altKey||document.querySelector('dialog[open]'))return
 if(e.target.matches('select'))return
 if(!lobby.classList.contains('ready')&&['ArrowLeft','ArrowRight'].includes(e.code))cycleHero(e.code==='ArrowLeft'?-1:1)
 else if(!lobby.classList.contains('ready')&&['KeyQ','KeyE'].includes(e.code))choose((subclass+(e.code==='KeyQ'?-1:1)+classes.length)%classes.length)
 else if(e.code==='Escape'&&lobby.classList.contains('ready'))prepareRun(false)
 else if(e.code==='KeyM'&&lobby.classList.contains('ready')){
  const site=document.querySelector('#spawnSite')
  site.focus()
  site.showPicker?.()
 }else if(e.code==='Enter'&&e.target===document.body)document.querySelector(lobby.classList.contains('ready')?'#start':'#pickHero').click()
 else return
 e.preventDefault()
})
