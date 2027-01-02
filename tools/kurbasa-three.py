"""Kurbasa 3. Local +Y faces the square, in metres."""
import json
from math import atan2, cos, sin, pi, hypot
from mesh_kit import bm,slot_for,bar,rod
from site_export import root,scene,finish,export

scene['osm']='108639482'
a=atan2(-17.4,18.5)
def local(x,z):
    return ((x-667.06)*cos(a)+(z-185.03)*sin(a),(x-667.06)*sin(a)-(z-185.03)*cos(a))
rows=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
path=next(r[1] for r in rows if len(r)>4 and r[4]==108639482)
plan=[local(*map(float,s.split(','))) for s in path[1:].split()[:-1]]
from square_kit import face,rotate,window,iron
wall='c8bfaa'
dark='48484b'
stone='866054'
white='e2e0d8'
width=hypot(18.5,17.4)
depth=hypot(16.9,17.8)
# The mapped ring runs clockwise in game space, opposite the Blender wall order.
plan=plan[::-1]
for i,(x,y) in enumerate(plan):
    u,v=plan[(i+1)%len(plan)]
    l=hypot(u-x,v-y)
    prior=set(bm.verts)
    front=i==3
    n=8 if front else 7 if i!=1 else 6
    step=l/n
    for low,high,c in ((-2,.98,stone),(.98,4.52,'9c9181'),(4.52,14.95,wall),
                       (14.95,16.33,'515455'),(16.33,17.01,'b5aa9a')):
        face([(0,0,low),(0,0,high),(l,0,high),(l,0,low)],c)
    for z,b,h,c in ((.96,.28,.14,'5e4d44'),(4.49,.26,.18,'827971'),
                    (14.92,.34,.23,'8b8478'),(16.33,.35,.13,wall),(17.04,.45,.14,dark)):
        bar(l/2,.016,z,l+.13,b,h,c)
    for j in range(n):
        t=(j+.5)*step
        bar(t,.05,15.61,step-.16,.13,1.15,'464f57')
        for d in (-.43,0,.43):bar(t+d*step,.144,15.61,.062,.1,1.22,'7b7771')
        for k,z in enumerate((6.22,9.64,13.07)):
            bar(t,.07,z,1.71,.14,1.86,'706962')
            bar(t,.16,z,1.58,.072,1.74,('51606e','637483','454b57')[(j+2*k)%3])
            c=white if (k+j)%5 else '736758'
            bar(t-.29,.224,z,.062,.067,1.79,c)
            bar(t,.223,z+.46,1.62,.061,.058,c)
            bar(t,.21,z-.96,1.83,.29,.098,'8e8982')
        if front:
            for s in (-1,1):
                bar(t+s*1.155,.13,9.69,.55,.31,10.36,wall)
                for k in range(13):
                    bar(t+s*1.155,.292,4.83+k*.796,.545,.017,.024,'a69c8d')
            bar(t,.14,4.01,step-.08,.21,.76,'6c6d6c')
        elif i==0 and j==2:
            bar(t,.21,1.51,2.52,.46,3.04,dark)
            for s in (-1,1):bar(t+s*.6,.5,1.62,1.05,.14,2.22,'546671')
            bar(t,.83,3.17,3.17,1.75,.15,'555d62')
        else:
            window(t,2.53,2.51 if i==2 else 1.77,2.17)
        if j in (1,5):
            bar(t,.28,14.47,.84,.57,.53,'dfdbce')
            rod((t-.085,.56,14.47),(t-.085,.61,14.47),.207,'56595a',n=10)
    if i==2:
        bar(l/2,.61,3.66,l+.08,1.32,.19,dark)
        for t in (3.4,8.2,12.9):
            bar(t,.4,1.86,3.13,.14,1.44,'b49778')
    rod((.29,.17,.1),(.29,.17,16.68),.077,dark)
    rotate(prior,atan2(v-y,u-x),x,y)
bar(0,-depth/2,16.87,width,depth,.36,'6a6964')
for t,d,w,l in ((5,5,1.1,2.7),(18,8,1.6,2.3),(13,16,3.2,3.8),(7,19,1.3,2.2)):
    bar(t-width/2,-d,17.48,w,l,.92,wall)
    bar(t-width/2,-d,17.98,w+.19,l+.16,.109,dark)

# Ground-floor shop windows and two pairs of glazed doors.
bar(0,.35,2.26,width,.37,2.59,'4a3e37')
for s in (-1,1):
    for j in range(4):
        t=s*(3.92+j*2.49)
        bar(t,.56,2.23,2.34,.09,2.33,'425361')
        bar(t,.631,1.72,2.18,.065,1.14,('8e5047','b6a48c','57746a','957568')[(j+s)%4])
        bar(t,.69,2.97,2.31,.064,.043,'736659')
        bar(t,.698,2.67,.053,.08,.72,dark)
        bar(t,.745,2.32,2.33,.102,.069,dark)
        bar(t,.728,1.08,2.35,.117,.075,dark)
        if j==2:
            for d in (-.68,0,.68):
                bar(t+d,.7,1.79,.52,.034,.76,'c6bcaa')
                for k in range(3):bar(t+d,.737,1.69+.112*k,.37,.025,.048,'715749')
    x=s*1.37
    bar(x,.53,2.15,2.64,.31,2.71,'254779')
    for d in (-1,1):
        bar(x+.46*d,.72,2.14,.91,.108,2.56,white)
        bar(x+.46*d,.81,2.44,.78,.083,1.78,'485866')
        bar(x+.12*d,.89,2.04,.053,.091,.48,'ae8553')
bar(0,.98,3.61,width+.34,2.18,.158,'3d4655')
bar(0,2.01,3.68,width+.51,.19,.53,'244c90')
for k in range(-65,66):bar(k*.195,2.121,3.68,.041,.046,.49,'325da4')
for t in (-10,-7.3,-4.5,-1.7,1.7,4.5,7.3,10):
    bar(t,1.79,4.19,.064,.072,.77,dark)
    rod((t,.16,4.44),(t,1.89,3.76),.044,dark)
bar(0,1.79,4.55,width,.085,.072,dark)
bar(5.96,.38,8.06,3.13,.17,.82,'2d4679')
for j in range(3):bar(6.23,.49,7.88+j*.15,1.87-j*.21,.04,.055,'d6d3bf')
for t,c in ((-1.11,'507695'),(1.11,'922f31')):
    bar(t,.835,2.67,.41,.13,.57,c)
    for j in range(3):bar(t,.918,2.53+.12*j,.31,.028,.044,'d6c6a9')
for t in (-9.48,-6.12,3.44,7.34):
    rod((t,.29,4.51),(t,.54,4.98),.035,iron)
    bar(t,.551,5.04,2.16,.11,.52,'625d51')
for t in (-11.6,11.6):
    rod((t,.24,1.04),(t,.24,4.46),.065,iron)
for side in (-1,1):
    x=side*2.39
    bar(x,.8,2.37,.23,.17,.51,dark)
    bar(x,.907,2.37,.164,.067,.39,'ebdcb8')
finish('kurbasaThreeHouse','building')

for j in range(6):
    d=3.48-.34*j
    bar(0,d/2,.074+j*.148,9.42-j*.08,d,.148,'90584b')
    bar(0,d-.02,.13+j*.148,9.42-j*.08,.084,.033,'b08472')
for s in (-1,1):
    x=4.34*s
    for d,z in ((1.24,.88),(2.19,.58),(3.25,.148)):
        rod((x,d,z),(x,d,z+.85),.038,iron)
    rod((x,1.21,1.74),(x,3.34,.98),.047,iron)
    rod((x,.68,1.74),(x,1.21,1.74),.047,iron)
    for j in range(6):
        t=s*(5.68+j*1.16)
        bar(t,1.17,.23,.96,1.13,.77,'714e43')
        bar(t,1.17,.64,1.02,1.21,.085,'b2a08a')
        bar(t,1.17,.69,.9,1.07,.052,'554b3c')
        for k in range(5):
            u=t+.28*cos(k*2.51)
            v=1.17+.36*sin(k*2.51)
            rod((u,v,.7),(u+.05*cos(k),v,.96+.082*sin(t+k)),.147,
                ('586737','677840','788048')[k%3],r2=.077,n=5)
finish('kurbasaThreeSite','site')
export('kurbasa-three-108639482.blend','kurbasaThreeKit')
