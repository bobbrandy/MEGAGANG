import json,sys
from math import hypot,atan2,cos,sin,pi
from mesh_kit import bm,bar,rod
from site_export import root,scene,finish,export,check_eaves
from square_kit import face,rotate
from brick_courses import horizontal_joint
osm=int(sys.argv[1])
scene['osm']=str(osm)
rows=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
points=next(r[1] for r in rows if len(r)>4 and r[4]==osm)
points=[tuple(map(float,s.split(','))) for s in points[1:].split()[:-1]]
num,start,wall,roof={
 284464251:(5,0,'b58e69','575453'),
 284291884:(12,2,'e6cea2','466452')
}[osm]
name='gro'+str(num)
X,Z=points[start]
a=atan2(points[start-1][1]-Z,points[start-1][0]-X)
def local(x,z):
    return ((x-X)*cos(a)+(z-Z)*sin(a),(x-X)*sin(a)-(z-Z)*cos(a))
plan=[local(*points[(start-j)%len(points)]) for j in range(len(points))]
w=plan[1][0]
white,iron,stone,green='f3eee6','434849','888279','376747'
old=num==5
door=w/2 if old else 7.47
trim='936e50' if old else 'fff4dc'
h=3.49
for i,(x,y) in enumerate(plan):
    u,v=plan[(i+1)%4]
    l=hypot(u-x,v-y)
    prior=set(bm.verts)
    for lo,hi,c in [(-1,.48,'756457'),(.48,h,wall)]:
        face([(0,0,lo),(0,0,hi),(l,0,hi),(l,0,lo)],c)
    for z,b,d in [(3.27,.1,.25),(3.43,.14,.42),(.5,.09,.16)]:
        bar(l/2,.055,z,l+.14,d,b,trim)
    if old:
        for j in range(20):horizontal_joint(l,.61+j*.135,'99765c')
        for t in [.27,l-.27]:
            for j in range(8):bar(t,.046,.64+j*.36,.51,.17,.31,'ba9370')
    bays=([1.13,2.77,6.56,8.2] if old else [1.73,4.52]) if i==0 else [l*.23,l*.74]
    for t in bays:
        c='786456' if old else white
        b=1.09 if old else .96
        bar(t,.06,1.81,b+.22,.15,1.97,trim)
        bar(t,.146,1.81,b,.06,1.76,c)
        bar(t,.19,1.81,b-.14,.04,1.6,'475660')
        bar(t,.22,1.6,.062,.047,1.26,c)
        bar(t,.22,2.21,b,.047,.07,c)
        bar(t,.17,.89,b+.36,.34,.1,trim)
        bar(t,.13,2.87,b+.38,.25,.14,trim)
        if old:
            for j in range(7):bar(t+(j-3)*.172,.081,3.04,.157,.16,.19,'c09a74')
    rotate(prior,atan2(v-y,u-x),x,y)
verts,faces,pitch,_=json.loads((root/'maps/roof-data.js').read_text().split('=',1)[1])[str(osm)]
check_eaves(plan,verts,local)
for indices in faces:
    face([(*local(*verts[k][:2]),h+verts[k][2]*pitch) for k in indices[::-1]],roof)
bar(door,.09,1.42,1.51,.22,2.72,trim)
bar(door,.24,1.4,1.27,.14,2.55,'503935')
bar(door,.33,2.35,1.13,.06,.43,'475660')
for s in [-1,1]:
    bar(door+s*.29,.325,1.14,.5,.057,1.74,'664a39')
    bar(door+s*.12,.41,1.14,.044,.12,.26,'c2a277')
if old:
    face([(door-1.11,.16,3.2),(door,.16,4.42),(door+1.11,.16,3.2)],wall)
    for s in [-1,1]:
        rod((door,.25,4.44),(door+s*1.25,.25,3.26),.086,trim)
        face([(door,.26,4.44),(door+s*1.25,.26,3.26),(door,-1.92,4.44)],roof)
    def arc(j):return (door+.59*cos(pi*j/16),.23,3.14+.59*sin(pi*j/16))
    for j in range(16):
        face([(door,.216,3.14),arc(j+1),arc(j)],'83624d')
        rod(arc(j),arc(j+1),.072,'c29c77')
        if j%3==2:rod((door,.253,3.14),arc(j),.024,trim)
    rod((.39,.23,2.74),(w-.39,.23,2.74),.033,'695443')
    for t in (.23,w-.23):
        for j in range(8):bar(t,.068,.62+j*.34,.43 if j%2 else .6,.18,.21,trim)
else:
    for j in range(31):
        t=(j+.5)/31
        rod((w*t,0,h),(4.48,-4.48,5.91),.018,'627c66',n=5)
    rod((0,.13,h),(w,.13,h),.083,white)
    rod((.21,.13,h),(.21,.13,.23),.064,white)
    bar(door,.72,2.86,2.18,1.74,.14,roof)
finish(name+'House','building')
bar(door,.71,-.18,2.13,1.42,.59,stone)
boundary=set(bm.verts)
if old:
    # Render the separate street garage in the gap before no. 7.
    bar(-3.06,.07,1.06,4.38,5.3,3.34,'c3c0b9')
    bar(-3.06,2.751,1.04,3.44,.13,2.49,'743c36')
    bar(-3.06,2.83,1.04,.039,.037,2.5,'412928')
    for j in range(21):bar(-3.06,2.725,.09+j*.127,4.38,.014,.014,'938e86')
    for t in [-5,-1.12]:
        for j in range(4):bar(t+(j-1.5)*.064,2.75,2.1,.035,.042,.105,iron)
    bar(-3.06,.07,2.78,4.65,5.59,.16,'555557')
    for j in range(36):bar(-5.33+j*.13,.07,2.87,.065,5.6,.059,'706e70')
def fence(a,b,d):
    n=round((b-a)/.19)
    for j in range(n):
        t=a+(j+.5)*(b-a)/n
        bar(t,d,.65,(b-a)/n*(.985 if old else .73),.072,2.01 if old else 1.68,
            ('81838a' if j%2 else '878890') if old else '56534b')
    for z in [.26,1.21]:bar((a+b)/2,d-.075,z,b-a,.087,.08,iron)
    count=max(1,round((b-a)/2.52))
    for j in range(count+1):
        t=a+(b-a)*j/count
        if old:bar(t,d,.58,.11,.14,2.18,iron)
        else:
            bar(t,d,.65,.38,.38,2.18,'ab6646')
            for k in range(12):bar(t,d,.22+.127*k,.39,.39,.014,'d29b79')
            bar(t,d,1.77,.51,.51,.11,stone)
            rod((t,d,1.81),(t,d,2),.34,stone,.06,n=4)
            for k in range(6):
                rod((t,d,2.14-.14*cos(k*pi/6)),(t,d,2.14-.14*cos((k+1)*pi/6)),
                    max(.005,.14*sin(k*pi/6)),white,max(.005,.14*sin((k+1)*pi/6)))
fence(-.87 if old else -.68,door-(1.25 if old else 1.77),2.69 if old else 3.55)
if old:fence(door+1.25,w,2.69)
else:
    prior=set(bm.verts)
    fence(.32,12.6,0)
    rotate(prior,-pi/2,-.68,3.55)
# Keep a clear strip across the junction, including the garage apron.
rotate(boundary,0,0,-1.65 if old else -.66)
finish(name+'Site','site')
export(f'{name}-{osm}.blend',name+'Kit')
