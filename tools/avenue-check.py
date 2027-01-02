"""Offline smoke test: menu starts, camera, mini-map, unloaded sectors and east boundary."""
from pathlib import Path
import tempfile,subprocess,os,shutil,re,json,base64
root=Path(__file__).resolve().parents[1]
chrome=os.environ.get('CHROME') or shutil.which('chromium') or '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
code="""
scene.requestPointerLock=()=>{}
window.requestAnimationFrame=()=>0
const result={}
const snap=(name,c)=>document.body.setAttribute('data-pic-'+name,c.toDataURL('image/jpeg',.91))
renderer.setSize(1040,624);camera.aspect=1040/624;camera.fov=65;camera.updateProjectionMatrix()
renderer.debug.onShaderError=(gl,p,v,f)=>{throw Error(gl.getShaderInfoLog(v)+gl.getShaderInfoLog(f))}
for(const name of [...Object.keys(avenue.starts),'cityRandom','market']){
 document.getElementById('spawnSite').value=name
 document.querySelector('#start').click();document.querySelector('#weaponPicker [data-weapon]').click()
 const {x,y,z}=hero.position
 result[name]={x,z,y,free:free(x,z),tiles:avenue.loaded.size,active:mobs.filter(m=>m.body.visible).length}
 camera.position.set(x,y+1.66,z);camera.rotation.set(.095,-yaw,0,'YXZ')
 hero.visible=false
 followSun(camera.position);sky.position.copy(camera.position)
 renderView();snap(name,scene)
 renderNav()
 if(name==='levan'){toggleMap(true);snap('map',bigMap)
 const rect=bigMap.getBoundingClientRect()
 const e={clientX:rect.left+.62*rect.width,clientY:rect.top+.64*rect.height,deltaY:-1,preventDefault(){},stopPropagation(){}}
 const before=mapPoint(e)
 bigMap.onwheel(e)
 const after=mapPoint(e)
 if(mapWidth>=fullWidth||Math.hypot(before.x-after.x,before.z-after.z)>.001)throw Error('map zoom')
 toggleMap(false)}
 menu(true)
}
const sample=Array.from({length:250},()=>nextStart(true))
result.distribution=[sample.filter(([x])=>x<0).length,sample.filter(([x,z])=>x>0&&x<1000&&z>0&&z<1000).length,sample.filter(([x])=>x>3000).length]
if(result.distribution.includes(0)||!sample.every(([x,z,h])=>free(x,z)&&Number.isFinite(h)&&Number.isFinite(footHeight(x,z))))throw Error('city start')
result.limit=!free(avenueData.bounds[2]+1,1608)
function walk(a,b){
 const encode=(x,z)=>x+z*16384,seen=new Set(),pending=[]
 const push=(x,z,d)=>{
  const k=encode(x,z)
  if(seen.has(k))return
  seen.add(k)
  const score=Math.round(Math.hypot(b.x-x,b.z-z))
  ;(pending[score]??=[]).push([x,z,d])
 }
 const sx=Math.round(a.x/2)*2,sz=Math.round(a.z/2)*2
 if(!clear(a.x,a.z,sx-a.x,sz-a.z))throw Error('start blocked')
 push(sx,sz,0)
 let cursor=pending.length-1, remaining=1
 while(remaining && seen.size<500000){
  const [x,z,d]=pending[cursor].pop();remaining--
  if(Math.hypot(b.x-x,b.z-z)<2 && clear(x,z,b.x-x,b.z-z))return d
  for(const [u,v] of [[2,0],[-2,0],[0,2],[0,-2]]){
   if(seen.has(encode(x+u,z+v))||!clear(x,z,u,v))continue
   push(x+u,z+v,d+2);remaining++
  }
  cursor=Math.max(0,cursor-2)
  while(!pending[cursor]?.length&&cursor<pending.length)cursor++
 }
 throw Error('Disconnected count='+seen.size+' '+a.x+' to '+b.x)
 function clear(x,z,u,v){
  for(let i=0;i<=5;i++)if(!free(x+u*i/5,z+v*i/5))return false
  return true
 }
}
result.walk=['terminal','rotok','levan','market'].map((a,i)=>walk(result[a],result[['rotok','levan','market','dns'][i]]))
result.links={}
for(const [site,near] of Object.entries({alex:'dns',selection:'alex',grove:'selection',farm:'grove',river:'dns',sand:'market',royal:'sand',tar:'royal',letra:'tar',yarm:'levan',four:'levan',fish:'four',train:'dns'})){
 if(!result[site].free||!result[site].active||!result[site].tiles)throw Error('Invalid start '+site)
 result.links[site]=walk(result[site],result[near])
}
result.footprints=avenueData.homes.length
document.body.setAttribute('data-result',JSON.stringify(result))
"""
source=(root/'maps/center.html').read_text()
with tempfile.TemporaryDirectory() as prof,tempfile.NamedTemporaryFile(mode='w',suffix='.html',dir=root/'maps') as f:
 f.write(source.replace('<meta charset=utf-8>', '<meta charset=utf-8><script>window.onerror=(msg,url,line)=>document.body?.setAttribute("data-error",msg+" @ "+url+" "+line)</script>').replace('loop(0)',"window.addEventListener('load',()=>{try{"+code+"}catch(err){document.body.setAttribute('data-error',err.stack)}})"));f.flush()
 run=subprocess.run([chrome,'--headless','--enable-unsafe-swiftshader','--user-data-dir='+prof,'--virtual-time-budget=2000','--dump-dom',Path(f.name).as_uri()],capture_output=True,timeout=220)
 dom=run.stdout
 if b'data-error="' in dom or b'data-result="' not in dom:raise RuntimeError([re.findall(b'data-error="([^"]*)"',dom),run.stderr[-520:]])
 for name,pic in re.findall(b'data-pic-([a-z]+)="data:image/jpeg;base64,([^"]+)',dom):
  (root/'review'/('avenue-'+name.decode()+'.jpg')).write_bytes(base64.b64decode(pic))
 results=json.loads(re.search(b'data-result="([^"]*)"',dom)[1].replace(b'&quot;',b'"'))
 print(results,flush=True)
 assert results["cityRandom"]["free"] and results["cityRandom"]["active"]>0
 assert results['limit'] and results['market']['x']==794
 for name in ['dns','levan','rotok','terminal']:
  a=results[name]
  assert a['free'] and a['active']>0 and a['tiles']>0 and (a['x']<0 or a['x']>1000)
