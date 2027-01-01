"""Audit centre footway axes against the served game. Run after centre-audit.py."""
import csv,math,os,sys
from pathlib import Path
import xml.etree.ElementTree as ET
from playwright.sync_api import sync_playwright
from shapely import LineString,box,get_parts,union_all

root=Path(__file__).resolve().parents[1]
src=root/'survey'
register=src/'centre-surroundings.csv'
with register.open() as f:
    rows=list(csv.DictReader(f))
ids={r['osm'][4:] for r in rows if r['feature']=='highway=footway' and r['osm'].startswith('way/')}
nodes,ways={},{}
for tile in sorted(Path(sys.argv[1]).glob('*.osm')):
    for e in ET.parse(tile).getroot():
        i=e.get('id')
        if e.tag=='node':
            nodes[i]=(500+(float(e.get('lon'))-30.112)*72003,500+(49.793-float(e.get('lat')))*111225)
        elif e.tag=='way' and i in ids:
            ways[i]=[n.get('ref') for n in e.findall('nd')]
assert ids and ids==set(ways)
bounds=box(0,0,1000,1000)
tracks={}
for i,refs in ways.items():
    line=LineString([nodes[k] for k in refs]).intersection(bounds)
    tracks[i]=[part for part in get_parts(line) if part.length>0]
    assert tracks[i],i

def samples(part):
    points=[]
    for (x,z),(u,v) in zip(part.coords,list(part.coords)[1:]):
        n=max(1,math.ceil(math.hypot(u-x,v-z)/.2))
        points.extend([[x+(u-x)*j/n,z+(v-z)*j/n] for j in range(n)])
    return points+[list(part.coords[-1])]

with sync_playwright() as pw:
    browser=pw.chromium.launch(channel='chrome',args=['--enable-gpu'])
    tab=browser.new_page()
    errors=[]
    tab.on('pageerror',lambda e: errors.append(str(e)))
    tab.goto(os.environ.get('CITY_CHECK_URL','http://127.0.0.1:18791/'),timeout=120000)
    tab.wait_for_selector('#waitWeb',state='detached',timeout=90000)
    paths=tab.evaluate('''()=>data.filter(r=>r[0]===3).map(r=>r[1]).concat(
        millDecks.map(d=>'M'+d.x+','+d.z+' '+(d.x+d.l*d.dx)+','+(d.z+d.l*d.dz)))''')
    axes=union_all([LineString([tuple(map(float,p.split(','))) for p in path[1:].split()])
                    for path in paths if 'M' not in path[1:] and 'Z' not in path and ' ' in path])
    mapped=axes.buffer(.12)
    result=tab.evaluate("""tracks=>{
      const result={}
      for(const [id,parts] of Object.entries(tracks)){
        let count=0,blocked=0,trees=0,step=0,obstacle=null,tree=null
        for(const points of parts){
          let last=null
          for(const [x,z] of points){
            count++
            if(!free(x,z)){blocked++;obstacle??=[x,z]}
            if(treeSites.some(([u,v])=>(x-u)**2+(z-v)**2<.85**2)){trees++;tree??=[x,z]}
            const y=footHeight(x,z)
            if(last!==null)step=Math.max(step,Math.abs(y-last))
            last=y
          }
        }
        result[id]=[count,blocked,trees,step,obstacle,tree]
      }
      return result
    }""",{i:[samples(p) for p in parts] for i,parts in tracks.items()})
    browser.close()
    assert not errors,errors

reports=[]
for row in rows:
    i=row['osm'][4:]
    if row['osm']!='way/'+i or i not in tracks:continue
    count,blocked,trees,step,obstacle,tree=result[i]
    length=sum(p.length for p in tracks[i])
    missing=sum(p.difference(mapped).length for p in tracks[i])
    def coord(pt):return [round(v,2) for v in pt] if pt else ['','']
    reports.append([row['osm'],round(length,2),round(missing,3),count,blocked,trees,round(step,3),*coord(obstacle),*coord(tree)])
    if row['review']=='pending' or row['evidence'].startswith('centre-walks.csv /'):
        row['review']='mapped' if missing<.001 else 'pending'
        row['evidence']='centre-walks.csv / '+('axis' if missing<.001 else 'check alignment')
assert len(reports)==len(ids)
with (src/'centre-walks.csv').open('w') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow('osm length_m unmatched_m samples blocked near_tree max_step_m blocked_x blocked_z tree_sample_x tree_sample_z'.split())
    w.writerows(reports)
with register.open('w') as f:
    w=csv.DictWriter(f,fieldnames=rows[0].keys(),lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
print(len(reports),'ways,',sum(r[3] for r in reports),'samples')
