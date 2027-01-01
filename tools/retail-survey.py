"""OSM candidates within 35 m of each shopping centre footprint. Requires Shapely 2."""
import csv
from pathlib import Path
import sys
import xml.etree.ElementTree as ET
from math import cos,radians
from shapely.geometry import LineString,Polygon,Point

root=Path(__file__).resolve().parents[1]
tile=Path(sys.argv[1])/'30.114,49.788,30.145,49.806.osm'
data=ET.parse(tile).getroot()
def xy(e):
    return ((float(e.get('lon'))-30.12)*111320*cos(radians(49.8)),
            (float(e.get('lat'))-49.8)*111200)
nodes={e.get('id'):xy(e) for e in data.findall('node')}
def shape(e):
    if e.tag=='node':
        return Point(nodes[e.get('id')])
    ids=[n.get('ref') for n in e.findall('nd')]
    if len(ids)<2 or any(i not in nodes for i in ids):
        return None
    pts=[nodes[i] for i in ids]
    if ids[0]==ids[-1] and len(ids)>3:
        return Polygon(pts)
    return LineString(pts)

targets=['91230519','223584625']
sites={e.get('id'):shape(e) for e in data.findall('way') if e.get('id') in targets}
assert set(sites)==set(targets) and all(s.is_valid for s in sites.values())
keys=['entrance','shop','amenity','public_transport','highway','barrier','building',
      'building:part','parking','leisure','natural','landuse','man_made','railway',
      'traffic_calming','advertising','tourism','power','aeroway']
rows=[]
for e in data:
    if e.tag not in ('node','way'):continue
    tags={t.get('k'):t.get('v') for t in e.findall('tag')}
    feature=next((k for k in keys if k in tags),None)
    if not feature:continue
    obj=shape(e)
    if obj is None:continue
    for target,site in sites.items():
        distance=site.distance(obj)
        if distance>35:continue
        ref=e.tag+'/'+e.get('id')
        category=feature+'='+tags[feature]
        if ref=='way/'+target:category='complex'
        rows.append((target,category,ref,round(distance,1),tags.get('surface',''),
                     tags.get('access',''),tags.get('wheelchair','')))
for target,store in zip(targets,('1752782646','2351001663')):
    assert sites[target].covers(Point(nodes[store])),target
    assert any(r[0]==target and r[2]=='node/'+store for r in rows)
    print(target,sum(r[0]==target for r in rows))
with (root/'survey/retail-surroundings.csv').open('w',newline='') as f:
    writer=csv.writer(f,lineterminator='\n')
    writer.writerow(['building_id','feature','osm','gap_m','surface','access','wheelchair'])
    writer.writerows(sorted(rows))
