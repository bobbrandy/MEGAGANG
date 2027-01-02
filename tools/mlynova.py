"""One independent Blender file per lot, one browser asset per house."""
import json,sys
from math import hypot,atan2,cos,sin
from mesh_kit import bm,bar,rod
from square_kit import face,rotate
from site_export import root,scene,finish,export
spec=json.loads((root/'maps/mlynova-three.js').read_text().split('const mlynova=')[1].split('\nfunction')[0])
osm=sys.argv[1]
scene['osm']=osm
n,i,j,h,levels,wall,roof,door,d,fence=spec[osm]
key='mlyn'+str(n)
rows=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
path=next(r[1] for r in rows if len(r)>4 and r[4]==int(osm))
p=[tuple(map(float,s.split(','))) for s in path[1:].split()[:-1]]
x,z=p[i]
u,v=p[j]
a=atan2(v-z,u-x)
plan=[((u-x)*cos(a)+(v-z)*sin(a),(u-x)*sin(a)-(v-z)*cos(a)) for u,v in p]
L=hypot(u-x,v-z)
D=-sum(y for x,y in plan)/2
assert D>5
trim,glass,brick='eeeae1','394e59','c9b184'
def window(t,z,w=1.15,blind=False):
    bar(t,.08,z,w+.23,.19,1.94,trim)
    bar(t,.19,z,w,.06,1.7,'aeaead' if blind else glass)
    if blind:
        for j in range(13):bar(t,.23,z-.78+.13*j,w,.035,.021,'908d88')
    else:
        bar(t,.23,z,.064,.071,1.7,trim)
        bar(t,.23,z+.41,w,.073,.065,trim)
    bar(t,.18,z-.98,w+.39,.41,.091,'aaa59d')
for k,(u,v) in enumerate(plan):
    x,y=plan[(k+1)%4]
    l=hypot(u-x,v-y)
    prior=set(bm.verts)
    face([(0,0,-2),(0,0,h),(l,0,h),(l,0,-2)],brick if k==2 else wall)
    bar(l/2,0,-.55,l,.15,2.61,'85786c')
    bar(l/2,0,h-.11,l+.13,.34,.22,roof)
    if k==1:
        for t in (2,5.1,8,10.55,13.1,15.65,18.3):
            window(t,5.41)
            if t>6:
                bar(t,.18,6.52,1.88,.37,.14,trim)
                face([(t-.92,.25,6.58),(t,.25,6.88),(t+.92,.25,6.58)],trim)
                if t!=15.65:window(t,1.89)
        for t in (6.7,19.93):
            bar(t,.09,5.3,.32,.28,3.44,trim)
            for b in range(9):bar(t,.16,.92+.31*b,.51,.28,.284,trim)
        for z in (3.45,3.64):bar(l/2,.12,z,l,.42,.13,trim)
    else:
        for t in ([3.6,7.25] if k==2 else [l*(b+.5)/round(l/3.5) for b in range(round(l/3.5))]):
            window(t,5.35,1.23,k==2)
            window(t,1.92)
    if k==2:
        # Pale exposed masonry along the courtyard end.
        for b in range(14):
            for col in range(4):
                t=.39+.46*col+.22*(b%2)
                bar(t,.016,1.08+.16*b,.445,.046,.146,('c2a57c','d5bf98','bca57f')[(b+col)%3])
        bar(.18,.16,3.54,.18,.19,7.23,'92918c')
    rotate(prior,atan2(v-y,u-x),x,y)
P,Q=(4,-D/2,h+2.35),(L-4,-D/2,h+2.35)
A,B,C,E=(-.32,.37,h),(L+.32,.37,h),(L+.32,-D-.33,h),(-.32,-D-.33,h)
for poly in [[B,A,P,Q],[C,B,Q],[E,C,Q,P],[A,E,P]]:face(poly,roof)
rod(P,Q,.085,roof)
bar(8,-5.25,h+2.3,.83,.68,1.53,'955f43')
bar(8,-5.25,h+3.06,.96,.78,.13,roof)
bar(door,.13,1.39,1.49,.31,2.86,'513c33')
bar(door,.29,1.93,1.12,.06,1.26,glass)
bar(door,.52,2.94,2.23,1.14,.11,roof)
# Shallow glazed porch along the lane
bar(3.21,.43,1.63,6.41,.88,3.36,wall)
bar(3.21,.56,3.36,6.62,1.36,.15,roof)
bar(3.21,1.19,3.32,6.67,.13,.14,trim)
rod((-.1,1.24,3.34),(6.52,1.24,3.34),.091,trim)
for j in range(12):bar(.14+j*.56,1.2,3.28,.052,.21,.132,'c5c6bf')
for t in (.32,6.34):
    rod((t,1.24,3.34),(t,1.24,3.11),.071,trim)
    rod((t,1.24,3.11),(t,1.04,2.9),.071,trim)
    rod((t,1.04,2.9),(t,1.04,.24),.071,trim)
    rod((t,1.04,.24),(t,1.31,.147),.071,trim)
    for z in (.65,2.51):bar(t,.99,z,.18,.27,.067,'b1b3ad')
prior=set(bm.verts)
window(1.76,1.89,.71)
rotate(prior,0,0,.86)
bar(4.85,.9,1.53,2.85,.13,3.04,glass)
for t in (3.43,4.36,5.32,6.24):bar(t,1,1.53,.1,.12,3.11,trim)
for z in (.22,2.2,3):bar(4.85,1,z,2.93,.11,.11,trim)
finish(key+'House','building')
for a,b in [(-6.5,-4.1),(-2,0)]:
    for t in (a,b):bar(t,0,.91,.11,.11,2.15,fence)
    for t in (a,b):bar(t,0,2.02,.16,.17,.088,'777a7b')
    for z in (.19,1.69):bar((a+b)/2,0,z,b-a,.08,.08,fence)
    for j in range(round((b-a)/.145)):bar(a+.08+j*.145,0,.99,.032,.035,1.85,fence)
for j in range(4):bar(door,.22+j*.43,.01,2.12,.42,.07,'aaa39a')
bar(4.85,1.3,.02,3.12,.78,.095,'998e83')
# Paved strip between the existing sidewalks. Cross joints follow the lane.
for j in range(11):
    bar(.95+j*1.94,3.96,-.042,1.936,3.14,.135,('777573','797775','757472')[j%3])
for t in (3.4,11.3,18.3):
    for k in range(7):bar(t+k*.07,2.61,.034,.042,.32,.022,'414443')
finish(key+'Site','site')
export(f'{key}-{osm}.blend',key+'Kit')
