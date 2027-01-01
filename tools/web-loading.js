(()=>{
 const view=document.getElementById('waitWeb')
 const total=document.querySelectorAll('link[as=image]').length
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
