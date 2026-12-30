// Short mono clips are embedded so the file:// edition works offline.
const sfx=(()=>{
 const slider=document.querySelector('#effectsVolume')
 const key='megagang.effects'
 try{slider.value=localStorage.getItem(key)??slider.value}catch{}
 let ctx,master,stride=0,motor=0
 const bank={},playing=new Set()
 function init(){
  if(!ctx){
   const Audio=window.AudioContext||window.webkitAudioContext
   if(!Audio)return
   try{ctx=new Audio({latencyHint:'interactive'})}catch{return}
   master=ctx.createGain()
   master.gain.value=slider.value/100
   master.connect(ctx.destination)
   for(const [name,data] of Object.entries(effectSamples)){
    const bytes=atob(data),buffer=ctx.createBuffer(1,bytes.length/2,22050)
    const out=buffer.getChannelData(0)
    for(let i=0;i<out.length;i++)out[i]=((bytes.charCodeAt(2*i+1)<<24)>>16|bytes.charCodeAt(2*i))/32768
    bank[name]=buffer
   }
   build()
  }
  if(ctx.state!=='running')ctx.resume().catch(()=>{})
 }
 function build(){
  // Layer filtered noise and pitch sweeps into reusable one-shots.
  function cue(name,duration,compose){
   const hz=22050,b=ctx.createBuffer(1,Math.ceil(duration*hz),hz),out=b.getChannelData(0)
   function layer(start,len,amp,from,to=from,noise=false,attack=.004){
    let phase=0,low=0,slow=0
    for(let i=0;i<len*hz;i++){
     const t=i/hz,x=t/len,f=from+(to-from)*x
     phase+=2*Math.PI*f/hz
     low+=Math.min(1,f*4/hz)*(Math.random()*2-1-low)
     slow+=.028*(low-slow)
     const env=Math.min(1,t/attack)*(1-x)**1.6
     out[Math.round(start*hz)+i]+=amp*env*(noise?low-slow:Math.sin(phase))
    }
   }
   const air=(s,d,a,f,g,r)=>layer(s,d,a,f,g,true,r)
   compose(layer,air)
   bank[name]=b
  }
  cue('step',.19,(t,n)=>{t(0,.09,.16,126,56);n(0,.12,.65,980,240);n(.052,.13,.16,3400,700)})
  cue('dash',.32,(t,n)=>{n(0,.31,.85,450,3400,.075);t(0,.21,.13,190,52)})
  cue('jump',.21,(t,n)=>{n(0,.2,.61,1850,420);t(0,.15,.1,93,260)})
  cue('beer',.34,(t,n)=>{n(0,.32,.7,2300,260,.07);t(0,.23,.14,1260);t(.02,.23,.06,2380)})
  cue('mud',.34,(t,n)=>{n(0,.33,.92,1350,320,.06);t(.03,.16,.2,165,61)})
  cue('scoop',.31,(t,n)=>{for(let i=0;i<26;i++)n(i*.009,.07,.22,500+Math.random()*2600,370)})
  cue('paint',.25,(t,n)=>{n(0,.24,.54,5100,720,.055);n(.036,.16,.5,1300,320)})
  cue('splash',.27,(t,n)=>{
   n(0,.16,.55,3500,730);t(0,.1,.3,320,58)
   for(let i=0;i<10;i++)t(.016*i,.09,.09,310+Math.random()*650,120)
  })
  cue('mist',.95,(t,n)=>{n(0,.94,.33,3900,620,.07);for(let i=0;i<16;i++)t(.05*i,.1,.065,180+Math.random()*190,770)})
  cue('bite',.32,(t,n)=>{for(let i=0;i<9;i++)n(.025*i,.1,.25,4000,450);t(.06,.18,.12,240,64)})
  cue('phone',.83,t=>{for(const s of [0,.16,.48,.64])for(const f of [660,880])t(s,.18,.13,f)})
  cue('hurt',.35,(t,n)=>{n(0,.19,.8,1700,180);t(0,.34,.45,140,38)})
  cue('shield',.33,t=>{for(const f of [450,905,1355])t(0,.32,.13,f,f*.96)})
  cue('engine',.63,(t,n)=>{for(const f of [52,104,156])t(0,.62,.085,f,f+3,false,.145);n(0,.62,.45,550,630,.12)})
  cue('door',.48,(t,n)=>{n(0,.46,.38,3400,480,.045);t(.22,.2,.34,110,47);n(.22,.12,.5,1300,300)})
  cue('click',.08,(t,n)=>{n(0,.04,.18,4100,1500);t(0,.074,.15,740,442)})
  cue('xp',.12,t=>t(0,.115,.12,810,1340))
  cue('loss',1,t=>{t(0,.98,.25,220,48);t(.18,.76,.19,164,45)})
  cue('level',.67,t=>[494,740,988].forEach((f,i)=>t(i*.095,.46,.15,f)))
 }
 function play(name,volume=1,pitch=1,delay=0){
  if(!ctx||document.hidden||!bank[name]||!master.gain.value||playing.size>=24)return
  const src=ctx.createBufferSource(),gain=ctx.createGain()
  src.buffer=bank[name]
  src.playbackRate.value=pitch*(.965+Math.random()*.07)
  gain.gain.value=volume
  src.connect(gain).connect(master)
  playing.add(src)
  src.onended=()=>{playing.delete(src);gain.disconnect()}
  src.start(ctx.currentTime+delay)
 }
 function stop(){
  rearSound.pause()
  for(const src of playing)src.stop()
  playing.clear()
  motor=stride=0
 }
 function move(speed,dt){
  if(minibus.riding){
   motor-=dt
   if(motor<=0){const rate=.86+speed*.04;play('engine',.73,rate);motor=.32/rate}
  }else motor=0
  if(transport.locked||battle.air||battle.dash||speed<.1){stride=0;return}
  stride+=speed*dt
  if(stride>=1+speed*.105){stride-=1+speed*.105;play('step',speed>5?.54:.38)}
 }
 function impact(id,distance){
  const v=.88/(1+distance*.062)
  if(id==='beer')play('glass',v)
  else if(id==='voice')play('dash',v*.48,1.8)
  else{
   play('splash',v,id==='mud'?.62:id==='spit'?1.5:1)
   if(id==='nasvay')play('mist',v)
  }
 }
 for(const event of ['pointerdown','keydown','touchend'])addEventListener(event,init,true)
 document.addEventListener('visibilitychange',()=>{if(document.hidden)stop()})
 document.addEventListener('click',e=>{if(e.target.closest('button'))play('click')},true)
 document.addEventListener('change',e=>{if(e.target.matches('select,input'))play('click')})
 slider.oninput=()=>{
  rearSound.volume=.55*slider.value/100
  if(master)master.gain.value=slider.value/100
  try{localStorage.setItem(key,slider.value)}catch{}
 }
 return {play,stop,move,impact}
})()
