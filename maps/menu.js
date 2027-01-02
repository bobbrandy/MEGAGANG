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
function startingWeapon(){return heroDefaults[heroIds[picker.selectedIndex]][0]}
function heroStyle(){return heroDefaults[heroIds[picker.selectedIndex]][2]??0}
function selectHero(){
 const id=heroIds[picker.selectedIndex],i=heroStyle()
 const [weapon,color]=heroDefaults[id]
 menuPortrait.enter()
 lobby.style.setProperty('--tone',color)
 menuPortrait.tint(color)
 heroName=picker.value
 document.querySelector('#caption').firstChild.data=heroName.toUpperCase()
 const footer=document.querySelector('footer')
 footer.textContent=heroName+footer.textContent.slice(footer.textContent.indexOf('　'))
 outfit(i);bogdanLook(id==='bogdan',i);friendLook(id,i)
 equipmentRoom.wear(career.data.heroes[id])
 lightActor(hero);battle.preview()
 document.querySelector('#starter').textContent=arsenal.weapons[weapon][0]
 document.querySelector('#weaponInfo').textContent=arsenal.weapons[weapon][1]
 document.querySelector('header small').textContent=heroName.toUpperCase()+' · ЦЕНТР'
}
// Keep save and network indices stable while the roster is temporarily closed.
for(const option of picker.options)option.hidden=option.disabled=!option.defaultSelected
picker.onchange=selectHero
selectHero()
function menu(open,training=tutorial.active){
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
 lobby.classList.toggle('ready',ready)
 document.querySelector(ready?'#start':'#pickHero').focus({preventScroll:true})
}
document.querySelector('#pickHero').onclick=()=>prepareRun(true)
document.querySelector('#backHero').onclick=()=>prepareRun(false)
document.querySelector('#trainingStart').onclick=()=>menu(false,true)
document.querySelector('#start').onclick=()=>menu(false,false)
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
 if(e.code==='Escape'&&lobby.classList.contains('ready'))prepareRun(false)
 else if(e.code==='KeyM'&&lobby.classList.contains('ready')){
  const site=document.querySelector('#spawnSite')
  site.focus()
  site.showPicker?.()
 }else if(e.code==='Enter'&&e.target===document.body)document.querySelector(lobby.classList.contains('ready')?'#start':'#pickHero').click()
 else return
 e.preventDefault()
})
