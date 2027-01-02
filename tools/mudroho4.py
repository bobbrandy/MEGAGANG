"""No. 4. Front runs toward the southwest, street along negative local Y."""
import json
from math import hypot,atan2
from mesh_kit import bar,rod,bm,slot_for
from site_export import root,scene,finish,export
from mathutils import Matrix
scene['osm']='95928819'
nodes,rings,slope,tone=json.loads((root/'maps/roof-data.js').read_text().split('=',1)[1])[scene['osm']]
length=hypot(19.51,19.1)
cream,stone,trim,glass='e4c487','968775','fff5e0','485760'
def local(x,z,r):
    dx,dz=x-633.81,z-437.19
    return ((-19.51*dx+19.1*dz)/length,(19.1*dx+19.51*dz)/length,8.3+r*slope)
points=[local(*v) for v in nodes]
roof=[bm.verts.new(v) for v in points]
for ring in rings:
    f=bm.faces.new([roof[j] for j in ring])
    f.normal_update()
    if f.normal.z<0:f.normal_flip()
    f.material_index=slot_for(tone)
for a,b in [(0,4),(1,4),(2,5),(3,5),(4,5)]:
    rod(points[a],points[b],.074,'547168',n=6)
def box(t,d,y,w,r,h,c):
    bar(t,-d,y,w,r,h,c)
def window(t,y,grille):
    box(t,.07,y,1.52,.17,2.4,trim)
    box(t,.18,y,1.32,.08,2.19,glass)
    box(t,.24,y,.067,.067,2.17,trim)
    box(t,.24,y+.54,1.37,.077,.075,trim)
    box(t,.22,y-1.21,1.75,.39,.11,trim)
    if grille:
        for i in range(-4,5):
            box(t+i*.146,.3,y,.023,.022,2.17,'535353')
        for dy in (-.62,.62):
            box(t,.303,y+dy,1.38,.025,.025,'535353')
for i in range(4):
    x,y,_=points[(i+1)%4]
    u,v,_=points[i]
    l=hypot(u-x,v-y)
    prior=set(bm.verts)
    box(l/2,-.12,4.14,l,.24,8.32,cream)
    box(l/2,.045,.36,l,.18,.74,stone)
    for z,r,h in [(.77,.27,.11),(4.06,.21,.11),(7.64,.33,.2),(7.88,.51,.14),(8.18,.67,.23)]:
        box(l/2,.35*r,z,l+.19,r,h,trim)
    for t in (.38,l-.38):
        for j in range(16):
            box(t,.084,1.03+j*.42,.76,.21,.385,'f1dfbf')
    count=8 if i in (1,3) else 4
    for j in range(count):
        t=(j+.5)*l/count
        if i==3 and j==1:continue
        for k in (0,1):
            window(t,2.26+3.68*k,k==0)
            if i==3:
                for s in (-1,1):
                    box(t+s*.84,.117,2.26+k*3.68,.112,.22,2.57,trim)
                box(t,.15,3.54+k*3.68,1.96,.28,.13,trim)
        if i in (1,3) and j in (2,4,6):
            box(t+.97,.4,4.69,.75,.49,.5,'dedad1')
            rod((t+1.04,-.64,4.69),(t+1.04,-.68,4.69),.189,'74736d',n=12)
    rod((l-.95,-.29,.21),(l-.95,-.29,8.12),.079,'81796c')
    transform=Matrix.Translation((x,y,0)) @ Matrix.Rotation(atan2(v-y,u-x),4,'Z')
    for vert in set(bm.verts)-prior:
        vert.co=transform @ vert.co
# Entrance bay with a projecting pediment and two white posts.
t=length*1.5/8
window(t,5.94,False)
box(t,.11,1.97,2.3,.28,2.97,'513d34')
for s in (-1,1):
    box(t+s*.48,.29,1.96,.88,.12,2.59,'684739')
    box(t+s*.48,.375,2.21,.65,.051,1.61,'3c4950')
    box(t+s*.127,.44,1.67,.04,.078,.52,'d0ad67')
    box(t+s*1.37,1.41,2.08,.29,.34,3.11,trim)
    for y in (.78,3.44):box(t+s*1.37,1.41,y,.42,.49,.23,trim)
    bar(t+s*.96,-.86,4.19,2.13,2.02,.16,'434853',s*.355)
box(t,1.79,3.67,3.78,.17,.38,'344779')
for d in (.05,1.82):
    verts=[bm.verts.new((t+a,-d,h)) for a,h in [(-1.91,3.82),(1.91,3.82),(0,4.53)]]
    bm.faces.new(verts).material_index=slot_for('525561')
box(t-1.92,.17,2.19,.71,.18,.86,'314678')
finish('mudroho4Office','building')
for j in range(4):
    d=3.14-.35*j
    box(t,d/2,.07+.14*j,3.73,d,.14,stone)
    box(t,d,.12+.14*j,3.75,.084,.036,'c6b8a5')
for a in (-1,1):
    x=t+a*1.79
    for d,h in [(1.48,1.54),(2.07,1.54),(3.14,1.12)]:
        box(x,d,h/2,.044,.044,h,'696863')
    rod((x,-1.48,1.54),(x,-2.07,1.54),.036,'696863')
    rod((x,-2.07,1.54),(x,-3.14,1.12),.036,'696863')
finish('mudroho4Stairs','site')
# Lawn, kerbs, forecourt posts and wrought-iron boundary towards No. 10.
for j in range(16):
    x=9.5+j
    box(x,2.81,-.014,1,3.87,.12,'75874e')
    box(x,4.75,.054,1,.15,.19,'e3ded2')
    for side in (-1,1):
        crown=.51+.034*((j+side)%3)
        box(x+side*.24,4.18,crown-.08,.48,.68,.16,'577541' if j%2 else '476733')
    box(x,4.18,.22,.997,.79,.51,['486433','53683b','3f5834'][j%3])
for x in (9,25):
    box(x,2.81,.05,.15,3.87,.18,'e3ded2')
for j in range(5):
    x=-.85-j*1.89
    box(x,1.74,1.01,.22,.22,2.03,'514e4a')
    box(x,1.74,2.05,.32,.32,.11,'999287')
    if j==4:continue
    for h in (.28,1.64):box(x-.945,1.74,h,1.89,.058,.081,'424747')
    for k in range(1,10):
        box(x-k*.189,1.74,.94,.037,.039,1.67,'424747')
for j in (0,1,3,4):
    box(1.11+j*1.83,6.77,.35,.096,.096,.71,'797773')
finish('mudroho4Garden','grounds')
export('mudroho4-95928819.blend','mudroho4Site')
