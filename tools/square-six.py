"""House 6, Torhova Square. Local +Y faces the square, in metres."""
import json
from math import atan2, cos, sin, pi, hypot
from mesh_kit import bm,slot_for,bar,rod
from site_export import root,scene,finish,export

scene['osm']='223250924'
a=atan2(16.5,-18.1)
def local(x,z):
    return ((x-668.46)*cos(a)+(z-15.34)*sin(a),(x-668.46)*sin(a)-(z-15.34)*cos(a))
verts,faces,slope,tone=json.loads((root/'maps/roof-data.js').read_text().split('=',1)[1])[scene['osm']]
rows=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
path=next(r[1] for r in rows if len(r)>4 and r[4]==223250924)
plan=[local(*map(float,s.split(','))) for s in path[1:].split()[:-1]]
from square_kit import face,rotate,window,iron
ochre='e2b875'
cream='f2e6cc'
base='928474'
frame='473b34'
door=1.12
span=hypot(18.1,16.5)
def panel(x,y,z,w,h,c):
    face([(x-w/2,y,z-h/2),(x-w/2,y,z+h/2),(x+w/2,y,z+h/2),(x+w/2,y,z-h/2)],c)
def rail(x,y,z,w,h,c=iron):
    bar(x,y,z,w,.049,h,c)

# Facade of the single visible storey. Yard openings are estimates.
for i,(x,y) in enumerate(plan):
    u,v=plan[(i+1)%len(plan)]
    length=hypot(u-x,v-y)
    prior=set(bm.verts)
    panel(length/2,0,-.66,length,2.68,base)
    panel(length/2,0,2.97,length,4.59,ochre)
    bar(length/2,.014,.68,length+.07,.23,.09,'b19a7e')
    bar(length/2,.02,5.15,length+.18,.42,.23,cream)
    bar(length/2,.02,5.31,length+.31,.63,.1,'aea89a')
    if i!=6 and length>3.1:
        n=max(1,int(length/3.45))
        for j in range(n):
            t=(j+.5)*length/n
            window(t,2.53,1.35,1.99)
            bar(t,.12,3.7,1.76,.29,.145,cream)
        if length>8:rod((.22,.19,.08),(.22,.19,5.24),.072,'746659')
    rotate(prior,atan2(v-y,u-x),x,y)
for indices in faces:
    f=bm.faces.new([bm.verts.new((*local(*verts[i][:2]),5.34+verts[i][2]*slope)) for i in indices])
    f.normal_update()
    if f.normal.z<0:f.normal_flip()
    f.material_index=slot_for(tone)

# Recessed ochre arcade beneath the cornice.
pitch=span/57
bar(0,.086,4.97,span,.22,.21,cream)
bar(0,.081,4.36,span,.22,.078,'b2946b')
for j in range(57):
    x=(j-28)*pitch
    for k in range(8):
        def arc(q):return (x+.15*cos(q),.209,4.73+.16*sin(q))
        p,q=arc(k*pi/8),arc((k+1)*pi/8)
        face([p,q,(q[0],.209,4.98),(p[0],.209,4.98)],cream)
    bar(x+.5*pitch,.122,4.69,pitch-.3,.17,.56,cream)
    for z,w in ((4.44,.184),(4.52,.156)):bar(x+.5*pitch,.151,z,w,.21,.057,cream)

for x in (-span/2+.24,door-2.08,door+2.08,span/2-.24):
    bar(x,.122,2.53,.39,.27,3.69,cream)
    for h in (.81,4.22):bar(x,.16,h,.53,.35,.19,cream)
    for j in range(9):bar(x,.256,1.07+j*.36,.39,.026,.016,'c7baa5')

# Three barred windows to the left, four openings to the right of the portal.
for x in (4.65,6.81,8.97,-2.61,-5.43,-8.25,-10.88):
    w=1.43 if x>0 else 1.48
    bar(x,.073,1.245,w+.43,.17,.93,'b48b55')
    bar(x,.18,1.26,w-.29,.13,.47,cream)
    if x<0:
        for s in (-1,1):bar(x+s*(w/2+.164),.13,2.54,.18,.28,3.48,cream)
        for k in range(-4,5):bar(x+.173*k,.18,1.59,.094,.16,.18,cream)
    bar(x,.128,2.84,w,.21,2.08,frame)
    panel(x,.243,2.84,w-.14,1.92,'4a5053')
    for s in (-1,1):rail(x+s*w*.245,.278,2.84,.045,2.02,frame)
    for h in (2.51,3.25):rail(x,.28,h,w,.067,frame)
    bar(x,.15,1.78,w+.33,.49,.107,'736656')
    for k in range(-3,4):rail(x+k*.207,.32,2.84,.022,2.04)
    for h in (2.35,3.07):rail(x,.33,h,w,.032)
    for k in range(-3,3):
        t=x+(k+.5)*.207
        for sign in (-1,1):
            rod((t-.103,.34,2.35),(t,.34,2.35+.147*sign),.014,iron,n=4)
            rod((t,.34,2.35+.147*sign),(t+.103,.34,2.35),.014,iron,n=4)
    for j in range(8):
        u=(j-4)*w/8
        bar(x+u+w/16,.151,3.91-.125*(u+w/16)**2,w/8+.01,.29,.09,frame)

# Entrance, twin blue plaques and bowed canopy.
bar(door,.13,2.29,3.29,.31,3.82,cream)
bar(door,.33,1.66,1.59,.18,2.58,'31292a')
bar(door+.44,.48,1.65,.066,.116,.34,'aa9981')
bar(door,.34,3.31,1.31,.14,.56,'233a6b')
bar(door+1.092,.34,2.38,.49,.13,.7,'314f80')
for x,z,w in ((door,3.31,1.31),(door+1.092,2.38,.49)):
    for j in (-1,0,1):rail(x,.431,z+j*.079,w*(.74 if j else .61),.02,'dfd6ad')
for j in range(20):
    def arch(k,y,z):
        x=(k-10)*.18
        return (door+x,y,4.16-.108*x*x+z)
    points=[arch(j,.11,0),arch(j,1.85,0),arch(j+1,1.85,0),arch(j+1,.11,0)]
    face(points,'786c5e')
    face(points[::-1],'65584e')
    for h in (-.11,0):rod(arch(j,1.85,h),arch(j+1,1.85,h),.027,iron,n=6)
    if j%2==0:rod(arch(j,.11,0),arch(j,1.85,0),.026,iron,n=5)
for s in (-1,1):
    x=door+s*1.79
    rod((x,.2,2.99),(x,1.8,3.79),.035,iron)
    rod((x,.2,3.79),(x,1.8,3.79),.035,iron)
# Pendant under the canopy and the offset vertical flagstaff.
rod((door,1.42,4.14),(door,1.42,3.82),.019,iron,n=5)
rod((door,1.42,3.82),(door,1.42,3.71),.082,'b3a68a',r2=.124,n=8)
rod((door,1.42,3.7),(door,1.42,3.65),.075,'efe0b9',n=8)
rod((door-1.83,.34,2.44),(door-2.37,1.13,4.83),.032,iron,n=6)
for s in (-1,1):
    x=door+s*1.79
    for j in range(1,8):
        rod((x,.2+j*.2,3.79),(x,.2+j*.2,2.99+j*.1),.016,iron,n=4)
finish('squareSixHouse','building')

for j in range(3):
    depth=1.64-j*.34
    bar(door,depth/2,.065+j*.13,2.46-j*.14,depth,.13,base)
    bar(door,depth-.021,.113+j*.13,2.47-j*.14,.06,.034,'bcb09d')
# Kerb blocks and litter basket at the entrance.
for j in range(24):
    t=(j-11.5)*.995
    bar(t,5.53,.001-.004*t,.974,.185,.165,'ddd7c8')
x,y=-.73,4.97
for z,r in ((.09,.194),(.73,.237),(.83,.249)):
    rod((x,y,z-.032),(x,y,z+.032),r,iron,n=12)
for j in range(12):
    a0=j*pi/6
    rod((x+.181*cos(a0),y+.181*sin(a0),.02),(x+.23*cos(a0),y+.23*sin(a0),.82),.015,iron,n=5)
rod((x,y,.54),(x,y,.823),.202,'776582',r2=.235,n=12)
rod((x,y,.824),(x,y,.832),.209,'363339',n=12)
finish('squareSixPavement','site')
export('square-six-223250924.blend','squareSixKit')
