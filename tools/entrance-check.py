"""Street views and 1–2 metre approach checks for mapped entrances."""
from pathlib import Path
import tempfile,subprocess,os,shutil,re,json,base64
root=Path(__file__).resolve().parents[1]
chrome=os.environ.get('CHROME') or shutil.which('chromium') or '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
code="""
scene.requestPointerLock=()=>{}
window.requestAnimationFrame=()=>0
const result={}
const snap=(name,c)=>document.body.setAttribute('data-pic-'+name,c.toDataURL('image/jpeg',.91))
hero.visible=false
const w=400,h=240,out=document.createElement('canvas'),ctx=out.getContext('2d')
out.width=4*w;out.height=10*h
renderer.setSize(w,h);camera.aspect=w/h;camera.fov=61;camera.updateProjectionMatrix()
renderer.debug.onShaderError=(gl,p,v,f)=>{throw Error(gl.getShaderInfoLog(v)+gl.getShaderInfoLog(f))}
let count=0
function shot(id,x,z,dx,dz,distance){
 const at=d=>[x+dx*d,z+dz*d]
 const clear=[1,1.3,1.6,2].every(d=>free(...at(d)))
 const [u,v]=at(distance)
 avenue.update(u,v)
 camera.position.set(u,footHeight(u,v)+1.66,v)
 camera.lookAt(x,footHeight(...at(1))+distance*.165+1.5,z)
 followSun(camera.position);sky.position.copy(camera.position)
 renderView()
 const left=count%4*w,top=Math.floor(count/4)*h
 ctx.drawImage(scene,left,top,w,h)
 ctx.fillStyle=clear?'#164034':'#9f3114';ctx.fillRect(left,top,137,23)
 ctx.fillStyle='white';ctx.font='16px monospace';ctx.fillText(id,left+5,top+17)
 result[id]=clear
 count++
}
for(const [id,x,z,a] of [[95928875,701.644,513.113,-1.005],[96712970,940.28,157.46,-Math.PI/2],[98649661,360.156,685.29,2.269]]){
 shot(id,x,z,Math.sin(a),Math.cos(a),13)
}
for(const [id,k,n,height,q] of avenueData.homes){
 const nodes=neighbourhoods[id]?.[6]
 if(!nodes)continue
 let area=0
 for(let j=0;j<q.length;j+=2)area+=q[j]*q[(j+3)%q.length]-q[j+1]*q[(j+2)%q.length]
 for(const j of nodes){
  const x=q[j*2],z=q[j*2+1],dx=q[(2*j+2)%q.length]-x,dz=q[(2*j+3)%q.length]-z
  const factor=Math.sign(area)/Math.hypot(dx,dz)
  shot(id+'-'+j,x,z,dz*factor,-dx*factor,8)
 }
}
snap('entrances',out)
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
 print(len(results),[key for key,v in results.items() if not v],flush=True)
 assert len(results)>=37 and all(results.values())
