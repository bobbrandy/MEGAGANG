"""Estimate parking equipment inside OSM amenity=parking polygons only."""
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
        elif e.tag=='way' and e.find("tag[@k='amenity'][@v='parking']") is not None:
            refs=[n.get('ref') for n in e.findall('nd')]
            if len(refs)>=4 and refs[0]==refs[-1]:sites[int(e.get('id'))]=refs,{t.get('k'):t.get('v') for t in e.findall('tag')}
assert sites
from shapely.geometry.polygon import orient
from io import StringIO
def data(file,name):
    return json.loads((maps/'assets'/file).read_text().split('const '+name+'=')[1])
survey=data('districtSurvey.js','districtSurvey')
street=data('streetSurvey.js','streetSurvey')
obstacles.extend(LineString(pairs(q)).buffer(.5) for *_,parts in survey['lines'] for q in parts)
obstacles.extend(Point(x,z).buffer(1.2) for _,x,z in street['trees'])
obstacles.extend(Point(x,z).buffer(.8) for _,_,x,z,*_ in street['fixtures'])
obstacles.extend(Polygon(pairs(q)).buffer(.4) for k,q in game['areas'] if k==3)
obstacles.extend(LineString(pairs(edge)).buffer(.4) for _,_,edges,*_ in data('gardens.js','gardens') for edge in edges)
# Keep vehicle manoeuvring clear of buildings, water and fenced areas.
solid=STRtree(obstacles[:len(game['homes'])]+obstacles[len(game['homes'])+len(game['roads']):])
tree=STRtree(obstacles)
roads=[LineString(pairs(q)).buffer(w/2+1.5) for w,f,b,q in game['roads'] if not f and not b]
drive=STRtree(roads)
lots=[]
stops=[]
report=StringIO()
writer=csv.writer(report,lineterminator='\n')
writer.writerow(['osm','x','z','parking','surface','area_m2','estimated_spaces','status'])
prior=[]
for i,(refs,tags) in sorted(sites.items()):
    site=Polygon([nodes[k] for k in refs]).buffer(0)
    if site.is_empty or not zone.contains(site):continue
    typ=tags.get('parking','')
    surf=tags.get('surface','')
    state='survey'
    bays=[]
    if (typ in ('','surface','street_side','lane') and surf in ('','asphalt') and
        site.geom_type=='Polygon' and not site.interiors and 'building' not in tags and
        not any(p.intersection(site).area>1 for p in prior)):
        prior.append(site)
        site=orient(site,1)
        ring=list(site.exterior.coords)
        apron=site.union(union_all([roads[j] for j in drive.query(site.buffer(6))])).buffer(.15)
        taken=[]
        # Rows along boundaries, then back-to-back rows parallel to the longest axis.
        rows=sorted(zip(ring,ring[1:]),key=lambda e:-math.dist(*e))
        if site.area>900 and typ in ('','surface'):
            a,b,c=site.minimum_rotated_rectangle.exterior.coords[:3]
            if math.dist(a,b)<math.dist(b,c):a,b=b,c
            dx,dz=b[0]-a[0],b[1]-a[1]
            L=math.hypot(dx,dz)
            cx,cz=site.minimum_rotated_rectangle.centroid.coords[0]
            W=site.minimum_rotated_rectangle.area/L
            count=int((W-6)/17)
            def axis(t,d):
                return cx+(dx*t-dz*d)/L,cz+(dz*t+dx*d)/L
            for j in range(count):
                d=(j-(count-1)/2)*17
                for direction in (-1,1):
                    # Cross aisle near the ends and every 14 spaces.
                    for k in range(int((L-22)/2.65)):
                        if k%17>=14:continue
                        mid=(k+.5)*2.65-L/2+11
                        rows.append((axis(mid-direction*1.325,d),axis(mid+direction*1.325,d)))
        for (x,z),(u,v) in rows:
            length=math.hypot(u-x,v-z)
            n=int((length-.4)/2.65)
            if abs(length-2.65)<.00001:n=1
            elif n<2:continue
            c,s=(u-x)/length,(v-z)/length
            for k in range(n):
                t=length/2+2.65*(k-(n-1)/2)
                def point(a,b):
                    return (round(x+c*(t+a)-s*b,2),round(z+s*(t+a)+c*b,2))
                outline=[point(a,b) for a,b in [(-1.28,5.25),(-1.28,.22),(1.28,.22),(1.28,5.25)]]
                bay=Polygon(outline)
                if not site.contains(bay) or tree.query(bay,predicate='intersects').size:continue
                back=Polygon([point(a,b) for a,b in [(-1.22,5.25),(-1.22,9.75),(1.22,9.75),(1.22,5.25)]])
                if not apron.contains(back) or solid.query(back,predicate="intersects").size:continue
                if any(bay.intersects(space) or back.intersects(other) for other,space in taken):continue
                # Preserve the aisle from the main Germes doors to the parking lane.
                if i==287137744 and math.dist(point(0,.84),(1199.2,-78.38))<3.8:continue
                taken.append((bay,bay.union(back)))
                bays.append([*point(0,.84),round(-math.atan2(s,c),6)])
                if typ not in ('street_side','lane'):
                    stops.append([i,'wheelStop',*point(0,.84),round(-math.atan2(s,c),6)])
        lots.append([i,[round(v,2) for p in ring for v in p],bays,typ not in ("street_side","lane")])
        state='marked' if bays else 'paved'
    writer.writerow([i,round(site.centroid.x,2),round(site.centroid.y,2),typ,surf,round(site.area,2),len(bays),state])
print(len(lots),sum(bool(b) for _,_,b,_ in lots),sum(len(b) for _,_,b,_ in lots),len(stops))
(root/'survey/parking.csv').write_text(report.getvalue())
(maps/'assets/parkingSites.js').write_text('// OpenStreetMap contributors, ODbL. Estimated rows, tools/parking-survey.py\nconst parkingLots='+json.dumps(lots,separators=(',',':'))+'\n')
