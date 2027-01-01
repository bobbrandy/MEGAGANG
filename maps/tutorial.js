const tutorial=(()=>{
 const card=document.getElementById('lesson')
 const lessons=[
  ['Рух','Пройди 5 м за допомогою WASD або стрілок. Повертай камеру мишею.',5],
  ['Біг','Утримуй лівий Shift і пробіжи 8 м у будь-якому напрямку.',8],
  ['Стрибок','Натисни пробіл, щоб стрибнути. У повітрі можна стрибнути ще раз.'],
  ['Мапа','Натисни M, щоб відкрити мапу, і ще раз, щоб закрити. Синя стрілка показує, де ти.'],
  ['Перший бій','Здолай двох суперників. Підійди ближче й повернися до них обличчям. Герой атакує сам. Тут ти невразливий.']
 ]
 if(touchMode){
  lessons[0][1]='Пройди 5 м лівим джойстиком. Проведи пальцем по сцені, щоб повернути камеру.'
  lessons[1][1]='Відхили джойстик до краю й пробіжи 8 м.'
  lessons[2][1]='Торкнися «Стрибок». У повітрі можна стрибнути ще раз.'
  lessons[3][1]='Торкнися мінімапи праворуч, потім натисни «Закрити».'
 }
 let index=-1,distance=0
 function show(i){
  index=i;distance=0
  card.hidden=i<0
  document.body.classList.toggle('training',i>=0)
  if(i<0)return
  const [title,hint]=lessons[i]
  card.querySelector('small').textContent='НАВЧАННЯ · '+(i+1)+' / '+lessons.length
  card.querySelector('strong').textContent=title
  card.querySelector('p').textContent=i===4&&battle.heroId==='evgeniy'?'Зупинись і повернись до суперників. Аура діє лише попереду.':hint
  card.querySelector('progress').value=i/lessons.length
  if(i===4)battle.wave.count=2
 }
 function step(moved){
  if(index<0||index>=lessons.length)return
  if(index<2){
   if(!battle.dash&&(index===0||keys.ShiftLeft))distance+=moved
   const goal=lessons[index][2]
   card.querySelector('progress').value=(index+Math.min(1,distance/goal))/lessons.length
   if(distance>=goal)show(index+1)
  }else if(index===2&&battle.air>0)show(3)
  else if(index===4){
   const score='Перший бій · '+battle.kills+' / 2'
   const title=card.querySelector('strong')
   if(title.textContent!==score)title.textContent=score
   if(battle.kills>=2){
    index++;card.hidden=true
    pauseRun()
   }
  }
 }
 return {
  get active(){return index>=0},
  get complete(){return index===lessons.length},
  reset(enabled){show(enabled?0:-1)},
  mapClosed(){if(index===3)show(4)},
  step
 }
})()
