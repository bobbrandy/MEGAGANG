"""Estimate pitch equipment inside OSM leisure=pitch polygons only."""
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
nodes,sites={},{}
for f in sorted(Path(sys.argv[1]).glob('*.osm')):
    for e in ET.parse(f).getroot():
        if e.tag=='node':
            nodes[e.get('id')]=(500+(float(e.get('lon'))-30.112)*72003,500+(49.793-float(e.get('lat')))*111225)
        elif e.tag=='way' and e.find("tag[@k='leisure'][@v='pitch']") is not None:
            refs=[n.get('ref') for n in e.findall('nd')]
            if len(refs)>=4 and refs[0]==refs[-1]:sites[int(e.get('id'))]=refs,{t.get('k'):t.get('v') for t in e.findall('tag')}
assert sites
tree=STRtree(obstacles)
from shapely.affinity import rotate
courts=[]
modules=[]
with (root/'survey/pitches.csv').open('w',newline='') as stream:
    writer=csv.writer(stream,lineterminator='\n')
    writer.writerow(['osm','x','z','sport','surface','estimated_module'])
    for i,(refs,tags) in sorted(sites.items()):
        site=Polygon([nodes[k] for k in refs]).buffer(0)
        if site.is_empty or not zone.contains(site):continue
        sport=tags.get('sport','')
        surface=tags.get('surface','')
        name=''
        rect=site.minimum_rotated_rectangle
        x,z=round(rect.centroid.x,2),round(rect.centroid.y,2)
        a,b,c=rect.exterior.coords[:3]
        L,W=math.dist(a,b),math.dist(b,c)
        if W>L:a,b,L,W=b,c,W,L
        angle=round(math.atan2(a[1]-b[1],b[0]-a[0]),6)
        for k in range(10):
            l,w=round(L*(.98-.025*k),2),round(W*(.98-.025*k),2)
            bounds=rotate(box(x-l/2,z-w/2,x+l/2,z+w/2),-angle,(x,z),use_radians=True)
            if not site.contains(bounds) or tree.query(bounds,predicate='intersects').size:continue
            if l<10 or w<5:break
            if sport=='soccer':
                name='fullGoal' if w>=38 and l>=65 else 'smallGoal'
            elif sport=='basketball':name='yardHoop'
            elif sport in ('volleyball','beachvolleyball','tennis'):
                name='courtNet' if sport=='tennis' else 'volleyNet'
            if not name:break
            courts.append([x,z,angle,l,w,sport,surface])
            if name in ('courtNet','volleyNet'):
                modules.append([i,name,x,z,angle,round((w-.5)/10,4)])
            else:
                for s in (-1,1):
                    d=s*(l/2-1.6)
                    modules.append([i,name,round(x+d*math.cos(angle),3),round(z-d*math.sin(angle),3),round(angle+(math.pi if s<0 else 0),6)])
            break
        writer.writerow([i,x,z,sport,surface,name])
assert courts
print(len(courts),len(modules))
(maps/'assets/pitchSites.js').write_text('// OpenStreetMap contributors, ODbL. Approximate layouts by tools/pitch-survey.py\n'+''.join('const '+key+'='+json.dumps(data,separators=(',',':'))+'\n' for key,data in [('pitchSites',modules),('pitchLines',courts)]))
