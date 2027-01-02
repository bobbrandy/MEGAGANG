"""One independent Blender file per lot, one browser asset per house."""
import json,sys
from math import hypot,atan2,pi,cos,sin
from mesh_kit import bm,bar,rod
from square_kit import face,rotate
from site_export import root,scene,finish,export
spec=json.loads((root/'maps/shevchenka-row.js').read_text().split('const shevRow=')[1].split('\nfunction')[0])
osm=sys.argv[1]
scene['osm']=osm
n,i,j,h,levels,wall,roof,door,d,fence=spec[osm]
key='shevRow'+str(n)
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
trim='eeeae1' if n!=13 else '69412a'
glass,stone,cream='354c55','86796a','f6eddb'
def pane(t,z,w=1.38,H=1.53,y=0,c=trim,bays=2):
    bar(t,y+.064,z,w+.14,.145,H+.16,c)
    bar(t,y+.149,z,w,.071,H,glass)
    for k in range(1,bays):bar(t+w*(k/bays-.5),y+.21,z,.066,.056,H,c)
    if n not in (9,15,17):bar(t,y+.21,z+H*.23,w,.065,.064,c)
    bar(t,y+.128,z-H/2-.093,w+.26,.33,.083,c)

def gable(t,z,w,depth,rise,col):
    for s in [-1,1]:
        bar(t+s*w/4,depth/2,z+rise/2,hypot(w/2,rise)+.12,depth,.11,col,s*atan2(rise,w/2))
    face([(t-w/2,depth,z),(t,depth,z+rise),(t+w/2,depth,z)],wall)

for k,(u,v) in enumerate(plan):
    x,y=plan[(k+1)%len(plan)]
    l=hypot(u-x,v-y)
    before=set(bm.verts)
    face([(0,0,-2),(0,0,h),(l,0,h),(l,0,-2)],wall)
    bar(l/2,0,-.52,l,.14,2.18,'754c3a' if n==4 else stone)
    bar(l/2,0,h-.097,l+.19,.36,.19,roof)
    if abs(y)+abs(v)>.05 and l>4:
        count=max(1,round(l/3.64))
        for b in range(count):
            if n==11 and b%2:continue
            for floor in range(levels):
                pane(l*(b+.5)/count,(3.41 if n==13 else 1.83)+floor*h/levels,1.22,1.54)
    rotate(before,atan2(v-y,u-x),x,y)
if n in (16,17):
    face([(*p,h+.04) for p in plan],roof)
    if n==16:
        for s in [-1,1]:
            edge=-5.3+s*5.45
            face([(0,-5.3,h+2.01),(L,-5.3,h+2.01),(L,edge,h+.05),(0,edge,h+.05)][::s],roof)
            t=L/2+s*L/2
            face([(t,-10.65,h),(t,0,h),(t,-5.3,h+2.01)][::s],wall)
else:
    rise={4:2.55,6:1.55,8:1.76,9:.83,11:2.42,12:3.26,13:2.11,14:1.75,15:1.61}[n]
    if n==12:
        for s in [-1,1]:
            edge=L/2+s*(L/2+.24)
            face([(L/2,.27,h+rise),(edge,.27,h),(edge,-D-.24,h),(L/2,-D-.24,h+rise)][::-s],roof)
        for y in [0,-D]:
            face([(0,y,h),(L/2,y,h+rise),(L,y,h)][::1 if y==0 else -1],wall)
        for s in (-1,1):
            t=L/2+1.79*s
            face([(t-1.11, .04,h+.12),(t+.98,.04,h+.12),(t-s*.78,.04,h+1.63)][::-1],glass)
            for k in range(5):bar(t+s*(k-2)*.36,.1,h+.59-k*.098,.055,.08,1.12-.19*k,trim)
    elif n==4:
        profile=[(.28,h+.06),(-.98,h+1.67),(-D/2,h+rise),(-D+1,h+1.67),(-D-.28,h+.06)]
        for (u,z),(v,w) in zip(profile,profile[1:]):
            face([(-.24,u,z),(-.24,v,w),(L+.24,v,w),(L+.24,u,z)],roof)
        for t in (0,L):face([(t,y,z) for y,z in profile][::1 if t else -1],roof)
    else:
        r=L*.29
        P,Q=(r,-D/2,h+rise),(L-r,-D/2,h+rise)
        A,B,C,E=(-.32,.37,h),(L+.32,.37,h),(L+.32,-D-.33,h),(-.32,-D-.33,h)
        for poly in [[B,A,P,Q],[C,B,Q],[E,C,Q,P],[A,E,P]]:face(poly,roof)
        rod(P,Q,.076,roof)
    if n!=9:
        for f in ([.36,.64] if n in (8,14) else [.43]):
            bar(L*f,-D*.47,h+rise,.56,.63,1.53,'835946')
            bar(L*f,-D*.47,h+rise+.76,.67,.73,.11,'61554c')

if n==4:
    for k in range(21):
        t=.11+k*.27
        rod((t,.29,h+.06),(t,-.98,h+1.67),.034,'584139',n=5)
    bar(2.89,.23,h,5.92,.28,.13,trim)
    rod((5.64,.29,h),(5.64,.29,.48),.075,'684739')
    rod((5.64,.29,.48),(5.64,.61,.26),.075,'684739')
    pane(3.12,1.79,3.54,1.74,bays=3)
    for t in (9,12.41,15.46):pane(t,1.7)
    for t in (.15,5.63):bar(t,.14,1.72,.24,.31,3.45,'784e3e')
elif n==6:
    for t in (4.72,7.88,11.02):pane(t,1.77,1.34,1.52,c='c4c0af')
    gable(door,2.67,3.49,1.13,.53,'766050')
elif n==8:
    bar(11.38,.071,1.87,6.54,.18,3.54,'aa8e73')
    for t in (4.36,6.6,10.4,12.8):pane(t,1.86,1.4,1.65,.17 if t>8 else 0)
    for k in range(25):bar(11.38,.17,.58+k*.113,6.54,.012,.011,'b69e89')
    bar(8,.09,1.73,.42,.28,3.56,'ac8463')
    for t in (3.35,8.48):rod((t,.29,.12),(t,.29,h+.65),.087,'828783')
elif n==9:
    for t in (2.15,6.22,10.29):
        for floor in range(5):
            if floor==0 and t==6.22:continue
            z=1.61+floor*3.19
            bar(t,.08,z,3.45,.2,3.13,'675e59')
            pane(t,z,2.99,2.61,.2,bays=3)
            bar(t,.23,z-1.44,3.61,.84,.15,'e4ded2')
elif n==11:
    for t in (8.5,11.41):pane(t,1.81,1.24)
    bar(2.62,.12,1.68,5.26,.34,3.49,'e7e4dc')
    for k in range(27):bar(2.62,.313,.23+k*.116,5.24,.032,.014,'b7b3aa')
    for k in range(49):bar((k+.5)*L/49,.036,3.46,.125,.79,.087,'928f84')
elif n==12:
    bar(L/2,.033,1.02,L,.145,2.1,'806458')
    for t in [2.41,5.13,8.17]:
        pane(t,2.08,2.08,1.82,.12,bays=3)
        for k in range(8):bar(t-.98+k*.28,.42,2.09,.029,.045,2.02,'5c3a35')
        for z in [1.11,2.28,3.07]:bar(t,.43,z,2.19,.063,.045,'68423c')
    bar(5.34,.32,3.54,1.05,.44,.67,'c7c5b8')
    bar(5.34,.56,3.54,.59,.041,.5,'706a63')
elif n==13:
    for k in range(28):bar(L/2,.018,1.87+k*.12,L,.022,.012,'c3ac93')
    bar(L/2,.08,.82,L,.27,1.82,'b89b81')
    for k in range(6):
        t=L*(k+.5)/6
        pane(t,3.34,1.13,1.85)
        if k:
            bar(t,.27,.91,1.12,.13,1.34,'7a4c33')
            for side in (-1,1):bar(t+side*.33,.36,.91,.047,.052,1.3,'5f3827')
        else:continue
        for s in (-1,1):bar(t+s*.81,.095,3.41,.2,.26,2.84,cream)
        for z in (2.07,4.52):bar(t,.161,z,1.84,.32,.153,cream)
        for j in range(7):
            a=(j-3)*.17
            bar(t+.95*sin(a),.18,3.79+.96*cos(a),.15,.22,.33,cream,a)
    for j in range(36):bar((j+.5)*L/36,.16,5.1,.19,.3,.28,cream)
elif n==14:
    rod((.27,.29,3.18),(L-.27,.29,3.18),.047,'ad9854',n=6)
    for t in (1.3,3.68,6.12,8.45):pane(t,2.15,.97,1.71)
    for t in (.22,L-.22):bar(t,.13,1.98,.37,.31,3.9,'c5bda9')
elif n==15:
    for t in (4.68,6.28,8.13):pane(t,1.78,.86,1.49,bays=1)
    gable(door,2.55,2.54,.89,.69,'674733')
    bar(1,.17,1.82,1.34,.18,1.46,'bf906f')
elif n==16:
    for t in (1.83,4.79,7.12,12.51,15.19):
        pane(t,1.78,1.11,1.81)
        if t<3 or t>14:pane(t,5.1,1.11,1.81)
    bar(8.56,.69,4.87,9.78,1.51,2.76,'c4c6c8')
    pane(8.56,5.34,9.45,1.68,1.45,bays=10)
    for z in (6.42,6.67):bar(L/2,.15,z,L+.12,.34,.12,'8b473a')
elif n==17:
    bar(L/2,.11,3.34,L,.41,.76,cream)
    for k in range(9):
        t=L*(k+.5)/9
        if abs(t-door)<1.9:continue
        pane(t,1.53,2.47,2,.07,'51423b',3)
        for j in range(12):bar(t+(j-5.5)*.216,.49,2.77,.212,.85,.085,'b94924' if j%2 else 'efa542')
        for j in range(6):bar(t+(j-2.5)*.4,.332,1.52,.027,.049,1.95,trim)
    bar(L/2,.21,.23,L,.47,.47,'824531')
if n in (14,16,15,11):
    for k in range(5,int(h/.121)):
        bar(L/2,.013,k*.121,L,.015,.011,{14:'aeaa94',16:'bd7d6d',15:'c0b49e',11:'c3beb0'}[n])
bar(door,.091,1.26,1.59,.23,2.53,trim)
bar(door,.22,1.21,1.41,.14,2.43,'883f28' if n==6 else '5d4637')
for s in (-1,1):
    bar(door+.33*s,.307,1.58,.57,.047,1.28,'924931' if n==6 else glass)
    bar(door+.11*s,.369,1.18,.05,.083,.41,'be9a54')
if n==6:
    for s in (-1,1):
        for z0 in (.56,1.52):bar(door+s*.33,.349,z0,.48,.055,.69,'773822')
        bar(door+s*1.03,.12,1.37,.48,.37,2.77,'f2efe9')
if n not in (6,15,17):bar(door,.51,2.62,2.05,1.18,.15,roof)
for t in [.16,L-.16]:rod((t,.16,.13),(t,.16,h),.063,'b9b6aa')
finish(key+'House','building')
if d:
    for lo,hi in [(0,door-1.11),(door+1.11,L)]:
        w=hi-lo
        if w<.31:continue
        if n==8 and lo>0:
            # Only the short railing by the recessed opening reaches the pavement.
            for t in (lo,lo+1.94):
                bar(t,d,.52,.064,.068,1.07,'494b45')
            for z0 in (.21,.93):bar(lo+.97,d,z0,1.94,.056,.049,'494b45')
            for k in range(10):bar(lo+.105+k*.19,d,.55,.038,.045,.78,'55534b')
            continue
        bays=max(1,round(w/2.5))
        bar((lo+hi)/2,d,.072,w,.23,.49,stone)
        for k in range(bays+1):
            t=lo+w*k/bays
            c=cream if n in (11,15) else ('925d49' if n==14 else fence)
            size=.12 if n==16 else .26
            bar(t,d,.81,size,size,1.76,c)
            bar(t,d,1.71,size+.11,size+.11,.12,stone)
            if n==14:
                for r in range(13):bar(t,d+.133,.17+r*.116,.26,.014,.014,'b5907c')
                for side in (-1,1):
                    face([(t-.19,d+.19*side,1.77),(t+.19,d+.19*side,1.77),(t,d,1.94)][::side],stone)
                    face([(t+.19*side,d-.19,1.77),(t+.19*side,d+.19,1.77),(t,d,1.94)][::-side],stone)
        if n in (15,16):
            for k in range(round(w/.17)):bar(lo+.08+k*.17,d,.92,.094 if n==16 else .043,.061,1.33,fence)
            for z in (.36,1.49):bar((lo+hi)/2,d,z,w,.093,.076,fence)
        else:
            bar((lo+hi)/2,d,.88,w,.097,1.37,fence)
            for k in range(round(w/.21)):bar(lo+.1+k*.21,d+.067,.89,.041,.06,1.33,fence)
for j in range(max(2,round(d/.43)+1)):bar(door,.22+j*.43,.01,1.81,.42,.068,'a7a094')
if n==6:
    bar(L+1.51,.03,.83,2.98,.14,1.94,'89a778')
    for t in [L+.1,L+1.51,L+2.94]:bar(t,.07,.87,.105,.2,2.06,'455947')
if n==17:
    # Lane between the shop and the low white house.
    for j in range(12):
        bar(L+1.46,-.5-j,.023,2.8,.99,.064,'a29b90')
    for j in range(3):bar(L/2,.37+j*.72,.012,L,.71,.068,'aaa094')
finish(key+'Site','site')
export(f'{key}-{osm}.blend',key+'Kit')
