"""Audit garage exports after district-source.py. Standard Python, no Blender required."""
import base64,csv,json,math,struct
from collections import Counter
from pathlib import Path

root=Path(__file__).resolve().parents[1]
def data(path):
    return json.loads((root/'maps'/path).read_text().split('const ')[1].split('=',1)[1].strip().rstrip(';'))

city=data('avenue-data.js')
plan=data('garage-fronts.js')
west,north,east,south=city['bounds']
stride=(east-west)//10+1
dem=list(v for v, in struct.iter_unpack('<h',base64.b64decode(city['dem'])))
def elevation(x,z):
    u,v=(x-west)/10,(z-north)/10
    i,j=int(u),int(v)
    a,b=u-i,v-j
    n=i+j*stride
    return ((1-b)*((1-a)*dem[n]+a*dem[n+1])+b*((1-a)*dem[n+stride]+a*dem[n+stride+1]))*.01

with (root/'survey/garage-fronts.csv').open() as f:
    expected={r['osm']:int(r['doors']) for r in csv.DictReader(f)}
assert expected=={i:sum(len(indices) for n,indices in rows.values()) for i,rows in plan.items()}
footprints={i:list(zip(q[::2],q[1::2])) for i,_,_,_,q in city['homes']}
def area(pts):
    return abs(sum(a*d-b*c for (a,b),(c,d) in zip(pts,pts[1:]+pts[:1])))/2

actual={}
types=Counter()
seam=[]
with (root/'build/survey/shells.jsonl').open() as f:
    for line in f:
        for i,faces,items in json.loads(line):
            doors=[item for item in items if item[0].startswith('garage')]
            if str(i) not in plan:
                assert not doors,i
                continue
            # Vertical walls have zero plan area. Detect missing or duplicate roof faces.
            footprint=footprints[i]
            roof=sum(area(list(zip(f[1::3],f[3::3]))) for f in faces)
            assert abs(area(footprint)-roof)<.1,(i,area(footprint),roof)
            actual[str(i)]=len(doors)
            sign=1 if sum(a*d-b*c for (a,b),(c,d) in zip(footprint,footprint[1:]+footprint[:1]))>0 else -1
            targets=[]
            for edge,(bays,indices) in sorted(plan[str(i)].items(),key=lambda entry:int(entry[0])):
                j=int(edge)
                x,z=footprint[j]
                u,v=footprint[(j+1)%len(footprint)]
                length=math.hypot(u-x,v-z)
                nx,nz=sign*(v-z)/length,sign*(x-u)/length
                for index in indices:
                    t=(index+.5)/bays
                    targets.append((x+(u-x)*t+.07*nx,z+(v-z)*t+.07*nz,nx,nz))
            assert len(doors)==len(targets),i
            for (_,x,_,z,a,*rest),(u,v,nx,nz) in zip(doors,targets):
                assert math.hypot(x-u,z-v)<.001 and -math.sin(a)*nx-math.cos(a)*nz>.999,i
            assert len({(x,z) for _,x,y,z,*_ in doors})==len(doors),i
            for name,x,y,z,a,w,h,*_ in doors:
                types[name]+=1
                assert 2.16<w<=3.05 and 1.8<h<=2.63,(i,w,h)
                # The historic centre has a separate blended height field.
                if -70<x<1070 and -70<z<1070:
                    seam.append((i,x,z))
                    continue
                assert abs(y-elevation(x,z)-.03)<.002,(i,x,y,z)
assert actual==expected
print(len(actual),'buildings',types,'central seam excluded from DEM test',len(seam))
