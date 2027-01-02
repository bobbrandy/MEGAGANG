"""BNAU residence 3. Local X runs southwest, negative Y faces the street."""
from mesh_kit import bar,rod,bm,slot_for
from site_export import root,scene,finish,export
from math import hypot,atan2
from mathutils import Matrix
import json
scene['osm']='95928821'
nodes,rings,slope,tone=json.loads((root/'maps/roof-data.js').read_text().split('=',1)[1])[scene['osm']]
length=hypot(50.6,46.61)
h=14.44
def local(x,z,r):
    dx,dz=x-745.71,z-337.16
    return ((-50.6*dx+46.61*dz)/length,(46.61*dx+50.6*dz)/length,h+r*slope)
points=[local(*row) for row in nodes]
roof=[bm.verts.new(p) for p in points]
for ring in rings:
    f=bm.faces.new([roof[j] for j in ring])
    f.normal_update()
    if f.normal.z<0:f.normal_flip()
    f.material_index=slot_for(tone)
for a,b in [(18,19),(20,21),(12,13),(13,15),(15,14),(16,17)]:
    rod(points[a],points[b],.075,'7f3836',n=6)
teal,white,iron='53b2b1','f5f1e4','494747'
def box(t,d,y,w,r,height,c):
    bar(t,-d,y,w,r,height,c)
def window(t,y,street,level):
    box(t,.074,y,1.56,.12,2.01,white)
    box(t,.15,y,1.42,.045,1.89,'4c6069')
    box(t,.19,y,.065,.052,1.92,white)
    box(t,.19,y+.48,1.47,.052,.066,white)
    box(t,.18,y-1.04,1.77,.36,.103,white)
    if street:
        for s in (-1,1):
            box(t+s*.783,.143,y,.074,.11,2.04,white)
        if level==0:
            for j in range(7):
                box(t+(j-3)*.214,.26,y-.23,.023,.024,1.51,iron)
        if level==2:
            box(t,.15,y+1.14,1.83,.26,.17,white)
def lintel(t):
    verts=[bm.verts.new((t+dx,-d,y)) for d in (.1,.26)
           for dx,y in [(-.78,3.21),(.78,3.21),(1.12,3.73),(-1.12,3.73)]]
    for ring in [(4,5,6,7),(0,3,2,1),(0,1,5,4),(2,3,7,6),(1,2,6,5),(3,0,4,7)]:
        bm.faces.new([verts[j] for j in ring]).material_index=slot_for(white)
# Reverse each mapped edge so the negative local Y axis points outside.
for i in range(12):
    x,y,_=points[(i+1)%12]
    u,v,_=points[i]
    span=hypot(u-x,v-y)
    prior=set(bm.verts)
    front=i==3
    public=i in (2,3,4)
    box(span/2,-.13,h/2,span,.26,h,teal)
    box(span/2,.055,.35,span,.135,.71,'665e60')
    for z,depth,thick,c in [(.72,.23,.09,'817a78'),(7.23,.37,.15,white),
                            (13.83,.35,.21,white),(14.12,.54,.12,white),(14.34,.81,.19,white)]:
        box(span/2,depth*.34,z,span+.11,depth,thick,c)
    if public:
        box(span/2,.27,13.68,span,.22,.067,'e1e2d9')
        box(span/2,.22,7.01,span,.11,.056,white)
        for k in range(int(span/.56)):
            box((k+.5)*.56,.25,13.98,.16,.28,.19,white)
        for k in range(12):
            box(span/2,.014,.96+k*.515,span,.033,.019,'448f91')
    count=17 if front else (5 if public else int(span/3.52))
    for j in range(count):
        t=(j+.5)*span/count
        entrance=(front and j==8) or (i==9 and j==count//2)
        for k in range(4):
            if k==0 and entrance:continue
            window(t,2.18+k*3.48,public,k)
        if entrance:
            box(t,.16,1.7,2.16,.33,3.1,iron)
            box(t,.36,1.67,1.83,.096,2.72,'4a3028')
            box(t,.43,2.84,1.69,.06,.36,'37484f')
            for s in (-1,1):
                box(t+s*1.14,.28,1.76,.21,.4,3.32,white)
                box(t+s*.085,.475,1.6,.04,.055,.54,'cea971')
            box(t,.39,3.42,2.76,.86,.21,white)
            box(t,1.04,.086,3.13,2.08,.17,'938b82')
            box(t-1.86,.19,2.17,.82,.16,.53,'2d4d70')
        elif public and j%2==0:lintel(t)
        if front and j in (3,6,8,10,13):
            box(t,.53,7.36,2.68,1.13,.14,white)
            for s in (-1,1):
                box(t+s*1.25,.58,7.84,.113,1.01,.92,white)
            for k in range(11):
                box(t+(k-5)*.22,1.01,7.8,.079,.095,.81,white)
            box(t,1.01,8.25,2.68,.22,.115,white)
    if public:
        for t in ([.65,span-.65,span/2-2.02,span/2+2.02] if front else [.65,span-.65]):
            box(t,.105,10.6,.52,.24,6.69,white)
            box(t,.185,13.74,.81,.41,.19,white)
        for t in (1.19,span-1.19):
            for height in (.86,3.67,7.28,10.48,13.35):
                box(t,.32,height,.195,.276,.055,'6d7773')
            rod((t,-.36,.41),(t,-.36,14.18),.074,'879494')
    transform=Matrix.Translation((x,y,0)) @ Matrix.Rotation(atan2(v-y,u-x),4,'Z')
    for vert in set(bm.verts)-prior:
        vert.co=transform @ vert.co
finish('dorm12Hall','building')
for start,end in [(1,31.7),(37.1,67.1)]:
    for j in range(12):
        width=(end-start)/12
        t=start+(j+.5)*width
        box(t,3.52,-.025,width,4.35,.17,'718545')
        box(t,5.72,.15,.017,.153,.015,'8e8984')
        box(t,5.72,.05,width,.15,.19,'dcd9cd')
        box(t,5.16,.29,width-.03,.79,.51,['486233','526b36','415b37'][j%3])
    for t in (start,end):
        box(t,3.52,.05,.14,4.36,.19,'dfded8')
# Estimated courtyard access, from the rear threshold to the existing walk.
for j in range(21):
    box(33.46,-17.5-j,.003,2.52,1,.084,'a79e92' if j%2 else 'afa698')
# Turn east to meet the existing paved path at (760,388).
# Join both runs at the same grade.
start=33.46
for j in range(13):
    p=[]
    for q,r in [(j,-1.26),(j,1.26),(j+1,1.26),(j+1,-1.26)]:
        dx=q+max(0,1-q/4)*r*(-50.6/46.61)
        t=start+(-50.6*dx+46.61*r)/length
        y=38+(46.61*dx+50.6*r)/length
        p.append(bm.verts.new((t,y,.049)))
    bm.faces.new(p).material_index=slot_for('a79e92' if j%2 else 'afa698')
finish('dorm12Beds','site')
# Small shelter and paper stand at the south-west corner.
steel='525659'
box(60,7.42,2.58,6.45,1.82,.16,steel)
box(60,8.31,2.44,6.45,.14,.27,'7b716a')
for t in (56.96,60,63.04):
    box(t,6.74,1.28,.092,.092,2.56,steel)
box(58.56,7.46,1.16,2.5,1.29,2.34,'706556')
box(58.56,8.13,1.41,2.24,.11,1.36,'3a484c')
for j in range(8):
    for k in range(4):
        box(57.6+j*.27,8.2,.96+k*.295,.234,.02,.262,
            ['858c91','ba6852','d1ba8c','666a83'][(j+k*3)%4])
for t in (60.56,62.63):
    box(t,7.17,.28,.11,.5,.56,steel)
for d in (6.97,7.15,7.33):
    box(61.6,d,.55,2.69,.16,.084,'816045')
finish('dorm12Stop','shelter')
export('dorm12-95928821.blend','dorm12Site')
