"""Book factory, Kurbasa 4. Local +Y faces the square, in metres."""
import json
from math import atan2, cos, sin, pi, hypot
from mesh_kit import bm,slot_for,bar,rod
from site_export import root,scene,finish,export

scene['osm']='108639477'
a=atan2(51.41,-55.21)
def local(x,z):
    return ((x-663.91)*cos(a)+(z-149.72)*sin(a),(x-663.91)*sin(a)-(z-149.72)*cos(a))
verts,faces,slope,tone=json.loads((root/'maps/roof-data.js').read_text().split('=',1)[1])[scene['osm']]
rows=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
path=next(r[1] for r in rows if len(r)>4 and r[4]==108639477)
plan=[local(*map(float,s.split(','))) for s in path[1:].split()[:-1]]
from square_kit import face,rotate,window,iron
plan=[plan[i] for i in (1,0,3,2)]
trim='dedad0'
for i,(x,y) in enumerate(plan):
    u,v=plan[(i+1)%4]
    l=hypot(u-x,v-y)
    prior=set(bm.verts)
    for low,high,c in [(-2,.46,'875346'),(.46,7.85,'c69879'),(7.85,11.86,'d4ad8e')]:
        face([(0,0,low),(0,0,high),(l,0,high),(l,0,low)],c)
    for z,b,h,c in [(.42,.12,.17,'915642'),(11.57,.22,.21,'95664b'),(11.83,.42,.18,'57463e')]:
        bar(l/2,.01,z,l+.14,b,h,c)
    if i==0:
        for z,h in [(2.1,3.3),(5.83,2.77)]:
            bar(24,.024,z,30,.065,h,'aa9f90')
        bays=[(11+3.25*j,2.01) for j in range(9)]+[(42+2.55*j,1.14) for j in range(13)]
    else:
        n=5 if i!=2 else 20
        bays=[((j+.5)*l/n,1.32 if i!=2 else 2) for j in range(n)]
    for j,(t,w) in enumerate(bays):
        for k,z in enumerate([2.04,5.87,9.69]):
            if i==0 and j==15 and k==0:continue
            bar(t,.074,z,w+.21,.13,2.34,'7f5a46')
            bar(t,.15,z,w+.09,.052,2.21,trim)
            bar(t,.183,z,w,.035,2.08,['495860','525258','38404a'][(j+k)%3])
            bar(t,.216,z+.44,w,.054,.06,trim)
            for s in ([-1,1] if w>1.5 else [0]):
                bar(t+s*w/6,.216,z-.303,.055,.048,1.46,trim)
            if i==0 and j>=9:
                for q in range(9):
                    bar(t+(q-4)*.154,.093,z+1.33,.142,.12,.24,'c69570' if q%2 else 'b78764')
                if not k and 13<=j<=18:
                    for q in range(-4,5):bar(t+.123*q,.273,z,.023,.04,2.11,trim)
                    for q in range(-4,5):bar(t,.275,z+.2*q,w,.04,.024,trim)
            bar(t,.182,z-1.11,w+.22,.31,.085,'aaa399')
    for t in ([.23,39.6,64.1,l-.26] if not i else [.27]):
        rod((t,.17,.84),(t,.17,11.84),.082,'827771',n=7)
        rod((t,.17,.84),(t,.46,.54),.082,'827771',n=7)
    if i==1:
        for t,z in [(4.8,8),(8,5),(11,4.2)]:
            bar(t,.34,z,1,.6,.71,trim)
            rod((t,.64,z),(t,.68,z),.26,'585759',n=10)
    rotate(prior,atan2(v-y,u-x),x,y)
for indices in faces:
    f=bm.faces.new([bm.verts.new((*local(*verts[i][:2]),11.86+verts[i][2]*slope)) for i in indices])
    f.normal_update()
    if f.normal.z<0:f.normal_flip()
    f.material_index=slot_for('625b56')
t=57.3
bar(t,.105,2,2.51,.25,3,trim)
for s in [-1,1]:
    bar(t+s*.545,.25,2,1.03,.095,2.66,'45634c')
    bar(t+s*.545,.31,2.36,.88,.05,1.63,'313e43')
    bar(t+s*.106,.39,1.76,.045,.095,.46,trim)
# Small bronze plaque to the left of the public door.
bar(t+3.71,.11,1.97,.64,.19,.86,'423126')
for j in range(5):bar(t+3.71,.22,2.14-j*.079,.43 if j else .28,.026,.021,'bc9e6d')
bar(t,.37,3.6,2.96,.84,.12,'665444')
for side in (-1,1):
    x=t+side*1.27
    rod((x,.16,3.03),(x,.73,3.55),.034,iron,n=6)
    bar(x,.49,3.51,.086,.74,.074,iron)
bar(t,.77,3.54,2.96,.093,.149,'473b32')
finish('kurbasaFourWing','building')
bar(t,1.72,-.09,3.96,3.44,.18,"8c8173")
for j in range(5):
    d=3.1-.33*j
    bar(t,d/2,.15*(j+1)-.1,3.96,d,.2,'97897a')
for s in [-1,1]:
    bar(t+s*2.09,1.46,.38,.22,2.92,1.06,'945641')
    bar(t+s*2.09,1.46,.945,.26,2.96,.08,'b3a896')
    for d in (.5,1.73,2.78):
        rod((t+s*2.09,d,.97),(t+s*2.09,d,1.82-.44*max(0,d-1.73)),.036,iron)
    rod((t+s*2.09,.42,1.82),(t+s*2.09,1.73,1.82),.041,iron)
    rod((t+s*2.09,1.73,1.82),(t+s*2.09,2.83,1.34),.041,iron)
for x in [11,21,31,43,51,66,72]:
    bar(x,1.1,.19,4.9,.97,.56,'646135')
    for j in range(7):
        bar(x+.69*(j-3),1.1,.49,.79,.92,.19+.14*cos(x+j),'747741')
finish('kurbasaFourSite','site')
export('kurbasa-four-108639477.blend','kurbasaFourKit')
