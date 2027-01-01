"""Classify every OSM building=roof. Export only clear rectangular sites."""
import json,sys,math,csv
from pathlib import Path
import xml.etree.ElementTree as ET
from shapely import Polygon,LineString,Point,STRtree,box,union_all
root=Path(__file__).resolve().parents[1]
maps=root/'maps'
game=json.loads((maps/'avenue-data.js').read_text().split('const avenueData=')[1].strip().rstrip(';'))
zone=union_all([box(*z) for z in game['zones']]).difference(box(-5,-5,1005,1005))
def pairs(q):return list(zip(q[::2],q[1::2]))
obstacles=[Polygon(pairs(q)).buffer(1) for *_,q in game['homes']]
obstacles+=[LineString(pairs(q)).buffer(w/2+.5) for w,_,_,q in game['roads']]
obstacles+=[Polygon(pairs(q)).buffer(.5) for k,q in game['areas'] if k==0]
walks=json.loads((maps/'assets/prospectWalks.js').read_text().split('const prospectWalks=')[1])
obstacles+=[LineString(pairs(q)).buffer(1.3) for q in walks]
def data(file,name):
    return json.loads((maps/'assets'/file).read_text().split('const '+name+'=')[1].splitlines()[0].rstrip(';'))
survey=data('districtSurvey.js','districtSurvey')
street=data('streetSurvey.js','streetSurvey')
obstacles.extend(LineString(pairs(q)).buffer(.5) for *_,parts in survey['lines'] for q in parts)
obstacles.extend(Point(x,z).buffer(1.2) for _,x,z in street['trees'])
obstacles.extend(Point(x,z).buffer(.8) for _,_,x,z,*_ in street['fixtures'])
obstacles.extend(Polygon(pairs(q)).buffer(.4) for k,q in game['areas'] if k==3)
obstacles.extend(LineString(pairs(edge)).buffer(.4) for _,_,edges,*_ in data('gardens.js','gardens') for edge in edges)
obstacles.extend(Polygon(pairs(q)) for _,q,*_ in data('parkingSites.js','parkingLots'))
obstacles.extend(Polygon(pairs(q)) for q in data('playSites.js','sandPlots'))
obstacles.extend(LineString(pairs(q)).buffer(.9) for q in data('playSites.js','playPaths'))
for name in ('playSites','pitchSites'):
    obstacles.extend(Point(x,z).buffer(3) for _,_,x,z,*_ in data(name+'.js',name))
obstacles.extend(Point(x,z).buffer(2.6 if name=='shelter' else 1.1) for _,name,x,z,*_ in street['fixtures'])
obstacles.extend(Point(x,z).buffer(.8) for x,z,*_ in street['stops'])
obstacles.extend(Point(x,z).buffer(.6) for _,x,z,*_ in survey['posts']+survey['markers'])
obstacles.extend(Point(x,z).buffer(2) for _,_,x,z,*_ in data('streetscape.js','streetDetails'))
tree=STRtree(obstacles)
nodes,ways={},{}
for f in sorted(Path(sys.argv[1]).glob('*.osm')):
    for e in ET.parse(f).getroot():
        if e.tag=='node':
            nodes[e.get('id')]=(500+(float(e.get('lon'))-30.112)*72003,500+(49.793-float(e.get('lat')))*111225)
        elif e.tag=='way' and e.find("tag[@k='building'][@v='roof']") is not None:
            ways[e.get('id')]=[n.get('ref') for n in e.findall('nd')]
accepted=[]
rows=[]
for r in csv.DictReader((root/'survey/buildings.csv').open()):
    if r['type']!='roof' or r['status']!='excluded':continue
    i=r['osm']
    poly=Polygon([nodes[k] for k in ways[i]])
    rect=poly.minimum_rotated_rectangle
    pts=list(rect.exterior.coords)
    a,b,c=pts[:3]
    if math.dist(a,b)<math.dist(b,c):a,b,c=pts[1:4]
    w,d=math.dist(a,b),math.dist(b,c)
    angle=math.atan2(a[1]-b[1],b[0]-a[0])
    x,z=rect.centroid.coords[0]
    status='estimated'
    if not zone.contains(rect):status='boundary'
    elif d<1.6 or w>32 or d>15 or poly.area<.91*w*d:status='shape'
    elif tree.query(rect,predicate='intersects').size or any(rect.intersects(p) for p in accepted):status='overlap'
    else:accepted.append(rect)
    rows.append([i,round(x,3),round(z,3),round(angle,6),round(w,3),round(d,3),status])
assert rows and accepted
with (root/'survey/canopies.csv').open('w') as stream:
    writer=csv.writer(stream,lineterminator='\n')
    writer.writerow(['osm','x','z','angle','width','depth','status'])
    writer.writerows(rows)
