import json
from math import hypot,atan2,cos,sin
from mesh_kit import bm,bar,rod
from site_export import root,scene,finish,export
from square_kit import face,rotate
from square_kit import window
from brick_courses import brickwork,horizontal_joint
osm=284291879
scene['osm']=str(osm)
name='hal9'
start,step=0,-1
rows=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
points=next(r[1] for r in rows if len(r)>4 and r[4]==osm)
points=[tuple(map(float,s.split(','))) for s in points[1:].split()[:-1]]
X,Z=points[start]
U,V=points[(start+step)%4]
a=atan2(V-Z,U-X)
def local(x,z):
    return ((x-X)*cos(a)+(z-Z)*sin(a),(x-X)*sin(a)-(z-Z)*cos(a))
plan=[local(*points[(start+step*j)%4]) for j in range(4)]
assert all(y<0 for x,y in plan[2:]), "footprint extends into street"
w=plan[1][0]
white,iron,stone,green='f3eee6','434849','888279','324b41'
h,peak=6.26,9.12
wall,roof='e2ded1','54535a'
door=w/2
for i,(x,y) in enumerate(plan):
    u,v=plan[(i+1)%4]
    l=hypot(u-x,v-y)
    prior=set(bm.verts)
    for lo,hi,c in [(-1,.47,'706c66'),(.47,h,wall)]:
        face([(0,0,lo),(0,0,hi),(l,0,hi),(l,0,lo)],c)
    if i%2==0:
        brickwork(l,.52,39,'b9b3a5')
        face([(0,0,h),(l*.5,0,peak),(l,0,h)],wall)
        for j in range(1,20):
            dx=j*.144*l/(2*(peak-h))
            z=h+j*.144
            face([(dx,.012,z),(dx,.012,z+.013),(l-dx,.012,z+.013),(l-dx,.012,z)],'b9b3a5')
        for j in range(3):
            for k in range(3-j):
                bar(l/2+(k-1+j/2)*.24,.037,7.88+j*.22,.21,.067,.185,iron)
        for t in (0,l):rod((t,.11,h),(l/2,.11,peak),.104,roof)
    else:
        for j in range(39):horizontal_joint(l,.52+j*.144,'b9b3a5')
    for z in [3.14,h-.06]:bar(l/2,.077,z,l,.21,.12,'8f897e')
    if i==2:
        # Tall frosted pane and narrow low lights seen from Miniaila.
        for t,z,b,d in [(l*.53,4.59,1.02,2.31),(l*.53,2.46,1.1,.62),(l*.68,2.37,.56,.4)]:
            bar(t,.08,z,b+.16,.17,d+.17,'8d887f')
            bar(t,.183,z,b,.061,d,'a6b8bf' if b>1 else '505150')
            for side in (-1,1):
                bar(t+side*(b/2+.028),.213,z,.055,.063,d+.09,white)
            bar(t,.214,z+d/2+.024,b+.11,.065,.046,white)
            bar(t,.142,z-d/2-.078,b+.26,.33,.109,white)
        bar(l*.62,.081,2.78,.17,.16,.17,iron)
    elif not i:
        for t in [1.71,l-1.71]:
            for z in [1.76,4.75]:window(t,z,1.78,1.62)
        window(door,4.74,1.18,1.88)
    else:
        for t in [1.61,4.48] if i==1 else [l*.5]:
            window(t,4.76,1.19,1.62)
            if i==1:window(t,1.78,1.19,1.52)
    rotate(prior,atan2(v-y,u-x),x,y)
for s in (1,3):
    A,B,C,D=[plan[(j+s)%4] for j in range(4)]
    def apex(p,q):return ((p[0]+q[0])/2,(p[1]+q[1])/2,peak)
    face([(*A,h),apex(A,D),apex(B,C),(*B,h)],roof)
    rod((*A,h),(*B,h),.106,'747071')
rod(apex(plan[0],plan[1]),apex(plan[2],plan[3]),.107,roof)
bar(1.65,-4.55,6.99,.39,.39,2.89,white)
bar(1.65,-4.55,8.48,.5,.5,.16,iron)
rod((1.65,-4.55,8.56),(1.65,-4.55,8.79),.32,iron,.041,n=4)
for t in [.14,w-.14]:rod((t,.16,.24),(t,.16,h),.078,'888581')
bar(door,.09,1.34,1.54,.19,2.67,'887c6f')
bar(door,.22,1.34,1.31,.1,2.42,'563d36')
bar(door,.29,1.8,.99,.053,1.11,'42535a')
bar(door-.48,.34,1.07,.06,.09,.26,white)
bar(door,.81,2.79,2.51,1.79,.15,roof)
for s in [-1,1]:rod((door+s*.98,.1,2.18),(door+s*.98,1.36,2.73),.04,iron)
finish(name+'House','building')
bar(door,.71,-.18,2.13,1.42,.59,stone)
def fence(a,b,d,n):
    bar((a+b)/2,d,.61,b-a,.14,1.95,'96918b')
    bar((a+b)/2,d,1.84,b-a,.12,.58,'8f4335')
    # Narrow folds in the upper sheet, visible from the Miniaila junction.
    for j in range(n):
        mid=a+(b-a)*(j+.5)/n
        span=(b-a)/n-.46
        bar(mid,d,1.555,span,.17,.047,'6b4c42')
        bar(mid,d,2.13,span,.175,.057,'69362d')
        for k in range(1,12):
            bar(mid+span*(k/12-.5),d,1.84,.025,.146,.52,'81352b')
    for j in range(n+1):
        t=a+(b-a)*j/n
        bar(t,d,.86,.46,.43,2.77,wall)
        for k in range(12):bar(t,d,.2+k*.165,.467,.437,.015,'b9b3a5')
        bar(t,d,2.27,.55,.53,.112,stone)
fence(-1,11,-10.65,4)
for a,b in [(-1,door-1.65),(door+1.65,11)]:
    fence(a,b,11.76,2)
    bar((a+b)/2,3.83,-.083,3.12,1.62,.24,'605143')
    for s in [-1,1]:bar((a+b)/2,3.83+s*.81,.05,3.31,.106,.23,stone)
finish(name+'Site','site')
export(f'{name}-{osm}.blend',name+'Kit')
