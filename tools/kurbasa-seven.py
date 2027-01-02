"""Kurbasa 7/1. Local +Y faces the square, in metres."""
import json
from math import atan2, cos, sin, pi, hypot
from mesh_kit import bm,slot_for,bar,rod
from site_export import root,scene,finish,export

scene['osm']='108639481'
a=atan2(-39.31,-35)
def local(x,z):
    return ((x-614.90)*cos(a)+(z-303.06)*sin(a),(x-614.90)*sin(a)-(z-303.06)*cos(a))
verts,faces,slope,tone=json.loads((root/'maps/roof-data.js').read_text().split('=',1)[1])[scene['osm']]
rows=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
path=next(r[1] for r in rows if len(r)>4 and r[4]==108639481)
plan=[local(*map(float,s.split(','))) for s in path[1:].split()[:-1]]
from square_kit import face,rotate,window,iron
# The street corner joins Preobrazhenska to Kurbasa. The intermediate
# survey vertex on the short front is retained in the roof mesh.
plan=[plan[i] for i in (5,4,2,1,0,6)]
cream='dfd8c8'
steel='583f37'
stone='837c73'
def pane(t,z,w,h,trim,d=.1):
    bar(t,d,z,w+.14,.12,h+.12,trim)
    bar(t,d+.075,z,w,.06,h,'4c5860')
    bar(t,d+.12,z+h*.22,w,.054,.072,trim)
    for s in [-1,1]:bar(t+s*w/6,d+.12,z-.14*h,.057,.058,h*.72,trim)
    bar(t,d+.1,z-h/2-.07,w+.22,.31,.095,'ae9985')
def balcony(t,z,closed,tone):
    bar(t,.63,z,2.52,1.35,.17,'886957')
    if closed:
        bar(t,1.22,z+.51,2.45,.17,.98,tone)
        pane(t,z+1.79,2.23,1.56,cream,1.29)
        for s in [-1,1]:
            bar(t+s*1.17,.65,z+.5,.12,1.25,1,tone)
            bar(t+s*1.17,.65,z+1.78,.09,1.25,1.61,'627382')
        bar(t,.65,z+2.67,2.55,1.41,.11,'665953')
    else:
        for h in [.18,.98]:bar(t,1.22,z+h,2.41,.065,.064,tone)
        for j in range(13):bar(t+(j-6)*.19,1.22,z+.58,.038,.043,.81,tone)
        for s in [-1,1]:
            bar(t+s*1.15,.63,z+.99,.064,1.22,.065,tone)
            for j in range(5):bar(t+s*1.15,.24+j*.19,z+.55,.038,.038,.87,tone)
for i,(x,y) in enumerate(plan):
    u,v=plan[(i+1)%6]
    l=hypot(u-x,v-y)
    prior=set(bm.verts)
    for low,high,c in [(-2,1.22,stone),(1.22,4.27,'b8835b'),(4.27,14.01,'bd865a'),(14.01,17.22,'ad7451')]:
        face([(0,0,low),(0,0,high),(l,0,high),(l,0,low)],c)
    for z,b,h,c in [(1.19,.25,.13,'998c7d'),(4.26,.19,.16,'87553b'),(13.96,.21,.19,'87553b'),(16.87,.31,.19,'926749'),(17.16,.52,.19,'694f43')]:
        bar(l/2,.016,z,l+.11,b,h,c)
    n=[16,7,0,4,11,0][i]
    for j in range(n):
        t=(j+.5)*l/n
        for k,z in enumerate([2.77,5.91,9.12,12.33,15.57]):
            if not k and ((i==0 and j in [4,6,13]) or (i==1 and j==3)):continue
            has=(0<k<4 and ((i==0 and j in [3,4,7,8,11,13]) or (i==1 and j in [1,5]) or (i==4 and j in [2,8])))
            trim=cream if (j*5+k+i)%7<2 else '743d2b'
            pane(t,z,1.73 if has else 1.53,1.84,trim)
            if not k and i==1:
                for m in range(9):bar(t+.18*(m-4),.31,z,.025,.04,1.98,'706c65')
            if has:
                closed=(i,j,k) in [(0,3,1),(0,3,2),(0,7,3),(0,11,2),(0,13,1),(0,13,3),(1,5,1),(1,5,2),(4,2,1)]
                balcony(t,z-1.28,closed,cream if closed else ('794032' if j%2 else steel))
    for t in [.26,l-.26]:
        rod((t,.16,.68),(t,.16,17.13),.082,'78452f',n=6)
    if i==1:
        bar(l/2,.18,2.26,2.36,.41,3.54,cream)
        pane(l/2,2.28,1.86,3.21,cream,.42)
        bar(l/2,.47,4.04,4.62,.26,.54,'354b74')
        bar(l/2,.89,3.69,3.21,1.87,.12,'78787a')
        for t in [1.32,22.94]:bar(t,.35,4.88,.86,.16,.49,'24538c')
    if i in (2,5):
        bar(l/2,.11,1.52,1.36,.25,2.94,'535967')
        for j in range(3):pane(l/2+(j-1)*3,15.54,1.1,1.41,steel)
    rotate(prior,atan2(v-y,u-x),x,y)
for indices in faces:
    f=bm.faces.new([bm.verts.new((*local(*verts[i][:2]),17.22+verts[i][2]*slope)) for i in indices])
    f.normal_update()
    if f.normal.z<0:f.normal_flip()
    f.material_index=slot_for('625b56')
pitch=hypot(35,39.31)/16
for j in [4,6,13]:
    t=pitch*(j+.5)
    d=.47 if j==4 else .18
    bar(t,d/2,2.13,2.52,d,2.84,'63564c')
    pane(t,2.08,2.18,2.52,cream if j==4 else steel,d+.02)
    bar(t,d+.24,1.86,.049,.12,.43,cream)
    bar(t,1.16,3.81,2.93,2.43,.14,'355387' if j==4 else '684b3e')
    if j==4:
        bar(t,2.34,3.64,2.89,.18,.38,'365286')
        for s in [-1,1]:bar(t+1.28*s,.29,2.14,.11,.48,2.49,'637985')
    for side in (-1,1):
        u=t+side*1.26
        rod((u,.13,3.07),(u,1.91,3.74),.036,steel,n=6)
        bar(u,1.19,3.72,.083,2.27,.09,steel)
finish('kurbasaSevenHouse','building')
for j in [4,6,13]:
    t=pitch*(j+.5)
    for k in range(3):
        d=1.96-.255*k
        bar(t,d/2,.14*(k+1)-.116,2.88,d,.232,'978977')
    for s in [-1,1]:
        a=t+s*1.29
        for d,z in [(.72,.42),(1.45,.42),(1.89,.14)]:
            rod((a,d,z),(a,d,z+.92),.041,cream,n=6)
        rod((a,.72,1.34),(a,1.45,1.34),.048,cream,n=6)
        rod((a,1.45,1.34),(a,1.89,1.06),.048,cream,n=6)
        for d in (.95,1.18,1.64):
            top=1.34-max(0,d-1.45)*.64
            rod((a,d,.42 if d<1.45 else .28),(a,d,top),.019,cream,n=5)
# Kurbasa landing
prior=set(bm.verts)
x,y=plan[1]
u,v=plan[2]
t=hypot(u-x,v-y)/2
for j in range(3):
    d=2.35-.32*j
    bar(t,d/2,.14*(j+1)-.11,3.16,d,.22,stone)
for s in [-1,1]:
    bar(t+1.49*s,.81,.39,.18,1.64,.86,'937d6d')
rotate(prior,atan2(v-y,u-x),x,y)
finish('kurbasaSevenSite','site')
export('kurbasa-seven-108639481.blend','kurbasaSevenKit')
