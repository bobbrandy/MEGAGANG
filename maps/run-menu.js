// Pick a road with room for movement, the chase camera and the first wave.
const nextStart=(()=>{
 const key='megagang.recentStarts'
 let recent=[]
 try{
  const saved=JSON.parse(localStorage.getItem(key))
  if(Array.isArray(saved))recent=saved.filter(p=>Array.isArray(p)&&p.length===2&&p.every(Number.isFinite)).slice(0,12)
 }catch{}
 function clear(x,z,dx,dz){
  let h=footHeight(x,z)
  for(let i=-12;i<=20;i++){
   const u=x+i*.5*dx,v=z+i*.5*dz,y=footHeight(u,v)
   if(!free(u,v)||i>-12&&Math.abs(y-h)>.25)return false
   if(Math.abs(i)<=3&&(!free(u-dz*1.6,v+dx*1.6)||!free(u+dz*1.6,v-dx*1.6)))return false
   h=y
  }
  return true
 }
 function remember(x,z,dx,dz){
  recent=[[x,z],...recent.slice(0,11)]
  try{localStorage.setItem(key,JSON.stringify(recent))}catch{}
  return [x,z,Math.atan2(dx,-dz)]
 }
 let streets
 function cityStreet(){
  if(!streets){
   streets=[]
   for(const [width,foot,bridge,q] of avenueData.roads){
    if(foot||bridge||width<4)continue
    for(let i=2;i<q.length;i+=2){
     const x=q[i-2],z=q[i-1],u=q[i]-x,v=q[i+1]-z,len=Math.hypot(u,v)
     if(len<5)continue
     // Keep the odds proportional to street length, including long blocks.
     const n=Math.ceil(len/24)
     for(let j=0;j<n;j++){
      const m=(j+.5)/n,a=x+u*m,b=z+v*m
      if(avenue.covered(a,b))streets.push([a,b,u/len,v/len,len/n])
     }
    }
   }
  }
  for(let i=0;i<96&&streets.length;i++){
   const [a,b,dx,dz,len]=streets[Math.floor(Math.random()*streets.length)]
   const shift=(Math.random()-.5)*len,x=a+dx*shift,z=b+dz*shift
   if(recent.some(([u,v])=>Math.hypot(x-u,z-v)<150))continue
   if(![-30,30].every(u=>[-30,30].every(v=>avenue.covered(x+u,z+v))))continue
   const sign=Math.random()<.5?1:-1
   if(clear(x,z,dx*sign,dz*sign))return remember(x,z,dx*sign,dz*sign)
  }
 }
 return (city=false)=>{
  // The original centre has a separate street network.
  if(city&&Math.random()>=.1){
   const start=cityStreet()
   if(start)return start
  }
  const roads=transport.roads,offset=Math.floor(Math.random()*roads.length)
  for(const gap of [110,45,5])for(let i=0;i<roads.length;i++){
   const {x,z,links}=roads[(offset+i)%roads.length]
   if(links.size<2||x<35||x>965||z<35||z>965||recent.some(([a,b])=>Math.hypot(x-a,z-b)<gap))continue
   const [link]=links,len=Math.hypot(link.x-x,link.z-z)
   if(!len)continue
   const sign=Math.random()<.5?1:-1,dx=sign*(link.x-x)/len,dz=sign*(link.z-z)/len
   if(!clear(x,z,dx,dz))continue
   return remember(x,z,dx,dz)
  }
  return [794,106,-.06]
 }
})()

const runMenu=document.getElementById('runMenu')
const resumeButton=runMenu.querySelector('#resumeRun')
const confirmButton=runMenu.querySelector('#confirmRun')
const autoLabel=document.createElement('label')
autoLabel.id='autoChoice'
autoLabel.innerHTML='<input type="checkbox"> Автовибір із наступного рівня зброї'
resumeButton.before(autoLabel)
const autoChoice=autoLabel.querySelector('input')
let pendingRunAction=null,animationSleeping=false,pausedAt=0,pausedDuration=0
function closeRunMenu(){
 runMenu.close()
 const now=performance.now()
 pausedDuration+=now-pausedAt
 last=now-pausedDuration
 if(animationSleeping){
  animationSleeping=false
  requestAnimationFrame(loop)
 }
}
function pauseRun(action=null){
 if(selecting||expanded)return
 sfx.stop();sfx.play('click',1,.8)
 keys={}
 document.exitPointerLock?.()
 webSetting.style.display=action?"none":"flex";autoLabel.hidden=!!action
 pendingRunAction=action;districtRun.describe()
 const t=Math.floor(battle.elapsed)
 runMenu.querySelector('small').textContent=heroName+' · '+classes[subclass]
 runMenu.querySelector('h2').textContent=action==='restart'?'Почати заново?':action==='leave'?'Вийти із забігу?':'Пауза'
 runMenu.querySelector('p').textContent=action?(tutorial.active||career.isGuest?'Ти втратиш прогрес цього забігу.':'Досвід героя залишиться. Зброя забігу скинеться.'):
  'Рівень героя '+battle.heroLevel+'　·　'+Math.floor(t/60)+':'+String(t%60).padStart(2,'0')+'　·　Здоров’я '+battle.hp
 resumeButton.textContent=action?'Скасувати':'Продовжити'
 confirmButton.hidden=!action
 confirmButton.textContent=action==='restart'?'Почати новий забіг':'До вибору героя'
 runMenu.querySelector('div').hidden=!!action
 if(!runMenu.open){pausedAt=performance.now();runMenu.showModal()}
 if(tutorial.active){
  autoLabel.hidden=true
  runMenu.querySelector('#runStats').hidden=true
  runMenu.querySelector('small').textContent='Навчання · '+heroName
  if(!action)runMenu.querySelector('p').textContent='Тренування можна повторити будь-коли.'
  if(tutorial.complete){
   runMenu.querySelector('h2').textContent='Навчання завершено!'
   runMenu.querySelector('p').textContent='Ти здолав обох суперників. Тепер вибери героя та місце старту для першого забігу.'
   runMenu.querySelector('div').hidden=true
   resumeButton.textContent='До вибору героя'
  }
 }
 resumeButton.focus()
}
function resumeRun(){
 sfx.play('click',1,1.3)
 closeRunMenu()
 if(tutorial.complete){menu(true);return}
 keys={}
 if(!battle.paused)lockCamera()
}
resumeButton.onclick=()=>pendingRunAction?pauseRun():resumeRun()
runMenu.oncancel=e=>{e.preventDefault();resumeButton.click()}
runMenu.querySelector('#restartRun').onclick=()=>pauseRun('restart')
runMenu.querySelector('#leaveRun').onclick=()=>pauseRun('leave')
confirmButton.onclick=()=>{
 closeRunMenu()
 menu(pendingRunAction==='leave')
}
