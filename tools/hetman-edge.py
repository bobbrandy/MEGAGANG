import json,sys
from math import hypot,atan2,cos,sin,pi
from mesh_kit import bm,bar,rod
from site_export import root,scene,finish,export,check_eaves
from square_kit import face,rotate
osm=int(sys.argv[1])
scene['osm']=str(osm)
rows=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
points=next(r[1] for r in rows if len(r)>4 and r[4]==osm)
points=[tuple(map(float,s.split(','))) for s in points[1:].split()[:-1]]
num,door,wall,roof={
 284275891:(13,3.42,'c4c0b5','5e6061'),
 431573713:(16,5.67,'e4e0d4','85817b'),
 284255056:(18,7.53,'e5e3dd','777b81')
}[osm]
name='hetman'+str(num)
start=0 if num==13 else 2
X,Z=points[start]
a=atan2(points[start-1][1]-Z,points[start-1][0]-X)
def local(x,z):
    return ((x-X)*cos(a)+(z-Z)*sin(a),(x-X)*sin(a)-(z-Z)*cos(a))
plan=[local(*points[(start-j)%len(points)]) for j in range(len(points))]
w=plan[1][0]
white,iron,stone,green='f3eee6','434849','888279','376747'
def window(t,b):
    c=white if num!=13 else 'b2a898'
    bar(t,.06,1.81,b+.17,.164,1.82,c)
    bar(t,.161,1.81,b,.068,1.63,'475963')
    for s in ([-.31,.31] if b>1.5 else [0]):bar(t+s,.21,1.8,.062,.07,1.66,c)
    bar(t,.21,2.2,b,.062,.057,c)
    bar(t,.17,.859,b+.35,.36,.096,white)
    if num==13:
        for j in range(10):bar(t+(j-4.5)*.167,.073,2.86,.158,.17,.22,'d4cfc5')
for i,(x,y) in enumerate(plan):
    u,v=plan[(i+1)%len(plan)]
    l=hypot(u-x,v-y)
    prior=set(bm.verts)
    for lo,hi,c in [(-1,.43,stone),(.43,3.49,wall)]:
        face([(0,0,lo),(0,0,hi),(l,0,hi),(l,0,lo)],c)
    if num!=18:
        for j in range(22):bar(l/2,.006,.48+j*.137,l,.02,.012,'aca99f')
    bar(l/2,.05,3.43,l+.29,.32,.14,white)
    if l>4:rod((.14,.216,.2),(.14,.216,3.42),.057,iron)
    if l>4:
        rod((.14,.216,3.42),(.14,.37,3.55),.057,iron)
        for z in (.55,2.72):bar(.14,.18,z,.18,.23,.056,white)
    if not i and num==16:
        rod((0,.29,2.96),(l,.29,2.96),.04,'cda752')
        for j in range(10):bar(l-.18,.06,.58+j*.28,.36,.15,.17,white)
    if not i and num==18:
        bar(l/2,.067,.44,l,.16,.076,stone)
    if not i and num==13:
        rod((0,.23,3.43),(l,.23,3.43),.075,white)
    if i:
        for j in range(int(l/3.82)):window(l*(j+.5)/int(l/3.82),1.25)
    else:
        for t in {13:[1.21,6.52,10.28],16:[1.33,3.34],18:[1.65,4.86]}[num]:
            window(t,1.66 if num==18 else 1.36)
        bar(door,.114,1.36,1.54,.236,2.54,white)
        bar(door,.28,1.31,1.31,.129,2.36,'5c4840' if num==13 else '527263')
        bar(door,.36,1.88,.96,.059,.92,'435565')
        bar(door+.5,.43,1.34,.04,.083,.32,'d8b27f')
        bar(door,.64,2.69,2.14,1.42,.119,roof)
    if num==16 and i%2==0:
        face([(0,0,3.49),(l/2,0,5.94),(l,0,3.49)],wall)
        for s in [-1,1]:rod((l/2,.11,5.94),(l/2+s*l/2,.11,3.49),.083,white)
        bar(l/2,.061,4.56,.91,.129,1.39,white)
        bar(l/2,.15,4.56,.71,.063,1.21,'737f82')
    rotate(prior,atan2(v-y,u-x),x,y)
if num==16:
    for s in (1,3):
        A,B,C,D=[plan[(j+s)%4] for j in range(4)]
        def ridge(a,b):return ((a[0]+b[0])/2,(a[1]+b[1])/2,5.94)
        face([(*A,3.49),ridge(A,D),ridge(B,C),(*B,3.49)],roof)
        for j in range(42):
            t=j/42
            rod((A[0]*(1-t)+B[0]*t,A[1]*(1-t)+B[1]*t,3.49),tuple(m*(1-t)+n*t for m,n in zip(ridge(A,D),ridge(B,C))),.029,'777671',n=5)
else:
    verts,faces,pitch,_=json.loads((root/'maps/roof-data.js').read_text().split('=',1)[1])[str(osm)]
    check_eaves(plan,verts,local)
    for indices in faces:
        face([(*local(*verts[k][:2]),3.49+verts[k][2]*pitch) for k in indices[::-1]],roof)
if num==18:
    bar(11.87,.52,1.11,4.85,1.09,3.27,'d9b7ac')
    bar(11.87,.46,2.84,5.21,1.83,.19,'676560')
    for s in [-1,1]:
        bar(11.87+s*.985,1.105,1.19,1.94,.13,2.47,'afb4bc')
        bar(11.87+s*.16,1.21,1.18,.053,.08,.28,iron)
    for j in range(26):bar(9.38+j*.198,.47,2.95,.06,1.79,.047,'80807d')
    for t in [8,10.9]:rod((t,-3,3.63),(t,-3,6.68),.092,'959ca2')
else:
    bar(w*.41,-4.35,5.06,.64,.65,2.86,'9e6d55')
    bar(w*.41,-4.35,6.53,.81,.82,.127,iron)
finish(name+'House','building')
bar(door,.71,-.18,2.13,1.42,.59,stone)
if num==16:
    for t in [.26,2.28,4.27]:
        bar(t,1.89,1.24,.088,.09,2.73,green)
        rod((t,.04,2.92),(t,1.89,2.58),.041,green)
    for z in [.17,1.29,2.58]:bar(2.26,1.89,z,4.12,.06,.062,green)
    for j in range(26):bar(.27+j*.16,1.89,.71,.027,.035,1.16,green)
    for j in range(38):
        t=.24+j*.111
        z=2.57+.14*sin(t*4.3)
        rod((t,1.88,z),(t+.25,2.06,z+.15),.17,['737339','84853e','9e6037'][j%3],.068,n=5)
elif num==18:
    for t in [.21,3.02,5.86]:
        bar(t,1.14,.67,.34,.31,1.83,white)
        bar(t,1.14,1.61,.42,.4,.12,stone)
    for t in [1.61,4.44]:
        bar(t,1.14,.74,2.56,.086,1.19,'984a41')
        bar(t,1.14,.18,2.58,.22,.52,stone)
else:
    for s in [-1,1]:
        bar(.49+s*.78,3.09,.74,1.55,.16,1.92,'325684')
        bar(.49+s*.78,3.09,1.87,1.56,.069,.061,'385677')
    for j in range(5):bar(j*.78-1.07,3.09,1.73,.049,.09,.38,'365477')
    for t in [5,7.3,9.6,11.9]:bar(t,3.09,.68,.113,.11,1.95,iron)
    for z in [.21,1.38]:bar(8.43,3.09,z,6.96,.07,.07,iron)
finish(name+'Site','site')
export(f'{name}-{osm}.blend',name+'Kit')
