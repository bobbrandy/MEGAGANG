"""Street front of the cafe, its low wing and the adjoining apartment building."""
import json,sys
from math import hypot,atan2,cos,sin,pi
from mesh_kit import bm,bar,rod
from square_kit import face,rotate
from site_export import root,scene,finish,export

osm=sys.argv[1]
scene['osm']=osm
spec=json.loads((root/'maps/coffee-row.js').read_text().split('const coffeeRow=')[1].split('\nfunction')[0])
i,j,h,levels,doors,wall,key=spec[osm]
rows=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
path=next(r[1] for r in rows if len(r)>4 and r[4]==int(osm))
p=[tuple(map(float,s.split(','))) for s in path[1:].split()[:-1]]
x,z=p[i]
u,v=p[j]
a=atan2(v-z,u-x)
plan=[((u-x)*cos(a)+(v-z)*sin(a),(u-x)*sin(a)-(v-z)*cos(a)) for u,v in p]
L=hypot(u-x,v-z)
D=-min(y for t,y in plan)
white,roof,iron,stone,glass='f2efe4','626567','453d39','786d63','405663'
cafe=key=='cup11'
wing=key=='cupWing'

def pane(t,z,w=1.28,H=1.6,y=0,c=white):
    bar(t,y+.064,z,w+.14,.145,H+.16,c)
    bar(t,y+.149,z,w,.071,H,glass)
    bar(t,y+.21,z,.066,.056,H,c)
    bar(t,y+.21,z+H*.23,w,.065,.064,c)
    bar(t,y+.128,z-H/2-.093,w+.26,.33,.083,c)

def gable(t,z,w,rise,y,c):
    face([(t-w/2,y,z),(t,y,z+rise),(t+w/2,y,z)],c)
    for s in (-1,1):bar(t+s*w/4,y+.03,z+rise/2,hypot(w/2,rise)+.14,.24,.14,white,s*atan2(rise,w/2))

def arc(t,z,r,y):
    for k in range(14):
        a=(k+.5)*pi/14
        bar(t-r*cos(a),y,z+r*sin(a),.12,.16,r*.235,white,a)

def balcony(t,z,w):
    bar(t,.61,z,w,1.36,.16,'817869')
    for b in range(round(w/.17)):bar(t-w/2+.08+b*.17,1.23,z+.53,.037,.048,1.05,'415341')
    for v in (.18,1.04):bar(t,1.23,z+v,w,.083,.061,iron)
    for s in (-1,1):bar(t+s*w/2,.67,z+.98,.06,1.23,.08,iron)

for k,(x,y) in enumerate(plan):
    u,v=plan[(k+1)%len(plan)]
    if not (k==i and j==(i+1)%len(plan)) and key=='mint7':x,y,u,v=u,v,x,y
    l=hypot(u-x,v-y)
    prior=set(bm.verts)
    face([(0,0,-2),(0,0,h),(l,0,h),(l,0,-2)],wall)
    bar(l/2,0,-.58,l,.15,2.15,stone)
    bar(l/2,0,h-.09,l+.18,.42,.18,white)
    if abs(y)+abs(v)>.04 and not (wing and k in (3,4)):
        n=round(l/3.5)
        for b in range(n):
            for floor in range(levels):
                if cafe and k==1:continue
                pane((b+.5)*l/n,1.9+floor*h/levels,1.32)
        if key=='mint7' and l>25:
            for t in (5,17,34,46):
                for floor in (1,2):balcony(t,floor*h/3,2.81)
    rotate(prior,atan2(v-y,u-x),x,y)
if wing:
    face([(*q,h) for q in reversed(plan)],roof)
    gable(2.61,3.58,4.19,.71,.24,white)
    for t in (.85,4.37):
        pane(t,1.76,.7,1.98)
        for k in (-1,0,1):bar(t+.2*k,.28,1.76,.036,.041,2.03,white)
    arc(2.61,2.39,.88,.29)
else:
    rise=1.56 if cafe else 2.71
    P,Q=(D*.34,-D/2,h+rise),(L-D*.34,-D/2,h+rise)
    A,B,C,E=(-.25,.33,h),(L+.25,.33,h),(L+.25,-D-.24,h),(-.25,-D-.24,h)
    for poly in [[B,A,P,Q],[C,B,Q],[E,C,Q,P],[A,E,P]]:face(poly,roof)
    rod(P,Q,.065,roof)
    for t in ([5.5] if cafe else [8,17,32,45]):
        bar(t,-D*.48,h+rise,.56,.63,1.55,'875a4b')
        bar(t,-D*.48,h+rise+.76,.69,.76,.14,'5a4f49')
if cafe:
    for t in (1.72,3.64,5.56,10.19,12.12,14.06):
        pane(t,5.62,1.06,2.05)
        bar(t,.1,6.91,1.58,.27,.15,'b9ae98')
        bar(t,.12,4.41,1.62,.36,.13,white)
        for b in range(4):bar(t+(b-1.5)*.37,.1,4.19,.13,.22,.29,white)
    for t in (3.64,12.12):
        bar(t,.08,1.86,5.26,.19,3.29,'a05640')
        for k in range(9):bar(t,.187,.48+k*.31,5.26,.045,.02,'874737')
        for s in (-1,1):pane(t+s*1.77,1.61,1.08,1.85,.21)
        gable(t,3.51,4.27,.64,.34,white)
    bar(7.78,.11,4.35,3.03,.39,8.13,white)
    pane(7.78,5.36,1.12,2.81,.31)
    for t in (6.34,9.22,.19,L-.19):bar(t,.18,4.15,.37,.45,8.18,white)
    bar(7.78,.26,8.51,.75,.41,1.43,white)
    for t in (7.12,8.44):
        for k in range(12):
            a=k*pi/6
            bar(t+.16*cos(a),.36,8.18+.16*sin(a),.085,.11,.094,stone,-a)
    for k in range(49):bar(.14+k*.318,.19,7.55,.14,.45,.28,white)
    bar(L/2,.16,7.76,L,.57,.15,white)
else:
    if not wing:
        gable(22.4,h,15.2,3.38,.26,wall)
        for s in (-1,1):
            t=22.4+s*7.6
            face([(t,.27,h),(22.4,.27,h+3.38),(22.4,-D/2,h+2.71),(t,-D/2,h+2.71)],roof)
        for t in (17.91,26.89):pane(t,11.06,.69,.76,.28,iron)
        pane(22.4,11.31,1.01,1.24,.26,iron)
        arc(22.4,11.95,.57,.56)
        for b in range(16):
            t=22.4+(b-6)*3.18
            for floor in range(3):
                if not floor and min(abs(t-d) for d in doors)<1.57:continue
                pane(t,1.86+floor*h/3,1.42,1.71)
            if b in (5,6,7):
                face([(t-.72*cos(k*pi/14),.25,9.59+.72*sin(k*pi/14)) for k in range(15)],glass)
                arc(t,9.59,.78,.26)
                bar(t,.31,9.91,.067,.06,.65,white)
        for t,z in [(11.2,8.25),(24,10.83),(37.01,8.34)]:
            bar(t,.24,z,.91,.51,.55,'dedbcd')
            for k in range(7):bar(t-.34+.083*k,.51,z,.04,.027,.41,'746d60')
        for s in (-1,1):
            t=41.5+s*2.39
            bar(t,.22,1.66,2.95,.49,2.73,'705345')
            pane(t,1.72,2.58,2.22,.46,'bda68b')
        for k in range(17):
            theta=(k-8)*.081
            bar(41.5+5.88*sin(theta),.68,5.88*cos(theta)-2.15,.51,1.53,.13,'934d36',theta)
        for s in (-1,1):bar(41.5+s*3.67,.43,1.32,.19,.81,2.66,'794d3c')

        balcony(22.4,6.91,10.19)
        for t in (9.68,13,35.12,44.66):balcony(t,6.91,2.79)
        bar(22.4,.65,2.91,4.23,1.38,.35,'497b61')
for t in doors:
    b=.32 if cafe else .07
    bar(t,b,1.31,1.47,.37,2.71,'a68c54' if wing else iron)
    pane(t,1.67,1.05,1.4,b+.18,iron)
    bar(t+.39,b+.44,1.08,.054,.072,.35,'c8ac75')
if cafe:
    for t in (7.12,8.44):
        face([(t+.144*cos(k*pi/8),.37,8.18+.144*sin(k*pi/8)) for k in range(16)],glass)
    rod((7.78,.24,9.18),(7.78,.24,11.38),.037,iron,n=6)
    for k in range(3):bar(7.78,.26,9.18+.09*k,.91-.22*k,.53-.09*k,.1,white)
    for t in doors:
        bar(t,.61,2.54,1.24,.06,.22,glass)
        for k in range(-2,3):bar(t+k*.26,.66,2.54,.034,.05,.22,'957053')
elif wing:
    for t in (.85,4.37):
        face([(t-.35,.16,2.74),(t,.16,3.21),(t+.35,.16,2.74)],glass)
        for s in (-1,1):
            rod((t+s*.36,.27,2.73),(t,.27,3.23),.052,white)
            rod((t+s*.2,.27,2.73),(t,.27,3.02),.023,white)
    face([(2.61+.82*cos(k*pi/16),.31,2.39+.82*sin(k*pi/16)) for k in range(17)],glass)
    for k in range(1,6):
        a=k*pi/6
        rod((2.61,.39,2.39),(2.61+.82*cos(a),.39,2.39+.82*sin(a)),.023,white)
    bar(2.61,.53,1.31,.073,.06,2.53,'c49740')
    for z in (3.89,4.21):bar(L/2,.12,z,L,.38,.098,white)
elif key=='mint7':
    for k in range(15):
        t=22.4+(k-7)*.67
        for s in (-1,1):
            for z in (7.09,7.95):
                rod((t,1.27,z),(t+s*.33,1.27,7.52),.021,iron,n=5)
    face([(22.4+.49*cos(k*pi/16),.51,11.95+.49*sin(k*pi/16)) for k in range(17)],glass)
    bar(22.4,.59,12.19,.06,.07,.49,white)
    bar(22.4,.62,12.53,.22,.21,.26,white)
finish(key+'House','building')
if cafe:
    for k in range(6):bar(L/2,.37+k*.74,.018,L,.733,.063,'a69c90' if k%2 else 'b1a99c')
if wing:
    for k in range(4):bar(L/2,.52+k*.99,.018,L,.982,.063,'b5aa9a')
for t in ([] if cafe or wing else doors):
    for k in range(6):bar(t,.37+k*.74,.018,1.93,.733,.063,'a69c90')
if wing:
    for s in (-1,1):
        t=2.61+s*.96
        for y in (.49,1.42):bar(t,y,.52,.049,.049,1.04,iron)
        rod((t,.49,1.08),(t,1.42,1.01),.041,iron)
    for j in range(2):bar(2.61,.51+.38*j,.102-.035*j,1.99,.38,.17-.07*j,stone)
    bar(-5.4,.23,.68,10.8,.34,1.76,white)
    for t in (-10.75,-7.2,-3.6,0):bar(t,.23,1.09,.36,.49,2.36,white)
    for k in range(12):
        t=-.45-.9*k
        arc(t,1.56,.43,.24)
        bar(t,.24,1.79,.047,.09,.58,white)
    bar(-5.4,.23,2.09,10.8,.34,.12,white)
if cafe:
    for t in (1,6.25,9.31,14.9):
        bar(t,.66,.56,.4,.43,1.15,'67483b')
        bar(t,.66,1.13,.53,.51,.17,'90654e')
if key=='mint7':
    for t in (14,30,36):
        bar(t,1.64,.27,2.38,.87,.61,'a49787')
        bar(t,1.64,.62,2.11,.69,.19,'556343')
finish(key+'Site','site')
export(f'{key}-{osm}.blend',key+'Kit')
