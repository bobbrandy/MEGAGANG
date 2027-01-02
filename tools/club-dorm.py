"""Dormitory 2. Local +Y faces the lane, in metres."""
import json
from math import atan2, cos, sin, pi, hypot
from mesh_kit import bm,slot_for,bar,rod
from site_export import root,scene,finish,export

scene['osm']='108637779'
a=atan2(40.5,38.5)
def local(x,z):
    return ((x-465.60)*cos(a)+(z-123.42)*sin(a),(x-465.60)*sin(a)-(z-123.42)*cos(a))
verts,faces,slope,tone=json.loads((root/'maps/roof-data.js').read_text().split('=',1)[1])[scene['osm']]
rows=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
path=next(r[1] for r in rows if len(r)>4 and r[4]==108637779)
plan=[local(*map(float,s.split(','))) for s in path[1:].split()[:-1]]
from square_kit import face,rotate
brick='a76a50'
iron='652f32'
stone='736252'
width=hypot(38.5,40.5)
def balcony(t,z):
    bar(t,.95,z,4.08,2.01,.22,'74665e')
    for s in [-1,1]:
        bar(t+s*1.93,1,z+.96,.054,1.91,.068,iron)
        # Deep stepped concrete corbels under the slab, with a projecting end cap.
        x=t+s*1.62
        for j in range(4):
            d=1.79-.38*j
            bar(x,d/2,z-.18-.151*j,.32,d,.16,'797069')
        bar(x,1.76,z-.193,.39,.33,.204,'908279')
        bar(t+s*1.93,1.91,z+.55,.062,.064,1.03,'713b36')
        rod((t+s*1.62,.08,z-.84),(t+s*1.62,1.75,z-.14),.106,'655a54',n=6)
        for k in range(10):bar(t+s*1.93,.19+k*.187,z+.53,.033,.036,.89,iron)
    bar(t,1.929,z+.74,3.92,.045,.043,'733b38')
    for k in range(23):bar(t+(k-11)*.174,1.92,z+.53,.034,.041,.89,iron)
    for h in [.18,.98]:bar(t,1.92,z+h,3.98,.058,.068,iron)
def gable(t,z,w,h):
    face([(t-w,.26,z),(t,.26,z+h),(t+w,.26,z)],brick)
    for s in [-1,1]:
        rod((t+s*w,.34,z),(t,.34,z+h),.095,'6e4536',n=6)
        face([(t,.35,z+h),(t+s*w,.35,z),(t+s*w,-.24,z),(t,-5.75,z+h)][::-s],'594945')
    bar(t,.336,z+.81,1.45,.19,.91,'413f40')
    for j in range(5):bar(t,.46,z+.5+.145*j,1.41,.07,.044,'755749')
for i,(x,y) in enumerate(plan):
    u,v=plan[(i+1)%4]
    l=hypot(u-x,v-y)
    prior=set(bm.verts)
    n=17 if i%2==0 else 5
    for low,high,c in [(-2,.9,stone),(.9,4.05,'ba6e57'),(4.05,11.44,brick)]:
        face([(0,0,low),(0,0,high),(l,0,high),(l,0,low)],c)
    for z,b,h,c in [(.89,.22,.11,'68584a'),(4.04,.36,.175,'814e38'),(4.24,.23,.09,'95533f'),(11.04,.36,.19,'774939'),(11.36,.51,.2,'93563d')]:
        bar(l/2,.016,z,l+.11,b,h,c)
    for j in range(7):bar(l/2,.017,1.19+j*.39,l,.04,.031,'8b473b')
    if i<2:
        for j in range(int(l/.56)):
            for k in range(2):
                bar(.28+j*.56,.058,.26+.36*k,.54,.145,.32,['625449','7b6654','8e7862'][(j*7+k)%3])
        for j in range(int(l/.32)):bar(.15+j*.32,.19,11.18,.18,.13,.21,'b1785d')
        for k in range(40):
            for j in range(int(l/.57)):
                if sin(j*211+k*53)<.63:continue
                t=j*.57+.14+.26*(k%2)
                face([(t+dx,.004,4.34+k*.165+dz) for dx,dz in [(-.127,.006),(-.127,.14),(.127,.14),(.127,.006)]],
                     ['ae7b5f','965540','bf896b'][(k+3*j)%3])
        gable(l/2,11.45,5.25 if i==0 else 7.61,2.58 if i==0 else 3.38)
    for j in range(n):
        t=(j+.5)*l/n
        if i==1 and j in [0,4]:continue
        central=i<2 and j==n//2
        if i==0:
            bar(t,.058,7.61,2.44,.15,.13,'835039')
            for s in [-1,1]:bar(t+s*1.23,.037,7.65,.079,.095,6.45,'91543f')
        for k,z in enumerate([2.35,5.85,9.34]):
            if central and not k:
                bar(t,.145,1.79,1.86,.34,2.88,'743530')
                bar(t,.35,1.75,.033,.046,2.57,'401f20')
                bar(t-.19,.398,1.45,.23,.089,.056,'c79f6f')
                continue
            if i==1 and k==0:continue
            trim=iron if central else ['d8d1c5','77655c','afaa96','68564c'][(j+3*k+i)%4]
            h=2.76 if central else 1.94
            y0=z-.204 if central else z
            bar(t,.107,y0,2.04,.18,h+.21,'744732')
            bar(t,.216,y0,1.91,.093,h+.09,trim)
            bar(t,.282,y0,1.78,.056,h-.053,['455062','596476','404751'][(j+k)%3])
            bar(t,.327,y0+.26*h,1.82,.046,.065,trim)
            for s in [-1,1]:bar(t+s*.3,.328,y0,.059,.055,h,trim)
            bar(t,.234,y0-h/2-.078,2.11,.36,.115,'766458')
            if i==0 and not k and abs(j-8)<3:
                for m in range(9):bar(t+.2*(m-4),.396,z,.027,.039,1.97,'99877b')
            if central and (i==0 or k==1):balcony(t,z-1.6)
    if i==1:
        t=l/2
        for s in [-1,1]:
            face([(t,.1,3.94),(t+s*1.72,.1,3.38),(t+s*1.72,2.06,3.38),(t,2.06,3.94)][::s],'604a42')
            rod((t+s*1.72,2.06,3.38),(t,2.06,3.94),.077,'d2baa0',n=6)
        face([(t-1.72,2.05,3.38),(t,2.05,3.94),(t+1.72,2.05,3.38)],'dbc5a5')
        bar(t+2.32,.16,2.61,1.41,.24,.98,'2e4765')
    for t in [.36,l-.37]:
        rod((t,.16,.54),(t,.16,11.43),.079,'6d5246',n=7)
    rotate(prior,atan2(v-y,u-x),x,y)
for indices in faces:
    f=bm.faces.new([bm.verts.new((*local(*verts[i][:2]),11.44+verts[i][2]*slope)) for i in indices])
    f.normal_update()
    if f.normal.z<0:f.normal_flip()
    f.material_index=slot_for('684d46')
finish('clubDormHouse','building')
for i in [0,1]:
    prior=set(bm.verts)
    x,y=plan[i]
    u,v=plan[i+1]
    t=hypot(u-x,v-y)/2
    for k in range(3):
        d=1.98-.31*k
        bar(t,d/2,.13*(k+1)-.113,2.87,d,.226,'948576')
    for s in [-1,1]:
        bar(t+1.46*s,.73,.19,.16,1.49,.47,stone)
    if i==0:
        for a in [7,15,21,35,42,49]:
            bar(a,1.18,.039,2.62,1.24,.16,'674732')
            for j in range(5):bar(a+.47*(j-2),1.18,.288,.56,1.1,.42+.14*sin(j+a),'586234')
    rotate(prior,atan2(v-y,u-x),x,y)
finish('clubDormSite','site')
export('club-dorm-108637779.blend','clubDormKit')
