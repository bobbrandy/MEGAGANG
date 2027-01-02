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
num={284464253:7,284464254:9}[osm]
high=num==7
start=3
wall,roof,h,door=('d6d1c5','585759',6.73,17.4) if high else ('b7785c','615e5d',3.49,3.8)
name='gro'+str(num)
X,Z=points[start]
a=atan2(points[0][1]-Z,points[0][0]-X)
def local(x,z):
    return ((x-X)*cos(a)+(z-Z)*sin(a),(x-X)*sin(a)-(z-Z)*cos(a))
plan=[local(*points[(start+j)%len(points)]) for j in range(len(points))]
assert all(y<0 for x,y in plan[2:]), "footprint extends into street"
w=plan[1][0]
white,iron,stone,green='f3eee6','434849','888279','376747'
from square_kit import window
glass='40515b'
def pane(t,z,width,height,c,d=0):
    bar(t,d+.05,z,width+.17,.13,height+.17,c)
    bar(t,d+.13,z,width,.05,height,glass)
    bar(t,d+.18,z,.067,.053,height,c)
    bar(t,d+.18,z+.23*height,width,.058,.066,c)
    bar(t,d+.16,z-.5*height-.09,width+.33,.34,.1,c)
for i,(x,y) in enumerate(plan):
    u,v=plan[(i+1)%4]
    l=hypot(u-x,v-y)
    prior=set(bm.verts)
    for lo,hi,c in [(-1,.52,'706659'),(.52,h,wall)]:
        face([(0,0,lo),(0,0,hi),(l,0,hi),(l,0,lo)],c)
    bar(l/2,.055,h-.09,l+.34,.44,.19,'756e64')
    if not i:
        for j in range(int((h-.7)/.146)):
            horizontal_joint(l,.59+j*.146,'b5aea2' if high else '9e674d',depth=.02,thickness=.012)
        if high:
            bar(l/2,.05,3.49,l,.24,.14,'b4a797')
            for t in [2,5.3,9,13.3]:
                for z in [1.73,5.12]:pane(t,z,1.42,1.69,white)
                bar(t,.053,3.96,1.58,.12,.58,'bfaa94')
                for z in (3.66,4.26):bar(t,.116,z,1.65,.08,.08,'dfd6bf')
                for s in (-1,1):bar(t+s*.75,.119,3.96,.076,.08,.55,'dfd6bf')
            for j in range(3):
                ht=1.22+.51*j
                t=22.94-j*.98
                bar(t,.08,4.27+ht/2,.98,.18,ht+.17,white)
                bar(t,.19,4.27+ht/2,.84,.062,ht,glass)
                bar(t,.24,4.94,.85,.047,.061,white)
            bar(21.83,.08,1.49,4.49,.18,3.01,'918f88')
            for j in range(7):
                bar(21.83,.18,.19+.42*j,4.23,.09,.399,'838a92')
            for j in range(4):bar(20.3+j*1.02,.244,2.29,.94,.06,.36,glass)
            pane(17.4,5.09,1.08,2.15,'9c968d')
            # Projecting gable above garage and stair.
            face([(15,.12,h),(20,.12,9.12),(25.1,.12,h)],wall)
            for xend in [14.86,25.24]:
                rod((20,.22,9.18),(xend,.22,h),.127,white)
                face([(20,.23,9.18),(xend,.23,h),(20,-5.7,9.18)],roof)
        else:
            for t in [1.38,6.53,9.65,12.85,15.92]:pane(t,1.77,1.32,1.72,'706961')
            bar(20.7,.76,1.36,5.76,1.62,3.33,'e5e3dd')
            pane(20.7,1.54,1.63,1.63,'573d37',1.57)
            bar(20.7,.82,3.07,6.09,2.05,.17,roof)
            for j in range(36):bar(17.79+j*.166,.82,3.17,.064,2.07,.064,'777570')
            rod((17.92,1.72,.23),(17.92,1.72,3.21),.074,iron)
    else:
        n=int(l/3.78)
        for j in range(n):
            t=(j+.5)*l/n
            window(t,1.8)
            if high:window(t,5.09)
    rotate(prior,atan2(v-y,u-x),x,y)
bar(door,.113,1.28,1.69,.24,2.6,'514136')
for s in [-1,1]:
    bar(door+.38*s,.256,1.31,.71,.075,2.3,'68493d')
    bar(door+.38*s,.31,1.71,.56,.05,1.22,glass)
    bar(door+.14*s,.39,1.22,.041,.09,.29,'cfb58b')
if high:
    for j in range(16):
        def arch(k):return (door+1.01*cos(k*pi/16),.24,2.18+.91*sin(k*pi/16))
        face([(door,.16,2.18),arch(j+1),arch(j)],'514136')
        rod(arch(j),arch(j+1),.106,'afa18c')
    for s in [-1,1]:bar(door+s,.14,1.06,.24,.34,2.28,'afa18c')
else:bar(door,.61,2.72,2.23,1.44,.14,roof)
verts,faces,pitch,_=json.loads((root/'maps/roof-data.js').read_text().split('=',1)[1])[str(osm)]
check_eaves(plan,verts,local)
for indices in faces:
    face([(*local(*verts[k][:2]),h+verts[k][2]*pitch) for k in indices[::-1]],roof)
if not high:
    for j in range(99):
        t=(j+.5)/99
        rod((w*t,0,h),(4.62+14.67*t,-4.59,h+2.49),.028,'797775',n=5)
    for f in (.33,.66,1):
        a,b=4.62*f,w*(1-f)+19.29*f
        rod((a,-4.59*f,h+2.49*f),(b,-4.59*f,h+2.49*f),.078 if f==1 else .036,'777573')
    rod((13.23,-4,4.96),(13.23,-4,6.75),.101,iron)
    rod((13.23,-4,6.75),(13.23,-4,6.93),.21,iron,.01)
finish(name+'House','building')
bar(door,.71,-.18,2.13,1.42,.59,stone)
if high:
    # Leave the garage driveway and arched entry open.
    for j in range(6):
        t=.19+1.52*j
        bar(t,1.83,.76,.34,.38,1.99,white)
        bar(t,1.83,1.79,.48,.51,.099,stone)
        if j<5:bar(t+.76,1.83,.75,1.31,.087,1.51,'37674d')
    bar(3.99,1.83,.04,7.88,.41,.62,stone)
    for j in range(56):
        t=8.14+j*.137
        bar(t,1.83,.69,.031,.047,1.49,iron)
        if j%4==0:rod((t,1.83,1.42),(t,1.83,1.62),.068,iron,.004,n=4)
    for z in [.17,1.22]:bar(11.9,1.83,z,7.68,.083,.061,iron)
else:
    for j in range(7):bar(6+j*1.93,1.56,.63,.089,.092,1.94,stone)
    for j in range(56):
        t=6+j*.193
        for sign in [-1,1]:
            rod((t,1.56,.09),(t+sign*.68,1.56,1.39),.009,'787771',n=3)
    for z in [.08,1.39]:bar(11.44,1.56,z,12.1,.039,.037,iron)
    for j in range(14):bar(j*.16,1.56,.68,.155,.091,1.97,'40574d')
finish(name+'Site','site')
export(f'{name}-{osm}.blend',name+'Kit')
