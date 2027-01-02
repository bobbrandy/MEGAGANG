(()=>{
 const view=document.getElementById('waitWeb')
 if(matchMedia('(pointer: coarse)').matches||(navigator.maxTouchPoints>0&&matchMedia('(hover: none)').matches)){
  window.phoneTextures=webTextures
 }
 const urls=new Set(window.phoneTextures?Object.values(webTextures):Object.keys(webTextures))
 for(const href of urls){
  const link=document.createElement('link')
  Object.assign(link,{rel:'preload',as:'image',crossOrigin:'anonymous',href})
  document.head.append(link)
 }
 const total=urls.size
 const loaded=new Set()
 const observer=new PerformanceObserver(list=>{
  if(!view.isConnected){observer.disconnect();return}
  for(const entry of list.getEntries())if(entry.name.endsWith('.webp'))loaded.add(entry.name)
  view.textContent=loaded.size<total?'МІСТО ДОБРА · Завантаження міста '+Math.round(100*loaded.size/total)+'%':'МІСТО ДОБРА · Підготовка сцени…'
 })
 observer.observe({type:'resource',buffered:true})
 window.addEventListener('error',e=>{
  if(!view.isConnected)return
  observer.disconnect()
  view.textContent=e.message?.includes('WebGL')?'Для гри увімкни апаратне прискорення та WebGL у браузері.':'Не вдалося завантажити гру. Онови сторінку.'
 },true)
})()

;(()=>{
 const game=document.currentScript.dataset.game
 const queue=Array.from(document.querySelectorAll('meta[name="city-pack"]'),m=>m.content)
 const total=queue.length
 const view=document.getElementById('waitWeb')
 const ready=new Promise(resolve=>document.addEventListener('DOMContentLoaded',resolve,{once:true}))
 window.cityPayload=Object.create(null)
 let count=0
 async function worker(){
  while(queue.length){
   const url=queue.shift()
   const response=await fetch(url)
   if(!response.ok)throw Error('City data '+response.status)
   Object.assign(window.cityPayload,await response.json())
   view.textContent='МІСТО ДОБРА · Дані міста '+(++count)+' / '+total
  }
 }
 Promise.all([ready,worker(),worker()]).then(()=>{
  if(!window.THREE)throw Error('Missing renderer')
  const script=document.createElement('script')
  script.src=game
  document.body.append(script)
 }).catch(error=>{
  queue.length=0
  console.error(error)
  view.textContent='Не вдалося завантажити місто. Перевір з’єднання й онови сторінку.'
 })
})()
