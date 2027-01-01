"""Collect true footprint rings, terrain heights, design parameters and source tags."""
import json,sys
import xml.etree.ElementTree as ET
from pathlib import Path
from playwright.sync_api import sync_playwright

root=Path(__file__).resolve().parents[1]
src=root/'maps'
out=root/'build/survey'
out.mkdir(parents=True,exist_ok=True)
keys=('building:levels','height','roof:shape','roof:material','roof:colour','building:material','addr:street')
tags={}
for path in sorted(Path(sys.argv[1]).glob('*.osm')):
    for e in ET.parse(path).getroot().findall('way'):
        info={v.get('k'):v.get('v') for v in e.findall('tag') if v.get('k') in keys}
        if info:
            tags[e.get('id')]=info
with sync_playwright() as pw:
    chrome=pw.chromium.launch(channel='chrome',args=['--enable-gpu'])
    page=chrome.new_page()
    page.goto((src/'center.html').as_uri(),timeout=120000)
    page.wait_for_selector('#waitWeb',state='detached',timeout=90000)
    center=page.evaluate('''()=>data.filter(r=>r[0]>=6).map(([,d,levels,,id,use],j)=>{
     const rings=d.slice(1).split(' M').map(str=>str.split(' ').map(s=>s.split(',').map(Number)))
     for(const r of rings)if(r[0][0]===r.at(-1)[0]&&r[0][1]===r.at(-1)[1])r.pop()
     const [n,wall,cap='#686768']=design(id,use,levels,rings[0])
     const h=id===371484184?15.6:id===98649867?15.75:floorSchedule(id,use,n,levels)[n]
     const vec=r=>r.map(([x,z])=>new T.Vector2(x,z))
     const flat=T.ShapeUtils.triangulateShape(vec(rings[0]),rings.slice(1).map(vec))
     return {id,use,n,h,rings,base:padHeights[j],wall,cap,flat,center:true}
    })''')
    outer=page.evaluate('''()=>avenueData.homes.map(([id,k,n,h,q])=>{
     const pts=[]
     let base=0
     for(let j=0;j<q.length;j+=2){
      pts.push(new T.Vector2(q[j],q[j+1]))
      base+=terrainHeight(q[j],q[j+1])
     }
     return {id,k,n,h,base:base/pts.length,flat:T.ShapeUtils.triangulateShape(pts,[])}
    })''')
    chrome.close()
assert len(set(e['id'] for e in center+outer))==len(center)+len(outer)
for entry in center+outer:
    entry['tags']=tags.get(str(entry['id']),{})
(out/'massing.json').write_text(json.dumps(center+outer,separators=(',',':')))
print(len(center),len(outer))
