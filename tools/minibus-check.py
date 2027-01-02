"""Check minibus travel with normal game time steps on the city map."""
from pathlib import Path
import tempfile,subprocess,os,shutil,re,json
root=Path(__file__).resolve().parents[1]
chrome=os.environ.get('CHROME') or shutil.which('chromium') or '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
code="""
scene.requestPointerLock=()=>{}
document.querySelector('#start').click();document.querySelector('#weaponPicker [data-weapon]').click()
window.requestAnimationFrame=()=>0

renderer.setSize(480,300)
const audit=[],[stops,lines]=minibusData,player=hero.position
const key=code=>onkeydown({code,repeat:false})
try{
 reset()
 key('KeyM')
 for(const button of document.querySelectorAll('#busFilter button'))button.click()
 document.querySelector('#nearestBus').click()
 if(!pin)throw Error('nearest stop')
 key('KeyM')
 for(const [number,[ids,idx,path]] of Object.entries(lines)){
  for(const id of ids){
   const [name,x,z]=stops[id]
   if(!free(x,z))audit.push(['blocked stop',name])
   player.set(x,footHeight(x,z),z);transport.step(.01)
   if(!document.querySelector('#busNotice').textContent.includes('Сісти'))throw Error(name)
  }
  for(const dir of [1,-1]){
   const [name,x,z]=stops[ids.at(dir===1?0:-1)]
   const [end,u,v]=stops[ids.at(dir===1?-1:0)]
   transport.reset()
   player.set(x,footHeight(x,z),z);transport.step(.01)
   for(let j=0;j<6&&!document.querySelector('#busNotice').textContent.includes('№ '+number+' → '+end);j++){
    key('KeyG');transport.step(.01)
   }
   key('KeyF')
   if(!transport.riding||!transport.locked)throw Error('boarding '+name)
   let blocked=0,first=[],frames=0
   for(;frames<20000&&transport.riding;frames++){
    transport.step(.05)
    if(!free(player.x,player.z)){blocked++;if(first.length<4)first.push([player.x,player.z])}
   }
   if(transport.locked||Math.hypot(player.x-u,player.z-v)>30||!free(player.x,player.z))throw Error('arrival '+end+' '+JSON.stringify(player))
   audit.push([number,dir,frames,blocked,first])
   transport.reset();player.set(x,footHeight(x,z),z);transport.step(.01);key('KeyF')
   for(let i=0;i<110;i++)transport.step(.05)
   const prev=player.clone()
   key('KeyF')
   if(transport.locked||!free(player.x,player.z)||player.distanceTo(prev)>6||Math.hypot(player.x-x,player.z-z)<12)throw Error('exit '+name)
  }
 }
}catch(error){audit.push(String(error))}
document.body.setAttribute('data-audit',JSON.stringify(audit))
"""
source=(root/'maps/center.html').read_text()
with tempfile.TemporaryDirectory() as prof,tempfile.NamedTemporaryFile(mode='w',suffix='.html',dir=root/'maps') as f:
 f.write(source.replace('loop(0)',code));f.flush()
 dom=subprocess.check_output([chrome,'--headless','--enable-unsafe-swiftshader','--user-data-dir='+prof,'--virtual-time-budget=1000','--dump-dom',Path(f.name).as_uri()],stderr=subprocess.DEVNULL,timeout=100)
 results=json.loads(re.search(b'data-audit="([^"]+)"',dom)[1].replace(b'&quot;',b'"'))
 print(results)

 assert len(results)==6 and all(len(row)==5 and row[3]==0 for row in results)
