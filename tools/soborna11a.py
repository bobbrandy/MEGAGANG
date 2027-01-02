"""Soborna 11-A, single-storey pavilion. Local origin X620 Z590."""
import json
from math import hypot,atan2,pi,cos,sin
from mesh_kit import Matrix,bar,rod,bm,slot_for
from site_export import root,scene,finish,export

scene['osm']='141950580'
nodes=json.loads((root/'maps/roof-data.js').read_text().split('=',1)[1])[scene['osm']][0]
outline=[(x-620,590-z) for x,z,h in nodes if h==0]
assert len(outline)==5
cream,glass,base,metal,yellow='f3eee1','50616d','8c4637','747c80','eab337'

def box(t,d,z,w,b,h,c):
    bar(t,-d,z,w,b,h,c)

def edge(i):
    x,y=outline[(i+1)%5]
    u,v=outline[i]
    return hypot(u-x,v-y),Matrix.Translation((x,y,0)) @ Matrix.Rotation(atan2(v-y,u-x),4,'Z')

def apply(mat,prior):
    for point in set(bm.verts)-prior:
        point.co=mat @ point.co

def face(points,c):
    bm.faces.new([bm.verts.new(p) for p in points]).material_index=slot_for(c)

def awning(t):
    # Curved metal cover, end ribs and two posts outside the door swing.
    for j in range(12):
        def arc(k,d):
            a=pi*(.14+.72*k/12)
            return (t+3*cos(a),-d,2.52+2.18*sin(a))
        face([arc(j,-.6),arc(j,2.74),arc(j+1,2.74),arc(j+1,-.6)],'616c70')
        def top(k,d):
            x,y,z=arc(k,d)
            return (x,y,z+.08)
        face([top(j,-.6),top(j+1,-.6),top(j+1,2.74),top(j,2.74)],'738186')
        face([arc(j,2.74),top(j,2.74),top(j+1,2.74),arc(j+1,2.74)],'4b5355')
        for d in (1,2.74):
            rod(arc(j,d),arc(j+1,d),.047,'444b4c')
    for k in (0,12):
        rod(arc(k,-.6),arc(k,2.74),.063,metal)
    for s in (-1,1):
        a=t+2.57*s
        rod((a,-2.36,0),(a,-2.36,3.54),.111,yellow,n=12)
        rod((a,-2.36,0),(a,-2.36,.16),.18,metal)
        box(a,1.08,3.43,.17,3.26,.15,metal)

for i in range(5):
    l,mat=edge(i)
    prior=set(bm.verts)
    box(l/2,-.12,1.97,l,.24,4.02,'af9582')
    box(l/2,.055,.34,l,.19,.72,base)
    box(l/2,.14,3.53,l+.34,.47,.97,metal)
    for z in (3.03,4.06):box(l/2,.19,z,l+.49,.59,.095,'d0d5d2')
    n=(8,2,9,4,5)[i]
    step=l/n
    for j in range(n):
        t=(j+.5)*step
        door=(i==4 and j==3) or (i==2 and j==4)
        if i==0 and j in (3,4,5):
            box(t,.11,1.82,step-.04,.25,2.4,'98765e')
            continue
        low=.035 if door else .63
        box(t,.19,(3+low)/2,step-.055,.2,3-low,cream)
        box(t,.31,(3+low)/2,step-.23,.08,2.82-low,glass)
        box(t,.38,2.45,step,.07,.092,cream)
        box(t,.38,(3+low)/2,.087,.07,3-low,cream)
        if door:
            for s in (-1,1):box(t+s*.145,.44,1.17,.052,.09,.63,cream)
            awning(t)
        else:
            for h in (1.36,1.91):box(t,.381,h,step,.071,.061,cream)
            box(t,.28,.61,step,.43,.091,cream)
        box(j*step,.18,1.51,.14,.56,3.02,base if j%3==0 else cream)
        box(j*step,.39,3.54,.035,.05,.92,'606769')
    if i==2:box(l/2,.49,3.54,4.73,.19,.91,'e57429')
    apply(mat,prior)
face([(x,y,3.94) for x,y in reversed(outline)],'777d80')
for t in (-3,-1.7,1):
    box(t,-4,4.34,1.11,.79,.78,'e1dfd4')
    rod((t,3.61,4.34),(t,3.57,4.34),.28,'626969',n=12)
finish('soborna11aShop','building')

# Timber screen and planting outside the north windows.
l,mat=edge(4)
# Fabric awning over the timber enclosure at the north windows.
for j in range(12):
    a=1.18+j*.497
    b=a+.497
    c='393d56' if j%2 else '41465d'
    top=[(a,-.54,3.07),(a,-3.56,2.61),(b,-3.56,2.61),(b,-.54,3.07)]
    face(top,c)
    face([(x,y,z-.037) for x,y,z in reversed(top)],'393846')
    box((a+b)/2,3.56,2.48,.496,.046,.265,c)
for t in (1.38,6.99):
    rod((t,-3.43,1.2),(t,-3.43,2.64),.034,yellow)
    rod((t,-3.43,2.58),(t,-.49,3.02),.032,metal)
for t in (1.38,4.24,6.99):
    box(t,3.43,.62,.13,.14,1.29,'473b30')
for j in range(28):
    box(1.48+j*.2,3.43,.57,.181,.086,1.12,'75513e' if j%2 else '644732')
box(4.18,3.43,1.17,5.86,.19,.097,'4d372b')
box(4.18,3.02,.52,5.64,.72,1.01,'534738')
for j in range(17):
    rod((1.55+j*.33,-3.04,1),(1.55+j*.33,-3.04,1.32+.08*(j%3)),.28,'536643',.18)
apply(mat,set())
l,mat=edge(2)
prior=set(bm.verts)
for j in range(7):
    for k in range(-2,3):
        box(l/2+k*.84,.44+j*.88,.013,.838,.878,.062,'afa595' if (j+k)%2 else 'bcb4a7')
for t in (l/2-3.57,l/2+3.57):
    rod((t,-1.21,.02),(t,-1.21,.74),.22,'494741',.29,12)
    rod((t,-1.21,.74),(t,-1.21,.8),.31,'292a28',n=12)
apply(mat,prior)
finish('soborna11aForecourt','site')
export('soborna11a-141950580.blend','soborna11aSite')
