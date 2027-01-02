"""Park entrance, provisional uses of the two mapped footprints."""
from math import hypot,atan2
import sys,json
from mesh_kit import bm,bar,rod
from square_kit import face,rotate
from site_export import root,scene,finish,export

osm=sys.argv[1]
scene['osm']=osm
key,h,front={'1571745906':('parkDiner',4.1,5),'1571745905':('parkWest',6.74,3)}[osm]
diner=key=='parkDiner'
rows=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
path=next(r[1] for r in rows if len(r)>4 and r[4]==int(osm))
p=[tuple(map(float,s.split(','))) for s in path[1:].split()]
X,Z=p[0]
frame,red,stone,metal='35383a','b72334','a29c93','a2a9ab'
def edge(i):
    (u,v),(x,z)=p[i:i+2]
    return hypot(u-x,v-z),atan2(z-v,u-x),x-X,Z-z

face([(x-X,Z-z,h) for x,z in p[:-1]],'666868')
for i in range(len(p)-1):
    l,a,x,y=edge(i)
    prior=set(bm.verts)
    mid=l/2
    face([(0,0,-2),(0,0,h),(l,0,h),(l,0,-2)],'515357' if diner else 'd8d6ca')
    bar(mid,0,-.8,l,.17,2.1,frame)
    bar(mid,0,h+.14,l+.1,.33,.31,metal if not diner else frame)
    bar(mid,.12,h+.32,l+.14,.45,.087,'d0d2cf')
    n=max(1,round(l/(1.91 if diner else 3.09)))
    for j in range(n):
        t=(j+.5)*l/n
        if diner and i in (0,6):
            if j%4==1:
                bar(t,.08,2.91,1.14,.2,.61,frame)
                for k in range(5):bar(t,.19,2.69+k*.11,1.08,.06,.044,'7e8183')
            continue
        for level in range(1 if diner else 2):
            if i==front and not level and abs(t-mid)<1.76:continue
            w=l/n-(.08 if diner else .81)
            z=1.61 if diner else 1.77+3.23*level
            H=2.69 if diner else (1.84 if level else 2.45)
            bar(t,.1,z,w+.14,.19,H+.15,frame)
            bar(t,.22,z,w,.071,H,'415766' if (j+level)%3 else '495e68')
            bar(t,.28,z+.31*H,w,.052,.08,frame)
            if not diner:
                bar(t,.27,z,.062,.07,H,frame)
                bar(t,.18,z-H/2-.1,w+.31,.46,.12,metal)
    if i==front:
        bar(mid,.26,1.34,3.54,.41,2.72,frame)
        for s in (-1,1):
            bar(mid+s*.8,.51,1.33,1.51,.1,2.49,'465d67')
            bar(mid+s*.15,.62,1.23,.065,.09,.66,'e6dfcd')
        bar(mid,.89,2.84,4.78,1.94,.17,frame)
        if diner:
            bar(mid,.29,3.54,l,.34,1.03,red)
            for s in (-1,1):
                for k in range(3):bar(mid+s*(4.42+k*.43),.49,3.54,.21,.089,.96,'f8f2e9')
        else:
            bar(mid,1.86,2.85,4.84,.096,.23,metal)
        for s in (-1,1):
            t=mid+s*2.08
            rod((t,.31,3.01),(t,1.79,2.74),.036,frame)
            bar(mid+s*.8,.58,.21,1.52,.055,.106,metal)
            bar(mid+s*.8,.58,2.39,1.52,.055,.052,metal)
        if diner:
            bar(mid,.46,3.01,l,.09,.078,frame)
            for j in range(n+1):
                if abs(j*l/n-mid)>1.78:bar(j*l/n,.32,1.53,.053,.073,2.94,metal)
        else:
            bar(mid,.17,3.48,l,.51,.12,metal)
            for t in (.28,l-.28):
                rod((t,.34,.31),(t,.34,h+.18),.081,metal)
                for k in (1.1,3.43,6.2):bar(t,.22,k,.19,.33,.06,frame)
    if not diner and i==2:
        for s in (-1,1):
            q=-6.2+s*6.2
            face([(.84,-6.2,h+1.53),(.84,q,h+.56),(l-.84,q,h+.56),(l-.84,-6.2,h+1.53)][::-s],'b7baba')
            for j in range(34):
                t=.84+(l-1.68)*j/33
                rod((t,-6.2,h+1.56),(t,q,h+.58),.032,'838e93',n=4)
        bar(mid,-6.2,h+1.53,l-1.6,.24,.14,metal)
        for t,sign in ((.84,-1),(l-.84,1)):
            face([(t,0,h),(t,0,h+.56),(t,-6.2,h+1.53),(t,-12.4,h+.56),(t,-12.4,h)][::sign],metal)
        for q in (0,-12.4):bar(mid,q,h+.28,l-1.68,.084,.56,metal)
    rotate(prior,a,x,y)
finish(key+'House','building')
l,a,x,y=edge(front)
prior=set(bm.verts)
for j in range(6):bar(l/2,.45+.86*j,.01,4.28,.85,.063,'b4aca0')
if diner:
    for s in (-1,1):
        for d in (.83,3.91):bar(l/2+s*2.08,d,.47,.06,.06,.94,metal)
        for z in (.37,.66,.94):bar(l/2+s*2.08,2.37,z,.06,3.18,.06,metal)
        for d in (.83,3.91):bar(l/2+s*2.08,d,.075,.16,.16,.065,frame)
    for row in range(2):
        for j in range(6):
            t,d=l+1.65+j*2.35,1.6+row*2.47
            bar(t,d,.76,.86,.85,.095,'b78c67')
            bar(t,d,.39,.12,.12,.76,frame)
            bar(t,d,.044,.51,.51,.067,frame)
            for s in (-1,1):
                for axis in (0,1):
                    u,v=t+s*.69*axis,d+s*.69*(1-axis)
                    bar(u,v,.43,.45,.46,.083,frame)
                    for side in (-1,1):bar(u+side*.17,v,.18,.045,.43,.41,frame)
                    bar(u+s*.21*axis,v+s*.21*(1-axis),.67,.05 if axis else .45,.45 if axis else .05,.47,frame if j%3 else red)
else:
    for s in (-1,1):
        for j in range(4):bar(l/2+s*(2.82+j*.91),1.44,.05,.89,2.85,.13,stone)
        bar(l/2+s*4.51,2.83,.21,3.91,.21,.43,metal)
        for j in range(4):
            t=l/2+s*(3.04+j*.98)
            bar(t,2.83,.45,.965,.29,.066,stone)
rotate(prior,a,x,y)
finish(key+'Site','site')
export(f'{key}-{osm}.blend',key+'Kit')
