"""Estimate garage entrances from the same projected OSM geometry as avenue.js."""
import csv,json,math
from pathlib import Path
from shapely import Polygon,LineString,Point,STRtree

root=Path(__file__).resolve().parents[1]
def data(name):
    return json.loads((root/'maps'/name).read_text().split('const ')[1].split('=',1)[1].strip().rstrip(';'))

city=data('avenue-data.js')
plans=data('neighbourhood-data.js')
def pairs(q):
    return list(zip(q[::2],q[1::2]))
roads=[LineString(pairs(q)) for _,foot,bridge,q in city['roads'] if not foot and not bridge and len(q)>=4]
lanes=STRtree(roads)
houses=[Polygon(pairs(r[-1])).buffer(0) for r in city['homes']]
walls=STRtree(houses)
fronts={}
rows=[]
for index,(osm,_,_,_,q) in enumerate(city['homes']):
    _,front,use,*_=plans[str(osm)]
    if use not in ('garage','garages'):
        continue
    pts=pairs(q)
    edges=list(zip(pts,pts[1:]+pts[:1]))
    sign=1 if sum(x*v-z*u for (x,z),(u,v) in edges)>0 else -1
    longest=max(math.dist(a,b) for a,b in edges)
    candidates=[]
    for j,((x,z),(u,v)) in enumerate(edges):
        length=math.hypot(u-x,v-z)
        if length<2.35 or use=='garages' and length<longest*.28:
            continue
        dx,dz=(u-x)/length,(v-z)/length
        nx,nz=dz*sign,-dx*sign
        def at(t,d):
            return x+dx*t+nx*d,z+dz*t+nz*d
        bays=max(1,int(length/3.65+.5)) if use=='garages' else 1
        pitch=length/bays
        active=[]
        distances=[]
        for k in range(bays):
            t=(k+.5)*pitch
            # Keep a car-width corridor clear between the doors and adjacent walls.
            path=Polygon([at(t+s,d) for s,d in [(-1.12,.1),(1.12,.1),(1.12,3.8),(-1.12,3.8)]])
            if len(walls.query(path,predicate='intersects')):
                continue
            active.append(k)
            point=Point(at(t,3))
            distances.append(min(35,point.distance(roads[lanes.nearest(point)])))
        if active:
            score=25*len(active)/bays-sum(distances)/len(active)+(5 if j==front else 0)
            candidates.append((score,j,nx,nz,bays,active,length))
    # On a narrow garage or an L-shaped row, use the shorter return only
    # when none of the usual long walls has room for an approach.
    primary=[r for r in candidates if r[-1]>=2.6 and (use=='garage' or r[-1]>=longest*.83)]
    if primary:
        candidates=primary
    faces={}
    depth=houses[index].area/longest
    for _,j,nx,nz,bays,active,length in sorted(candidates,reverse=True):
        if faces and (use=='garage' or depth<9.5 or nx*ax+nz*az>-.94):
            continue
        faces[j]=[bays,active]
        if len(faces)==1:
            ax,az=nx,nz
        if len(faces)==2:
            break
    fronts[osm]=faces
    rows.append([osm,use,round(depth,2),'+'.join(map(str,faces)),sum(len(a) for _,a in faces.values()),'estimated' if faces else 'review'])
with (root/'survey/garage-fronts.csv').open('w') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['osm','type','mean_depth_m','edges','doors','status'])
    w.writerows(rows)
(root/'maps/garage-fronts.js').write_text('// OSM contributors, ODbL. Estimated by tools/garage-fronts.py.\nconst garageFronts='+json.dumps(fronts,separators=(',',':'))+'\n')
print(len(rows),sum(r[4] for r in rows),sum(not r[4] for r in rows))
