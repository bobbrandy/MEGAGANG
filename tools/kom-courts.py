"""Estimated service buildings behind Komendantska Street. Run once per OSM ID."""
import json
import sys
from math import atan2, hypot
import bpy
from mathutils import Vector
from mathutils.geometry import tessellate_polygon
from mesh_kit import bar, bm, rod
from square_kit import rotate, face, window
from site_export import root, scene, finish, export

osm=sys.argv[1]
scene['osm']=osm
# Edge indices refer to the unfiltered OSM path. Keep loading bays off narrow gaps.
key,h,wall,cap,entry,bays,blind={
    '1058015870':('komShed',3.65,'b4b1a3','77685e',5,4,{2,4}),
    '1058015872':('komDepot',3.41,'d9c9ae','686262',2,2,{0,1,4}),
    '1058015873':('komStore',3.84,'c69879','696359',2,1,{1,3}),
    '1058015874':('komBooth',3.19,'b4b1a3','6d625a',3,1,{2}),
    '1058015878':('komLong',3.52,'d6c6b7','636464',2,2,set())
}[osm]
data=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
path=next(r[1] for r in data if len(r)>4 and r[4]==int(osm))
p=[tuple(map(float,s.split(','))) for s in path[1:].split()]
X,Z=p[0]
assert sum(x*v-u*z for (x,z),(u,v) in zip(p,p[1:]))>0
iron='403d36'
frames='dcd8c9'
stone='83776c'
colors=['626e61','685856','556970','726555','645e57']
# Slope toward the back edge. All walls share one roof plane.
(a,b),(c,d)=p[entry:entry+2]
span=hypot(c-a,d-b)
def height(x,z):
    return h+.038*((x-a)*(d-b)-(z-b)*(c-a))/span
outline=[Vector((x-X,Z-z,height(x,z))) for x,z in reversed(p[:-1])]
for tri in tessellate_polygon([outline]):
    face([outline[j] for j in tri],cap)
for i,((x,z),(u,v)) in enumerate(zip(p,p[1:])):
    L=hypot(u-x,v-z)
    m=L/2
    axis=atan2(z-v,u-x),x-X,Z-z
    prev=set(bm.verts)
    low=min(height(x,z),height(u,v))-.14
    bar(m,-.102,low/2-.48,L,.22,low+.96,wall)
    face([(0,0,low-.02),(0,0,height(x,z)),(L,0,height(u,v)),(L,0,low-.02)],wall)
    bar(m,.039,.08,L,.13,.65,stone)
    rod((0,.018,height(x,z)),(L,.018,height(u,v)),.105,cap,n=6)
    if L>2:
        bar(.18,.087,low/2,.11,.14,low,cap)
    if i==entry:
        front=axis
        doors=[(j+.5)*L/bays for j in range(bays)]
        if key=='komBooth':doors=[1.54]
        if key=='komStore':doors=[13.34]
        for j,t in enumerate(doors):
            w=1.18 if key in ('komBooth','komStore') else min(3.18,L/bays-.58)
            H=2.28 if key in ('komBooth','komStore') else 2.64
            bar(t,.08,H/2,w+.21,.21,H+.18,iron)
            color=colors[(j+int(osm))%5]
            if key=='komDepot':
                bar(t,.216,H/2,w,.086,H,color)
                for k in range(1,13):bar(t,.269,k*H/13,w,.034,.025,iron)
            else:
                for s in (-1,1):
                    bar(t+s*w/4,.22,H/2,w/2-.042,.09,H,color)
                    for y in (.22,H-.21):bar(t+s*w/4,.278,y,w/2-.11,.048,.057,iron)
                    if key=='komShed':
                        rod((t+s*.1,.29,.23),(t+s*(w/2-.1),.29,H-.22),.044,iron,n=5)
            bar(t+.13,.31,1.14,.085,.086,.34,frames)
            bar(t,.28,H+.26,w+.32,.56,.11,cap)
        if key=='komBooth':
            window(m+.52,1.69,1.64,1.19)
            window(L-1.42,1.69,1.45,1.19)
        if key=='komLong':
            for j in range(1,bays):bar(j*L/bays,.109,1.61,.39,.29,3.22,stone)
    elif i not in blind and L>3:
        n=max(1,int(L/4))
        for j in range(n):
            t=(j+.5)*L/n
            if key=='komShed':
                bar(t,.086,2.38,1.34,.14,.56,iron)
                for k in range(5):bar(t,.19,2.18+.1*k,1.28,.14,.045,cap)
            else:window(t,2.09,1.49,.78 if key!='komBooth' else 1.24)
    rotate(prev,*axis)
finish(key+'House','building')
prev=set(bm.verts)
areas=[]
rails=[]
for t in doors:
    depth=2.24 if key in ('komBooth','komStore') else 3.42
    width=min(3.54,span/bays-.16) if key not in ('komBooth','komStore') else 1.84
    areas.append((t,depth/2,width,depth))
    for j in range(3):bar(t,depth*(j+.5)/3,.027,width,depth/3-.016,.055,'a49d92')
    bar(t,depth-.16,.062,width-.18,.17,.028,iron)
    for j in range(12):bar(t+(j-5.5)*(width-.29)/12,depth-.16,.081,.034,.16,.017,stone)
if key=='komBooth':
    rails.append((4.75,.85,3.46,.88))
    bar(4.75,.85,.18,3.46,.88,.36,stone)
    for j in range(7):
        x=3.34+j*.47
        rod((x,.85,.34),(x,.85,.97+.16*(j%2)),.32,'526441',.14,7)
elif key in ('komLong','komShed'):
    for t in (.19,span-.19):
        rails.append((t,.72,.24,.24))
        rod((t,.72,0),(t,.72,.87),.12,iron)
        rod((t,.72,.62),(t,.72,.75),.126,'e3bd5a')
rotate(prev,*front)
finish(key+'Site','site')
export(f'{key}-{osm}.blend',key+'Kit',layout=True)
with (root/'maps/assets'/f'{key}Kit.js').open('a') as f:
    f.write('const '+key+'Plot='+json.dumps([doors,rails,areas])+'\n')
