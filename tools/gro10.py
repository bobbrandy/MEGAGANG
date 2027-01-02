"""Street and lane elevations of the corner house at Hrodzynskykh 10/2."""
import json
from math import hypot,atan2,cos,sin,pi
from mesh_kit import bm,bar,rod
from site_export import root,scene,finish,export
from square_kit import face,rotate,window
from brick_courses import brickwork

osm=284275898
scene['osm']=str(osm)
rows=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
path=next(r[1] for r in rows if len(r)>4 and r[4]==osm)
points=[tuple(map(float,s.split(','))) for s in path[1:].split()[:-1]]
X,Z=points[1]
a=atan2(points[2][1]-Z,points[2][0]-X)
def local(x,z):
    return ((x-X)*cos(a)+(z-Z)*sin(a),(x-X)*sin(a)-(z-Z)*cos(a))
plan=[local(*p) for p in points[1:]+points[:1]]
assert all(y<0 for x,y in plan[2:])
w=plan[1][0]
h,peak=6.48,9.76
brick,cap,roof='c27d56','916349','77756e'
steel,white,green='626362','eae6d9','476558'
def diamond(t,z):
    for r,d,c in [(.48,.032,'e1bc8f'),(.37,.067,'426a6c')]:
        face([(t-r,d,z),(t,d,z+r),(t+r,d,z),(t,d,z-r)],c)
for i,(x,y) in enumerate(plan):
    u,v=plan[(i+1)%4]
    l=hypot(u-x,v-y)
    prior=set(bm.verts)
    for lo,hi,c in [(-1,.58,'78736b'),(.58,h,brick)]:
        face([(0,0,lo),(0,0,hi),(l,0,hi),(l,0,lo)],c)
    if i<2:brickwork(l,.61,40,'a56b48')
    bar(l/2,.045,3.33,l,.12,.128,'b37753')
    if i%2:
        face([(0,0,h),(l/2,0,peak),(l,0,h)],brick)
        for j in range(1,21):
            t=j/22
            bar(l/2,.011,h+t*(peak-h),l*(1-t),.025,.014,'a56b48')
        for s in [-1,1]:
            rod((l*.5,.14,peak),(l*.5+s*(l*.5+.2),.14,h-.08),.109,'725446')
            diamond(l*.5+s*2.39,7.44)
        rod((l*.5,.034,8.48),(l*.5,.081,8.48),.17,'503d36',n=12)
    else:
        bar(l/2,.045,h-.09,l+.32,.37,.16,cap)
        rod((0,.24,h-.09),(l,.24,h-.09),.095,steel)
    if i==0:
        for t in [2.41,5.34]:
            window(t,1.87,1.55,1.67)
            window(t,4.95,1.48,1.66)
        window(11.16,1.84,1.59,1.62)
        # Recessed glazing and horizontal boarding on the upper street bay.
        bar(9.86,.52,3.45,5.46,1.19,.21,steel)
        bar(9.86,.54,4.92,5.36,1.13,2.77,'6d5f4e')
        for j in range(6):
            bar(7.67+j*.88,1.136,5.42,.78,.073,1.56,'485562')
        for j in range(7):
            bar(9.86,1.149,3.62+j*.153,5.39,.11,.14,'b49c7a' if j%2 else 'bfa784')
        bar(9.86,.62,6.34,5.64,1.49,.14,roof)
    elif i==1:
        for z in [1.71,4.95]:
            for t in [l*.35,l*.64]:window(t,z,1.72,1.62)
        for t in [l*.35,l*.64]:
            bar(t,.143,5.34,1.61,.083,.061,white)
            bar(t,.079,5.86,1.98,.19,.16,cap)
    else:
        for j in range(4):
            for z in [1.82,4.9]:window((j+.5)*l/4,z)
    rotate(prior,atan2(v-y,u-x),x,y)
for s in (0,2):
    A,B,C,D=[plan[(j+s)%4] for j in range(4)]
    def ridge(p,q):return ((p[0]+q[0])/2,(p[1]+q[1])/2,peak)
    face([(*A,h),ridge(A,D),ridge(B,C),(*B,h)],roof)
    for j in range(60):
        t=j/60
        rod((A[0]*(1-t)+B[0]*t,A[1]*(1-t)+B[1]*t,h),tuple(m*(1-t)+n*t for m,n in zip(ridge(A,D),ridge(B,C))),.033,'898880',n=5)
for t in [.18,w-.18]:
    rod((t,.24,.31),(t,.24,h-.1),.072,steel)
    rod((t,.24,h-.1),(t,.13,h),.072,steel)
    for z in (.58,2.82):bar(t,.19,z,.19,.3,.065,'657675')
    rod((t,.24,.31),(t,.47,.21),.074,steel)
door=8.25
bar(door,.11,1.34,1.57,.25,2.68,'624331')
bar(door,.26,1.65,1.18,.065,1.33,'42525a')
bar(door+.5,.33,1.11,.052,.09,.28,white)
bar(door,.73,2.85,2.49,1.65,.16,steel)
finish('gro10House','building')
bar(door,.71,-.18,2.13,1.42,.59,'81796e')
for a,b in [(0,6.76),(9.74,w)]:
    n=round((b-a)/.148)
    for j in range(n):
        bar(a+(j+.5)*(b-a)/n,4.35,.69,.132,.068,1.89,green if j%3 else '557468')
    for z in [.26,1.42]:bar((a+b)/2,4.35,z,b-a,.15,.076,steel)
    for t in [a,b]:
        bar(t,4.35,.72,.28,.31,2.07,'c4baa8')
        bar(t,4.35,1.79,.38,.38,.11,steel)
# Short return along the alley. Keep the corner path clear.
for j in range(31):bar(w+.49,4.35-j*.173,.57,.084,.162,1.81,'93806b' if j%2 else '897b69')
for z in [.19,1.31]:bar(w+.49,1.75,z,.15,5.39,.081,'736457')
# Low white gable faces the lane behind the main brick volume.
prior=set(bm.verts)
bar(2.42,-2.14,1.08,4.84,4.28,3.21,'ddd9cb')
brickwork(4.84,.22,17,'b6b2a7')
face([(0,0,2.685),(2.42,0,4.07),(4.84,0,2.685)],'d8d6c9')
face([(0,-4.28,2.685),(4.84,-4.28,2.685),(2.42,-4.28,4.07)],'d8d6c9')
for t in [-.17,5.01]:
    face([(t,.28,2.59),(2.42,.28,4.07),(2.42,-4.48,4.07),(t,-4.48,2.59)],roof)
    rod((t,.28,2.59),(2.42,.28,4.07),.084,steel)
    for k in range(25):
        d=.24-k*.193
        rod((t,d,2.59),(2.42,d,4.07),.036,'888880',n=5)
window(2.42,1.46,2.04,1.47)
bar(2.42,.18,2.42,2.61,.39,.14,white)
rotate(prior,-pi/2,w+.08,-16.53)
finish('gro10Site','site')
export('gro10-284275898.blend','gro10Kit')
