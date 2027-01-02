"""Soborna 1/1. Local east, north, up at game (440,570)."""
import json
from math import atan2,hypot
from mesh_kit import Matrix,bar as b,rod,bm,slot_for
from site_export import root,scene,finish,export

scene['osm']='132151376'
nodes,rings,slope,tone=json.loads((root/'maps/roof-data.js').read_text().split('=',1)[1])[scene['osm']]
cream,peach,plaster,iron,glass='f8f2e2','e5a377','e6d4b5','534337','455969'
h=10.14
points=[(x-440,570-z,h+r*slope) for x,z,r in nodes]
roof=[bm.verts.new(p) for p in points]
for indices in rings:
    face=bm.faces.new([roof[j] for j in indices])
    face.normal_update()
    if face.normal.z<0:face.normal_flip()
    face.material_index=slot_for(tone)

def transform(i):
    x,y,_=points[i]
    u,v,_=points[(i+1)%12]
    return hypot(u-x,v-y),Matrix.Translation((x,y,0)) @ Matrix.Rotation(atan2(v-y,u-x),4,'Z')

def place(mat,old):
    for vertex in set(bm.verts)-old:vertex.co=mat @ vertex.co

def pane(t,y,w,H=1.89,d=.18,c=cream,n=2):
    b(t,d,y,w+.14,.12,H+.13,'776957')
    b(t,d+.09,y,w,.08,H,glass)
    for j in range(n+1):b(t-w/2+w*j/n,d+.16,y,.061,.071,H+.05,c)
    for k in (-.5,.24,.5):b(t,d+.16,y+H*k,w+.06,.081,.063,c)
    b(t,d+.17,y-H/2-.07,w+.26,.36,.078,cream)

def balcony(t,y,closed,c):
    b(t,.62,y,2.03,1.35,.17,'c6b6a0')
    if closed:
        b(t,.64,y+.55,1.94,1.21,.97,c)
        pane(t,y+1.94,1.79,1.82,1.22,c,3)
        for s in (-1,1):b(t+s*.924,.64,y+1.94,.09,1.21,1.95,glass)
    else:
        pane(t,y+1.46,1.39,2.58,.18,iron)
        for j in range(-6,7):b(t+j*.15,1.25,y+.58,.034,.04,1.06,iron)
        for k in (.25,1.09):b(t,1.25,y+k,1.91,.067,.067,iron)
        for s in (-1,1):b(t+s*.92,.66,y+1.09,.06,1.24,.065,iron)

def door(t,d=.22):
    b(t,d,1.55,1.76,.24,3.12,iron)
    pane(t,1.44,1.5,2.71,d+.13)
    for s in (-1,1):b(t+s*.12,d+.36,1.33,.047,.07,.5,'c4a471')

def front(l):
    m=l/2
    for side in (-1,1):
        def t(u):return u if side<0 else l-u
        b(t(4),.065,h/2,8,.13,h,peach if side<0 else cream)
        b(t(9),.035,h/2,2,.07,h,'a48c73')
        for u in (2.28,5.95,12,15.46,18.86,22.27):
            wide=u in (12,22.27)
            for y in (5.26,8.48):
                pane(t(u),y,1.67 if wide else 1.04,c=iron if u in (15.46,22.27) else cream,n=3 if wide else 2)
            if u<8 or u==22.27 or side<0 and u in (12,18.86):
                pane(t(u),1.85,1.21,2.07,c=iron)
        for u in (9,24.04):
            door(t(u))
            balcony(t(u),3.49,u==9 or side>0,cream if u==9 else iron)
            balcony(t(u),6.69,u!=9,cream)
        for u in (11,19.86):
            b(t(u),.42,4.4,.74,.46,.54,'ddd7cc')
            rod((t(u),.64,4.4),(t(u),.7,4.4),.18,'777678',n=10)
        rod((t(16.93),.36,.1),(t(16.93),.36,h),.083,'756e68')
    for t,w,c in [(15.4,4.88,'065994'),(39.1,5.15,'443535'),(45.1,5.6,'443535')]:
        b(t,.28,1.52,w,.49,3.04,'9f8c79')
        door(t,.49)
        for s in (-1,1):pane(t+s*(w/4+.44),1.52,w/2-1.09,2.12,.54)
        b(t,1.03,3.01,w+.14,2.12,.14,iron)
        b(t,2.01,3.35,w+.14,.21,.76,c)
    b(l-4,1.03,3.29,8.74,2.41,.2,'806048')
    b(l-4,2.15,3.19,8.74,.19,.19,'604532')
    b(m,.65,5.73,9.74,1.34,11.46,plaster)
    b(m,1.35,.32,9.8,.19,.64,'68605a')
    b(m,1.33,11.38,10,.53,.21,cream)
    for j in (-1,0,1):
        for y in (5.15,8.4):pane(m+j*3.23,y,1.13,1.98,1.37,cream if j else iron)
        b(m+j*1.14,1.35,10.64,.4,.13,.59,'49464a')
        if j:pane(m+j*3.23,1.85,1.12,2.02,1.37)
    door(m,1.41)
    b(m,1.92,3.16,3.56,1.42,.16,'625248')
    for s in (-1,1):
        rod((m+s*5.04,1.79,11.51),(m,1.79,13.04),.105,'4b3b33')
        b(m+s*1.25,1.56,2.4,.19,.29,.45,'d6c499')
    for k in range(2):
        a,bx=(-5.04,0) if not k else (0,5.04)
        verts=[bm.verts.new((m+x,d,13.04-.30*abs(x))) for x,d in [(a,-3.94),(bx,-3.94),(bx,1.79),(a,1.79)]]
        bm.faces.new(verts).material_index=slot_for(tone)
    bm.faces.new([bm.verts.new((m+x,1.42,z)) for x,z in [(-5,11.45),(0,13.03),(5,11.45)]]).material_index=slot_for(cream)

for i in range(12):
    l,mat=transform(i)
    old=set(bm.verts)
    b(l/2,-.12,h/2,l,.24,h,peach if i==0 else cream if i==2 else plaster)
    b(l/2,.081,.31,l,.22,.62,'6d6258')
    for z,d,H in [(h-.42,.39,.18),(h-.19,.65,.22),(h+.01,.84,.13)]:
        b(l/2,.14,z,l+.23,d,H,cream)
    if i==1:front(l)
    elif i==0:
        b(l/2,.11,1.42,l,.22,2.84,'a49a8c')
        b(l/2,.13,3.42,l,.51,.16,cream)
        for t in (8.44,11.52,14.61,17.8):
            for y in (5.1,8.35):pane(t,y,.97 if t==11.52 else 1.39)
        for t in (3.7,10.5,15.9):pane(t,1.66,3.17,d=.29,n=3)
        b(3.7,.54,5.03,4.36,1.16,3.22,peach)
        pane(3.7,5.1,1.2,d=1.17)
        b(3.7,.61,8.19,4.17,1.29,2.76,'697d86')
        for t in (2.4,3.7,5):pane(t,8.25,1.21,d=1.32)
        for y in (6.69,9.64):b(3.7,.69,y,4.67,1.62,.17,cream)
    else:
        n=max(2,round(l/3.5))
        for j in range(n):
            t=(j+.5)*l/n
            for y in (1.84,5.26,8.48):
                if i in (5,9) and j==0 and y<2:door(t)
                else:pane(t,y,1.19,c=iron if j%3==0 else cream)
        if i==2:b(1.62,.95,3.27,3.63,2.15,.22,'806048')
    if i in (0,2,7):
        for t in (l*.28,l*.73):
            b(t,-3.6,h+1.58,1.36,.89,3.13,'aa9983')
            b(t,-3.6,h+3.18,1.64,1.06,.18,cream)
    place(mat,old)
finish('sobornaOneHouse','building')

l,mat=transform(1)
for t in (9,24.04,l-24.04,l-9):
    b(t,.66,.046,2.15,1.24,.102,'a69985')
for t in (15.4,39.1,45.1):
    for j in range(3):b(t,1.21+.53*j,.023,2.51,.524,.071,'b5ac99')
for t in (9,24.04,l/2,l-24.04,l-9):
    for j in range(6):
        b(t,1.64+j*.58,.011,2.13,.575,.059,'b6ac98' if j%2 else 'bcb4a7')
for t,d0 in ((3.5,4.38),(55.8,3.54)):
    for d in (d0,d0+.57):
        b(t,d,.033,.24,.24,.058,'72675b')
        rod((t,d,.01),(t,d,.79),.072,iron)
        for side in (-1,1):
            rod((t+side*.083,d,.062),(t+side*.083,d,.087),.019,'afa698',n=6)
    rod((t,d0,.79),(t,d0+.57,.79),.069,iron)
place(mat,set())
finish('sobornaOneSite','site')
export('soborna-one-132151376.blend','sobornaOneSite')
