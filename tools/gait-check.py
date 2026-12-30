"""Measure planted ankle drift during straight pursuit on the centre map."""
from pathlib import Path
import tempfile,subprocess,os,shutil,re,json
root=Path(__file__).resolve().parents[1]
chrome=os.environ.get('CHROME') or shutil.which('chromium') or '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
maps=root/'maps'
code="""
window.addEventListener('load',()=>{
 window.requestAnimationFrame=()=>{}
 selecting=false;choose(0);reset()
 const p=hero.position,results=[]
for(let j=0;j<8;j++){
 const actor=j===7?leader:mobs[j%5],speed=[1.35,1.65,1.95,2.25,2.55,2.85,3.6,3.65][j]
 actor.body.visible=true;actor.body.rotation.y=.0;actor.motion=1
 const dt=1/60,dz=speed*dt
 let last=[],errors=[]
 for(let k=0;k<110;k++){
  actor.body.position.set(p.x,p.y+.9*actor.body.scale.y,p.z-3+k*dz)
  actor.walk(dt,true,Infinity,8,speed)
  actor.soles.forEach((foot,l)=>{
   const f=foot.getWorldPosition(new V())
   if(k>20&&last[l]&&Math.abs(foot.userData.pitch)<.08&&Math.abs(f.y-last[l].y)<.003)errors.push(Math.abs(f.z-last[l].z)/dz)
   last[l]=f
  })
 }
 results.push([speed,errors.length,errors.sort((a,b)=>a-b)[Math.floor(errors.length*.5)]])
 actor.body.visible=false
}
// Visual turning must settle on the travel axis, including wall slides.
for(const [speed,heading,desired] of [[3.8,0,0],[6.8,0,0],[3.8,Math.PI,Math.PI],
 [6.8,Math.PI/2,Math.PI/2],[3.8,-Math.PI/2,-Math.PI/2],[2.687,0,.785]]){
 const dt=1/60,d=speed*dt,x=p.x,z=p.z,dx=-Math.sin(heading)*d,dz=-Math.cos(heading)*d
 resetFacing()
 hero.rotation.y=desired
 let last=[],errors=[]
 for(let k=0;k<110;k++){
  p.set(x+dx*k,p.y,z+dz*k)
  p.y=footHeight(p.x,p.z)
  steerBody(dt,true,dx,dz)
  animateStyle(k*dt*1000,true,dt,speed)
  ankles.forEach((foot,l)=>{
   const f=foot.getWorldPosition(new V())
   if(k>24&&last[l]&&Math.abs(foot.userData.pitch)<.08&&Math.abs(f.y-last[l].y)<.003)
    errors.push(Math.hypot(f.z-last[l].z,f.x-last[l].x)/d)
   last[l]=f
  })
 }
 results.push([speed,errors.length,errors.sort((a,b)=>a-b)[Math.floor(errors.length*.5)]])
 p.set(x,footHeight(x,z),z)
}
document.body.setAttribute('data-slip',JSON.stringify(results))
})
"""
with tempfile.TemporaryDirectory() as prof,tempfile.NamedTemporaryFile(mode='w',suffix='.html',dir=maps) as f:
    f.write((maps/'center.html').read_text().replace('loop(0)',code))
    f.flush()
    dom=subprocess.check_output([chrome,'--headless','--enable-unsafe-swiftshader',
        '--user-data-dir='+prof,'--virtual-time-budget=2000','--dump-dom',Path(f.name).as_uri()],timeout=90)
    rows=json.loads(re.search(rb'data-slip="([^"]+)"',dom).group(1))
    assert len(rows)==14
    for speed,count,ratio in rows:
        print(f'{speed} m/s, {count} samples, median drift {ratio:.2%}')
    assert all(n>=8 and r<.03 for _,n,r in rows)
