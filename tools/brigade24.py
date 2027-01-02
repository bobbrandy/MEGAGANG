"""West elevation from street panoramas. Side bays and roof pitches inferred."""
import json,sys
from math import hypot,atan2
from mesh_kit import bar,bm,rod
from square_kit import face,rotate
from site_export import root,scene,finish,export

osm=sys.argv[1]
scene['osm']=osm
key={'288092135':'kazkaTwo','288092136':'brigadeFour'}[osm]
two=key=='kazkaTwo'
rows=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
path=next(r[1] for r in rows if len(r)>4 and r[4]==int(osm))
p=[tuple(map(float,s.split(','))) for s in path[1:].split()]
X,Z=p[0]
cream,stone,iron='e9ded0','908474','343538'
wall,roof,h=('a7543e','63403a',5.04) if two else ('c9c6bb','625d59',5.65)
def orient(prev,a,x,y):
    # The street lies to the right of the directed footprint edge.
    verts=set(bm.verts)-prev
    for v in verts:v.co.y*=-1
    for f in {f for v in verts for f in v.link_faces}:f.normal_flip()
    rotate(prev,a,x,y)

for i,((x,z),(u,v)) in enumerate(zip(p,p[1:])):
    prev=set(bm.verts)
    L=hypot(u-x,v-z)
    a=atan2(z-v,u-x)
    bar(L/2,-.12,(h-1.6)/2,L,.24,h+1.6,wall)
    bar(L/2,0,.08,L,.14,.56,stone)
    bar(L/2,0,h-.09,L,.31,.18,roof)
    if i:
        n=round(L/3.6)
        for j in range(n):
            t=L*(j+.5)/n
            door=i==1 and j==1
            base=.08 if door else 1.06
            for y,w,c in [(.05,1.67,cream),(.095,1.44,'425059')]:
                bar(t,y,(base+3.46)/2,w,.09,3.46-base,c)
            bar(t,.15,2.88,1.5,.04,.07,cream)
            bar(t,.15,2.04,.06,.04,2.8,cream)
            bar(t,.17,base,1.84,.32,.11,stone)
            if door:bar(t,.62,3.59,2.5,1.3,.14,iron)
    elif two:
        # Long stepped opening with a pale masonry reveal and timber slats.
        for j,b in enumerate([2.68,2.23,1.75,1.75,1.75,2.23,2.68]):
            t=6.9+j*.88
            bar(t,.04,(b+4.04)/2,.89,.14,4.04-b,cream)
            bar(t,.13,(b+4.01)/2,.88,.05,3.74-b,'392f2a')
            bar(t,.177,b+.04,.89,.12,.099,cream)
            if j in (0,1,5,6):
                sign=1 if j<3 else -1
                bar(t+sign*.414,.18,b-.19,.068,.11,.47,cream)
            for k in (-1,0,1):
                bar(t+k*.286,.18,(b+4.01)/2,.105,.09,3.76-b,'ba885e')
        bar(9.54,.21,4.17,6.65,.45,.12,roof)
        for j in range(20):
            bar(6.6+j*.34,.02,5.32,.031,.04,.59,iron)
        bar(9.81,0,5.61,6.53,.06,.046,iron)
        # Square belvedere over the north corner.
        bar(4,-2.62,6.1,4.65,4.72,2.34,wall)
        for j in range(3):
            bar(4,-.23,6.37-j*.51,3.4,.15,.49,cream if j==2 else '403a37')
        for t in (2.43,3.52,4.52,5.57):
            bar(t,-.12,6.43,.1,.1,1.53,'765445')
        corners=[(1.21,.2,7.23),(6.79,.2,7.23),(6.79,-5.45,7.23),(1.21,-5.45,7.23)]
        for j in range(4):face([corners[j],corners[j-1],(4,-2.62,8.52)],roof)
        for j in range(5):
            t=.66+j*1.14
            bar(t,.11,2.34,1.03,.12,2.99-.34*j,'433632')
            bar(t,.21,3.91-.17*j,1.18,.27,.15,cream)
            for k in (-1,0,1):bar(t+k*.28,.2,2.34,.04,.04,3-.34*j,iron)
    else:
        bar(7.46,.01,5.78,14.95,.36,.78,wall)
        bar(12,.11,3.4,5.95,.28,6.48,'d7d0c4')
        for j in range(26):
            bar(.32+j*.568,.23,5.86,.34,.16,.29,'81786b')
        for t in (.26,9.21,12.12,14.76):
            bar(t,.27,3.16,.52,.52,6.5,cream)
            for k in (-.13,.13):bar(t+k,.55,3.5,.066,.046,5.94,stone)
            rod((t,.57,4.63),(t,.67,4.63),.21,cream,n=12)
            rod((t,.67,4.63),(t,.7,4.63),.105,stone,n=12)
        for j,t in enumerate([2.02,4.75,7.48,10.64,13.43]):
            y=.26 if j>=3 else .05
            bar(t,y,2,1.96,.28,2.98,cream)
            bar(t,y+.17,1.91,1.42,.09,2.43,'392f2a')
            for k in range(5):
                bar(t-.52+.26*k,y+.23,2.61,.25,.06,.94,
                    ['896445','9b7758','966d47'][(j+k)%3])
            for k in range(3):
                bar(t,y+.245,1.06+k*.41,1.34,.056,.038,iron)
            for s in (-1,1):
                bar(t+s*.71,y+.232,1.89,.081,.09,2.51,stone)
            for z0 in (4.73,5.06):bar(t,y+.202,z0,1.91,.37,.075,cream)
            bar(t,y+.23,1.4,.07,.07,1.45,stone)
            for height,w,d,c in [(.59,1.98,.14,stone),(3.38,1.92,.17,stone),
                                 (3.85,1.79,.72,wall),(4.28,2.15,.12,stone),
                                 (4.39,2.02,.1,cream),(4.89,1.72,.24,stone)]:
                bar(t,y+.17,height,w,.37,d,c)
        bar(7.46,.25,6.19,15.06,.53,.17,stone)
        bar(12,.28,6.69,6.01,.57,.17,stone)
    orient(prev,a,x-X,Z-z)
plan=json.JSONDecoder().raw_decode((root/'maps/roof-data.js').read_text().split('"'+osm+'":')[1])[0]
verts=[(x-X,Z-z,h+d*(.16 if two else .22)) for x,z,d in plan[0]]
for indices in plan[1]:face([verts[j] for j in reversed(indices)],roof)
finish(key+'House','building')
prev=set(bm.verts)
if two:
    for j in range(9):
        t=1+j*2
        bar(t,2.45,1.09,2,.09,2.26,'316347')
        for k in range(10):bar(t-.9+k*.2,2.51,1.09,.04,.055,2.22,'427653')
        bar(t-1,2.53,1.11,.095,.13,2.39,iron)
    bar(9,2.45,2.24,18.1,.19,.09,iron)
    for t in [7,11]:
        for s in (-1,1):
            rod((t,2.59,1.51),(t+s*.3,2.59,1.12),.026,iron)
            rod((t,2.59,.73),(t+s*.3,2.59,1.12),.026,iron)
else:
    for j in range(16):
        bar(j+.04,1.69,.008,.98,1.54,.062,['9d9589','ada499','a8a397'][j%3])
        bar(j+.04,2.51,.032,.99,.14,.11,stone)
orient(prev,atan2(Z-p[1][1],p[1][0]-X),0,0)
finish(key+'Site','site')
export(f'{key}-{osm}.blend',key+'Kit')
