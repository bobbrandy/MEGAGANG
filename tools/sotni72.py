import json
from math import hypot,atan2,cos,sin,pi
from mesh_kit import bm,bar,rod
from site_export import root,scene,finish,export
from square_kit import face,rotate
osm=284135116
scene['osm']=str(osm)
rows=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
points=next(r[1] for r in rows if len(r)>4 and r[4]==osm)
points=[tuple(map(float,s.split(','))) for s in points[1:].split()[:-1]]
X,Z=points[2]
a=atan2(points[1][1]-Z,points[1][0]-X)
def local(x,z):
    return ((x-X)*cos(a)+(z-Z)*sin(a),(x-X)*sin(a)-(z-Z)*cos(a))
plan=[local(*points[(2-j)%4]) for j in range(4)]
stone,white,iron,red='d1cdc0','f6f3eb','463636','853644'
h=3.24
def grille(t,y,z,w,height,n):
    for k in range(n+1):
        x=t+w*(k/n-.5)
        for u,v in [(0,.53),(.53,1)]:
            rod((x,y+.12*sin(pi*u),z+height*u),(x,y+.12*sin(pi*v),z+height*v),.022,white,n=5)
    for k in [0,.45,1]:bar(t,y+.12*sin(pi*k),z+height*k,w,.048,.045,white)
for i,(x,y) in enumerate(plan):
    u,v=plan[(i+1)%4]
    l=hypot(u-x,v-y)
    prior=set(bm.verts)
    face([(0,0,-1),(0,0,h),(l,0,h),(l,0,-1)],stone)
    bar(l/2,.014,.025,l,.09,.63,'504140')
    for j in range(22):bar(l/2,.003,.37+j*.13,l,.014,.011,'aaa598')
    bar(l/2,.11,h-.06,l+.38,.29,.15,iron)
    if i==0:
        for t,b,z,H in [(1.8,1.66,1.69,1.24),(4.36,1.7,1.69,1.24),(6.72,1.73,1.43,2.38)]:
            bar(t,.08,z,b+.19,.16,H+.2,white)
            bar(t,.178,z,b,.061,H,'374554')
            bar(t,.24,z,.095,.08,H,white)
            bar(t,.23,z+.24*H,b,.085,.075,white)
            bar(t,.176,z-H/2-.06,b+.34,.33,.105,white)
            if t<6:grille(t,.27,z-H/2,b,H,8)
        bar(6.72,.24,.52,1.76,.12,.58,white)
        bar(6.72,.24,2.94,2.49,.62,.12,white)
        bar(6.72,.21,3.8,2.91,.16,.71,'f3eee1')
        bar(6.72,.304,3.8,2.78,.05,.6,'354c73')
    if i==3:
        bar(4.4,.06,1.72,1.11,.16,1.52,white)
        bar(4.4,.18,1.72,.96,.11,1.33,'515965')
        grille(4.4,.27,1.04,.98,1.36,5)
        bar(1.46,.06,1.68,1.65,.17,1.05,'e4e0d9')
    rotate(prior,atan2(v-y,u-x),x,y)
# Short, steep lower slope with a nearly flat crown.
def ring(inset,z):
    return [(x+inset*(1 if x<4 else -1),y+inset*(-1 if y>-5 else 1),z) for x,y in plan]
for j in range(9):
    low=ring(-.24+j*.119,h+j*.16)
    high=ring(-.24+(j+1)*.119,h+(j+1)*.16)
    for i in range(4):
        face([low[i-1],high[i-1],high[i],low[i]],red)
        rod(low[i-1],low[i],.023,'662732',n=5)
        rod(low[i],high[i],.054,'9d4c55',n=6)
face(high[::-1],'723240')
finish('sotni72House','building')
bar(6.72,.77,-.155,2.73,1.54,.56,'938782')
bar(6.72,1.49,.11,2.79,.15,.035,'b9b1a6')
for j in range(4):
    t=-.22-2.45*j
    z=[0,.03,.09,.32][j]
    bar(t,.16,z+.49,.43,.45,1.9,stone)
    for k in range(9):bar(t,.16,z+.16+k*.14,.45,.47,.018,'a39b90')
    bar(t,.16,z+1.45,.56,.58,.087,red)
    if j==3:break
    for level in [.28,1.13]:bar(t-1.225,.16,z+level,2.45,.06,.053,iron)
    for k in range(1,12):
        def rim(m):return (t-m*2.45/12,.16,z+1.16+.15*sin(pi*m/12))
        rod(rim(k-1),rim(k),.022,iron)
        if k==11:rod(rim(11),rim(12),.022,iron)
        top=1.16+.15*sin(pi*k/12)
        bar(t-k*2.45/12,.16,z+top/2+.065,.034,.035,top-.13,iron)
finish('sotni72Site','site')
export('sotni-72-284135116.blend','sotni72Kit')
