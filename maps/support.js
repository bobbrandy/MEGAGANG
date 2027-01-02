function supportChat(box,request){
 box.innerHTML=`<button type="button" hidden>Попередні повідомлення</button>
 <div role="log"></div><small role="alert"></small>
 <form><input aria-label="Повідомлення" placeholder="Написати повідомлення…" maxlength="1000" required autocomplete="off"><button>Надіслати</button></form>`
 const [older,log,error,form]=box.children
 const input=form.elements[0]
 let target,epoch=0,before,last
 async function load(action='read'){
  if(!target||document.hidden&&action==='read')return
  const ticket=++epoch
  try{
   const {messages}=await request({action,target,before,text:action==='send'?input.value:undefined})
   if(ticket!==epoch)return
   error.textContent=''
   if(action==='send')input.value=''
   older.hidden=messages.length<100
   if(messages.at(-1)?.id===last&&last)return
   last=messages.at(-1)?.id
   log.replaceChildren()
   if(!last)log.textContent='Повідомлень ще немає'
   for(const m of messages){
    const row=document.createElement('div'),label=document.createElement('strong')
    label.textContent=(m.staff?'Адміністратор':target)+' · '+new Date(m.sent).toLocaleString('uk-UA',{dateStyle:'short',timeStyle:'short'})
    row.append(label,document.createElement('br'),m.body)
    log.append(row)
   }
   log.scrollTop=log.scrollHeight
   older.onclick=()=>{before=messages[0].id;load()}
  }catch(code){
   if(ticket===epoch)error.textContent=code===429?'Зачекай 30 секунд':code===401?'Увійди знову':'Помилка зв’язку. Спробуй ще раз.'
  }
 }
 const latest=document.createElement('button')
 latest.textContent='До нових'
 older.after(latest)
 latest.hidden=true
 latest.onclick=()=>{before=undefined;latest.hidden=true;load()}
 older.addEventListener('click',()=>latest.hidden=false)
 form.onsubmit=async e=>{
  e.preventDefault()
  if(!input.value.trim()||form.inert)return
  before=undefined;latest.hidden=true
  form.inert=true
  const current=target
  await load('send')
  if(target===current){form.inert=false;input.focus()}
 }
 setInterval(()=>{if(!before&&!form.inert&&box.getClientRects().length)load()},2500)
 return name=>{
  target=name;epoch++;last=before=undefined
  input.value=error.textContent=log.textContent=''
  form.inert=false;older.hidden=latest.hidden=true
  if(target)load()
 }
}
