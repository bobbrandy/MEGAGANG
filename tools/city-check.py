"""Measure the local web build in Chrome. Run after build-web.py and serve on port 18791."""
import csv,math,os,sys
from pathlib import Path
from playwright.sync_api import sync_playwright

locations = [(794, 106, -.16), (511, 543, 0), (529, 402, 2.45), (3453, 1336, .24), (794, 106, -.16)]
if '--districts' in sys.argv:
    locations[-1:-1] = [(308, -1555, -.45), (3152, 662, -.2), (143, -1426, -1), (949, -768, .23),
                        (-740, 1142, -.8), (-790, 1090, -.8), (672, 1360, -.46),
                        (3576, 1363, 2.2), (-916, -1312, -2.35), (-3216, -3812, 2.56), (-1179, -1707, .67), (-2460, -2819, -2.85), (-2636, -2400, -1.9), (-1425, -1414, 2.1), (-1400, -1730, -.9), (2887, 377, -2.3), (1607, 2788, -2.8), (4508, 1707, -1.6), (4492, 1686, -1.57), (4488, 1730, .8), (4524, 1685, 1.6), (3809, 1456, .7), (4406, 1589, 1.0), (4421, 1584, 1.38), (6308, 1572, 2.88), (3149, 322, -1.62)]
views=[]
if '--facades' in sys.argv or '--outer' in sys.argv:
    filename='outer-levels.csv' if '--outer' in sys.argv else 'facade-views.csv'
    with (Path(__file__).resolve().parents[1]/'survey'/filename).open() as f:
        views=list(csv.DictReader(f))
    if '--osm' in sys.argv:
        selected=set(sys.argv[sys.argv.index('--osm')+1].split(','))
        views=[view for view in views if view['osm'] in selected]
        assert selected=={view['osm'] for view in views}
    assert views
    locations=[]
    for view in views:
        x,z,u,v=(float(view[key]) for key in ('x','z','target_x','target_z'))
        # The chase camera sits behind the player at (-sin(yaw), cos(yaw)).
        locations.append((x,z,math.atan2(u-x,z-v)))
sample = """async ([x,z,a])=>{
 hero.position.set(x,footHeight(x,z),z)
 yaw=a
 keys={}
 resetCombat()
 const times=[]
 let calls=0,t=performance.now(),tri=0
 for(let i=-45;i<180;i++){
  battle.hp=100
  if(battle.paused)battle.key({key:'1'})
  renderer.info.reset()
  await new Promise(requestAnimationFrame)
  const n=performance.now()
  if(i>=0){
   times.push(n-t)
   calls+=renderer.info.render.calls
   tri+=renderer.info.render.triangles
  }
  t=n
 }
 times.sort((a,b)=>a-b)
 return {x,fps:180000/times.reduce((a,b)=>a+b),p95:times[170],max:times[179],
  over50:times.filter(t=>t>50).length,calls:calls/180,tri:tri/180,
  heap:performance.memory.usedJSHeapSize,width:scene.width}
}"""
with sync_playwright() as pw:
    browser = pw.chromium.launch(channel='chrome', args=['--enable-gpu', '--enable-precise-memory-info'])
    tab = browser.new_page(viewport={'width': 1152, 'height': 720})
    errors = []
    tab.on('pageerror', lambda e: errors.append(str(e)))
    tab.on('console', lambda m: errors.append(m.text) if m.type == 'error' else None)
    tab.goto(os.environ.get('CITY_CHECK_URL', 'http://127.0.0.1:18791/'), timeout=90000)
    tab.wait_for_selector('#waitWeb', state='detached', timeout=90000)
    print(tab.evaluate("""()=>{
     const gl=renderer.getContext()
     return [performance.now(),performance.memory.usedJSHeapSize,
       gl.getParameter(gl.getExtension('WEBGL_debug_renderer_info').UNMASKED_RENDERER_WEBGL)]
    }"""))
    tab.evaluate("""()=>{
     scene.requestPointerLock=()=>{}
     document.querySelector('#enterGuest').click()
     document.querySelector('#spawnSite').value='market'
     let seed=123456
     Math.random=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296)
     menu(false,false)
     renderer.info.autoReset=false
    }""")
    if views and any(row['osm'] in ('1058023684','1058023685') for row in views):
        assert tab.evaluate('''()=>{
          for(const [x,z,dx,dz,n] of [[356.69,580.42,26.4,-18.51,9],[420.7,527.21,-37.71,29.5,13]]){
            const f=parkFrame(x,z,-Math.atan2(dz,dx))
            for(let j=0;j<n;j++){
              const t=(j+.5)*Math.hypot(dx,dz)/n
              if(free(...f.at(t,-.6)))return false
              for(let d=.95;d<=2.1;d+=.1)if(!free(...f.at(t,d)))return false
            }
          }
          return true
        }'''), 'Museum garage doors and aprons'
    if views and any(row['osm']=='98649872' for row in views):
        assert tab.evaluate('''()=>{
          const f=parkFrame(375.29,601.92,museumHomeAngle)
          for(const t of [9.8,20.9]){
            for(let d=1.15;d<=5.27;d+=.1)if(!free(...f.at(t,d)))return false
            for(let j=0;j<=60;j++)if(!free(...f.at(t+(15.3-t)*j/60,5.27+2.86*j/60)))return false
            if(free(...f.at(t,8.5)))return false
          }
          return free(...f.at(15.3,8.5))
        }'''), 'Museum neighbour entrances and fence'
    if views and any(row['osm'] in ('131542628','131542630','131542631','141244579') for row in views):
        assert tab.evaluate("""()=>{
          for(const [x,z,a,b] of [[552.3,715.25,-.876216,.481919],[529.15,674.69,-.684586,.728932],
                                  [578.25,764.605,-.973128,.230265],[583.6,631.58,-.869956,.49313]]){
            const clear=(t,d)=>free(x+a*d-b*t,z+b*d+a*t)
            for(const t of [-1,0,1])for(let j=9;j<=65;j++)if(!clear(t,j/10))return false
            for(const s of [-1,1])if(clear(s*2.52,2.52)||clear(s*2.7,x===552.3?1.57:3.77))return false
          }
          return true
        }"""), 'University entrances and planters'
    if views and any(row['osm']=='98649984' for row in views):
        assert tab.evaluate("""()=>{
          const point=(a,r)=>[466.52+r*Math.sin(a),698.03+r*Math.cos(a)]
          for(let i=0;i<10;i++)if(free(...point(-1.689+(i-4.5)*.177,20.44)))return false
          for(let i=0;i<=200;i++){
            const p=point(-1.689-.81+1.62*i/200,23.45)
            if(!free(...p))return false
          }
          return true
        }"""), 'University portico and outer walk'
    if views and any(row['osm']=='98649867' for row in views):
        assert tab.evaluate('''()=>{
          for(const t of [27.24,28.74,30.24]){
            for(let d=1.58;d<=18.78;d+=.1)if(!free(...museumFrame.at(t,d)))return false
          }
          for(let i=0;i<14;i++){
            const t=(i+.5)/14,x=389.22-32.92*t,z=636.05+26.62*t
            if(free(x,z)||treeSites.some(([u,v])=>Math.hypot(u-x,v-z)<1.1))return false
          }
          for(let t=14.77;t<=47;t+=.1){
            if(!free(...museumFrame.at(t,12.44+(t-14.77)*.06867)))return false
          }
          for(let i=0;i<5;i++){
            const t=33.65+i*2.9
            if(free(...museumFrame.at(t,11.86+(t-33)*.08)))return false
          }
          return free(355.1,663.65)&&!free(...museumFrame.at(24.5,5.1))
        }'''), 'Museum gate, lighting or street railings'
    if views and any(row['osm']=='132151376' for row in views):
        assert tab.evaluate('''()=>{
          const f=parkFrame(462.9,551.41,socialAngle),l=socialLength
          for(const t of [9,15.4,24.04,l/2,l-24.04,39.1,45.1,l-9]){
            for(let d=t===l/2?2.1:1.15;d<=6.5;d+=.2)
              if(!free(...f.at(t,-d)))return false
          }
          for(let t=51;t<60;t+=.1)if(!free(...f.at(t,-5.36+.037*(t-55))))return false
          return !free(...f.at(l/2,-1))&&!free(...f.at(3.5,-4.665))&&!free(...f.at(55.8,-3.825))
            &&[[461,594],[479,530],[425,549]].every(([x,z])=>free(x,z))
        }'''), 'Soborna 1/1 doors, bollards or camera points'
    if views and any(row['osm']=='284503441' for row in views):
        assert tab.evaluate('''()=>{
          const panes=world.children.filter(m=>m.name==='sobornyiWindows')
          if(panes.length!==1||!panes[0].material.userData.hotelGlass||
             panes[0].geometry.index.count!==65*6)return false
          for(const [end,z,half] of [[454.26,528,4.48],[449.78,515.23,1.93]]){
            for(let j=0;j<6;j++){
              const x=end-.23-j*.46
              if(!free(x,z)||Math.abs(footHeight(x,z)-sobornyiBase-.155*(j+1))>.002)return false
              if(free(x,z+half-.19)||free(x,z-half+.19))return false
            }
            for(let x=end;x<460;x+=.25)if(!free(x,z))return false
          }
          return !free(455.75,520)&&!free(442,514)&&
            Array.from({length:41},(_,i)=>free(423+i*.19,522+i*.36)).every(Boolean)
        }'''), 'Sobornyi glazing, stairs, forecourt or west passage'
    if views and any(row['osm']=='141950580' for row in views):
        assert tab.evaluate('''()=>{
          if(buildingScales.find(b=>b.id===141950580)?.count!==1)return false
          const entrances=pavilionFrames()
          for(const [f,t] of entrances){
            for(const s of [-1,1])if(free(...f.at(t+s*2.57,2.36)))return false
            for(const dx of [-.61,0,.61])for(let j=0;j<=28;j++){
              const [x,z]=f.at(t+dx,1+j*.25)
              if(!free(x,z)||treeSites.some(([u,v])=>Math.hypot(u-x,v-z)<.8))return false
            }
          }
          for(let j=0;j<=96;j++)if(!free(635+j*.05,574+j*.25))return false
          return !free(...entrances[0][0].at(4.18,3.16))
        }'''), 'Soborna 11A entrances, posts, screen or lane'
    if views and any(row['osm']=='95929867' for row in views):
        assert tab.evaluate('''()=>{
          const f=parkFrame(682.51,581.32,soborna11Angle)
          if(buildingScales.find(b=>b.id===95929867)?.count!==3)return false
          for(const path of [d=>f.at(20.3,d),d=>f.at(34.1,d),
              d=>f.at(37.72+d,-6.56),d=>f.at(17.42,-13.12-d)]){
            for(let j=0;j<33;j++){
              const [x,z]=path(1+j*.25)
              if(!free(x,z)||treeSites.some(([u,v])=>Math.hypot(u-x,v-z)<.8))return false
            }
          }
          return !free(...f.at(9,-18))&&!free(...f.at(27,6.3))
        }'''), 'Soborna 11 levels, entrances or landscaping'
    if views and any(row['osm']=='491969493' for row in views):
        assert tab.evaluate('''()=>{
          const f=parkFrame(586.2,420.38,-Math.atan2(26.71,-19.3))
          const t=Math.hypot(26.71,19.3)*.61
          for(const dx of [-.65,0,.65])
            for(let j=0;j<=32;j++)if(!free(...f.at(t+dx,-1.1-j*.25)))return false
          return [15.8,24.4].every(u=>!free(...f.at(u,-3.72)))
            &&[17.95,22.28].every(u=>!free(...f.at(u,-1.51)))
        }'''), 'Apelsin entrance, planting or lighting'
    if views and any(row['osm']=='95928822' for row in views):
        assert tab.evaluate('''()=>{
          const f=parkFrame(574.2,495.7,twoAngle)
          for(const t of [3.23,39.25,42.03]){
            for(let j=0;j<=32;j++)if(!free(...f.at(t,1.1+j*.25)))return false
          }
          return [[.46,1.95],[6.34,1.95],[36.14,3.08],[45.66,3.08],[18,5.15]]
            .every(([t,d])=>!free(...f.at(t,d)))
        }'''), '№2 paths, columns or planting'
    if views and any(row['osm']=='95928819' for row in views):
        assert tab.evaluate('''()=>{
          const f=parkFrame(633.81,437.19,fourAngle)
          for(let j=0;j<4;j++){
            const [x,z]=f.at(fourDoor,3.14-(j+.5)*.35)
            if(!free(x,z)||Math.abs(footHeight(x,z)-fourBase-.14*(j+1))>.002)return false
          }
          for(let j=0;j<30;j++)if(!free(...f.at(fourDoor,3.2+j*.25)))return false
          for(let t=0;t<=27;t+=.25)if(!free(...f.at(t,5.63)))return false
          return !free(...f.at(17,4.18))&&!free(...f.at(-4.63,1.74))&&free(...f.at(27,4))
        }'''), '№4 entrance, steps or fence'
    if views and any(row['osm']=='95928823' for row in views):
        assert tab.evaluate('''()=>{
          const f=parkFrame(691.11,405.58,tenAngle)
          for(const [name,t] of [['ОЩАДБАНК',8.9],['Здорова Родина',31.5],['ROZETKA',44.55]]){
            const [u,v]=f.at(t,0)
            if(!displayedBusinesses.some(([n,x,z])=>n===name&&Math.hypot(u-x,v-z)<1))return false
            for(let j=0;j<=38;j++)if(!free(...f.at(t,1.1+j*.25)))return false
          }
          return !free(...f.at(48,1.38))&&!free(...f.at(16,7.44))&&free(...f.at(48,2.88))
        }''')
    if views and any(row['osm']=='95928821' for row in views):
        assert tab.evaluate('''()=>{
          const f=parkFrame(745.71,337.16,dorm12Angle)
          if(buildingScales.find(b=>b.id===95928821)?.count!==4)return false
          for(const [t,d] of [[34.4,1.31],[33.46,-16.52]]){
            const [x,z]=f.at(t,d)
            if(!free(x,z)||Math.abs(footHeight(x,z)-dorm12Base-.171)>.003)return false
          }
          for(let j=0;j<30;j++)if(!free(...f.at(34.4,1.3+j*.26)))return false
          for(let j=0;j<=42;j++)if(!free(...f.at(33.46,-17-j*.5)))return false
          for(let j=0;j<=26;j++)if(!free(746.85+j*.5,387.78))return false
          return !free(...f.at(58.56,7.46))&&free(...f.at(61.6,8.55))
        }''')
    if views and any(row['osm']=='96712814' for row in views):
        assert tab.evaluate('''()=>{
          const f=parkFrame(776.31,307.26,hotel14Angle)
          for(let j=0;j<4;j++){
            const [x,z]=f.at(18.84,6.55-(j+.5)*.39)
            if(!free(x,z)||Math.abs(footHeight(x,z)-hotel14Base-.12*(j+1))>.002)return false
          }
          for(let j=0;j<=16;j++){
            const [x,z]=f.at(18.84,4.9-j*.23)
            if(!free(x,z)||Math.abs(footHeight(x,z)-hotel14Base-.48)>.002)return false
          }
          return !free(...f.at(24,2.8))&&!free(...f.at(8,4.96))&&free(...f.at(20.8,2.8))
        }''')
    if views and any(row['osm']=='98662985' for row in views):
        assert tab.evaluate('''()=>{
          const f=parkFrame(1018.92,77,m26Angle)
          if(free(...f.at(1.7,2.27))||!free(...f.at(1.7,4.35)))return false
          for(let t=0;t<=68;t+=2)for(let d=0;d<=9;d++){
            const [x,z]=f.at(t,d)
            if(Math.abs(cityGround(x,z)-elevation(x,z))>.001)return false
            if(t<=3&&d<4&&cityGround(x,z)>m26Base+.15)return false
          }
          for(const t of [23,37,49]){
            for(let j=0;j<4;j++){
              const [x,z]=f.at(t,3.26-(j+.5)*.36)
              const y=Math.max(elevation(x,z),m26Base+.14*(j+1))
              if(!free(x,z)||Math.abs(footHeight(x,z)-y)>.002)return false
            }
            if(!free(...f.at(t,9)))return false
          }
          for(let j=0;j<=20;j++){
            const [x,z]=f.at(52.2+j*.29,1.52)
            if(!free(x,z)||Math.abs(footHeight(x,z)-Math.max(elevation(x,z),m26Base+.56-j*.29*.084))>.002)return false
          }
          for(let t=16;t<=68;t+=.25)if(!free(...f.at(t,9.15)))return false
          return [12,30,43,60].every(t=>!free(...f.at(t,10.3)))&&[23,37,49].every(t=>free(...f.at(t,10.3)))
        }''')
    if views and any(row['osm']=='287358269' for row in views):
        assert tab.evaluate('''()=>{
          const f=parkFrame(...calypsoFrame.at(calypsoOffset,0),calypsoAngle)
          for(let i=0;i<5;i++){
            const [x,z]=f.at(0,3.32-(i+.5)*.36)
            if(!free(x,z)||Math.abs(footHeight(x,z)-calypsoBase-.155*(i+1))>.002)return false
          }
          for(let j=0;j<=40;j++)if(!free(...f.at(0,3.32+j*.25)))return false
          for(let i=0;i<=12;i++)if(!free(...f.at(-4.18+i*.25,4.23)))return false
          if(!free(...f.at(-4.18,2.1))||free(...f.at(-5.4,2.1)))return false
          return !free(...f.at(-1.42,8.93))&&free(...f.at(-.54,8.93))
        }''')
    if views and any(row['osm']=='96712970' for row in views):
        assert tab.evaluate('''()=>{
          for(let i=0;i<6;i++){
            const x=940.32-3.78+(i+.5)*.36
            if(!free(x,157.46)||Math.abs(footHeight(x,157.46)-hallBase-.15*(i+1))>.002)return false
          }
          const garden=parkFrame(960.52,132.82,-Math.atan2(19.4,-20.2))
          return !free(...garden.at(10,3.72))&&free(...garden.at(10,5))
        }''')
    if views and any(row['osm']=='98645515' for row in views):
        assert tab.evaluate('''()=>{
          const stair=squareStairs.find(s=>Math.abs(s.e.x-901.72)<.01&&Math.abs(s.e.z-225.54)<.01)
          if(!stair)return false
          const {e,base}=stair
          for(let i=0;i<5;i++){
            const [x,z]=e.at(15.15,4.14-(i+.5)*.32)
            if(!free(x,z)||Math.abs(footHeight(x,z)-base-.175*(i+1))>.002)return false
          }
          return !free(...e.at(e.l/2,-33))&&free(...e.at(e.l/2,-37))&&free(946.65,241.65)
        }'''),'Culture hall staircase, rear wall or access road'
    if views and any(row['osm']=='96712957' for row in views):
        # Cast down onto the exported treads at the same world positions as the player.
        assert tab.evaluate("""()=>{
          const [coords,faces]=councilSite.councilGround
          const geo=new T.BufferGeometry()
          geo.setAttribute('position',new T.Float32BufferAttribute(coords,3))
          geo.setIndex(Object.values(faces).flat())
          const stairs=new T.Mesh(geo,new T.MeshBasicMaterial({side:T.DoubleSide}))
          stairs.position.set(862.72,councilBase,149.92)
          stairs.rotation.y=Math.atan2(20.4,22)
          stairs.updateMatrixWorld()
          const samples=[]
          for(let j=0;j<5;j++)samples.push([0,6.28-(j+.5)*.37])
          for(let j=0;j<32;j++)samples.push([4.91+j*.29,3.31])
          const frame=parkFrame(862.72,149.92,stairs.rotation.y)
          const misses=[]
          for(const [t,d] of samples){
            const [x,z]=frame.at(t,d),h=footHeight(x,z)
            const ray=new T.Raycaster(new T.Vector3(x,h+.1,z),new T.Vector3(0,-1,0),0,.2)
            const hit=ray.intersectObject(stairs)[0]
            if(!free(x,z)||!hit||Math.abs(hit.point.y-h)>.002)misses.push([t,d,h,hit?.point.y])
          }
          geo.dispose()
          stairs.material.dispose()
          if(councilSpruces.length!==8)throw Error('Council planting count')
          for(const [x,z] of [[-20.915,-6.77],[-24.51,-13.98],[-27.66,-13.98],[-30.81,-13.98]]){
            if(free(...frame.at(x,z)))throw Error('Missing council obstacle '+x)
          }
          for(let i=0;i<=100;i++){
            const k=i/100
            if(!free(...frame.at(-17.78-.08*k,-.07-20*k))||
               !free(...frame.at(-26.18+13*k,2.24+.59*k)))throw Error('Council lawn blocks walk '+i)
          }
          for(const x of [-26.085,-29.235]){
            if(!free(...frame.at(x,-13.98)))throw Error('Blocked path between stops')
          }
          if(misses.length)throw Error('Council steps or ramp mismatch '+JSON.stringify(misses))
          return true
        }""")
    if views and any(row['osm']=='108642984' for row in views):
        # Trace the opening from the pavement to the courtyard and check both jambs.
        assert tab.evaluate("""()=>{
          const a=Math.atan2(35.41,33.5),c=Math.cos(a),s=Math.sin(a)
          const point=(t,d)=>[876.92+t*c-d*s,106.01+t*s+d*c]
          for(const t of [23,24,25]){
            let last
            for(let i=0;i<=60;i++){
              const [x,z]=point(t,2-i*.2),h=footHeight(x,z)
              if(!free(x,z)||!Number.isFinite(h)||Math.abs(h-last)>.3)return false
              last=h
            }
          }
          return [21,22,26,27].every(t=>!free(...point(t,-4)))
        }"""),'Mudroho 17 passage or side walls obstructed'
        # Cast down onto the exported treads at the same world positions as the player.
        assert tab.evaluate("""()=>{
          const [coords,faces]=mudrohoSouth.mudroho17Stairs
          const geo=new T.BufferGeometry()
          geo.setAttribute('position',new T.Float32BufferAttribute(coords,3))
          geo.setIndex(Object.values(faces).flat())
          const stairs=new T.Mesh(geo,new T.MeshBasicMaterial({side:T.DoubleSide}))
          stairs.position.set(910.42,workshopBase,141.42)
          stairs.rotation.y=Math.atan2(37.11,39.6)
          stairs.updateMatrixWorld()
          const samples=[[32.04,1.43]]
          for(let j=0;j<26;j++)samples.push([40.57-(j+.5)*.29,1.43])
          for(let j=0;j<6;j++)samples.push([29.14,3.35-(j+.5)*.31])
          const misses=[]
          for(const [t,d] of samples){
            const [x,z]=workshopAxis.at(-t,d),h=footHeight(x,z)
            const ray=new T.Raycaster(new T.Vector3(x,h+.1,z),new T.Vector3(0,-1,0),0,.2)
            const hit=ray.intersectObject(stairs)[0]
            if(!free(x,z)||!hit||Math.abs(hit.point.y-h)>.002)misses.push([t,d,h,hit?.point.y])
          }
          geo.dispose()
          stairs.material.dispose()
          if(misses.length)throw Error('Stair mismatch '+JSON.stringify(misses))
          return true
        }""")
    for index,site in enumerate(locations):
        result = tab.evaluate(sample, site)
        if views:
            result.update(osm=views[index]['osm'],z=site[1])
        print(result, flush=True)
        assert result['tri'] > 10000 and result['calls'] > 0
    if '--grass' in sys.argv:
        # Keep a reference set over the same moving patch grid. No frustum or
        # fog cut here, so only the grass radius can remove a visible blade.
        coverage=tab.evaluate("""()=>{
          const grass=world.children.find(o=>o.isInstancedMesh&&o.geometry.attributes.bladeRoot)
          const view={intersectsBox:()=>true,intersectsSphere:()=>true},eye=new T.Vector3(),p=new T.Vector3()
          const samples=[],all=new Map(),route=parkFrame(776,56,5*Math.PI/4)
          let checked=0
          for(let i=0;i<=64;i++){
            const [x,z]=route.at(7.3,44+i*.5)
            p.set(x,footHeight(x,z),z)
            playerFocus.value.copy(p)
            eye.set(x-4,p.y+5,z+4)
            updateGrass(p)
            for(const filter of groundBatches)filter(view,eye,Infinity)
            const visible=new Set(),a=grass.instanceMatrix.array
            for(let j=0;j<grass.count;j++){
              const u=a[j*16+12],v=a[j*16+14],key=u+','+v
              // A 2 m cell and its padding can overhang the cutoff by at most 3.55 m.
              if(Math.hypot(u-x,v-z)>21.1)throw Error('Distant grass retained at '+key)
              visible.add(key)
              if(!all.has(key))all.set(key,[u,v])
            }
            samples.push([x,z,visible])
          }
          for(const [x,z,visible] of samples)for(const [key,[u,v]] of all){
            if((x-u)**2+(z-v)**2>=17.5**2)continue
            if(!visible.has(key))throw Error('Missing grass at '+key+' from '+[x,z])
            checked++
          }
          return {samples:samples.length,checked,patches:all.size}
        }""")
        print('Grass coverage',coverage,flush=True)
        assert coverage['checked']>10000
    browser.close()
    assert not errors, errors
