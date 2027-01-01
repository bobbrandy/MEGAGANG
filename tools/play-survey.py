"""Estimate playground equipment inside OSM leisure=playground polygons only."""
import json,sys,math,csv
from io import StringIO
from pathlib import Path
import xml.etree.ElementTree as ET
from shapely import Polygon,LineString,Point,STRtree,box,union_all
from shapely.ops import polylabel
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
        elif e.tag=='way' and e.find("tag[@k='leisure'][@v='playground']") is not None:
            refs=[n.get('ref') for n in e.findall('nd')]
            if len(refs)>=4 and refs[0]==refs[-1]:sites[int(e.get('id'))]=refs
assert sites
tree=STRtree(obstacles)
result=[]
sandPlots=[]
playPaths=[]
with StringIO(newline='') as stream:
    writer=csv.writer(stream,lineterminator='\n')
    writer.writerow(['osm','x','z','area_m2','estimated_modules'])
    for i,refs in sorted(sites.items()):
        site=Polygon([nodes[k] for k in refs]).buffer(0)
        if site.is_empty or not zone.contains(site):continue
        free=site.difference(union_all([obstacles[j] for j in tree.query(site)]))
        a,b=site.minimum_rotated_rectangle.exterior.coords[:2]
        angle=round(math.atan2(a[1]-b[1],b[0]-a[0]),5)
        names=[]
        for name,r in [('yardSlide',3.3),('yardSwing',3.1),('yardSand',1.85)]:
            parts=[p for p in getattr(free,'geoms',[free]) if p.geom_type=='Polygon' and p.area>3*r*r]
            if not parts:continue
            p=polylabel(max(parts,key=lambda p:p.area),tolerance=.18)
            x,z=round(p.x,2),round(p.y,2)
            disk=Point(x,z).buffer(r,quad_segs=32)
            if not free.contains(disk):continue
            result.append([i,name,x,z,angle])
            names.append(name)
            free=free.difference(disk)
        if i==1082525838:
            # LUN 53290. The two gaps face the courtyard drives, positions estimated.
            outline=list(site.exterior.coords)
            assert len(outline)==5
            sandPlots.append([round(v,2) for pt in outline for v in pt])
            drives=[LineString(pairs(q)) for _,foot,bridge,q in game['roads'] if not foot and not bridge]
            for (x,z),(u,v) in zip(outline,outline[1:]):
                dx,dz=u-x,v-z
                length=math.hypot(dx,dz)
                angle=math.atan2(-dx,-dz)
                n=round(length/2)
                for k in range(n):
                    f=(k+.5)/n
                    if k==n//2 and ((x+u)/2>-980 or (z+v)/2<-1160):
                        gap=Point(x+f*dx,z+f*dz)
                        road=min(drives,key=gap.distance)
                        end=road.interpolate(road.project(gap))
                        assert gap.distance(end)<8 and LineString([gap,end]).intersection(site).length<.001
                        playPaths.append([round(v,2) for v in (gap.x,gap.y,end.x,end.y)])
                        continue
                    result.append([i,'yardRail',round(x+f*dx,3),round(z+f*dz,3),round(angle,6),round(length/(2*n),5)])
            names.append('yardRail')
            p=polylabel(max(getattr(free,'geoms',[free]),key=lambda poly:poly.area),tolerance=.04)
            assert free.contains(p.buffer(1.7))
            result.append([i,'yardArch',round(p.x,3),round(p.y,3),-1.16])
            names.append('yardArch')
        writer.writerow([i,round(site.centroid.x,2),round(site.centroid.y,2),round(site.area,1),' '.join(names)])
    assert len(playPaths)==2
    (root/'survey/playgrounds.csv').write_text(stream.getvalue())
print(len(result),len(set(r[0] for r in result)))
assets=[('sandPlots',sandPlots),('playPaths',playPaths),('playSites',result)]
(maps/'assets/playSites.js').write_text('// OpenStreetMap contributors, ODbL. Estimated equipment by tools/play-survey.py\n'+''.join('const '+key+'='+json.dumps(data,separators=(',',':'))+'\n' for key,data in assets))
