const profileStorage=(()=>{
 const prefix='megagang.locked.'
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
 // IndexedDB preserves the non-extractable CryptoKey without storing a password.
 function active(profile){
  return new Promise((resolve,reject)=>{
   const request=indexedDB.open('megagang.local',1)
   request.onupgradeneeded=()=>request.result.createObjectStore('session')
   request.onerror=()=>reject(request.error)
   request.onsuccess=()=>{
    const db=request.result
    const tx=db.transaction('session',profile===undefined?'readonly':'readwrite')
    const store=tx.objectStore('session')
    const op=profile===undefined?store.get('active'):profile?
     store.put({name:profile.name,key:profile.key,until:Date.now()+30*86400000},'active'):store.delete('active')
    tx.oncomplete=()=>resolve(op.result)
    tx.onabort=()=>reject(tx.error)
    db.close()
   }
  })
 }
 async function resume(){
  const saved=await active()
  if(!saved)return null
  if(saved.until>Date.now())return localAccount('login',saved.name,null,null,saved.key)
  await active(null)
  return null
 }
 async function localAccount(action,name,password,district,savedKey){
  if(action==='logout')return null
  if(!crypto.subtle||!navigator.locks)throw 503
  const id=prefix+name.toLowerCase(),record=localStorage.getItem(id)
  const fresh=!record||record==='pending'
  if(action==='register'&&!fresh)throw 409
  if(action==='login'&&fresh)throw record==='pending'?428:401
  const box=fresh?{salt:[...random(16)]}:JSON.parse(record)
  let key=savedKey
  if(!key){
   const base=await crypto.subtle.importKey('raw',bytes.encode(password),'PBKDF2',false,['deriveKey'])
   key=await crypto.subtle.deriveKey({name:'PBKDF2',salt:new Uint8Array(box.salt),iterations:600000,hash:'SHA-256'},
   base,{name:'AES-GCM',length:256},false,['encrypt','decrypt'])
  }
  const profile={name,id,record,key,salt:box.salt,progress:{}}
  if(fresh){profile.progress.home=district;await persist(profile,profile.progress)}
  else{
   try{
    const plain=await crypto.subtle.decrypt({name:'AES-GCM',iv:new Uint8Array(box.iv)},key,new Uint8Array(box.data))
    profile.progress=JSON.parse(new TextDecoder().decode(plain))
   }catch{throw 401}
  }
  return profile
 }
 const errors={
  missing:'Профілю власника тут немає. Відкрий vukhan.com у тому самому профілі Chrome, де грав раніше.',
  locked:'Збереження знайдено, але відкрити його не вдалося. Перевір старий пароль, розкладку та Caps Lock.',
  cancelled:'Перенесення скасовано. Збереження залишилося у браузері.',
  412:'Потрібен правильний код із файлу owner-code.txt на сервері.',
  413:'Профіль завеликий для перенесення. Копія залишилася у браузері.'
 }
 async function claimOwner(name,password,request){
  let record
  try{record=localStorage.getItem(prefix+name.toLowerCase())}catch{throw 503}
  if(!record||record==='pending')throw 'missing'
  let profile
  try{profile=await localAccount('login',name,password)}
  catch(code){throw code===503?503:'locked'}
  const {progress}=profile
  if(!progress.home)throw 422
  if(!confirm('Перенести збереження '+name+' з цього браузера на сервер гри? Копія залишиться на пристрої.'))throw 'cancelled'
  const invite=prompt('Введи одноразовий код власника сервера з owner-code.txt')
  if(!invite)throw 412
  return request({name,password,home:progress.home,progress,invite:invite.trim(),admin:true},'register')
 }
 return {active,resume,prefix,localAccount,persist,errors,claimOwner}
})()
