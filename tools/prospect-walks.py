"""Estimate short walks from modelled doors to mapped drives. Shapely 2."""
import csv,json,math
from pathlib import Path
from shapely import Point, LineString, Polygon, STRtree
from shapely.ops import nearest_points

src=Path(__file__).resolve().parents[1]/'maps'
def read(file,name):
    return json.loads((src/file).read_text().split('const '+name+'=')[1].strip().rstrip(';'))
def coords(q):
    return list(zip(q[::2],q[1::2]))
city=read('avenue-data.js','avenueData')
plans=read('assets/prospect.js','prospect')
lowrise=read('assets/lowrise.js','lowrise')
plans.update(lowrise)
survey=read('assets/districtSurvey.js','districtSurvey')
obstacles=[LineString(coords(p)) for _,_,_,parts in survey['lines'] for p in parts]
obstacles.extend(Point(x,z) for _,x,z in survey['posts'])
obstacles.extend(Polygon(coords(q)).buffer(0) for *_,q in city['homes'])
obstacles.extend(Polygon(coords(q)).buffer(0) for k,q in city['areas'] if not k and len(q)>=6)
for _,_,edges,_,gate in read('assets/gardens.js','gardens'):
    obstacles.extend(LineString(coords(edge)) for edge in edges)
    if gate:obstacles.append(Point(*gate[:2]))
blocked=STRtree(obstacles)
roads=[LineString(coords(q)) for w,foot,bridge,q in city['roads'] if not bridge]
links=STRtree(roads)
walks=[]
def connect(start,nx,nz,limit=28):
    options=[]
    for j in sorted(links.query(start.buffer(limit))):
        end=nearest_points(start,roads[j])[1]
        dist=start.distance(end)
        if not 1<dist<limit:continue
        if (end.x-start.x)*nx+(end.y-start.y)*nz<.5*dist:continue
        line=LineString([start,end])
        if len(blocked.query(line.buffer(.99),predicate='intersects')):continue
        options.append((dist,int(j),line))
    if options:
        path=min(options)[2]
        walks.append([round(v,2) for pt in path.coords for v in pt])

def side_approach(start,nx,nz):
    # At a dead end, turn along the facade after clearing the landing.
    choices=[]
    for j in sorted(links.query(start.buffer(34))):
        for offset in (0,1.8,3.8,6.0):
            corner=Point(start.x+offset*nx,start.y+offset*nz)
            end=nearest_points(corner,roads[j])[1]
            dist=corner.distance(end)
            if not 1<dist<34-offset:continue
            facing=((end.x-corner.x)*nx+(end.y-corner.y)*nz)/dist
            if facing<(-.24 if offset else .4):continue
            if offset and facing>.85:continue
            path=LineString([start,corner,end] if offset else [start,end])
            if len(blocked.query(path.buffer(1.02),predicate='intersects')):continue
            choices.append((path.length+bool(offset)*2,int(j),offset,path))
    if choices:
        walks.append([round(v,2) for pt in min(choices)[-1].coords for v in pt])

with (src.parent/'survey/outer-levels.csv').open() as f:
    provisional={int(r['osm']) for r in csv.DictReader(f)}
checked=0
doors=0
for i,_,_,_,q in city['homes']:
    if str(i) not in plans:continue
    pts=coords(q)
    edges=list(zip(pts,pts[1:]+pts[:1]))
    sign=1 if sum(x*v-z*u for (x,z),(u,v) in edges)>0 else -1
    for side,cols in plans[str(i)].items():
        (x,z),(u,v)=edges[int(side)]
        length=math.hypot(u-x,v-z)
        nx,nz=sign*(v-z)/length,sign*(x-u)/length
        for col,pattern in enumerate(cols):
            if not (pattern[1]=='5' if str(i) in lowrise else pattern[0] in 'EyzZHq'):continue
            doors+=1
            f=(col+.5)/len(cols)
            start=Point(x+f*(u-x)+1.55*nx,z+f*(v-z)+1.55*nz)
            before=len(walks)
            connect(start,nx,nz)
            if i in provisional and len(walks)==before:
                side_approach(start,nx,nz)
            if i in provisional and len(walks)>before:
                # Check the final rounded centreline with the actual half-width.
                path=LineString(coords(walks[-1]))
                end=Point(path.coords[-1])
                assert not len(blocked.query(path.buffer(.93),predicate='intersects')),i
                assert end.distance(roads[links.nearest(end)])<.02,i
                checked+=1
for _,_,*entries in read('assets/cottages.js','cottages').values():
    before=len(walks)
    assert entries and len(entries)%4==0
    for j in range(0,len(entries),4):
        x,z,nx,nz=entries[j:j+4]
        doors+=1
        connect(Point(x,z),nx,nz)
    # Two porches can share one approach when neither reaches a road directly.
    if len(entries)==8 and len(walks)==before:
        a,b=Point(*entries[:2]),Point(*entries[4:6])
        join=Point((a.x+b.x)/2+nx*5,(a.y+b.y)/2+nz*5)
        forks=[LineString([p,join]) for p in (a,b)]
        if all(not len(blocked.query(line.buffer(.99),predicate='intersects')) for line in forks):
            connect(join,nx,nz,36)
            if len(walks)>before:
                trunk=walks.pop()
                walks.extend([[round(p.x,2),round(p.y,2)]+trunk[:n] for p,n in [(a,4),(b,2)]])
print(checked,'validated outer approaches')
print(len(walks),'walks for',doors,'estimated entrances')
(src/'assets/prospectWalks.js').write_text('// Generated by tools/prospect-walks.py, estimated paths\nconst prospectWalks='+json.dumps(walks,separators=(',',':'))+'\n')
