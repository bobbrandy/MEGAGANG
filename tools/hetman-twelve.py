"""Recessed house. Street elevation and yard limits are estimates."""
import json
from math import hypot,atan2,cos,sin
from mesh_kit import bm,bar,rod
from site_export import root,scene,finish,export,check_eaves
from square_kit import face,rotate,window

osm=284255053
scene['osm']=str(osm)
rows=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
path=next(r[1] for r in rows if len(r)>4 and r[4]==osm)
points=[tuple(map(float,p.split(','))) for p in path[1:].split()[:-1]]
X,Z=points[2]
a=atan2(points[1][1]-Z,points[1][0]-X)
def local(x,z):
    return ((x-X)*cos(a)+(z-Z)*sin(a),(x-X)*sin(a)-(z-Z)*cos(a))
plan=[local(*points[(2-j)%4]) for j in range(4)]
w=plan[1][0]
h=3.54
wood,cream,metal='6d4f42','e7e5df','636566'
for i,(x,y) in enumerate(plan):
    u,v=plan[(i+1)%4]
    l=hypot(u-x,v-y)
    prior=set(bm.verts)
    for lo,hi,c in [(-1,.51,'877e71'),(.51,h,cream)]:
        face([(0,0,lo),(0,0,hi),(l,0,hi),(l,0,lo)],c)
    bar(l/2,.055,h-.08,l+.26,.33,.16,wood)
    bar(l/2,.04,.54,l,.13,.09,'bdb4a1')
    for t in [.18,l-.18]:
        rod((t,.16,.34),(t,.16,h),.063,metal,n=6)
        for z in (.56,2.53):bar(t,.13,z,.16,.25,.056,metal)
        rod((t,.16,.34),(t,.42,.19),.065,metal,n=6)
    for t in [[1.52,3.8,8.85],[2.67,7.36],[1.84,5.1,8.13],[4.86]][i]:
        window(t,1.8,1.43,1.62)
        for side in (-1,1):
            bar(t+side*.82,.115,1.8,.105,.15,1.85,wood)
        bar(t,.128,2.77,1.92,.26,.115,wood)
        bar(t,.152,.88,1.98,.37,.11,'b6aa99')
    rotate(prior,atan2(v-y,u-x),x,y)
verts,faces,pitch,_=json.loads((root/'maps/roof-data.js').read_text().split('=',1)[1])[str(osm)]
check_eaves(plan,verts,local)
for indices in faces:
    face([(*local(*verts[k][:2]),h+verts[k][2]*pitch) for k in indices[::-1]],'8b8780')
bar(3.12,-4.76,5.49,.62,.56,2.55,'a56c55')
bar(3.12,-4.76,6.8,.76,.7,.14,metal)
t=6.28
bar(t,.09,1.42,1.61,.2,2.66,wood)
bar(t,.22,1.42,1.34,.097,2.45,'866451')
for x in [t-.29,t+.29]:
    bar(x,.29,1.91,.51,.07,1.12,'465963')
    bar(x,.29,.8,.51,.07,.87,wood)
bar(t-.49,.355,1.26,.048,.12,.24,'dcbe78')
bar(t,.78,2.86,2.38,1.71,.14,metal)
for x in (t-.96,t+.96):
    rod((x,.16,2.18),(x,1.35,2.8),.049,metal)
finish('hetman12House','building')
bar(t,.71,-.18,2.18,1.42,.59,'908579')
for a,b in [(0,t-1.42),(t+1.42,w)]:
    n=round((b-a)/.19)
    for j in range(n):
        bar(a+(j+.5)*(b-a)/n,6.37,.54,.127,.072,1.89+.065*sin(j*3.1),'757b63')
        x=a+(j+.5)*(b-a)/n
        rod((x,6.37,1.48),(x,6.37,1.59),.078,'757b63',.006,n=4)
    for x in (a,b,(a+b)/2):
        bar(x,6.37,.66,.17,.18,2.13,'676650')
    for z in (.27,1.23):bar((a+b)/2,6.29,z,b-a,.09,.089,'535944')
    bar((a+b)/2,2.36,-.1,b-a-.36,1.06,.27,'685546')
    bar((a+b)/2,2.91,.008,b-a-.24,.1,.22,'9d9787')
finish('hetman12Site','site')
export('hetman12-284255053.blend','hetman12Kit')
