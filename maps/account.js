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
    <small>Один район для всіх героїв. Змінити його не можна. Земляки — союзники, інші райони — PvP.</small>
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
 const legacy=document.createElement('div')
 legacy.innerHTML='<p>Обери рідний район для всіх героїв. Змінити його не можна.</p><button>Підтвердити район</button>'
 const choice=home.cloneNode(true)
 legacy.querySelector('button').before(choice)
 panel.append(legacy)
 legacy.querySelector('button').onclick=()=>{
  if(!user||career.data.home||!validHome(choice.value))return
  career.data.home=choice.value
  career.save()
  label()
  if(entry.isConnected)finishEntry()
 }
 let user=null,dirty=false,saving=false,error=''
 function label(){
  const name=user?.name||'Гість'
  open.textContent='Кабінет　·　'+name+(error?'　⚠':dirty||saving?'　…':'')
  legacy.hidden=!user||!!career.data.home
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
 const prefix='megagang.locked.'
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
 const bytes=new TextEncoder()
 const random=n=>crypto.getRandomValues(new Uint8Array(n))
 async function persist(profile,progress){
  const iv=random(12)
  const cipher=await crypto.subtle.encrypt({name:'AES-GCM',iv},profile.key,bytes.encode(JSON.stringify(progress)))
  const next=JSON.stringify({salt:profile.salt,iv:[...iv],data:[...new Uint8Array(cipher)]})
  await navigator.locks.request(profile.id,()=>{
   if(localStorage.getItem(profile.id)!==profile.record)throw 409
   localStorage.setItem(profile.id,next)
   profile.record=next
  })
 }
 async function localAccount(action,name,password){
  if(action==='logout')return null
  if(!crypto.subtle||!navigator.locks)throw 503
  const id=prefix+name.toLowerCase(),record=localStorage.getItem(id)
  const fresh=!record||record==='pending'
  if(action==='register'&&!fresh)throw 409
  if(action==='login'&&fresh)throw record==='pending'?428:401
  const box=fresh?{salt:[...random(16)]}:JSON.parse(record)
  const base=await crypto.subtle.importKey('raw',bytes.encode(password),'PBKDF2',false,['deriveKey'])
  const key=await crypto.subtle.deriveKey({name:'PBKDF2',salt:new Uint8Array(box.salt),iterations:600000,hash:'SHA-256'},
   base,{name:'AES-GCM',length:256},false,['encrypt','decrypt'])
  const profile={name,id,record,key,salt:box.salt,progress:{}}
  if(fresh){profile.progress.home=home.value;await persist(profile,profile.progress)}
  else{
   try{
    const plain=await crypto.subtle.decrypt({name:'AES-GCM',iv:new Uint8Array(box.iv)},key,new Uint8Array(box.data))
    profile.progress=JSON.parse(new TextDecoder().decode(plain))
   }catch{throw 401}
  }
  return profile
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
    user.version=result.version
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
  form.reset();label()
  choice.value=''
  if(user&&entry.isConnected&&career.data.home)finishEntry()
 }
 async function serverAccount(action,name,password){
  if(action==='logout')return api(action)
  if(action==='login'){
   try{return await api('login',{name,password})}
   catch(code){if(code!==401)throw code}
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
   const result=online?await serverAccount(action,name,password):await localAccount(action,name,password)
   enter(action==='logout'?null:result)
  }catch(code){
   error=({412:'Потрібен код власника сервера.',423:'Реєстрацію закрито.',403:'Акаунт заблоковано.',422:'Обери рідний район для реєстрації.',400:'Перевір нікнейм і довжину пароля.',401:'Невірний нікнейм або пароль.',409:'Цей нікнейм уже зайнятий.',428:'Задай пароль і натисни «Реєстрація».',503:'Для захисту профілю відкрий гру через HTTPS у Chrome.',429:'Забагато спроб. Зачекай хвилину.'})[code]||'Не вдалося відкрити профіль. Спробуй ще раз.'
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
