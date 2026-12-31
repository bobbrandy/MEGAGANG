"""Estimate front gardens only where the city data has no mapped barrier. Shapely 2."""
import json, math
from pathlib import Path
from shapely import Polygon, Point, LineString, STRtree, box, get_parts, union_all
from shapely.ops import nearest_points

root=Path(__file__).resolve().parents[1]
src=root/'maps'

def data(file,name):
    return json.loads((src/file).read_text().split(f'const {name}=')[1].strip().rstrip(';'))

def pairs(q):
    return list(zip(q[::2],q[1::2]))

city=data('avenue-data.js','avenueData')
plans=data('neighbourhood-data.js','neighbourhoods')
survey=data('assets/districtSurvey.js','districtSurvey')
profiles=data('assets/cityMassing.js','cityMassing')
mapped=[LineString(pairs(p)) for _,_,_,parts in survey['lines'] for p in parts]
mapped.extend(Point(x,z) for _,x,z in survey['posts'])
barriers=STRtree(mapped)
roads=[]
clear=[box(-8,-8,1008,1008)]
for width,foot,bridge,q in city['roads']:
    if bridge:
        continue
    line=LineString(pairs(q))
    pavement=width*.5+(.7 if foot else 2.95 if width>5 else 1.24)
    clear.append(line.buffer(pavement,quad_segs=3))
    if not foot:
        roads.append(line.buffer(pavement,quad_segs=3))
streets=STRtree(roads)
for k,q in city['areas']:
    if k==0 and len(q)>=6:
        clear.append(Polygon(pairs(q)).buffer(.5))
walls=STRtree([Polygon(pairs(row[4])).buffer(.3) for row in city['homes']])
plots=[]
for number,(i,kind,n,h,q) in enumerate(city['homes']):
    points=pairs(q)
    wall=Polygon(points).buffer(0)
    clear.append(wall.buffer(1.05,quad_segs=2))
    plan=plans.get(str(i),[])
    if len(plan)<3 or plan[2]!='home' or plan[1]<0 or wall.area<24 or wall.area>360:
        continue
    if len(barriers.query(wall,predicate='dwithin',distance=6.5)):
        continue
    j=plan[1]
    if len(plan)>6 and plan[6]:
        j=plan[6][0]
    x,z=points[j]
    u,v=points[(j+1)%len(points)]
    length=math.hypot(u-x,v-z)
    if length<1:
        continue
    c,s=(u-x)/length,(v-z)/length
    sign=1 if Polygon(points).exterior.is_ccw else -1
    nx,nz=s*sign,-c*sign
    bays=max(1,math.floor(length/profiles[str(i)][4]+.5))
    t=0 if len(plan)>6 and plan[6] else (bays//2+.5)*length/bays
    x+=c*t
    z+=s*t
    door=Point(x,z)
    road=roads[streets.nearest(door)]
    end=nearest_points(door,road)[1]
    gap=door.distance(end)
    if gap<2.8 or gap>25 or (end.x-x)*nx+(end.y-z)*nz<gap*.68:
        continue
    left=min((a-x)*c+(b-z)*s for a,b in points)
    right=max((a-x)*c+(b-z)*s for a,b in points)
    depth=min((a-x)*nx+(b-z)*nz for a,b in points)
    if right-left>28 or depth< -30:
        continue
    path=LineString([(x,z),(x+nx*(gap-.85),z+nz*(gap-.85)),(end.x,end.y)])
    if any(j!=number for j in walls.query(path,predicate='intersects')) or len(barriers.query(path,predicate='dwithin',distance=.82)):
        continue
    plots.append((i,x,z,c,s,nx,nz,left,right,depth,gap,path))
    clear.append(path.buffer(1.18,quad_segs=3))
clear.extend(g.buffer(.9,quad_segs=3) for g in mapped)
obstacles=STRtree(clear)
result=[]
# Estimate returns alongside houses. Reject overlaps with previously placed sections.
grid={}
def cells(line):
    a,b,c,d=line.bounds
    for j in range(math.floor((a-1)/20),math.floor((c+1)/20)+1):
        for k in range(math.floor((b-1)/20),math.floor((d+1)/20)+1):
            yield j,k

for i,x,z,c,s,nx,nz,left,right,depth,gap,path in plots:
    def at(t,d):
        return x+c*t+nx*d,z+s*t+nz*d
    setback=min(9.8,gap-.94)
    lateral=1.84+i%13*.12
    a,b=left-lateral,right+lateral
    back=max(depth-1.6,-14)
    outline=LineString([at(a,back),at(a,setback),at(b,setback),at(b,back)])
    avoid=[clear[j] for j in obstacles.query(outline,predicate='intersects')]
    previous={v for key in cells(outline) for v in grid.get(key,[]) if v.intersects(outline)}
    cut=outline.difference(union_all(avoid+list(previous)))
    segments=[]
    for part in get_parts(cut):
        if part.geom_type!='LineString' or part.length<1.6:
            continue
        coords=list(part.coords)
        for start,end in zip(coords,coords[1:]):
            if math.dist(start,end)<1.32:
                continue
            segments.append([round(v,2) for v in (*start,*end)])
            buffer=LineString([start,end]).buffer(.72,quad_segs=2)
            for key in cells(buffer):
                grid.setdefault(key,[]).append(buffer)
    if segments:
        shrubs=[]
        if i%3!=1:
            for x1,z1,x2,z2 in segments:
                length=math.hypot(x2-x1,z2-z1)
                if length<5.2:
                    continue
                sign=nx*s-nz*c
                u=x1+.32*(x2-x1)-sign*(z2-z1)*.86/length
                v=z1+.32*(z2-z1)+sign*(x2-x1)*.86/length
                if len(obstacles.query(Point(u,v),predicate='dwithin',distance=.67))==0:
                    shrubs.append([round(u,2),round(v,2)])
        # Mount a small open leaf on an existing end post near the walk.
        # Keep the whole sweep shown here inside the garden and off the path.
        gate=[]
        for x1,z1,x2,z2 in segments:
            for a0,b0 in [(x1,z1),(x2,z2)]:
                t=(a0-x)*c+(b0-z)*s
                d=(a0-x)*nx+(b0-z)*nz
                if abs(t)>1.65 or abs(d-setback)>.04 or d<3:
                    continue
                delta=.33 if t>0 else -.33
                vx,vz=c*delta-nx*.944,s*delta-nz*.944
                edge=LineString([(a0+vx*.25,b0+vz*.25),(a0+vx*1.25,b0+vz*1.25)])
                if len(obstacles.query(edge,predicate='dwithin',distance=.04))>0:
                    continue
                gate=[round(a0+.62*vx,2),round(b0+.62*vz,2),round(-math.atan2(vz,vx),4)]
                break
            if gate:
                break
        result.append([i,[round(v,2) for p in path.coords for v in p],segments,shrubs,gate])
print('Estimates',len(result),'segments',sum(len(p) for _,_,p,_,_ in result))
(src/'assets/gardens.js').write_text('// Approximate gardens, not cadastral boundaries. OSM contributors, ODbL.\nconst gardens='+json.dumps(result,separators=(',',':'))+'\n')
