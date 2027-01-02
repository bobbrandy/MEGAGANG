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
lime,render,oak,iron='f1ede0','c4beb3','805132','434447'
def box(t,d,y,w,h,depth,color,angle=0):
    bar(t,-d,y,w,depth,h,color,angle)
def pane(t,d,y,w,h,n):
    box(t,d+.049,y,w+.21,h+.19,.12,'504e48')
    box(t,d+.13,y,w,h,.076,'607880')
    for j in range(n+1):
        box(t+w*(j/n-.5),d+.19,y,.072,h+.08,.075,oak)
    for v in (-.5,.5,.21):
        box(t,d+.19,y+h*v,w+.095,.073,.072,oak)
    box(t,d+.19,y-h/2-.084,w+.31,.105,.36,'c5bfaf')
for i,(x,z) in enumerate(outline):
    u,v=outline[(i+1)%len(outline)]
    length=hypot(u-x,v-z)
    # Continuous exterior skin between foundation and eaves.
    face=bm.faces.new([bm.verts.new(local(a,b,h)) for a,b,h in
                       [(x,z,-.05),(u,v,-.05),(u,v,8.58),(x,z,8.58)]])
    face.material_index=slot_for(render)
    prior=set(bm.verts)
    box(length/2,.095,.46,length,.98,.2,'785247')
    if i!=1:
        for y,h,r in [(.98,.09,.16),(8.02,.16,.17),(8.23,.22,.31),(8.52,.15,.48)]:
            box(length/2,r/2,y,length+.08,h,r,lime)
        wing=i in (0,2)
        count=5 if wing else int(length/4.4)
        for j in range(count):
            t=(length-(3.6 if wing else 0))*(j+.5)/count+(3.6 if i==0 else 0)
            if wing:
                box(t,.105,4.52,3.54,7.05,.21,lime)
                box(t,.24,4.54,3.21,6.78,.09,render)
                box(t,.31,4.51,3.23,.91,.08,'ada79d')
                for side in (-1,1):
                    box(t+side*1.72,.24,4.45,.21,7,.34,lime)
                    box(t+side*1.72,.27,1.14,.36,.33,.41,lime)
                    for k in range(8):
                        q=(k+.5)/8
                        box(t+side*(.27+q*1.29),.39,4.57-.19*sin(q*tau/2),.18,.083,.08,lime,
                            side*.44*cos(q*tau/2))
                rod((t,-.36,4.54),(t,-.56,4.54),.248,lime,n=16)
                rod((t,-.56,4.54),(t,-.58,4.54),.168,'bdb7ad',n=16)
                # Narrow raised border around each medallion panel.
                box(t,.38,4.15,3.05,.052,.09,lime)
                for side in (-1,1):
                    box(t+side*1.52,.38,4.36,.044,.46,.085,lime)
                    box(t+side*.88,.39,4.78,1.4,.064,.091,lime,side*.205)
                box(t,.39,1.35,2.88,.46,.32,'aaa59d')
                box(t,.41,1.59,2.98,.065,.39,'ded8cb')
                if i==2 or j in (1,3):
                    box(t,.53,1.54,1.39,1.61,.14,'725c47')
                    box(t,.61,1.54,1.28,1.5,.049,'dfd2b9')
                    box(t,.62,2.38,1.52,.073,.29,'5b5045')
            for y in (2.83,6.29):
                if wing:
                    pane(t,.32,y,2.82,2.33,3)
                else:
                    pane(t,.015,y,1.75,1.94,2)
    transform=Matrix.Translation(local(x,z,0)) @ Matrix.Rotation(atan2(u-x,v-z),4,'Z')
    for vert in set(bm.verts)-prior:
        vert.co=transform @ vert.co

def gable(w,y,rise,depth,off):
    profile=[(-w,y),(w,y),(w,y+.91),(0,y+.91+rise),(-w,y+.91)]
    vs=[bm.verts.new((t,-d,h)) for d in (off,off-depth) for t,h in profile]
    for indices in [[0,1,2,3,4],[9,8,7,6,5]]+[[j,j+5,(j+1)%5+5,(j+1)%5] for j in range(5)]:
        bm.faces.new([vs[j] for j in indices]).material_index=slot_for(render)
    for side in (-1,1):
        box(side*w/2,off-depth/2,y+.97+rise/2,hypot(w,rise)+.14,.13,depth+.19,lime,side*atan2(rise,w))

def arch(d,y,r,color,n):
    pts=[(r*cos(j*tau/24),-d,y+r*sin(j*tau/24)) for j in range(n+1)]
    for a,b in zip(pts,pts[1:]):
        rod(a,b,.085,color,n=6)

box(0,.04,4.53,4.68,7.44,.17,lime)
pane(0,.15,6.34,3.25,1.92,4)
for side in (-1,1):
    for t in (3.58,3.71,3.84):
        box(t*side,.115,4.42,.091,6.84,.13,'b2ada5')
    box(side*4.05,.12,8.48,2.1,1.21,.36,render)
    for y,w,h,r in [(7.92,2.95,.13,.51),(8.19,3.16,.33,.64),(8.47,3.26,.14,.82),(9.1,2.24,.11,.47)]:
        box(side*3.67,r/2,y,w,h,r,lime)
    box(side*2.08,.54,2.76,.46,3.72,1.13,lime)
    box(side*2.08,.58,4.57,.58,.14,1.28,'b4aea1')
    for j in range(4):
        box(side*.65,.31,9.31-j*.18,.83-j*.07,.115,.14,lime,-side*.38)
gable(2.42,8.96,.6,1.2,.17)
box(0,.04,8.64,4.84,1.06,.27,render)
arch(.29,9.12,.61,lime,24)
rod((0,-.29,9.12),(0,-.45,9.12),.31,lime,n=18)
for j in range(12):
    a=j*tau/12
    box(.44*sin(a),.39,9.12+.44*cos(a),.06,.17,.08,lime,a)
box(0,.2,2.52,3.32,3.32,.37,'432d23')
for j in range(4):
    t=(j-1.5)*.775
    box(t,.427,2.55,.75,3.13,.13,oak)
    for y in (1.32,1.78,2.46,3.1,3.82):
        box(t,.51,y,.57,.34 if y==1.32 else .53,.058,'603b26' if y==1.32 else '38515c')
    if j in (1,2):
        box((j-1.5)*.24,.58,2.13,.043,.48,.088,'ba9b57')
arch(.58,3.38,.77,oak,12)
box(0,.6,4.67,4.78,.18,1.39,lime)
gable(2.45,4.7,.44,1.33,1.33)
finish('ceremonyHall','building')

for j in range(6):
    depth=3.78-j*.36
    box(0,depth/2,.075+j*.15,9.6,.15,depth,'77777a')
    box(0,depth,.132+j*.15,9.6,.036,.058,'b6b4ae')
    for k in range(-4,5):
        box(k+.5*(j%2),depth+.003,.066+j*.15,.012,.124,.012,'49484a')
for t in (-4.49,4.49):
    for j in range(3):
        box(t,1.86+j*.89,1.36-j*.37,.065,1.04,.065,iron)
    for h in (1.12,1.46,1.84):
        box(t,1.15,h,.058,.058,1.43,iron)
        rod((t,-1.86,h),(t,-3.78,h-.8),.034,iron,n=6)
steps=set(bm.verts)
bar(14,-2.14,-.12,26,3.18,.53,'849454')
for d in (.62,3.72):
    bar(14,-d,-.06,26,.17,.54,'ddd9cb')
for t in (1,27):
    bar(t,-2.17,-.06,.17,2.95,.54,'ddd9cb')
for h in (.33,.89):
    bar(14,-3.72,h,26,.046,.048,'933b34')
for k in range(14):
    bar(1+2*k,-3.72,.59,.071,.071,.84,'933b34')
for k in range(26):
    t=1.5+k
    pts=[(t+.27*cos(a*tau/12),-3.72,.61+.27*sin(a*tau/12)) for a in range(12)]
    for a,b in zip(pts,pts[1:]+pts[:1]):
        rod(a,b,.018,'efeadd',n=4)
matrix=Matrix.Translation(local(*outline[0],0)) @ Matrix.Rotation(atan2(-20.2,19.4),4,'Z')
for vert in set(bm.verts)-steps:
    vert.co=matrix @ vert.co
assert all(abs(v.co.x)<4.81 and -.01<=-v.co.y<=3.81 for v in steps)
finish('ceremonyGrounds','site')
export('ceremony-96712970.blend','ceremonySite')
