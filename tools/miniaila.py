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
# Oblique view from the junction. Colour and hidden elevations are estimates.
small=osm==284303713
name,start,wall,roof,door={
    284303713:('min3',0,'b7654d','616061',8.4),
    284291887:('min2a',2,'b7ce9e','827970',8.92)
}[osm]
h,step=3.49,1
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
trim='e8e4d8' if small else 'ded6c6'
for i,(x,y) in enumerate(plan):
    u,v=plan[(i+1)%4]
    l=hypot(u-x,v-y)
    prior=set(bm.verts)
    for lo,hi,c in [(-1,.54,'786e61'),(.54,h,wall)]:
        face([(0,0,lo),(0,0,hi),(l,0,hi),(l,0,lo)],c)
    if small and i in (0,1):brickwork(l,.56,19,'904f42')
    if small and i in (0,2):
        face([(0,0,h),(l*.5,0,5.2),(l,0,h)],'915e49')
        for j in range(1,31):
            ht=min(j,31-j)*3.42/31
            bar(j*l/31,.018,h+ht/2,.037,.051,ht,'714a3a')
        bar(l/2,.074,4.1,1.05,.13,.69,trim)
        for k in range(6):bar(l/2,.15,3.87+.09*k,.9,.09,.067,'55453c')
    bar(l/2,.055,h-.1,l+.29,.37,.2,trim)
    for t in [.14,l-.14]:bar(t,.046,h*.5,.23,.124,h,trim)
    bays=([1.62,4.04,6.32] if small else [2.28,5.96]) if not i else [l*.23,l*.72]
    for t in bays:
        width=1.38 if small else 1.86
        window(t,1.8,width,1.64)
        if small:
            bar(t,.08,2.77,1.93,.19,.14,'dc9c79')
        else:
            for sign in [-1,1]:
                bar(t+.914*sign,.14,1.79,.112,.13,1.68,white)
                bar(t+.38*sign,.16,1.8,.046,.048,1.64,white)
            bar(t,.12,2.77,2.36,.23,.11,white)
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
bar(door,.07,1.32,1.49,.18,2.62,trim)
bar(door,.19,1.32,1.28,.116,2.44,'755446' if small else '534b3e')
bar(door,.28,1.69,1.06,.08,1.24,'41505a')
bar(door+.5,.35,1.11,.052,.11,.31,white)
bar(door,.73,2.77,2.48,1.68,.14,roof)
for s in [-1,1]:rod((door+s*.95,.18,2.22),(door+s*.95,1.22,2.72),.048,iron)
finish(name+'House','building')
bar(door,.71,-.18,2.13,1.42,.59,stone)
depth=3.62 if small else 3.14
length=door-1.42
count=round(length/(.151 if small else .134))
for j in range(count):
    t=(j+.5)*length/count
    top=1.54+.047*sin(j*.69) if small else 1.79
    bar(t,depth,(top-.28)/2,length/count*(.72 if small else .95),.066,top+.28,
        ('59463b' if j%4 else '685547') if small else ('46544d' if j%3 else '536359'))
for z in [.26,1.22]:
    bar(length/2,depth-.069,z,length,.09,.09,iron)
for j in range(4):
    t=length*j/3
    bar(t,depth,.73,.16,.17,2.01,iron)
    bar(t,depth,1.77,.2,.21,.08,stone)
bar(length-.37,depth+.111,1.12,.41,.13,.32,'536f72' if small else '438978')
bar(length-.37,depth+.184,1.17,.29,.032,.039,iron)
for t in [1.73,5.22]:
    bar(t,1.69,-.056,2.24,1.04,.21,'564636')
    for sign in [-1,1]:bar(t,1.69+sign*.52,.012,2.37,.085,.23,stone)
finish(name+'Site','site')
export(f'{name}-{osm}.blend',name+'Kit')
