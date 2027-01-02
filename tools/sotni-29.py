"""Nebesnoi Sotni 29/1. Local +Y faces the lane, in metres."""
import json
from math import atan2, cos, sin, pi, hypot
from mesh_kit import bm,slot_for,bar,rod
from site_export import root,scene,finish,export

scene['osm']='223287531'
a=atan2(-14.4,14.7)
def local(x,z):
    return ((x-538.60)*cos(a)+(z-67.60)*sin(a),(x-538.60)*sin(a)-(z-67.60)*cos(a))
rows=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
path=next(r[1] for r in rows if len(r)>4 and r[4]==223287531)
plan=[local(*map(float,s.split(','))) for s in path[1:].split()[:-1]]
from square_kit import face,rotate
plan=[plan[i] for i in [2,1,0,7,6,5,4,3]]
blue='4666a0'
white='dedfd8'
trim='b3b8bd'
metal='3a4253'
w=hypot(14.7,14.4)
entry=8.37
def pane(t,street=False):
    bar(t,.079,2.52,1.42,.16,2.44,trim)
    bar(t,.176,2.52,1.28,.071,2.29,'425469')
    bar(t,.24,2.52,.07,.07,2.28,white)
    bar(t,.25,2.91,1.29,.073,.072,white)
    bar(t,.2,1.28,1.58,.33,.109,trim)
    for k in range(7):bar(t+(k-3)*.188,.31,2.52,.024,.036,2.29,white)
    if street:
        # Rounded grille on the public side only.
        for z in (1.87,2.55,3.22):
            bar(t,.33,z,1.26,.033,.026,white)
            for i in (-1,0,1):
                # Shared inner and outer vertices for a thin strip facing the street.
                rings=[]
                for k in range(10):
                    a=k*pi/5
                    rings.append([bm.verts.new((t+i*.38+(.164+r)*cos(a),.35,z+(.247+r)*sin(a)))
                                  for r in (-.014,.014)])
                for (u,v),(x,y) in zip(rings,rings[1:]+rings[:1]):
                    bm.faces.new([u,x,y,v]).material_index=slot_for(white)
        return
    for k in range(4):
        for s in [-1,1]:
            rod((t+s*.57,.33,1.42+k*.54),(t-s*.57,.33,1.92+k*.54),.017,white,n=4)
for i,(x,y) in enumerate(plan):
    u,v=plan[(i+1)%8]
    l=hypot(u-x,v-y)
    prior=set(bm.verts)
    for low,high,c in [(-2,.53,'524944'),(.53,4.76,white)]:
        face([(0,0,low),(0,0,high),(l,0,high),(l,0,low)],c)
    for z,b,h,c in [(.53,.19,.09,'848184'),(4.68,.37,.14,metal)]:
        bar(l/2,.016,z,l+.095,b,h,c)
    if i==0:
        bar(l/2,.016,2.5,l,.054,2.28,blue)
        for t in [.36,10.36,l-.37]:bar(t,.055,2.58,.74,.121,4.05,blue)
        for j in range(170):
            t=.055+.12*j
            if abs(t-entry)>1.18:bar(t,.074,2.5,.025,.048,2.28,'506da2')
        for t in [1.61,4.61,6.17,11.86,13.43,16.47,18.05]:pane(t,street=True)
        bar(entry,.152,1.77,2.19,.33,2.93,metal)
        for s in [-1,1]:
            bar(entry+s*.507,.351,1.8,.948,.12,2.74,white)
            bar(entry+s*.507,.433,2.15,.84,.063,1.82,'3d4756')
            bar(entry+s*.108,.526,1.51,.049,.097,.57,'b09b68')
        for t in [5.4,14.96]:
            rod((t,.263,.56),(t,.263,4.72),.084,trim,n=7)
            rod((t,.263,.56),(t,.51,.28),.084,trim,n=7)
        bar(entry,.169,4.14,7.23,.29,.86,'2c3032')
    elif i==7:
        for t in [2.4,6.18,10.22,15.01]:pane(t)
    elif i in [2,6]:
        for t in [l*.28,l*.72]:pane(t)
    rotate(prior,atan2(v-y,u-x),x,y)
deck=bm.faces.new([bm.verts.new((x,y,4.75)) for x,y in plan[::-1]])
deck.material_index=slot_for('57595c')
for s in [-1,1]:
    face([(0,-5+s*5,4.75),(w,-5+s*5,4.75),(w,-5,6.19),(0,-5,6.19)][::-s],'64676b')
for x in [0,w]:
    face([(x,0,4.74),(x,-5,6.19),(x,-10,4.74)][::1 if x==0 else -1],white)
finish('sotni29Shop','building')
for k in range(3):
    d=2.28-k*.34
    bar(entry,d/2,.134*(k+1)-.119,2.45,d,.238,'868587')
for s in [-1,1]:
    x=entry+1.34*s
    for d in [.51,3.03]:
        bar(x,d,1.45,.102,.107,2.98,metal)
    for z in [.17,2.16,2.89]:bar(x,1.76,z,.077,2.62,.077,white)
    for j in range(8):
        d=.53+j*.353
        bar(x,d,1.49,.032,.039,2.71,white)
        for k in range(6):
            bar(x,d+.176,.34+k*.425,.35,.035,.038,white)
    for j in range(7):
        d=.706+j*.353
        for k in range(5):bar(x,d,.55+k*.425,.033,.342,.032,white)
    pts=[(entry,.23,3.63),(x,.23,2.91),(x,3.21,2.91),(entry,3.21,3.63)][::s]
    face(pts,'315aaa')
    face([(u,v,z-.037) for u,v,z in reversed(pts)],'4279bb')
    rod((entry,3.2,3.63),(x,3.2,2.91),.063,metal,n=6)
for z in [2.23,2.88]:bar(entry,3.05,z,2.69,.048,.045,white)
for j in range(7):
    x=entry+(j-3)*.376
    bar(x,3.06,2.55,.026,.043,.66,white)
    for s in [-1,1]:
        bar(x,3.07,2.55+s*.14,.25,.036,.03,white)
        bar(x+s*.11,3.07,2.55,.031,.039,.28,white)
for i in range(6):
    for j in range(5):bar(entry+(i-2.5)*.51,2.51+j*.45,-.04,.502,.442,.11,'9b938a' if (i+j)%2 else '918c84')
finish('sotni29Canopy','site')
export('sotni-29-223287531.blend','sotni29Kit')
