;(()=>{
 const online=!!document.querySelector('meta[name="megagang-accounts"]')
 const entry=document.querySelector('#entry'),login=document.querySelector('#enterAccount'),guest=document.querySelector('#enterGuest')
 const open=document.createElement('button'),panel=document.createElement('dialog')
 open.id='accountOpen';panel.id='account'
 document.querySelector('#lobby .utilities').prepend(open)
 document.body.append(panel)
 panel.innerHTML=`
  <div class="heading"><h2>Особистий кабінет</h2><button aria-label="Закрити">×</button></div>
  <div role="status"></div>
  <form>
   <label>Нікнейм<input name="nick" autocomplete="username" required minlength="3" maxlength="24" placeholder="3–24 літери, цифри, _ або -"></label>
   ${online?'<label>Пароль<input type="password" name="password" required minlength="10" maxlength="128" placeholder="Щонайменше 10 символів" autocomplete="current-password"></label>':''}
   <nav><button value="login">Увійти</button><button value="register">${online?'Реєстрація':'Створити профіль'}</button></nav>
   <p>${online?'Обліковий запис доступний на інших пристроях.':'Локальні профілі без пароля доступні всім у цьому браузері.'} Новий профіль починає з нуля. Гостьовий прогрес зберігається окремо.</p>
  </form>
  <nav><button id="signOut">Вийти</button><button id="retrySave">Повторити збереження</button></nav>
  <section></section>`
 const get=q=>panel.querySelector(q)
 const form=get('form'),logout=get('#signOut'),retry=get('#retrySave'),status=get('[role=status]')
 const prefix='megagang.profile.',active='megagang.active'
 let user=null,dirty=false,saving=false,error='',selected=0
 function label(){
  const name=user?.name||'Гість'
  open.textContent='Кабінет　·　'+name+(error?'　⚠':dirty||saving?'　…':'')
  form.hidden=!!user
  logout.hidden=!user
  logout.disabled=dirty||saving
  retry.hidden=!dirty||saving
  status.textContent=error||(!career.saved?'Сховище недоступне':name+'　/　'+(dirty||saving?'Зберігаємо…':online&&user?'Збережено на сервері':'У цьому браузері'))
  if(entry.isConnected&&!user&&!error)status.textContent='Увійди або створи профіль'
  status.classList.toggle('warning',!!error||!career.saved)
 }
 function render(){
  label()
  const d=career.data,h=d.heroes[heroIds[selected]]
  const level=career.tier(h.kills)
  const meter=(x,max)=>'<progress value="'+Math.min(x,max)+'" max="'+max+'"></progress>'
  get('section').innerHTML=`
   <h3>Кар’єра　·　${d.silver} од. сміття</h3>
   <p>Здолано ${d.kills} ворогів　·　Ватажків ${d.bosses}　·　Рекорд ${d.best} рів.</p>
   <details><summary>Досягнення　${career.stock.filter(([,k,n])=>d[k]>=n).length} / ${career.stock.length}</summary>
   ${career.stock.map(([name,k,n,,task],i)=>`<article>${d[k]>=n?'★':'☆'} ${name} ${career.has(i)?'· Куплено':''}<span>${task} · ${Math.min(n,d[k])}/${n}</span>${meter(d[k],n)}</article>`).join('')}</details>
   <nav>${Array.from(picker.options,(o,i)=>`<button aria-pressed="${selected===i}">${o.text}</button>`).join('')}</nav>
   <h3>Майстерність ${level}/5　·　+${5*level} здоров’я</h3>
   ${meter(h.kills,125)}
   <p>Здолано ${h.kills} ворогів　·　Ватажків ${h.bosses}　·　Рекорд ${h.best} рів.</p>
   <p>За кожні 25 перемог отримуєш +5 здоров’я та −2% часу перезаряджання екіпірованої зброї. Прогрес зберігається після етапу або поразки. Бонуси діють з наступного забігу.</p>
   <div class="weapons">${Object.entries(h.weapons).filter(([id])=>(id!=='crypto'||heroIds[selected]==='yoda')&&(id!=='desk'||heroIds[selected]==='evgeniy')).sort((a,b)=>b[1]-a[1]).map(([id,x])=>
    `<article>${arsenal.weapons[id][0]}<span>${Math.min(x,125)}/125 · −${career.tier(x)*2}%</span>${meter(x,125)}</article>`).join('')}</div>`
  get('section').querySelectorAll('button').forEach((btn,i)=>btn.onclick=()=>{selected=i;render()})
 }
 open.onclick=()=>{selected=picker.selectedIndex;render();panel.showModal()}
 get('.heading button').onclick=()=>panel.close()
 async function api(action,data={}){
  const res=await fetch('/api/'+action,{method:'POST',headers:{'Content-Type':'application/json'},
   body:JSON.stringify(data),signal:AbortSignal.timeout(10000),keepalive:true})
  if(!res.ok)throw res.status
  return res.json()
 }
 async function flush(){
  if(saving||!dirty)return
  saving=true;error=''
  try{
   while(dirty){
    dirty=false
    const result=await api('save',{name:user.name,version:user.version,progress:career.data})
    user.version=result.version
   }
  }catch(code){
   dirty=true
   error=code===409?'Інший сеанс уже зберіг прогрес. Онови сторінку, щоб завантажити його. Поточні зміни не записано.':
    code===401?'Сеанс завершився. Увійди в цей акаунт в іншій вкладці й повтори збереження.':'Не вдалося зберегти. Перевір з’єднання.'
  }finally{saving=false;label()}
 }
 function save(){dirty=true;flush();label()}
 retry.onclick=flush
 window.addEventListener('beforeunload',event=>{
  if(dirty||saving){event.preventDefault();event.returnValue=true}
 })
 function enter(profile){
  user=profile;error=''
  if(!user)career.local()
  else if(online)career.load(user.progress,save)
  else career.local(prefix+user.name.toLowerCase())
  form.reset();render()
  if(user&&entry.isConnected)finishEntry()
 }
 async function change(action){
  panel.inert=true
  try{
   const name=form.elements.nick.value.trim()
   if(action!=='logout'&&!/^[-_\p{L}\p{N}]{3,24}$/u.test(name))throw 400
   if(online){
    const result=await api(action,action==='logout'?{}:{name,password:form.elements.password.value})
    enter(action==='logout'?null:result)
   }else if(action==='logout'){
    localStorage.removeItem(active);enter(null)
   }else{
    const key=prefix+name.toLowerCase()
    const exists=localStorage.getItem(key)!==null
    if(action==='register'){
     if(exists)throw 409
     localStorage.setItem(key,'{}')
    }else if(!exists)throw 401
    localStorage.setItem(active,name);enter({name})
   }
  }catch(code){
   error=({400:'Перевір нікнейм і довжину пароля.',401:online?'Невірний нікнейм або пароль.':'Профіль не знайдено.',409:'Цей нікнейм уже зайнятий.',429:'Забагато спроб. Зачекай хвилину.'})[code]||'Не вдалося відкрити профіль. Спробуй ще раз.'
   label()
  }finally{panel.inert=false}
 }
 panel.oncancel=e=>{if(panel.inert)e.preventDefault()}
 form.onsubmit=e=>{e.preventDefault();change(e.submitter?.value||'login')}
 logout.onclick=()=>{if(!dirty&&!saving)change('logout')}
 function finishEntry(){
  panel.close()
  panel.classList.remove('signingIn')
  entry.remove()
  document.querySelector('#heroNext').focus({preventScroll:true})
 }
 login.disabled=guest.disabled=false
 guest.onclick=()=>{enter(null);finishEntry()}
 login.onclick=async()=>{
  login.disabled=true
  login.textContent='Перевіряємо профіль…'
  let profile=null
  error=''
  try{
   if(online)profile=await api('session')
   else{
    const name=localStorage.getItem(active)
    if(name&&localStorage.getItem(prefix+name.toLowerCase()))profile={name}
   }
  }catch{error='Не вдалося завантажити профіль. Спробуй ще раз або грай як гість.'}
  if(!entry.isConnected)return
  login.disabled=false
  login.textContent='Увійти в кабінет'
  if(profile){enter(profile);return}
  panel.classList.add('signingIn')
  label()
  panel.showModal()
  form.elements.nick.focus()
 }
})()
