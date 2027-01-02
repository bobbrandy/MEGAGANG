"""Kurbasa cafe and path pavilion. Coordinates relative to first OSM point."""
import json,sys
from math import hypot,atan2,cos,sin,pi
from mesh_kit import bar,bm,rod,bmesh,paint,Matrix
from square_kit import face,rotate
from site_export import root,scene,finish,export

osm=sys.argv[1]
scene['osm']=osm
key={'1058017110':'whiteCat','132563008':'pathCafe'}[osm]
cat=key=='whiteCat'
h=3.49
rows=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
path=next(r[1] for r in rows if len(r)>4 and r[4]==int(osm))
p=[tuple(map(float,s.split(','))) for s in path[1:].split()]
X,Z=p[0]
white,wood,trim,glass='f4eee3','694d40','e2c3a1','42545d'
def edge(i):
    (x,z),(u,v)=p[i:i+2]
    if not cat:x,z,u,v=u,v,x,z
    return hypot(u-x,v-z),atan2(z-v,u-x),x-X,Z-z

def window(t,w,door=False):
    height=2.79 if door else 2.03
    z=2.93-height/2
    c=white if cat else wood
    bar(t,.08,z,w+.14,.19,height+.16,c)
    bar(t,.19,z,w,.071,height,glass)
    bar(t,.26,2.38,w,.073,.075,c)
    if door:
        bar(t,.27,1.4,.08,.08,2.69,c)
        for s in (-1,1):
            rod((t+s*.19,.39,.99),(t+s*.19,.39,1.46),.029,trim)
        if not cat:
            for s in (-1,1):
                rod((t+s*.81,.14,2.55),(t+s*.81,1.18,3.09),.041,wood,n=5)
                for z0 in (.99,1.46):rod((t+s*.19,.22,z0),(t+s*.19,.39,z0),.028,trim)
            bar(t,.28,.5,w,.09,.75,wood)
            bar(t,.63,3.15,w+.61,1.31,.14,wood)
    else:
        bar(t,.22,.82,w+.21,.38,.09,c)
        if not cat or w>2:
            for s in (-1,1):bar(t+w*s/6,.27,1.91,.068,.071,2.04,white if cat else trim)

face([(x-X,Z-z,h) for x,z in p[:-1][::-1 if cat else 1]],'65554c' if cat else '6b7676')
for i in range(len(p)-1):
    l,a,x,y=edge(i)
    prior=set(bm.verts)
    bar(l/2,0,-.8,l,.19,2.45,'877864')
    face([(0,0,-2),(0,0,h),(l,0,h),(l,0,-2)],'db9366' if cat else 'd4c197')
    bar(l/2,.12,h-.12,l+.27,.51,.31,'9e5941' if cat else wood)
    bar(l/2,.16,h+.11,l+.41,.77,.15,wood)
    if not cat and i!=2:
        n=5 if i==0 else 2
        for j in range(n):
            door=i==0 and j in (0,4)
            window((j+.5)*l/n,1.45 if door else l/n-.41,door)
    if cat and i==3:
        t=3.8
        for s in (-1,1):
            for j in range(6):
                bar(t+s*2.15,.135,.46+j*.071,2.64,.15,.066,
                    ['ae8d69','b8a188','c4aa85'][j%3])
        for j in range(16):
            def handle(k):
                return t+.18*cos(k*pi/8),.46,1.23+.18*sin(k*pi/8)
            rod(handle(j),handle(j+1),.027,white,n=6)
        for s in (-1,1):rod((t+s*.18,.27,1.23),(t+s*.18,.46,1.23),.029,white)
        window(t,1.67,True)
        for s in (-1,1):window(t+s*2.15,2.27)
        bar(t,.36,3.57,7.23,.41,1.02,'833d36')
        bar(t,.28,4.14,7.43,.57,.18,trim)
        for j in range(24):
            def crown(k):
                u=(k-12)/12
                return t+2.42*u,.31,4.19+1.03*(1-u*u)
            u,v=crown(j),crown(j+1)
            face([(u[0],.31,4.11),u,v,(v[0],.31,4.11)],'d39c71')
            rod((u[0],.39,u[2]-.16),(v[0],.39,v[2]-.16),.037,wood,n=5)
            rod(u,v,.086,trim,n=6)
        for j in range(4):window(9.43+j*3.48,1.83)
        for t in (7.72,14.61,21.59):
            bar(t,.21,1.74,.117,.15,3.57,white)
        bar(14.68,1.05,3.25,14.35,2.21,.19,wood)
        for j in range(4):bar(14.68,2.14,3.09+.125*j,14.35,.17,.114,'a55b44')
    if cat and i in (0,1,2,6):
        for j in range(3):window(l*(j+.5)/3,l/3-.36,i==6 and j==0)
    if cat and i==5:
        for j in range(3):window(2+j*3.54,2.23)
    rotate(prior,a,x,y)
if not cat:
    for t,length,rise,col in [(-5.8,5.63,1.04,'737d80'),(5.8,5.63,1.04,'828787'),(0,7.44,1.65,'667579')]:
        prior=set(bm.verts)
        z=h+(.38 if t else .66)
        bar(t,0,z-.16,length,7.51,.32,wood if t else trim)
        corners=[(t+sx*length/2,sy*3.755,z) for sx,sy in [(-1,-1),(1,-1),(1,1),(-1,1)]]
        for j,c in enumerate(corners):
            face([c,corners[(j+1)%4],(t,0,z+rise)],col)
            rod(c,(t,0,z+rise),.051,'474f50')
            end=corners[(j+1)%4]
            rod(c,end,.054,'474f50',n=6)
        rotate(prior,-atan2(16.3,-2.3),527.35-X,Z-377.52)
finish(key+'House','building')
l,a,x,y=edge(3 if cat else 0)
prior=set(bm.verts)
if cat:
    for j in range(8):bar(3.8,.46+j*.88,.009,3.46,.86,.06,'bfae9a')
    bar(14.68,1.04,.046,14.35,2.16,.25,'998370')
    for j in range(5):
        t=7.68+3.51*j
        bar(t,2.01,.71,.37,.38,1.31,trim)
        if j%2==0:bar(t,2.01,2.21,.14,.14,2.04,white)
        else:paint(bmesh.ops.create_icosphere(bm,subdivisions=2,radius=.14,matrix=Matrix.Translation((t,2.01,1.47))),white)
        if j==4:continue
        for z in (.34,.78,1.11):bar(t+1.755,2.01,z,3.21,.073,.061,white)
        for b in range(11):bar(t+.31+b*.29,2.01,.71,.038,.045,.81,white)
    for j in range(3):bar(22.1+j*.35,1.04,.076-j*.045,.35,1.98,.16,'aca190')
else:
    for t in (l*.1,l*.9):
        for k in range(10):bar(t,k*.78+.39,.009,2.11,.767,.062,'b3a896')
rotate(prior,a,x,y)
finish(key+'Site','site')
export(f'{key}-{osm}.blend',key+'Kit')
