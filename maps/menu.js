const lobby=document.getElementById('lobby')
const nikitaClasses=['Аналітик','Фотограф','Художник']
const nikitaSkills=['Що більше мобів на мапі, то сильніший кожен удар. Максимум +60%.','Що рідше ти атакуєш протягом 3 секунд, то більше шкоди завдаєш у наступні 3 секунди.','Усі атаки завдають на 25% більше шкоди.']
let subclass=0,selecting=true,period=0,attacks=0,bonus=1
const picker=document.querySelector('#character')
let classes,skills,heroName
function choose(i){
 subclass=i;outfit(i);bogdanLook(picker.selectedIndex===1,i);lightActor(hero);battle.preview(i)
 document.querySelectorAll('#choices button').forEach(el=>el.setAttribute('aria-pressed',Number(el.dataset.slot)===i))
 document.querySelector('#skill').textContent=skills[i]
 document.querySelector('header small').textContent=classes[i].toUpperCase()+' · ЦЕНТР'
}
function selectHero(){
 const bogdan=picker.selectedIndex===1
 heroName=picker.value
 classes=bogdan?['Синій','Фотограф','Батя']:nikitaClasses
 skills=bogdan?['Богдан то прискорюється, то сповільнюється. Його хитає, а у ворогів летять пляшки «1715».',nikitaSkills[1],'Коли ворог поруч, дзвінок на 3 секунди захищає від ударів. Перезаряджання триває 12 секунд. У бою допомагає фотоапарат.']:nikitaSkills
 document.querySelector('#caption').firstChild.data=heroName.toUpperCase()
 const footer=document.querySelector('footer')
 footer.textContent=heroName+footer.textContent.slice(footer.textContent.indexOf('　'))
 const choices=document.querySelector('#choices')
 choices.replaceChildren()
 const slots=bogdan?[1,0,2]:[0,1,2]
 for(const i of slots){
  const btn=document.createElement('button')
  btn.dataset.slot=i;btn.textContent=classes[i];btn.onclick=()=>choose(i)
  choices.append(btn)
 }
 choose(slots[0])
}
picker.onchange=selectHero
selectHero()
function menu(open,training=tutorial.active){
 tutorial.reset(!open&&training)
 if(open)document.getElementById('spawnSite').value='market' 
 selecting=open;lobby.hidden=!open;document.body.classList.toggle('selecting',open)
 keys={};hero.rotation.z=0;reset();hero.visible=true;arm.rotation.set(0,0,0,'XYZ');brush.rotation.z=-.42;brush.rotation.x=-.25
 if(open){
  document.exitPointerLock?.()
  mobs.forEach(m=>m.body.visible=false)
 }else{
  sfx.play('shield',.7,.77)
  document.activeElement.blur()
  scene.requestPointerLock?.()?.catch(()=>{})
 }
}
function preview(t){
 const narrow=innerWidth<=740
 hero.rotation.y=3.19+.04*Math.sin(t*.001)
 legs.forEach(l=>l.rotation.x=0)
 brush.rotation.z=-.20;brush.rotation.x=-2.26;arm.rotation.x=.57+.05*Math.sin(t*.002)
 animateStyle(t,false)
 camera.position.set(hero.position.x,hero.position.y+1.6,hero.position.z+(narrow?2.45:1.22))
 camera.lookAt(hero.position.x,hero.position.y+(narrow?.23:1.32),hero.position.z)
 camera.setViewOffset(innerWidth,innerHeight,narrow?0:-innerWidth*.245,0,innerWidth,innerHeight)
 sky.position.copy(camera.position)
 renderView()
 camera.clearViewOffset()
}
document.querySelector('#trainingStart').onclick=()=>menu(false,true)
document.querySelector('#start').onclick=()=>menu(false,false)
mode.onclick=()=>pauseRun()
menu(true)
