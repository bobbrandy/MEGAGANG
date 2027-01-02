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
# Provisional: street panoramas stop at the two ends of the block.
num,wall,roof,h,door={
 284275899:(4,'dfdcd2','776960',3.49,1.58),
 284275901:(6,'d1c6b4','878887',6.26,5.21)
}[osm]
start,step=3,-1
name='gro'+str(num)
X,Z=points[start]
U,V=points[(start+step)%4]
a=atan2(V-Z,U-X)
def local(x,z):
    return ((x-X)*cos(a)+(z-Z)*sin(a),(x-X)*sin(a)-(z-Z)*cos(a))
plan=[local(*points[(start+step*j)%4]) for j in range(4)]
assert all(y<0 for x,y in plan[2:]), "footprint extends into street"
w=plan[1][0]
white,iron,stone,green='f3eee6','434849','888279','324b41'
from square_kit import window
from brick_courses import brickwork
small=num==4
trim='e8e4d8' if small else 'ded6c6'
for i,(x,y) in enumerate(plan):
    u,v=plan[(i+1)%4]
    l=hypot(u-x,v-y)
    prior=set(bm.verts)
    for lo,hi,c in [(-1,.54,'786e61'),(.54,h,wall)]:
        face([(0,0,lo),(0,0,hi),(l,0,hi),(l,0,lo)],c)
    if small:
        if i in (0,1):brickwork(l,.56,19,'bcb8af')
        if not i:
            face([(0,0,h),(l*.5,0,5.2),(l,0,h)],'af8560')
            for j in range(1,24):
                t=j/24
                height=min(t,1-t)*3.42
                bar(t*l,.033,h+height/2,.024,.064,height,'89664d')
            bar(l/2,.081,4.14,.91,.131,.59,'775844')
            for j in range(5):bar(l/2,.17,3.951+j*.092,.76,.072,.054,'ad947b')
        if i==2:face([(0,0,h),(l/2,0,5.2),(l,0,h)],wall)
    else:
        bar(l/2,.053,3.16,l,.22,.14,'b6ada2')
        for j in range(19):
            z=3.28+j*.15
            face([(0,.018,z),(0,.018,z+.018),(l,.018,z+.018),(l,.018,z)],'a49988')
    bar(l/2,.05,h-.09,l+.29,.37,.18,trim)
    for t in [.14,l-.14]:bar(t,.046,h*.5,.23,.124,h,trim)
    if i==0:bays=[4.43] if small else [1.73,8.65]
    elif small:bays=[l*.24,l*.71] if i!=2 else [l*.5]
    else:bays=[l*.18,l*.5,l*.82]
    for t in bays:
        window(t,1.81,1.53,1.52)
        bar(t,.175,2.14,1.46,.071,.061,trim)
        bar(t,.079,2.72,1.88,.18,.13,'998a7a')
        if small:
            for s in [-1,1]:bar(t+s*.88,.09,1.8,.12,.19,1.77,'778a89')
        else:window(t,4.78,1.48,1.6)
    if not i and not small:
        bar(door,.06,4.79,3.03,.15,1.98,'8e785f')
        for j in range(4):bar(door+(j-1.5)*.732,.16,4.79,.663,.082,1.79,'4f5558' if j<2 else '9b7353')
        bar(door,.21,3.78,3.32,.56,.14,trim)
    rotate(prior,atan2(v-y,u-x),x,y)
if small:
    for s in (1,3):
        A,B,C,D=[plan[(j+s)%4] for j in range(4)]
        def apex(p,q):return ((p[0]+q[0])/2,(p[1]+q[1])/2,5.2)
        face([(*A,h),apex(A,D),apex(B,C),(*B,h)],roof)
        for j in range(41):
            t=j/41
            rod((A[0]*(1-t)+B[0]*t,A[1]*(1-t)+B[1]*t,h),tuple(m*(1-t)+n*t for m,n in zip(apex(A,D),apex(B,C))),.031,'91887c',n=5)
    bar(2.19,-6.07,4.89,.44,.49,2.14,'965f49')
    bar(2.19,-6.07,6.01,.56,.58,.13,iron)
else:
    verts,faces,pitch,_=json.loads((root/'maps/roof-data.js').read_text().split('=',1)[1])[str(osm)]
    check_eaves(plan,verts,local)
    for indices in faces:
        face([(*local(*verts[k][:2]),h+verts[k][2]*.26) for k in indices[::-1]],roof)
    for t in [.35,w-.35]:
        rod((t,.23,.31),(t,.23,h-.14),.071,'827d76')
        rod((t,.23,.31),(t,.44,.21),.074,'827d76')
        for z in (.64,2.62):bar(t,.17,z,.18,.31,.06,'64635f')
        rod((t,.23,h-.14),(t,.12,h),.072,'827d76')
    rod((0,.12,h),(w,.12,h),.08,'827d76')
bar(door,.07,1.32,1.49,.18,2.62,trim)
bar(door,.19,1.32,1.28,.116,2.44,'755446' if small else '534b3e')
bar(door,.28,1.69,1.06,.08,1.24,'41505a')
bar(door+.5,.35,1.11,.052,.11,.31,white)
bar(door,.73,2.77,2.48,1.68,.14,roof)
for s in [-1,1]:rod((door+s*.95,.18,2.22),(door+s*.95,1.22,2.72),.048,iron)
finish(name+'House','building')
bar(door,.71,-.18,2.13,1.42,.59,stone)
depth=2.91 if small else 3.25
def boundary(a,b):
    if small:
        for j in range(24):bar(a+(j+.5)*(b-a)/24,depth,.63,.123,.064,1.53,'61796e')
        for z in [.26,1.22]:bar((a+b)/2,depth,z,b-a,.109,.079,'544d45')
    else:
        bar((a+b)/2,depth,.69,b-a,.087,1.89,'818178')
        bar((a+b)/2,depth,1.66,b-a,.18,.075,'666964')
        for j in range(22):bar(a+(j+.5)*(b-a)/22,depth+.059,.69,.041,.067,1.88,'98988d')
    for t in [a,b]:
        bar(t,depth,.66,.28,.33,2.11,trim)
        bar(t,depth,1.75,.39,.42,.094,stone)
        if small:rod((t,depth,1.79),(t,depth,1.95),.27,stone,.04,n=4)
if small:boundary(3.02,w)
else:
    boundary(0,3.77)
    boundary(6.65,w)
finish(name+'Site','site')
export(f'{name}-{osm}.blend',name+'Kit')
