"""Club Lane 3. Local +Y faces the lane, in metres."""
import json
from math import atan2, cos, sin, pi, hypot
from mesh_kit import bm,slot_for,bar,rod
from site_export import root,scene,finish,export

scene['osm']='288092137'
a=atan2(-19,-18.20)
def local(x,z):
    return ((x-563.70)*cos(a)+(z-203.43)*sin(a),(x-563.70)*sin(a)-(z-203.43)*cos(a))
verts,faces,slope,tone=json.loads((root/'maps/roof-data.js').read_text().split('=',1)[1])[scene['osm']]
rows=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
path=next(r[1] for r in rows if len(r)>4 and r[4]==288092137)
plan=[local(*map(float,s.split(','))) for s in path[1:].split()[:-1]]
from square_kit import face,rotate
plan=[plan[i] for i in [2,1,0,5,4,3]]
brick='ad583b'
cream='e0cba5'
metal='61352c'
stone='736253'
glass='4b5155'
door=13.45
for i,(x,y) in enumerate(plan):
    u,v=plan[(i+1)%6]
    l=hypot(u-x,v-y)
    prior=set(bm.verts)
    for low,high,c in [(-2,1.04,stone),(1.04,5.25,brick)]:
        face([(0,0,low),(0,0,high),(l,0,high),(l,0,low)],c)
    for z,b,h,c in [(1.05,.25,.13,'91715d'),(4.69,.2,.11,cream),(5.02,.37,.14,cream),(5.23,.54,.12,'4c413a')]:
        bar(l/2,.016,z,l+.13,b,h,c)
    if i==0:
        for j in range(75):bar(.19+.35*j,.139,4.87,.17,.22,.21,cream)
        for t in [.36,l-.37]:
            for j in range(19):bar(t,.054,1.17+.19*j,.66+.21*(j%2),.15,.17,cream)
            rod((t,.24,.63),(t,.24,5.21),.074,'784933',n=6)
        for j in range(3):
            for m in range(41):
                bar(.35+m*.64,.034,.14+.32*j,.61,.09,.28,['6d5947','887566','66574e'][(j+m*m)%3])
    windows=[1.6,8.52,10.36,16.58,18.79,22.09,24.31] if not i else [(j+.5)*l/int(l/3.3) for j in range(int(l/3.3))]
    for j,t in enumerate(windows):
        tint=metal if not i and j>4 else 'dfd9c7'
        bar(t,.08,3.01,1.52,.19,2.52,'ad805d')
        bar(t,.19,3.01,1.36,.1,2.32,tint)
        bar(t,.26,3.01,1.22,.053,2.17,glass)
        bar(t,.311,3.44,1.23,.062,.087,tint)
        bar(t,.312,2.72,.069,.061,1.53,tint)
        bar(t,.19,1.79,1.66,.35,.13,cream)
        if not i:
            bar(t,.12,4.35,1.64,.18,.27,cream)
            bar(t,.092,1.43,1.1,.19,.41,'cf9a70')
            if j in [3,4]:
                for s in [-1,1]:
                    rod((t+s*.59,.37,1.97),(t-s*.59,.37,4.05),.022,cream,n=4)
    rotate(prior,atan2(v-y,u-x),x,y)
for indices in faces:
    f=bm.faces.new([bm.verts.new((*local(*verts[i][:2]),5.25+verts[i][2]*slope)) for i in indices])
    f.normal_update()
    if f.normal.z<0:f.normal_flip()
    f.material_index=slot_for('5b5048')
for t in [8,17,21]:
    bar(t,-5.7,7.63,.67,.91,1.68,'875c45')
    bar(t,-5.7,8.48,.81,1.02,.11,'534038')
bar(door,.18,2.46,2.14,.42,3.1,'794734')
for s in [-1,1]:
    bar(door+.48*s,.46,2.44,.91,.12,2.82,'623326')
    bar(door+.48*s,.55,2.85,.78,.073,1.57,glass)
    bar(door+.14*s,.63,2.14,.055,.07,.45,cream)
# Glazed projecting porch, light masonry sill and timber gable.
c=4.5
bar(c,1.02,.63,5.53,2.06,2.04,'c2ac8b')
for j in range(7):
    for k in range(10):
        t=c-2.37+.53*k+(j%2)*.22
        bar(t,2.063,.16+.217*j,.513,.054,.195,'d9c6a9')
bar(c,1.04,3.09,5.47,2.02,2.88,'50585e')
for j in range(7):bar(c+(j-3)*.89,2.08,3.09,.095,.15,2.99,metal)
for z in [1.65,3.67,4.5]:bar(c,2.08,z,5.51,.15,.13,metal)
for s in [-1,1]:
    for y in [.21,1.07,2.03]:bar(c+s*2.74,y,3.09,.1,.11,2.98,metal)
    for z in [1.65,3.67,4.5]:bar(c+s*2.74,1.04,z,.13,2.13,.12,metal)
face([(c-2.8,2.12,4.53),(c,2.12,5.47),(c+2.8,2.12,4.53)],'af8053')
for j in range(-14,15):
    h=.91-.06*abs(j)
    bar(c+j*.18,2.14,4.53+h/2,.158,.039,h,'bb8a59')
def gable(t,w,d,z,r):
    for s in [-1,1]:
        pts=[(t,0,z+r),(t+s*w,0,z),(t+s*w,d,z),(t,d,z+r)][::s]
        face(pts,'51463f')
        face([(x,y,h-.05) for x,y,h in reversed(pts)],'664837')
        rod(pts[1],pts[2],.083,metal,n=6)
        rod((t,d,z+r),(t+s*w,d,z),.075,metal,n=6)
gable(c,2.95,2.29,4.51,.99)
gable(door,2.08,2.41,4.29,.83)
finish('clubThreeHouse','building')
bar(door,1.93,-.079,3.39,3.86,.158,'807266')
for k in range(7):
    d=3.36-.289*k
    bar(door,d/2,.148*(k+1)-.113,3.21,d,.226,'948070')
for s in [-1,1]:
    x=door+s*1.63
    for d in [.22,2.25]:
        rod((x,d,.26),(x,d,4.36),.065,metal,n=6)
    for j in range(14):
        d=.19+j*.24
        z=1.04-max(0,d-1.6)*.507
        bar(x,d,z+.46,.04,.043,.93,metal)
    rod((x,.16,1.97),(x,1.6,1.97),.051,metal,n=6)
    rod((x,1.6,1.97),(x,3.34,1.08),.051,metal,n=6)
    for z in [3.84,4.22]:bar(x,1.2,z,.06,2.31,.062,metal)
    for j in range(6):
        y=.32+.35*j
        for k in range(10):
            def point(q):return (x,y+.16*cos(q*pi/5),4.03+.16*sin(q*pi/5))
            rod(point(k),point(k+1),.023,metal,n=4)
for z in [3.92,4.33]:bar(door,2.26,z,3.34,.067,.067,metal)
for j in range(9):
    t=door+(j-4)*.36
    for k in range(12):
        def loop(q):return (t+.166*cos(q*pi/6),2.26,4.12+.166*sin(q*pi/6))
        rod(loop(k),loop(k+1),.024,metal,n=4)
for t in [9.07,20.44]:
    bar(t,1.3,.114,3.65,1.95,.49,stone)
    bar(t,1.3,.37,3.42,1.76,.09,'564034')
    for j in range(6):bar(t-1.37+.55*j,1.25,.62,.62,1.42,.58+.21*cos(j+t),'574d30')
# Open scrolls below the porch gable and side braces.
for s in (-1,1):
    x=door+s*1.63
    rod((x,.28,3.04),(x,1.22,3.83),.038,metal,n=5)
    rod((x,2.21,3.04),(x,1.27,3.83),.038,metal,n=5)
    for j in range(3):
        t=door+s*(.24+j*.46)
        r=.207-.042*j
        for k in range(15):
            def curl(q):
                angle=q*pi/5-pi/2
                radius=r*(1-.047*q)
                return (t+s*radius*cos(angle),2.27,4.33+r+radius*sin(angle))
            rod(curl(k),curl(k+1),.019,metal,n=4)
    for j in range(5):
        y=.32+.27*j
        for k in (-1,1):
            rod((x,y-.122*k,1.12),(x,y+.122*k,1.88),.016,metal,n=4)
finish('clubThreePorch','site')
export('club-three-288092137.blend','clubThreeKit')
