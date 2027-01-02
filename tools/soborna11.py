"""Soborna 11. Front runs toward the southwest, street along negative local Y."""
import json
from math import hypot,atan2
from mesh_kit import bar,rod,bm,slot_for
from site_export import root,scene,finish,export
from mathutils import Matrix
scene['osm']='95929867'
nodes,rings,slope,tone=json.loads((root/'maps/roof-data.js').read_text().split('=',1)[1])[scene['osm']]
length=hypot(36.8,8.3)
cream,stone,trim,glass='c89c78','934a3b','eee9df','455765'
def local(x,z,r):
    dx,dz=x-682.51,z-581.32
    return ((-36.8*dx-8.3*dz)/length,(-8.3*dx+36.8*dz)/length,10.2+r*slope)
points=[local(*v) for v in nodes]
roof=[bm.verts.new(v) for v in points]
for ring in rings:
    f=bm.faces.new([roof[j] for j in ring])
    f.normal_update()
    if f.normal.z<0:f.normal_flip()
    f.material_index=slot_for(tone)
for a,b in [(0,4),(1,4),(2,5),(3,5),(4,5)]:
    rod(points[a],points[b],.074,'57565a',n=6)
def box(t,d,y,w,r,h,c):
    bar(t,-d,y,w,r,h,c)
def pane(t,y,w,h,d=.2,c=trim):
    box(t,d,y,w,.16,h,c)
    box(t,d+.09,y,w-.14,.07,h-.14,glass)
    box(t,d+.16,y,.061,.061,h,c)
    box(t,d+.16,y+.23*h,w,.058,.061,c)
    box(t,d+.1,y-h/2,w+.21,.35,.091,c)

def balcony(t,y,c):
    box(t,.68,y-1.11,3.54,1.58,.18,'aba098')
    for s in (-1,1):
        box(t+s*1.63,.69,y,.1,1.43,2.1,c)
    box(t,1.36,y-.58,3.35,.17,1.06,c)
    for k in range(-7,8):
        box(t+k*.218,1.455,y-.58,.018,.03,.96,'807e76')
    box(t,1.48,y-.055,3.41,.13,.065,trim)
    for k in (-1,0,1):
        pane(t+k*1.08,y+.54,1.08,1.26,1.38,c)
    box(t,.72,y+1.23,3.54,1.64,.13,'666262')

def shop(t,w,c):
    box(t,.19,1.57,w,.33,3.16,trim)
    pane(t,1.45,1.76,2.8,.47)
    for s in (-1,1):
        pane(t+s*(w/4+.42),1.69,w/2-1.07,1.99,.39)
        box(t+s*.137,.68,1.32,.049,.09,.58,'bfaa86')
    box(t,.85,3.02,w+.23,1.83,.14,'615955')
    box(t,1.69,3.36,w+.23,.2,.77,c)

# Edges 3 and 1 face the square and the avenue respectively.
for i in range(4):
    x,y,_=points[(i+1)%4]
    u,v,_=points[i]
    l=hypot(u-x,v-y)
    prior=set(bm.verts)
    box(l/2,-.12,5.08,l,.24,10.24,cream)
    box(l/2,.045,.45,l,.22,.93,stone)
    for h,d in [(1,.21),(9.74,.31),(10.02,.58),(10.19,.89)]:
        box(l/2,.08,h,l+d,d,.14,'8e6e5c' if h<10 else '584b43')
    for t in (1.1,l-1.1):
        rod((t,-.36,.1),(t,-.36,10.1),.072,'746e65')
    if i in (0,2):
        for j in (1,2):pane(5.35,2.03+3.19*j,1.22,1.74)
        if i==2:shop(6.56,10.16,'375477')
        else:pane(5.35,2.13,1.34,1.8)
    else:
        for j in range(12):
            t=(j+.5)*l/12
            for k in range(3):
                if not k and (i==3 and j in (5,6,7,10,11) or i==1 and j in (5,6,7)):continue
                h=2.06+k*3.19
                if k and j in (1,4,7,10):
                    c=['b8b2a1','64807a','e5e4d9','8d7869'][(j+k+i)%4]
                    if i==3 and j==10:c='e5e4d9' if k==1 else 'a2acab'
                    if i==3 and j==7:c='668578' if k==1 else '788ea1'
                    balcony(t,h,c)
                else:pane(t,h,1.65,1.85,c=trim if (k+j)%4 else '68554c')
            if j in (2,8):
                box(t+1,.48,6.65,.8,.55,.56,trim)
                rod((t+1,-.74,6.65),(t+1,-.79,6.65),.201,'757471',n=10)
        if i==3:
            shop(20.3,7.56,'aa3029')
            shop(34.1,5.3,'495f4a')
        else:shop(20.3,8.64,'b42528')
    transform=Matrix.Translation((x,y,0)) @ Matrix.Rotation(atan2(v-y,u-x),4,'Z')
    for vert in set(bm.verts)-prior:vert.co=transform @ vert.co
for t in (8.4,29.3):
    box(t,-6.45,12.58,2.1,.71,3.65,'ac7454')
    box(t,-6.45,14.4,2.32,.94,.18,'62574f')
finish('soborna11House','building')

# Paved walks lead across the grass to the existing square paving.
for t in (20.3,34.1):
    for j in range(12):
        box(t,.5+j,.017,2.52,.994,.065,'b6ac98' if j%2 else 'bcb5a7')
        for side in (-1,1):
            box(t+1.29*side,.5+j,.052,.095,1,.11,'cdcabf')
for a,b in [(2,8),(10,16),(24,30)]:
    for j in range(a,b):
        box(j+.5,6.3,.33,.998,.83,.68,['465632','596642','445636'][j%3])
    box((a+b)/2,6.81,.058,b-a,.16,.18,'b8b4a4')
# Low green steel railings beside the planting, leaving the store approach open.
for a,b in [(2,16),(24,36)]:
    for j in range(a,b+1,2):
        box(j,-18,.54,.088,.09,1.12,'325449')
        box(j,-18,1.122,.126,.126,.047,'527267')
        if j==b:continue
        for h in (.18,.86,1.02):box(j+1,-18,h,2,.056,.049,'406958')
        for k in range(1,10):box(j+k*.2,-18,.53,.031,.04,.72,'4a7967')
finish('soborna11Hedges','site')
export('soborna11-95929867.blend','soborna11Site')
