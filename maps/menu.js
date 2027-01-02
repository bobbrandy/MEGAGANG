const lobby=document.getElementById('lobby')
let selecting=true,heroName
const picker=document.querySelector('#character')
const heroDefaults={
 evgeniy:['desk','#55FFD1'],
 nikita:['voice','#23E6CE'],
 bogdan:['camera','#B174FF',1],
 bogdanchik:['voice','#39CFFF'],
 yoda:['crypto','#FFD342'],
 yarik:['beer','#FFDE23'],
 maksim:['guitar','#57E5FF'],
 guitarist:['guitar','#E0A569']
}
let runWeapon=null
function startingWeapon(){return runWeapon??heroDefaults[heroIds[picker.selectedIndex]][0]}
function heroStyle(){return heroDefaults[heroIds[picker.selectedIndex]][2]??0}
function showHeroStats(){
 const id=heroIds[picker.selectedIndex],profile=career.data.heroes[id]
 if(!roles.list[id])return
 const level=talents.progress(profile.kills).level,gear=equipmentRoom.stats(profile)
 const [role,stats,record]=document.querySelector('#heroStats').children
 role.textContent=roles.list[id][1]+' · Рівень '+level+' · '+career.balance()
 stats.textContent='ЗД '+equipmentRoom.maxHealth(level,gear)+'　Шкода +'+gear.power+'%　Захист '+gear.guard+'%'
 record.textContent='Здолано '+profile.kills+'　Ватажки '+profile.bosses+'　Рекорд хвиль '+profile.bestWave
}
function selectHero(){
 const id=heroIds[picker.selectedIndex],i=heroStyle()
 const [weapon,color]=heroDefaults[id]
 showHeroStats()
 menuPortrait.enter()
 lobby.style.setProperty('--tone',color)
 menuPortrait.tint(color)
 roles.shape(hero,id)
 heroName=picker.value
 document.querySelector('#caption').firstChild.data=heroName.toUpperCase()
 const footer=document.querySelector('footer')
 footer.textContent=heroName+footer.textContent.slice(footer.textContent.indexOf('　'))
 outfit(i);friendLook(id,i)
 equipmentRoom.wear(career.data.heroes[id])
 lightActor(hero);battle.preview()
 document.querySelector('#weaponInfo').textContent=roles.list[id]?.[2]||arsenal.weapons[weapon][1]
 document.querySelector('header small').textContent=heroName.toUpperCase()+' · ЦЕНТР'
}
const playable=Object.keys(roles.list)
for(const [i,option] of [...picker.options].entries()){
 const role=roles.list[heroIds[i]]
 option.hidden=option.disabled=!role
 if(role)option.text=role[0]
}
function cycleHero(delta){
 if(lobby.classList.contains('ready'))return
 const index=playable.indexOf(heroIds[picker.selectedIndex])
 picker.selectedIndex=heroIds.indexOf(playable[(index+delta+playable.length)%playable.length])
 selectHero()
}
document.querySelectorAll('.heroes button').forEach((btn,i)=>btn.onclick=()=>cycleHero(i?1:-1))
picker.onchange=selectHero
selectHero()
function menu(open,training=tutorial.active){
 atb.reset()
 if(open||training)runWeapon=null
 if(open&&career.isGuest)career.guest()
 onlineCity.restart()
 tutorial.reset(!open&&training)
 if(open)document.getElementById('spawnSite').value='market' 
 selecting=open;lobby.hidden=!open;document.body.classList.toggle('selecting',open)
 keys={};hero.rotation.z=0;reset();hero.visible=true;arm.rotation.set(0,0,0,'XYZ');brush.rotation.z=-.42;brush.rotation.x=-.25
 if(open){
  showHeroStats()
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
 if(!ready)showHeroStats()
 picker.disabled=ready
 lobby.classList.toggle('ready',ready)
 document.querySelector(ready?'#start':'#pickHero').focus({preventScroll:true})
}
document.querySelector('#pickHero').onclick=()=>prepareRun(true)
document.querySelector('#backHero').onclick=()=>prepareRun(false)
document.querySelector('#trainingStart').onclick=()=>menu(false,true)
const weaponPicker=document.createElement('dialog')
weaponPicker.id='weaponPicker'
weaponPicker.setAttribute('aria-labelledby','weaponHeading')
weaponPicker.innerHTML='<small></small><h2 id="weaponHeading">Вибери стартову зброю</h2><div></div><button type="button">‹ Назад</button>'
document.body.append(weaponPicker)
weaponPicker.querySelector('button').onclick=()=>weaponPicker.close()
document.querySelector('#start').onclick=()=>{
 const id=heroIds[picker.selectedIndex]
 const grid=weaponPicker.querySelector('div')
 grid.replaceChildren()
 weaponPicker.querySelector('small').textContent=heroName+' · Вибери одну зброю, щоб почати забіг'
 const first=heroDefaults[id][0]
 // A solo starter must be able to earn the first level without another weapon.
 for(const key of new Set([first,...Object.keys(arsenal.weapons)])){
  const [name,desc,damage]=arsenal.weapons[key]
  if(!damage||!personalWeaponAllowed(key,id))continue
  const button=document.createElement('button')
  button.dataset.weapon=key
  button.innerHTML=battle.icon(key)+'<strong>'+name+'</strong><span>'+desc+'</span>'
  button.onclick=()=>{
   if(!weaponPicker.open)return
   runWeapon=key
   weaponPicker.close()
   menu(false,false)
  }
  grid.append(button)
 }
 weaponPicker.showModal()
 weaponPicker.scrollTop=0
}
mode.onclick=()=>pauseRun()
menu(true)

const menuKeys=document.querySelector('#menuKeys')
document.querySelector('#showKeys').onclick=()=>menuKeys.showModal()
document.querySelector('#fullMenu').onclick=async()=>{
 if(document.fullscreenElement)await document.exitFullscreen()
 else await document.documentElement.requestFullscreen()
}
window.addEventListener('keydown',e=>{
 if(lobby.hidden||document.getElementById('entry')||e.defaultPrevented||e.metaKey||e.ctrlKey||e.altKey||document.querySelector('dialog[open]'))return
 if(e.target.matches('select'))return
 if(e.code==='ArrowLeft'||e.code==='ArrowRight')cycleHero(e.code==='ArrowLeft'?-1:1)
 else if(e.code==='Escape'&&lobby.classList.contains('ready'))prepareRun(false)
 else if(e.code==='KeyM'&&lobby.classList.contains('ready')){
  const site=document.querySelector('#spawnSite')
  site.focus()
  site.showPicker?.()
 }else if(e.code==='Enter'&&e.target===document.body)document.querySelector(lobby.classList.contains('ready')?'#start':'#pickHero').click()
 else return
 e.preventDefault()
})
