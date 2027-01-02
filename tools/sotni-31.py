"""Nebesnoi Sotni 31/2. Local +Y faces the lane, in metres."""
import json
from math import atan2, cos, sin, pi, hypot
from mesh_kit import bm,slot_for,bar,rod
from site_export import root,scene,finish,export,check_eaves

scene['osm']='288092138'
a=atan2(-20.11,23)
def local(x,z):
    return ((x-505.70)*cos(a)+(z-96.61)*sin(a),(x-505.70)*sin(a)-(z-96.61)*cos(a))
verts,faces,slope,tone=json.loads((root/'maps/roof-data.js').read_text().split('=',1)[1])[scene['osm']]
rows=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
path=next(r[1] for r in rows if len(r)>4 and r[4]==288092138)
plan=[local(*map(float,s.split(','))) for s in path[1:].split()[:-1]]
from square_kit import face,rotate
plan=[plan[i] for i in [1,0,7,6,5,4,3,2]]
brick='8c5841'
blue='8ab1c6'
white='cec7bb'
iron='393741'
slate='404465'
def pane(t,z,w,h,trim,grate=False):
    bar(t,.08,z,w+.19,.18,h+.2,'684a40')
    bar(t,.2,z,w,.09,h,trim)
    bar(t,.27,z,w-.129,.066,h-.14,'384653')
    bar(t,.326,z,.054,.054,h,trim)
    bar(t,.327,z+h*.22,w,.053,.058,trim)
    bar(t,.163,z-h/2-.09,w+.22,.36,.106,'988578')
    if grate:
        for j in range(7):bar(t+(j-3)*w/7,.38,z,.027,.039,h,iron)
        for s in [-1,1]:rod((t+s*w/2,.407,z-h/2),(t-s*w/2,.407,z+h/2),.019,iron,n=4)
def pediment(t,w,h,tone):
    face([(t-w,.27,5.51),(t,.27,5.51+h),(t+w,.27,5.51)],tone)
    for s in [-1,1]:
        rod((t+s*w,.33,5.57),(t,.33,5.57+h),.095,'615357',n=6)
        face([(t,.41,5.6+h),(t+s*w,.41,5.6),(t+s*w,-.08,5.6),(t,-4,5.6+h)][::-s],'554848')
for i,(x,y) in enumerate(plan):
    u,v=plan[(i+1)%len(plan)]
    l=hypot(u-x,v-y)
    prior=set(bm.verts)
    for low,high,c in [(-1.6,.32,'76645a'),(.32,1.98,white),(1.98,5.59,brick)]:
        face([(0,0,low),(0,0,high),(l,0,high),(l,0,low)],c)
    for z,b,h,c in [(1.98,.17,.08,'897769'),(5.36,.27,.15,'734a38'),(5.56,.43,.12,'4e4746')]:
        bar(l/2,.01,z,l+.095,b,h,c)
    if i<2:
        for k in range(23):
            for m in range(int(l/.49)):
                t=m*.49+.118+.24*(k%2)
                if sin(m*43+k*11)>.14:
                    face([(t+dx,.004,2.01+k*.141+dz) for dx,dz in [(-.114,0),(-.114,.118),(.114,.118),(.114,0)]],
                         ['ab7657','9c644a','83503b'][(k+m)%3])
        c=l-4.1 if i==0 else 3.73
        bar(c,.028,2.89,8.2 if not i else 7.46,.079,5.38,blue)
        for j in range(9):
            w=1.58-.135*j
            bar(l-w/2 if not i else w/2,.126,.31+j*.247,w,.154,.223,'b4a694')
        for t in [.32,l-.3]:
            rod((t,.168,.52),(t,.168,5.49),.079,'74625a',n=6)
    if i==0:
        pediment(3.43,3.43,1.57,'714333')
        pediment(l-4.1,4.1,1.37,blue)
        for j,t in enumerate([2.47,6.45,9.73,12.76,15.62,18.48,21.59,26.64]):
            pane(t,3.62,1.32,2.22,white if j in [3,4,7] else '492e29',j==7)
        for t in [4.1,8.23,11.47,18.91,22.64]:pane(t,1.03,1.06,1.04,'67554f',True)
        bar(15.2,.213,1.31,2.12,.46,2.42,'40383b')
        for s in [-1,1]:
            bar(15.2+s*.47,.49,1.31,.84,.13,2.26,'453640')
            bar(15.2+s*.17,.58,1.39,.11,.08,.91,'b9b3a5')
            bar(15.2+s*1.65,.23,1.48,.33,.41,2.92,white)
            face([(15.2,.07,3.53),(15.2+s*1.99,.07,2.91),(15.2+s*1.99,1.91,2.91),(15.2,1.91,3.53)][::s],slate)
        face([(13.21,1.91,2.91),(15.2,1.91,3.53),(17.19,1.91,2.91)],slate)
        bar(15.2,1.91,2.84,4.03,.13,.28,slate)
        # Horizontal supply pipe, wall brackets and the circular vent above the entrance.
        for lo,hi in ((.33,13.18),(17.22,l-.29)):
            rod((lo,.357,2.04),(hi,.357,2.04),.035,'aa9060',n=6)
        for t in (3.3,7.53,11.1,19.5,23.18):
            bar(t,.224,2.04,.061,.32,.115,iron)
        for t in (5.24,6.12):
            rod((t,.11,3.26),(t,.91,3.26),.035,iron,n=5)
            rod((t,.11,2.62),(t,.79,3.26),.032,iron,n=5)
        rod((5.24,.91,3.26),(6.12,.91,3.26),.036,iron,n=5)
        rod((15.2,.17,2.66),(15.2,.34,2.66),.158,iron,n=12)
        for j in (-1,0,1):bar(15.2,.347,2.66+j*.066,.227,.026,.023,'706659')
        bar(28.7,.18,3.26,1.18,.25,2.16,'49416b')
        for j in range(4):bar(28.7,.34,3.86-j*.33,.78-.1*j,.048,.077,'ccc5ae')
    elif i==1:
        for t in [2.41,6.32,9.72,13.07,16.67,20.05]:pane(t,3.56,1.42,2.13,'563832')
        bar(5.91,.132,1.3,1.64,.35,2.54,'463c44')
        bar(5.91,.71,2.59,2.4,1.53,.14,slate)
    else:
        for j in range(int(l/3.5)):pane(l*(j+.5)/int(l/3.5),3.49,1.28,1.92,'5c4034')
    rotate(prior,atan2(v-y,u-x),x,y)
check_eaves(plan,verts,local)
for indices in faces:
    f=bm.faces.new([bm.verts.new((*local(*verts[i][:2]),5.59+verts[i][2]*slope)) for i in indices])
    f.normal_update()
    if f.normal.z<0:f.normal_flip()
    f.material_index=slot_for('584a46')
for t in [8,12.26,19.65]:
    bar(t,-3.88,7.23,.54,.69,1.89,'81513e')
    bar(t,-3.88,8.18,.67,.81,.11,'564642')
finish('sotni31House','building')
for s in [-1,1]:
    t=15.2+s*1.79
    for d in [.47,1.69]:bar(t,d,1.46,.077,.083,2.91,slate)
    for j in range(10):
        for k in [-1,1]:rod((t,1.12-.46*k,.14+j*.26),(t,1.12+.46*k,.4+j*.26),.023,slate,n=4)
for j in range(5):
    for k in range(7):bar(15.2+(k-3)*.466,.45+j*.54,-.055,.459,.535,.146,'968e82' if (j+k)%2 else '9e978d')
for x in [5,9,21.4,25.81]:
    bar(x,1.08,-.058,3.52,1.29,.19,'695741')
    for j in range(7):bar(x+.47*(j-3),1.08,.16,.56,1.07,.27+.17*cos(x+j),'656437')
finish('sotni31Entrance','site')
export('sotni-31-288092138.blend','sotni31Kit')
