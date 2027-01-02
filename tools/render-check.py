"""Measure geometry submitted in WebGL at fixed viewpoints, including shadow passes."""
from pathlib import Path
import tempfile,subprocess,os,shutil,re,json,sys
root=Path(__file__).resolve().parents[1]
chrome=os.environ.get('CHROME') or shutil.which('chromium') or '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
code="""
scene.requestPointerLock=()=>{}
document.querySelector('#start').click();document.querySelector('#weaponPicker [data-weapon]').click()
window.requestAnimationFrame=()=>0
renderer.info.autoReset=false
renderer.setSize(800,500)
camera.aspect=1.6;camera.updateProjectionMatrix()
const audit={}
for(const [name,x,z,a,p] of [['brum',794,106,-.06,-.085],['bridge',260,739,-2.29,.07],['wheel',529,402,2.45,-.31],['campus',420,691,1.73,-.18],['south',535,820,2.8,.04]]){
 hero.position.set(x,footHeight(x,z),z);yaw=a;pitch=p;resetCombat()
 renderer.info.reset()
 loop(last+16)
 const info=renderer.info.render
 audit[name]={calls:info.calls,triangles:info.triangles}
}
document.body.setAttribute('data-audit',JSON.stringify(audit))
"""
source=(root/'maps/center.html').read_text()
if sys.argv[1:]==['before']:
 source=source.replace('const cityTriangleCounts=partitionCity()', 'for(const m of solids){m.castShadow=true;m.receiveShadow=true}')
with tempfile.TemporaryDirectory() as prof,tempfile.NamedTemporaryFile(mode='w',suffix='.html',dir=root/'maps') as f:
 f.write(source.replace('loop(0)',code));f.flush()
 dom=subprocess.check_output([chrome,'--headless','--enable-unsafe-swiftshader','--user-data-dir='+prof,'--virtual-time-budget=1000','--dump-dom',Path(f.name).as_uri()],stderr=subprocess.DEVNULL,timeout=100)
 results=json.loads(re.search(b'data-audit="([^"]+)"',dom)[1].replace(b'&quot;',b'"'))
 print(results)
 assert all(r['triangles']>10000 for r in results.values())
 (root/'review'/('render-'+(sys.argv[1] if len(sys.argv)>1 else 'current')+'.json')).write_text(json.dumps(results,indent=2)+'\n')
