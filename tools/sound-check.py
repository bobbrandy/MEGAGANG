"""Run each weapon against a stationary target and inspect actual Web Audio buffers."""
import json, os, re, shutil, subprocess, tempfile
from pathlib import Path
root = Path(__file__).resolve().parents[1]
chrome = os.getenv('CHROME') or shutil.which('chromium') or '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
test = """
scene.requestPointerLock=()=>{}
window.requestAnimationFrame=()=>0
const result={}, starts=[]
const original=AudioBufferSourceNode.prototype.start
AudioBufferSourceNode.prototype.start=function(...args){
 const samples=this.buffer.getChannelData(0)
 if(!samples.some(x=>Math.abs(x)>.01)||!samples.every(Number.isFinite))throw Error('invalid audio')
 starts.push(this.buffer.length)
 return original.apply(this,args)
}
const silent=!!document.querySelector('script[src="silent.js"]')
if(silent)HTMLMediaElement.prototype.play=function(){throw Error('unexpected media playback')}
window.dispatchEvent(new Event('pointerdown'))
const volume=document.getElementById('effectsVolume')
if(silent&&volume)throw Error('unexpected volume control')
if(!silent){volume.value=65;volume.oninput()}
for(const id of Object.keys(arsenal.weapons)){
 menu(false,false)
 const p=hero.position,m=mobs[0]
 for(const other of mobs){other.body.visible=false;other.delay=999}
 hero.rotation.y=0;m.body.visible=true;m.hp=1000;battle.immune=99
 battle.items=[{id,time:0,rank:1,bar:document.createElement('i')}]
 starts.length=0
 for(let k=0;k<Math.ceil(actionTimes[id][1]*20)+5;k++){
  m.body.position.set(p.x,p.y+.9,p.z+(id==='shawarma'?3:-3))
  combat(.05)
 }
 result[id]=starts.slice()
 if(silent?starts.length:!starts.length)throw Error('unexpected audio state '+id)
}
if(!silent){volume.value=0;volume.oninput()}
starts.length=0;sfx.play('camera')
if(starts.length||rearSound.volume)throw Error('mute')
document.body.dataset.sound=JSON.stringify(result)
"""
source=(root/'maps/center.html').read_text()
with tempfile.TemporaryDirectory() as profile,tempfile.NamedTemporaryFile(mode='w',suffix='.html',dir=root/'maps') as page:
    page.write(source.replace('loop(0)',"try{"+test+"}catch(e){document.body.dataset.failure=e.stack}"))
    page.flush()
    dom=subprocess.check_output([chrome,'--headless','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required','--user-data-dir='+profile,'--virtual-time-budget=1000','--dump-dom',Path(page.name).as_uri()],stderr=subprocess.DEVNULL,timeout=100)
    error=re.search(b'data-failure="([^"]+)"',dom)
    if error:raise RuntimeError(error[1].decode())
    print(json.loads(re.search(b'data-sound="([^"]+)"',dom)[1].replace(b'&quot;',b'"')))
