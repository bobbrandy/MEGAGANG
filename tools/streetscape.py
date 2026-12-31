"""Place street details from OSM nodes, reserving clearance around infrastructure."""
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
tree=STRtree(obstacles)
roads=STRtree([LineString(pairs(q)) for _,_,_,q in game['roads']])
bins=[Point(x,z) for _,name,x,z,*_ in street['fixtures'] if name=='litter']
rows=[]
placed=[]
def place(i,name,p,r,estimated=False):
    line=roads.geometries[roads.nearest(p)]
    foot=line.interpolate(line.project(p))
    a=math.atan2(p.x-foot.x,p.y-foot.y)
    for d in ([1.6,2.4,3.2] if estimated else [0,.8,1.6,2.4,3.2]):
        for j in ([0] if not d else [0,4,1,7,3,5,2,6]):
            angle=a+j*math.pi/4
            x,z=round(p.x+d*math.sin(angle),2),round(p.y+d*math.cos(angle),2)
            center=Point(x,z)
            if not zone.covers(center.buffer(r)) or tree.query(center,predicate='dwithin',distance=r).size:continue
            if any(math.hypot(x-u,z-v)<r+s+.35 for u,v,s in placed):continue
            placed.append((x,z,r))
            rows.append([i,name,x,z,round(a,5),d,'estimated' if estimated else 'offset' if d else 'mapped'])
            if estimated:bins.append(center)
            return
nodes={}
for f in sorted(Path(sys.argv[1]).glob('*.osm')):
    for e in ET.parse(f).getroot().findall('node'):
        if not len(e):continue
        t={a.get('k'):a.get('v') for a in e.findall('tag')}
        kind=t.get('amenity') or t.get('leisure')
        if kind in ('waste_disposal','drinking_water','picnic_table','bicycle_parking','bus_station') or 'bin' in t:
            nodes[int(e.get('id'))]=(kind,t.get('bin'),Point(500+(float(e.get('lon'))-30.112)*72003,500+(49.793-float(e.get('lat')))*111225))
types={'waste_disposal':('collectionPair',1.72),'drinking_water':('standpipe',.76),
       'picnic_table':('picnicSet',1.54),'bicycle_parking':('cycleStand',1.3)}
for i,(kind,_,p) in sorted(nodes.items()):
    if kind in types and zone.contains(p):
        name,r=types[kind]
        place(i,name,p,r)
for x,z,_,i,*_ in street['stops']:
    p=Point(x,z)
    if nodes.get(int(i),(None,None))[1] not in ('no','yes') and all(p.distance(b)>8 for b in bins):
        place(i,'stopBasket',p,.42,True)
assert rows
with (root/'survey/street-details.csv').open('w') as stream:
    writer=csv.writer(stream,lineterminator='\n')
    writer.writerow(['osm','module','x','z','angle','shift_m','position'])
    writer.writerows(rows)
(maps/'assets/streetscape.js').write_text('// © OpenStreetMap contributors, ODbL. See survey/street-details.csv\nconst streetDetails='+json.dumps([r[:5] for r in rows],separators=(',',':'))+'\n')
