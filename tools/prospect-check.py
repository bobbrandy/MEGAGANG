"""Audit each exported façade using the actual game tile instancer in Chrome."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import csv

root = Path(__file__).resolve().parents[1]
with sync_playwright() as pw:
    browser = pw.chromium.launch(channel='chrome',args=['--enable-gpu'])
    page = browser.new_page()
    page.goto((root/'maps/center.html').as_uri(),timeout=120000)
    page.wait_for_selector('#waitWeb',state='detached',timeout=90000)
    result = page.evaluate("""()=>{
     const group=new T.Group(),material=new T.MeshLambertMaterial()
     const tile=districtTile(group,material)
     let buildings=0,bays=0,sections=0,low=0,expected=0
     const checked=[]
     for(const [id,,n,h,q] of avenueData.homes){
      const small=lowrise[id],layout=small||prospect[id]
      if(!layout)continue
      if(small)low++
      if((small?(n<2||n>16||n===9):n!==9)||id===128911417)throw Error('Incorrect selection '+id)
      buildings++
      checked.push([String(id),n])
      let area=0
      for(let j=0;j<q.length;j+=2)area+=q[j]*q[(j+3)%q.length]-q[j+1]*q[(j+2)%q.length]
      for(const [edge,cols] of Object.entries(layout)){
       const j=Number(edge),a=q[j*2],b=q[j*2+1]
       const entries=neighbourhoods[id][6]
       if(entries&&(entries.includes(j)||entries.includes((j+1)%(q.length/2))||cols.some(col=>small?col[1]==='5':'EyzZHq'.includes(col[0]))))throw Error('Mapped entrance conflict '+id)
       const dx=q[(j*2+2)%q.length]-a,dz=q[(j*2+3)%q.length]-b,l=Math.hypot(dx,dz)
       if(!tile.frontage(id,'apartments',n,h,0,j,-1,a,b,dx/l,dz/l,l,Math.sign(area)))throw Error('Skipped '+id)
       if(!cols.every(col=>small?col.length===2*(n+1)&&/[PV][01]$/.test(col):col.length===10&&/[PVR]$/.test(col)))throw Error('Incomplete '+id)
       sections++
       bays+=cols.length
       expected+=cols.length*(n+1)
      }
     }
     tile.finish()
     let count=0,near=0,far=0
     for(const m of group.children){
      if(m.userData.districtSign){
       if(!m.position.toArray().every(Number.isFinite))throw Error('Invalid sign')
       m.material.map.dispose()
       m.material.dispose()
       m.geometry.dispose()
       continue
      }
      if(!m.instanceMatrix.array.every(Number.isFinite))throw Error('Invalid placement')
      const [full,simple]=m.userData.facades
      if(!simple.index.count||simple.index.count>full.attributes.position.count)throw Error('Invalid LOD')
      near+=full.attributes.position.count*m.count/3
      far+=simple.index.count*m.count/3
      count+=m.count
      m.dispose()
     }
     material.dispose()
     avenue.update(4508,1707)
     const pair=[...avenue.loaded].find(([c,asset])=>asset.group.children.some(m=>m.userData.facades))
     const asset=pair[1],mesh=asset.group.children.find(m=>m.userData.facades)
     for(const [d,idx] of [[200,0],[360,1],[320,1],[280,0],[320,0]]){
      asset.detail(d)
      if(mesh.geometry!==mesh.userData.facades[idx]||mesh.castShadow===Boolean(idx))throw Error('LOD switch')
     }
     return {buildings,low,bays,sections,count,expected,near,far,checked}
    }""")
    browser.close()
    checked=dict(result.pop('checked'))
    print(result)
    with (root/'survey/buildings.csv').open() as f:
        rows=list(csv.DictReader(f))
    with (root/'survey/haiok-levels.csv').open() as f:
        estimates={r['osm']:r['model_levels'] for r in csv.DictReader(f)}
    with (root/'survey/outer-levels.csv').open() as f:
        estimates.update({r['osm']:r['model_levels'] for r in csv.DictReader(f)})
    assert checked=={r['osm']:int(estimates.get(r['osm'],r['levels'])) for r in rows if r['model'] in ('lowrise','prospect')}
    low=sum(r['model']=='lowrise' for r in rows)
    assert low>=187 and result['low']==low
    assert result['buildings']==sum(r['model']=='prospect' for r in rows)+low
    assert result['count']==result['expected']>=165910
