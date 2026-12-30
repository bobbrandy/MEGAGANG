"""Generate offline street-level contact sheets, without changing the shipped scene."""
from pathlib import Path
import sys,tempfile,subprocess,base64,json,csv,os,shutil,re
root=Path(__file__).resolve().parents[1]
chrome=os.environ.get('CHROME') or shutil.which('chromium') or '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
zones={}
for row in csv.DictReader(open(root/'review/buildings.csv')):
 zones.setdefault(row['zone'],[]).append(int(row['osm']))
# Optional zone arguments produce one indexed camera attempt per footprint.
targets=sys.argv[1:]
assert all(z in zones for z in targets)
code="""
const zones=ZONES
const shots=document.createElement('canvas'),out=shots.getContext('2d')
shots.width=960;shots.height=5*180
const buildings=new Map(),roads=[]
for(const [k,d,,,id] of data){
 const p=d.split(' M')[0].slice(1).split(' ').map(s=>s.split(',').map(Number))
 if(k>=6)buildings.set(id,p)
 if(k>=3&&k<=5)for(let i=1;i<p.length;i++)roads.push([p[i-1],p[i],k])
}
function view(id,yard=false){
 const p=buildings.get(id)
 let best
 const area=p.slice(1).reduce((a,[x,z],i)=>a+p[i][0]*z-p[i][1]*x,0)
 for(let i=1;i<p.length;i++){
  const [a,b]=p[i-1],[u,v]=p[i],l=Math.hypot(u-a,v-b)
  if(l<(yard?.85:3))continue
  const x=(a+u)/2,z=(b+v)/2
  const options=yard?[18,12,8,5.5,3].flatMap(dist=>[0,.65,-.65].map(k=>{
   const nx=x+dist*Math.sign(area)*(v-b)/l+k*dist*(u-a)/l,nz=z-dist*Math.sign(area)*(u-a)/l+k*dist*(v-b)/l
   return [[nx,nz],[nx+.001,nz],0]
  })):roads
  for(const [[r,s],[t,w],k] of options){
   const dx=t-r,dz=w-s,f=Math.min(1,Math.max(0,((x-r)*dx+(z-s)*dz)/(dx*dx+dz*dz)))
   const X=r+dx*f,Z=s+dz*f,d=Math.hypot(X-x,Z-z)
   if(!(d>(yard?2.8:5)&&d<42)||X<3||X>997||Z<3||Z>997)continue
   const dot=Math.sign(area)*((v-b)*(X-x)-(u-a)*(Z-z))/(d*l)
   if(dot<.55)continue
   const score=dot*9+Math.min(l,30)*.28+k-Math.abs(d-17)*.25
   if(best&&score<=best.score)continue
   let clear=true
   for(let h=1;h<=d;h+=1.3){
    const u=x+(X-x)*h/d,v=z+(Z-z)*h/d
    // A sightline can cross the map boundary while the camera remains inside.
    if((u<3||v<3||u>997||v>997)?insideWall(u,v):!free(u,v)){clear=false;break}
   }
   if(clear&&free(X,Z))best={id,X,Z,yard,yaw:Math.atan2(x-X,Z-z),score}
  }
 }
 return best
}
hero.visible=false
camera.aspect=16/9;camera.fov=55;camera.updateProjectionMatrix()
renderer.setSize(640,360)
const results=[]
for(let j=0;j<5;j++){
 const zone='ABCDE'[j]+ROW
 const candidates=(zones[zone]||[]).map(view).filter(Boolean).sort((a,b)=>b.score-a.score)
 const selected=[]
 for(const v of candidates){
  if(selected.length===3)break
  if(selected.some(o=>Math.hypot(o.X-v.X,o.Z-v.Z)<29))continue
  const x=320*selected.length,y=j*180
  selected.push(v);results.push([zone,v.id,v.X,v.Z,v.yaw])
  camera.position.set(v.X,elevation(v.X,v.Z)+1.66,v.Z)
  followSun(camera.position)
  sky.position.copy(camera.position)
  camera.lookAt(v.X+Math.sin(v.yaw)*12,camera.position.y+2,v.Z-Math.cos(v.yaw)*12)
  renderer.render(world,camera)
  out.drawImage(scene,x,y,320,180)
  out.fillStyle='#151924';out.fillRect(x,y,134,18);out.fillStyle='white';out.font='12px monospace'
  out.fillText(zone+'  '+v.id,x+4,y+13)
 }
}
document.body.setAttribute('data-shots',shots.toDataURL('image/jpeg',.91).split(',')[1])
document.body.setAttribute('data-positions',JSON.stringify(results))
"""
if targets:
 code=code[:code.index('for(let j=0;j<5;j++){')]+"""
const zone='ROW'
shots.height=Math.ceil(zones[zone].length/3)*180
renderer.setSize(400,225)
for(const [i,id] of zones[zone].entries()){
 const x=(i%3)*320,y=Math.floor(i/3)*180,v=view(id)||view(id,true)
 if(v){
  camera.position.set(v.X,footHeight(v.X,v.Z)+1.66,v.Z)
  followSun(camera.position)
  sky.position.copy(camera.position)
  camera.lookAt(v.X+Math.sin(v.yaw)*12,camera.position.y+2,v.Z-Math.cos(v.yaw)*12)
  renderer.render(world,camera)
  out.drawImage(scene,x,y,320,180)
 }
 results.push([zone,id,v?.X,v?.Z,v?.yaw,v?(v.yard?'yard':'street'):'no clear view'])
 out.fillStyle='#151924';out.fillRect(x,y,176,18);out.fillStyle='white';out.font='12px monospace'
 out.fillText(zone+' '+id+' '+results.at(-1)[5],x+4,y+13)
}
"""+code[code.index("document.body.setAttribute"):]
html=(root/'maps/center.html').read_text()
with tempfile.TemporaryDirectory() as prof:
 for num in targets or range(1,6):
  with tempfile.NamedTemporaryFile(mode='w',suffix='.html',dir=root/'maps') as f:
   f.write(html.replace('loop(0)',code.replace('ZONES',json.dumps(zones)).replace('ROW',str(num))))
   f.flush()
   dom=subprocess.check_output([chrome,'--headless','--enable-unsafe-swiftshader','--user-data-dir='+prof,'--virtual-time-budget=1000','--dump-dom',Path(f.name).as_uri()],stderr=subprocess.DEVNULL,timeout=90)
   raw=re.search(b'data-shots="([^"]+)"',dom)[1]
   (root/f'review/street-{num}.jpg').write_bytes(base64.b64decode(raw))
   (root/f'review/street-{num}.json').write_bytes(re.search(b'data-positions="([^"]+)"',dom)[1].replace(b'&quot;',b'"'))
