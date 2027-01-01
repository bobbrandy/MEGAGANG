"""Mudroho 22. Local axes south, east, up from the entrance."""
from mesh_kit import bar,rod,bm,slot_for
from site_export import scene,finish,export
from mathutils import Matrix
from math import hypot,atan2,cos,sin,tau
scene['osm']='96712970'
outline=[(960.52,132.82),(940.32,152.22),(940.32,162.42),(959.62,183.63),
         (968.12,175.93),(956.02,161.82),(957.52,154.72),(969.42,142.42)]
def local(x,z,h):
    return z-157.46,x-940.32,h
# Estimated hips and ridge, with a valley meeting the courtyard.
nodes=[local(x,z,8.58) for x,z in outline]+[local(x,z,10.32) for x,z in
    [(960,141.8),(949,157.4),(960,175)]]
verts=[bm.verts.new(p) for p in nodes]
for indices in [(0,1,9,8),(1,2,9),(2,3,10,9),(3,4,10),(4,5,9,10),
                (5,6,9),(6,7,8,9),(7,0,8)]:
    f=bm.faces.new([verts[j] for j in indices])
    f.material_index=slot_for('85898a')
for a,b in [(8,9),(9,10),(0,8),(7,8),(3,10),(4,10)]:
    rod(nodes[a],nodes[b],.075,'a1a5a4',n=6)
def transform(i):
    x,z=outline[i]
    u,v=outline[i+1]
    bm.transform(Matrix.Translation(local(x,z,0)) @ Matrix.Rotation(atan2(u-x,v-z),4,'Z'))
finish('ceremonyRoof','building')
for i in (0,2):
    x,z=outline[i]
    u,v=outline[i+1]
    for j in range(5):
        t=(hypot(u-x,v-z)-3.6)*(j+.5)/5+(0 if i else 3.6)
        rod((t,-.51,4.54),(t,-.56,4.54),.248,'f1ede0',n=16)
        rod((t,-.56,4.54),(t,-.58,4.54),.168,'bdb7ad',n=16)
        bar(t,-.39,1.35,2.88,.32,.46,'aaa59d')
        bar(t,-.41,1.59,2.98,.39,.065,'ded8cb')
    transform(i)
    finish('ceremonyBays'+str(i),'trim')
bar(14,-2.14,-.12,26,3.18,.53,'849454')
for d in (.62,3.72):
    bar(14,-d,-.06,26,.17,.54,'ddd9cb')
for t in (1,27):
    bar(t,-2.17,-.06,.17,2.95,.54,'ddd9cb')
for h in (.33,.89):
    bar(14,-3.72,h,26,.046,.048,'933b34')
for k in range(14):
    bar(1+2*k,-3.72,.59,.071,.071,.84,'efeadd')
for k in range(26):
    t=1.5+k
    pts=[(t+.27*cos(a*tau/12),-3.72,.61+.27*sin(a*tau/12)) for a in range(12)]
    for a,b in zip(pts,pts[1:]+pts[:1]):
        rod(a,b,.018,'aa493b',n=4)
transform(0)
finish('ceremonyGarden','site')
export('ceremony-96712970.blend','ceremonySite')
