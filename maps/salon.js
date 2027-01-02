;(()=>{
 const {paths,colors,nodes,costs,available,spent}=talents
 const icons={
  heart:'M12 21 3 12C-2 5 7 0 12 7c5-7 14-2 9 5Z',
  shield:'M12 2 3 6v5q1 7 9 11 8-4 9-11V6Z M12 6v11',
  cross:'M9 3h6v6h6v6h-6v6H9v-6H3V9h6Z',
  crown:'M3 6l5 5 4-8 4 8 5-5-2 12H5Z M6 21h12',
  blade:'M8 13 18 3l4-1-1 5-10 10M5 11l8 8M9 15l-6 6M2 19l3 3',
  bolt:'M14 2 4 14h7l-1 8 10-13h-7Z',
  target:'M21 12a9 9 0 1 1-18 0 9 9 0 1 1 18 0M12 1v7m0 8v7M1 12h7m8 0h7M11 12h2',
  star:'M12 2l3 7 7 1-5 5 1 7-6-4-6 4 1-7-5-5 7-1Z'
 }
 const dialog=document.createElement('dialog')
 dialog.id='salon'
 dialog.setAttribute('aria-label','Перукарня')
 dialog.innerHTML=`
 <div class="tree">
 <small></small>
 <h2>Таланти</h2><output></output>
 <div class="paths">${paths.map((name,i)=>`<section style="--ink:${colors[i]}">
 <strong>${name}</strong>
 <div class="branches">
 <svg viewBox="0 0 100 100" preserveAspectRatio="none">${['M50 12L24 37','M50 12L76 37','M24 37L50 62','M76 37L50 62','M50 62V88'].map(d=>`<path d="${d}"/>`).join('')}</svg>
 ${nodes.slice(5*i,5*i+5).map(([title,icon],j)=>`<button style="left:${[50,24,76,50,50][j]}%;top:${[12,37,37,62,88][j]}%" title="${title}" aria-label="${title}, ${costs[j]} очк."><svg viewBox="0 0 24 24"><path d="${icons[icon]}"/></svg><sup>${costs[j]}</sup></button>`).join('')}
 </div></section>`).join('')}</div>
 <div class="info" aria-live="polite"></div>
 <div class="controls"><button id="clearCut">Скинути</button><button id="saveCut">Підстригтися</button></div>
 </div>
 <div class="mirror"><canvas></canvas><div><strong></strong><br><input type="range" min="-180" max="180" value="0" aria-label="Кут камери"></div></div>
 <button id="closeCut" aria-label="Закрити">×</button>`
 document.body.append(dialog)
 const get=q=>dialog.querySelector(q)
 const buttons=[...dialog.querySelectorAll('.branches button')]
 const canvas=get('canvas'),turn=get('input')
 let draft,profile,progress,studio,focus=0
 function describe(i){
  focus=i
  const hint=available(draft,i)?(draft.includes(i)?'Натисни ще раз, щоб зняти':'Натисни, щоб приміряти'):'Спершу обери талант вище'
  get('.info').innerHTML=`<strong>${nodes[i][0]} · ${costs[i%5]} очк.</strong>　${hint}<br>Кожен талант додає одну поділку довжини`
 }
 function refresh(){
  const left=progress.level-spent(draft)
  get('output').textContent=left<0?'Бракує очок: '+(-left):'Вільні очки: '+left
  get('small').textContent=heroName.toUpperCase()+'　 /　 РІВЕНЬ '+progress.level+(progress.goal?'　 /　 '+progress.xp+' з '+progress.goal+' XP':'　 /　 MAX')
  get('#saveCut').disabled=left<0
  buttons.forEach((b,i)=>{
   b.setAttribute('aria-pressed',draft.includes(i))
   b.classList.toggle('locked',!available(draft,i))
  })
  dialog.querySelectorAll('section').forEach((el,i)=>{
   const has=n=>draft.includes(i*5+n)
   el.querySelectorAll('.branches>svg path').forEach((p,j)=>p.classList.toggle('lit',[has(1),has(2),has(1)&&has(3),has(2)&&has(3),has(4)][j]))
  })
  get('.mirror strong').textContent=talents.lengths(draft).map((n,i)=>paths[i]+' '+n+'/5').join(' · ')
  studio.dress(draft)
  talents.style(studio.hair,draft,heroIds[picker.selectedIndex])
  describe(focus)
 }
 buttons.forEach((b,i)=>{
  b.onfocus=b.onpointerenter=()=>describe(i)
  b.onclick=()=>{
   describe(i)
   if(!available(draft,i))return
   if(draft.includes(i)){
    draft=draft.filter(n=>n!==i)
    for(const n of [...draft].sort((a,b)=>a-b))if(!available(draft,n))draft=draft.filter(id=>id!==n)
   }else draft.push(i)
   refresh()
  }
 })
 get('#clearCut').onclick=()=>{draft=[];refresh()}
 get('#closeCut').onclick=()=>dialog.close()
 get('#saveCut').onclick=()=>{
  if(spent(draft)>progress.level)return
  profile.talents=[...draft]
  equipmentRoom.wear(profile);career.save()
  if(career.saved)dialog.close()
  else get('.info').textContent='Зміни діють до закриття сторінки. Сховище недоступне.'
 }
 document.querySelector('#salonOpen').onclick=()=>{
  profile=career.data.heroes[heroIds[picker.selectedIndex]]
  progress=talents.progress(profile.kills)
  draft=[...profile.talents];turn.value=0
  studio??=createStudio()
  dialog.showModal();refresh();studio.draw()
 }
 function createStudio(){
  const view=new T.WebGLRenderer({canvas,alpha:true,antialias:true})
  const scene=new T.Scene(),eye=new T.PerspectiveCamera(31,1,.02,14)
  const face=new T.Group(),base=group(face,0,0,0)
  function dress(ids){
   base.clear()
   for(const source of talents.base(heroIds[picker.selectedIndex],heroStyle(),ids,false,false)){
    const copy=source.clone()
    copy.visible=true;base.add(copy)
   }
  }
  const hair=group(face,0,0,0)
  face.visible=true
  const light=new T.DirectionalLight(0xfff0de,2.4),rim=new T.DirectionalLight(0xffbd73,3)
  light.position.set(-2,3,-4);rim.position.set(1,2,2)
  scene.add(light,rim,new T.HemisphereLight(0xfffaff,0x92768a,1.55))
  const animate=buildBarbershop(scene,face)
  let started
  const motion=matchMedia('(prefers-reduced-motion: reduce)')
  let manualUntil=0,previous=0,orbit=0
  turn.oninput=()=>{manualUntil=performance.now()+4500}
  let frame
  dialog.addEventListener('close',()=>{cancelAnimationFrame(frame);started=null})
  function draw(){
   if(!dialog.open)return
   const w=canvas.clientWidth,h=canvas.clientHeight
   if(view.getPixelRatio()!==Math.min(2,devicePixelRatio))view.setPixelRatio(Math.min(2,devicePixelRatio))
   if(canvas.width!==Math.floor(w*view.getPixelRatio())||canvas.height!==Math.floor(h*view.getPixelRatio()))view.setSize(w,h,false)
   if(w>h)eye.setViewOffset(w,h,-.259*w,0,w,h)
   else eye.setViewOffset(w,h*.36,0,0,w,h)
   const now=performance.now()
   if(started==null){started=previous=now;orbit=manualUntil=0}
   const t=(now-started)/1000
   if(!motion.matches&&now>manualUntil)orbit+=(now-previous)*.001
   previous=now
   animate(t,orbit,Number(turn.value)*Math.PI/180,eye)
   view.render(scene,eye)
   frame=requestAnimationFrame(draw)
  }
  return {draw,hair,dress}
 }
})()
