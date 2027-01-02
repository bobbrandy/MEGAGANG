const gameAccount=(()=>{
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
   <label>Пароль<input type="password" name="password" required minlength="10" maxlength="128" placeholder="Щонайменше 10 символів" autocomplete="current-password"></label>
   <label>Рідний район · для реєстрації
    <select name="home"><option value="">Обери район</option></select>
    <small>Один район для всіх героїв. ${online?'Зміна доступна раз на 7 діб.':''} Земляки — союзники, інші райони — PvP.</small>
   </label>
   <nav><button value="login">Увійти</button><button value="register">Реєстрація</button></nav>
  </form>
  <nav><button id="signOut">Вийти</button><button id="retrySave">Повторити збереження</button></nav>`
 const get=q=>panel.querySelector(q)
 const form=get('form'),logout=get('#signOut'),retry=get('#retrySave'),status=get('[role=status]')
 const write=document.createElement('button'),chat=document.createElement('div')
 write.id='writeAdmin'
 const caption='Написати адміністратору'
 write.textContent=caption
 chat.className='support'
 chat.hidden=true
 logout.parentNode.before(write,chat)
 const thread=supportChat(chat,data=>api('support',data))
 write.onclick=()=>{
  chat.hidden=!chat.hidden
  thread(chat.hidden?null:user.name)
  if(!chat.hidden){write.textContent=caption;chat.querySelector('input').focus()}
 }
 async function presence(){
  if(!online||!user)return
  const current=user
  try{
   const {unread}=await api('support',{action:'ping'})
   if(user!==current)return
   write.textContent=caption+(unread?' · '+unread:'')
   open.title=unread?'Нових повідомлень · '+unread:''
   if(unread!==waiting){waiting=unread;label()}
  }catch(code){if(code===401&&current===user)location.reload()}
 }
 let waiting=0
 if(online)setInterval(presence,5000)
 const home=form.elements.home
 for(const [id,title] of Object.entries(homeDistricts))home.add(new Option(title,id))
 const district=document.createElement('div')
 district.innerHTML='<h3>Рідний район</h3><p></p><button>Змінити район</button>'
 const choice=home.cloneNode(true),apply=district.querySelector('button'),hint=district.querySelector('p')
 choice.name='newHome'
 choice.setAttribute('aria-label','Новий рідний район')
 apply.before(choice)
 write.before(district)
 let clockOffset=0
 function syncTime(result){
  if(!online)return
  clockOffset=result.serverTime-Date.now()
  user.homeAvailable=result.homeAvailable
 }
 function districtState(){
  const current=career.data.home
  district.hidden=!user||(!online&&!!current)
  if(district.hidden)return
  const locked=current&&user.homeAvailable>Date.now()+clockOffset
  hint.textContent=locked?'Наступна зміна з '+new Date(user.homeAvailable).toLocaleString('uk-UA')+' за місцевим часом.':
   online?'Район спільний для всіх героїв. Після вибору наступна зміна через 7 діб.':'Обери район для всіх героїв.'
  choice.disabled=!!locked||saving||dirty
  apply.textContent=current?'Змінити район':'Підтвердити район'
  apply.disabled=choice.disabled||!validHome(choice.value)||choice.value===current
 }
 choice.onchange=districtState
 setInterval(()=>{if(panel.open&&user&&choice.disabled)districtState()},1000)
 apply.onclick=async()=>{
  const next=choice.value
  if(!user||apply.disabled||!validHome(next))return
  if(career.data.home&&!confirm('Змінити район на «'+homeDistricts[next]+'» для всіх героїв? Наступна зміна через 7 діб.'))return
  if(!online){
   career.data.home=next;career.save();label()
   if(entry.isConnected)finishEntry()
   return
  }
  panel.inert=true;saving=true;error='';label()
  try{
   const result=await api('save',{name:user.name,version:user.version,changeHome:next})
   user.version=result.version
   syncTime(result)
   career.data.home=next
   if(entry.isConnected)finishEntry()
  }catch(code){
   choice.value=career.data.home||''
   error=({409:'Профіль змінився. Онови сторінку.',412:'Спочатку заверши забіг на всіх пристроях.',423:'Ще не минуло 7 діб. Онови сторінку.'})[code]||'Не вдалося змінити район. Онови сторінку.'
  }finally{saving=false;panel.inert=false;label();if(dirty)flush()}
 }
 let user=null,dirty=false,saving=false,error=''
 function label(){
  const name=user?.name||'Гість'
  open.textContent='Кабінет　·　'+name+(error?'　⚠':dirty||saving?'　…':'')
  districtState()
  form.hidden=!!user
  write.hidden=!online||!user
  if(waiting)open.textContent+=' · +'+waiting
  logout.hidden=!user
  logout.disabled=dirty||saving
  retry.hidden=!dirty||saving
  status.textContent=error||(!career.saved?'Сховище недоступне':dirty||saving?'Зберігаємо…':user?user.name+' · '+(homeDistricts[career.data.home]||'Обери район'):'')
  status.hidden=!status.textContent
  status.classList.toggle('warning',!!error||!career.saved)
 }
 open.onclick=()=>{label();panel.showModal()}
 get('.heading button').onclick=()=>panel.close()
 // Старые профили не имели пароля. Оставляем ник для первой регистрации.
 const {prefix,persist,localAccount}=profileStorage
 if(!online){
  try{
   for(const key of Object.keys(localStorage)){
    if(key.startsWith('megagang.profile.')){
     const id=key.slice('megagang.profile.'.length)
     if(!localStorage.getItem(prefix+id))localStorage.setItem(prefix+id,'pending')
     localStorage.removeItem(key)
    }
   }
   localStorage.removeItem('megagang.active')
  }catch{ /* Доступность хранилища проверяется и при входе. */ }
 }
 async function api(action,data={}){
  if(user)data.session=user.session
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
    if(!online){await persist(user,career.data);continue}
    const result=await api('save',{name:user.name,version:user.version,progress:career.data})
    user.version=result.version;syncTime(result)
   }
  }catch(code){
   dirty=true
   error=code===409?'Інший сеанс уже зберіг прогрес. Онови сторінку, щоб завантажити його. Поточні зміни не записано.':
    code===401?'Сеанс завершився. Увійди в цей акаунт після оновлення сторінки. Зміни не збережено.':'Не вдалося зберегти. Перевір з’єднання.'
  }finally{saving=false;label()}
 }
 function save(){dirty=true;flush();label()}
 retry.onclick=flush
 window.addEventListener('beforeunload',event=>{
  if(dirty||saving){event.preventDefault();event.returnValue=true}
 })
 function enter(profile){
  user=profile;error=''
  waiting=0;chat.hidden=true;thread(null);write.textContent=caption;open.title=''
  presence()
  onlineCity.setProfile(user)
  if(!user)career.guest()
  else career.load(user.progress,save)
  if(user)syncTime(user)
  choice.value=user?career.data.home||'':''
  form.reset();label()
  if(user&&entry.isConnected&&career.data.home)finishEntry()
 }
 async function serverAccount(action,name,password){
  if(action==='logout')return api(action)
  if(action==='login'){
   try{return await api('login',{name,password})}
   catch(code){if(code===428)return profileStorage.claimOwner(name,password,(data,path)=>api(path,data));if(code!==401)throw code}
   let record
   try{record=localStorage.getItem(prefix+name.toLowerCase())}catch{}
   if(!record||record==='pending')throw 401
   const {progress}=await localAccount('login',name,password)
   if(!confirm('Перенести збереження '+name+' з цього браузера на сервер гри? Копія залишиться на пристрої.'))throw 401
   return register(name,password,progress.home||home.value,progress)
  }
  return register(name,password,home.value)
 }
 async function register(name,password,district,progress){
  if(!validHome(district))throw 422
  const data={name,password,home:district,progress}
  try{return await api('register',data)}
  catch(code){
   if(code!==412)throw code
   const invite=prompt('Введи одноразовий код власника сервера')
   if(!invite)throw 412
   return api('register',{...data,invite:invite.trim()})
  }
 }
 async function change(action){
  panel.inert=true
  try{
   const name=form.elements.nick.value.trim()
   if(action!=='logout'&&!/^[-_\p{L}\p{N}]{3,24}$/u.test(name))throw 400
   const password=form.elements.password.value
   if(action!=='logout'&&(password.length<10||password.length>128))throw 400
   if(action==='register'&&!validHome(home.value))throw 422
   const result=online?await serverAccount(action,name,password):await localAccount(action,name,password,home.value)
   enter(action==='logout'?null:result)
  }catch(code){
   error=profileStorage.errors[code]||({412:'Потрібен код власника сервера.',423:'Реєстрацію закрито.',403:'Акаунт заблоковано.',422:'Обери рідний район для реєстрації.',400:'Перевір нікнейм і довжину пароля.',401:'Невірний нікнейм або пароль.',409:'Цей нікнейм уже зайнятий.',428:'Задай пароль і натисни «Реєстрація».',503:'Для захисту профілю відкрий гру через HTTPS у Chrome.',429:'Забагато спроб. Зачекай хвилину.'})[code]||'Не вдалося відкрити профіль. Спробуй ще раз.'
   label()
  }finally{panel.inert=false}
 }
 panel.oncancel=e=>{if(panel.inert)e.preventDefault()}
 const signIn=form.querySelector('[value=login]'),registerButton=form.querySelector('[value=register]')
 function registration(active){
  home.parentElement.style.display=active?'':'none'
  home.disabled=!active
  home.required=active
  if(!active)home.value=''
  signIn.type=active?'button':'submit'
  signIn.textContent=active?'Назад':'Увійти'
  registerButton.type=active?'submit':'button'
  registerButton.textContent=active?'Створити акаунт':'Реєстрація'
  form.elements.password.autocomplete=active?'new-password':'current-password'
 }
 function switchMode(event,active){
  event.preventDefault()
  error='';registration(active);label()
  if(active&&form.elements.nick.value&&form.elements.password.value)home.focus()
  else form.elements.nick.focus()
 }
 registerButton.onclick=e=>{if(home.disabled)switchMode(e,true)}
 signIn.onclick=e=>{if(!home.disabled)switchMode(e,false)}
 form.onreset=()=>registration(false)
 registration(false)
 form.onsubmit=e=>{e.preventDefault();change(home.disabled?'login':'register')}
 logout.onclick=()=>{if(!dirty&&!saving)change('logout')}
 function finishEntry(){
  panel.close()
  panel.classList.remove('signingIn')
  entry.remove()
  document.querySelector('#pickHero,#heroNext')?.focus({preventScroll:true})
 }
 guest.disabled=false
 guest.onclick=()=>{enter(null);finishEntry()}
 login.disabled=false
 panel.onclose=()=>{
  form.reset()
  if(user&&!career.data.home)change('logout')
 }
 login.onclick=()=>{
  error=''
  panel.classList.add('signingIn')
  label()
  panel.showModal()
  form.elements.nick.focus()
 }
 return {get session(){return user?.session}}
})()
