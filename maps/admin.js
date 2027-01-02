const el=id=>document.getElementById(id)
const notice=el('notice'),login=el('login'),registration=el('registration'),chat=document.querySelector('.support')
let session,players=[],selected,loading=false
async function api(data,path='admin'){
 const res=await fetch('/api/'+path,{method:'POST',headers:{'Content-Type':'application/json'},
  body:JSON.stringify({...data,session}),signal:AbortSignal.timeout(8000)})
 if(!res.ok)throw res.status
 return res.json()
}
const thread=supportChat(chat,api)
function fail(code){
 notice.textContent=profileStorage.errors[code]||({400:'Перевір нікнейм та пароль (10–128 символів)',401:'Невірний нікнейм або пароль',422:'У профілі не обрано район',503:'Перевір доступ браузера до сховища',403:'Немає доступу',409:'Забіг уже завершено',429:'Забагато спроб'})[code]||'Дані не оновлено. Перевір з’єднання.'
 if(session&&code===401)location.reload()
}
login.onsubmit=async e=>{
 e.preventDefault()
 try{
  const name=login.elements.nick.value.trim(),password=login.elements.password.value
  let result
  try{result=await api({name,password,admin:true},'login')}
  catch(code){
   if(code!==428)throw code
   result=await profileStorage.claimOwner(name,password,api)
  }
  session=result.session
  login.reset();login.hidden=true
  el('board').hidden=el('exit').hidden=registration.hidden=false
  await refresh()
 }catch(code){fail(code)}
}
el('exit').onclick=async()=>{
 try{await api({},'logout');location.reload()}catch(code){fail(code)}
}
function button(parent,text,click,pressed){
 const b=document.createElement('button')
 b.textContent=text;b.onclick=click
 if(pressed!==undefined)b.setAttribute('aria-pressed',String(pressed))
 parent.append(b)
 return b
}
async function control(action,p,question,run){
 if(!confirm(question+'?'))return
 try{
  await api({action,target:p?.id,run,enabled:action==='godMode'?!p.godMode:undefined})
  await refresh()
 }catch(code){fail(code)}
}
function choose(p){
 if(selected!==p.id){
  selected=p.id
  el('who').textContent='Листування · '+p.name
  chat.hidden=false
  thread(p.id)
 }
 render()
}
function render(){
 const list=el('players'),city=el('city'),info=el('info')
 const scroll=list.scrollTop
 list.replaceChildren();city.replaceChildren();info.replaceChildren()
 const online=players.filter(p=>p.online).length
 el('stats').textContent='Онлайн '+online+' / '+players.length+'　·　У грі '+players.filter(p=>p.runs.length).length
 for(const p of players){
  const active=p.id===selected
  if(p.id.includes(el('filter').value.trim().toLowerCase())){
   const state=p.banned?'Бан':p.runs.length?'У грі':p.online?'Меню':'Офлайн'
   button(list,p.name+' · '+state+(p.godMode?' · Безсмертя':'')+(p.unread?'　+'+p.unread:''),()=>choose(p),active)
  }
  if(active){
   const h=document.createElement('h3')
   h.textContent=p.name
   info.append(h)
   const mode=p.godMode?'Вимкнути безсмертя та вбивство з одного удару':'Увімкнути безсмертя та вбивство з одного удару'
   button(info,'Безсмертя й один удар · '+(p.godMode?'увімкнено':'вимкнено'),()=>control('godMode',p,mode+' для '+p.name),p.godMode)
   if(!p.self){
    const label=p.banned?'Розбанити':'Забанити'
    button(info,label,()=>control(p.banned?'unban':'ban',p,label+' '+p.name))
   }
  }
  for(const r of p.runs){
   const hp=(r.maxHp?r.hp+'/'+r.maxHp:Math.round(r.life*100)+'%')+' HP'
   const marker=button(city,p.name+' · '+hp,()=>choose(p),active)
   const clamp=n=>Math.min(96,Math.max(4,n))+'%'
   marker.style.left=clamp((r.x+6400)/152)
   marker.style.top=clamp((r.z+6600)/114)
   if(active){
    const row=document.createElement('div')
    row.className='row'
    row.textContent=hp+'　 X '+Math.round(r.x)+' / Z '+Math.round(r.z)+(r.paused?' · Пауза':'')
    button(row,'Убити',()=>control('kill',p,'Завершити забіг '+p.name,r.id))
    info.append(row)
   }
  }
 }
 list.scrollTop=scroll
}
el('filter').oninput=render
async function refresh(){
 if(!session||loading||document.hidden)return
 loading=true
 try{
  const result=await api({action:'list'})
  players=result.players.sort((a,b)=>b.unread-a.unread||b.online-a.online||b.latest-a.latest)
  registration.textContent=result.closed?'Відкрити реєстрацію':'Закрити реєстрацію'
  registration.onclick=()=>control(result.closed?'open':'close',null,registration.textContent)
  notice.textContent=''
  render()
 }catch(code){fail(code)}finally{loading=false}
}
setInterval(refresh,2000)
document.addEventListener('visibilitychange',refresh)
