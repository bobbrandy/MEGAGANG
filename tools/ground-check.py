"""Render a frozen view twice to check that hidden terrain details can be omitted."""
from pathlib import Path
import tempfile,subprocess,os,shutil,re,json
root=Path(__file__).resolve().parents[1]/'maps'
chrome=os.environ.get('CHROME') or shutil.which('chromium') or '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
page=(root/'center.html').read_text()
env=(root/'environment.js').read_text().replace('const visible=view.intersectsBox','const visible=window.drawAll||view.intersectsBox')
page=page.replace('<script src="environment.js"></script>','<script>'+env+'</script>')
test="""
window.addEventListener('load',()=>{
 window.requestAnimationFrame=()=>{}
 selecting=false;choose(2);reset()
 renderer.setPixelRatio(1);renderer.setSize(800,500)
 camera.aspect=1.6;camera.updateProjectionMatrix()
 const canvas=document.createElement('canvas'),ctx=canvas.getContext('2d',{willReadFrequently:true})
 canvas.width=800;canvas.height=500
 function sample(all){
  window.drawAll=all
  renderView()
  ctx.drawImage(scene,0,0)
  return ctx.getImageData(0,0,800,500).data
 }
 renderer.info.autoReset=false
 const audit=[]
 for(const [x,z,a] of [[499,452,.4],[499,452,3.54],[515,413,-.52],[794,106,-.06],[529,402,2.45]]){
  hero.position.set(x,footHeight(x,z),z);yaw=a;resetCombat();loop(last+33)
  renderer.info.reset()
  const before=sample(true),all=renderer.info.render.triangles
  renderer.info.reset()
  const after=sample(false),filtered=renderer.info.render.triangles
  let changed=0,peak=0
  for(let i=0;i<before.length;i++){
   const d=Math.abs(before[i]-after[i])
   if(d>2)changed++
   peak=Math.max(peak,d)
  }
  audit.push([x,z,a,changed,peak,all,filtered])
 }
 document.body.setAttribute('data-contact-check',JSON.stringify(audit))
})
"""
with tempfile.TemporaryDirectory() as prof,tempfile.NamedTemporaryFile(mode='w',suffix='.html',dir=root) as f:
 f.write(page.replace('loop(0)',test));f.flush()
 dom=subprocess.check_output([chrome,'--headless','--enable-unsafe-swiftshader','--user-data-dir='+prof,'--virtual-time-budget=2000','--dump-dom',Path(f.name).as_uri()],stderr=subprocess.DEVNULL,timeout=100)
 audit=json.loads(re.search(b'data-contact-check="([^"]+)"',dom)[1])
 print(audit)
 assert 'window.drawAll||view.intersectsBox' in page and len(audit)==5 and all(a[4]==0 and a[5]>a[6]>10000 for a in audit)
