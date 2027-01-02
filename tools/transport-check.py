"""Verify that city transport never starts a ride or deploys enemies without input."""
from pathlib import Path
import tempfile,subprocess,os,shutil,re,json
root=Path(__file__).resolve().parents[1]
chrome=os.environ.get('CHROME') or shutil.which('chromium') or '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
code="""
scene.requestPointerLock=()=>{}
document.querySelector('#start').click();document.querySelector('#weaponPicker [data-weapon]').click()
window.requestAnimationFrame=()=>0

renderer.setSize(480,300)
const audit=[]
for(const [x,z] of [[794,106],[260,739],[529,402],[420,691],[535,820]]){
 reset();hero.position.set(x,footHeight(x,z),z)
 const start=hero.position.clone(),count=mobs.length
 for(let i=0;i<20*620;i++){
  transport.step(.05)
  if(transport.locked||transport.riding||!hero.position.equals(start)||mobs.length!==count)
   throw Error('Unexpected transport event at '+[x,z,i])
 }
 audit.push([x,z,count])
}
const [x,z]=nextStart()
if(!free(x,z))throw Error('Blocked random spawn')
document.body.setAttribute('data-audit',JSON.stringify(audit))
"""
source=(root/'maps/center.html').read_text()
with tempfile.TemporaryDirectory() as prof,tempfile.NamedTemporaryFile(mode='w',suffix='.html',dir=root/'maps') as f:
 f.write(source.replace('loop(0)',code));f.flush()
 dom=subprocess.check_output([chrome,'--headless','--enable-unsafe-swiftshader','--user-data-dir='+prof,'--virtual-time-budget=1000','--dump-dom',Path(f.name).as_uri()],stderr=subprocess.DEVNULL,timeout=100)
 results=json.loads(re.search(b'data-audit="([^"]+)"',dom)[1].replace(b'&quot;',b'"'))
 print(results)

 assert len(results)==5 and all(row[2]==results[0][2] for row in results)
