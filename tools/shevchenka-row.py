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
                z=3.48+floor*2.75 if n==9 else (3.41 if n==13 else 1.83)+floor*h/levels
                pane(l*(b+.5)/count,z,1.22,1.54,c='493735' if n==9 else trim)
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
    for k in range(16):
        f=(k+.5)/16
        rod((-.32+f*(L+.64),.37,h),(r+f*(L-2*r),-D/2,h+rise),.028,'b8bbc0',n=5)
    rod((.23,.25,h),(.23,.25,.72),.064,'624b48')
    rod((.23,.25,.72),(.23,.47,.54),.064,'624b48')
    gable(door,2.67,3.49,1.13,.53,'766050')
elif n==8:
    bar(11.38,.071,1.87,6.54,.18,3.54,'aa8e73')
    for t in (4.36,6.6,10.4,12.8):pane(t,1.86,1.4,1.65,.17 if t>8 else 0)
    for k in range(25):bar(11.38,.17,.58+k*.113,6.54,.012,.011,'b69e89')
    bar(8,.09,1.73,.42,.28,3.56,'ac8463')
    for t in (3.35,8.48):rod((t,.29,.12),(t,.29,h+.65),.087,'828783')
elif n==9:
    # DIM.RIA 35229530. Local X increases to the viewer's left.
    bronze,slate,sand='493735','565657','e5d5ad'
    bar(L/2,.016,8.94,L,.056,13.98,sand)
    bar(L/2,.052,1.03,L,.141,2.4,'c9bcaa')
    bar(L/2,.057,2.68,L,.14,.93,'987550')
    for z in (4.72,4.87,15.77):bar(L/2,.115,z,L+.12,.23,.087,'877664')
    for x in (.12,4.29,8.28):rod((x,.177,2.2),(x,.177,15.88),.042,bronze)
    # Continuous four-storey glazing under the projecting cap.
    span=L-8.38
    for j in range(6):
        x=8.38+span*(j+.5)/6
        for k in range(8):
            z=2.26+(k+.5)*1.35
            bar(x,.26,z,span/6,.14,1.35,'546574' if (j+2*k)%5 else '697884')
        bar(x-span/12,.36,7.66,.038,.092,10.81,bronze)
    for k in range(9):bar(L-span/2,.361,2.26+k*1.35,span,.094,.049,bronze)
    bar(L-span/2,.27,13.16,span+.27,.89,.16,slate)
    for j in range(3):pane(8.38+span*(j+.5)/3,14.54,.76,2.13,.061,bronze,1)
    for x in (1.58,3.38,5.63,7.19):
        for floor in range(5):
            z=3.48+floor*2.75
            tall=floor in (0,1,4)
            height=2.06 if tall else 1.53
            pane(x,z,1.02,height,.074,bronze,2)
            if floor!=3:bar(x,.29,z+.39,1.02,.054,.047,bronze)
            top=z+height/2+.16
            bar(x,.172,top,1.33,.32,.11,slate if floor==3 else 'cabb99')
            if floor==3:
                for side in (-1,1):
                    rod((x+side*.68,.287,top),(x,.287,top+.138),.052,slate,n=4)
            if floor in (0,1):
                for k in range(5):bar(x+(k-2)*.188,.31,z,.017,.024,height,bronze)
                bar(x,.31,z-.49,1.04,.032,.039,bronze)
    for x in (.71,9.15):
        bar(x,.386,3.33,1.01,.14,2.17,bronze)
        bar(x,.482,3.43,.83,.082,1.83,'394751')
        bar(x+.3,.56,3.22,.04,.055,.47,'b79765')
    # Simple channel letters made from strokes on the glass curtain wall.
    letters=[
        [[(0,1),(1,1)],[(.5,1),(.5,0)]],
        [[(1,1),(0,1),(0,0),(1,0)],[(0,.5),(.86,.5)]],
        [[(0,0),(0,1),(1,0),(1,1)]],
        [[(0,0),(0,1),(.68,1),(1,.74),(1,.26),(.68,0),(0,0)]],
        [[(.2,0),(0,.2),(0,.8),(.2,1),(.8,1),(1,.8),(1,.2),(.8,0),(.2,0)]],
    ]
    for j,strokes in enumerate(letters):
        x=L-span/2+1.09-j*.46
        for line in strokes:
            for (u,v),(q,r0) in zip(line,line[1:]):
                rod((x-.34*u,.471,4.62+.31*v),(x-.34*q,.471,4.62+.31*r0),.041,'42bec2',n=6)
    for x in (.83,5.02,8.13):
        bar(x,.36,13.96,1.14,.91,.16,slate)
        bar(x,.78,14.35,1.14,.075,.68,'484344')
        bar(x,.78,14.71,1.18,.084,.057,bronze)
        for side in (-1,1):bar(x+side*.54,.41,14.35,.052,.74,.68,bronze)
elif n==11:
    for t in (8.5,11.41):pane(t,1.81,1.24)
    bar(2.62,.12,1.68,5.26,.34,3.49,'e7e4dc')
    for k in range(27):bar(2.62,.313,.23+k*.116,5.24,.032,.014,'b7b3aa')
    for k in range(20):
        x=door+(k-9.5)*.11
        bottom=2.62+.31*cos((k-9.5)*pi/20)
        bar(x,.68,(3.46+bottom)/2,.099,.085,3.46-bottom,'bdb9ac')
    for k in range(49):bar((k+.5)*L/49,.036,3.46,.125,.79,.087,'928f84')
elif n==12:
    bar(L/2,.033,1.02,L,.145,2.1,'806458')
    for t in [2.41,5.13,8.17]:
        pane(t,2.08,2.08,1.82,.12,bays=3)
        for k in range(8):bar(t-.98+k*.28,.42,2.09,.029,.045,2.02,'5c3a35')
        for z in [1.11,2.28,3.07]:bar(t,.43,z,2.19,.063,.045,'68423c')
        for k in range(7):
            x=t-.84+k*.28
            for j in range(6):
                def arc(v):return (x+.14*cos(v*pi/6),.46,2.28+.18*sin(v*pi/6))
                rod(arc(j),arc(j+1),.015,'743c32',n=4)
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
    for z in (4.94,5.32):bar(L/2,.132,z,L,.33,.083,cream)
    for j in range(18):
        x=L*(j+.5)/18
        rod((x-.108,.22,4.93),(x,.22,4.75),.044,cream,n=4)
        rod((x,.22,4.75),(x+.108,.22,4.93),.044,cream,n=4)
    for j in range(36):bar((j+.5)*L/36,.16,5.1,.19,.3,.28,cream)
elif n==14:
    rod((.27,.29,3.18),(L-.27,.29,3.18),.047,'ad9854',n=6)
    for t in (1.3,3.68,6.12,8.45):pane(t,2.15,.97,1.71)
    for t in (.22,L-.22):bar(t,.13,1.98,.37,.31,3.9,'c5bda9')
elif n==15:
    for t in (4.68,6.28,8.13):pane(t,1.78,.86,1.49,bays=1)
    gable(door,2.55,2.54,.89,.69,'674733')
    for x in (4.68,6.28,8.13):bar(x,.135,.93,1.17,.35,.092,cream)
    rod((3.75,.24,.31),(3.75,.24,3.26),.061,'a49a87')
    rod((3.75,.24,3.26),(3.75,.36,h),.066,'a49a87')
    for s in (-1,1):rod((door+s*.89,.12,2.04),(door+s*.89,.76,2.58),.035,'62492f')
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
        for j in range(12):
            x=t+(j-5.5)*.216
            c='b94924' if j%2 else 'efa542'
            face([(x-.108,.09,2.97),(x+.108,.09,2.97),(x+.108,.91,2.56),(x-.108,.91,2.56)],c)
            bar(x,.91,2.49,.216,.054,.14,c)
        for s in (-1,1):rod((t+s*1.22,.12,2.56),(t+s*1.22,.91,2.56),.031,'753b2b')
        for j in range(6):bar(t+(j-2.5)*.4,.332,1.52,.027,.049,1.95,trim)
    bar(L/2,.21,.23,L,.47,.47,'824531')
if n in (14,16,15,11):
    for k in range(5,int(h/.121)):
        bar(L/2,.013,k*.121,L,.015,.011,{14:'aeaa94',16:'bd7d6d',15:'c0b49e',11:'c3beb0'}[n])
if n!=9:
    bar(door,.091,1.26,1.59,.23,2.53,trim)
    bar(door,.22,1.21,1.41,.14,2.43,'883f28' if n==6 else '5d4637')
    for s in (-1,1):
        bar(door+.33*s,.307,1.58,.57,.047,1.28,'924931' if n==6 else glass)
        bar(door+.11*s,.369,1.18,.05,.083,.41,'be9a54')
if n==6:
    for s in (-1,1):
        for z0 in (.56,1.52):bar(door+s*.33,.349,z0,.48,.055,.69,'773822')
        bar(door+s*1.03,.12,1.37,.48,.37,2.77,'f2efe9')
if n not in (6,9,15,17):bar(door,.51,2.62,2.05,1.18,.15,roof)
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
            if n in (11,15):
                rod((t,d,1.77),(t,d,1.93),.26,cream,.041,n=4)
                for q in range(10):bar(t,d,.4+q*.126,.271,.27,.013,'b2a898')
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
if n==9:
    # Recessed garage shutter, retaining wall and a railing on the landing.
    centre=6.54
    bar(L/2,.69,2.15,L,1.43,.17,'bbb19f')
    for a,b in [(0,centre-1.42),(centre+1.42,L)]:
        bar((a+b)/2,.65,.82,b-a,1.32,2.53,'c8bba6')
        for k in range(1,5):bar((a+b)/2,1.32,k*.435,b-a,.031,.019,'a59986')
    bar(centre,.14,1.01,2.86,.13,2.18,'463430')
    for k in range(15):bar(centre,.226,.069+k*.137,2.79,.047,.024,'372d29')
    for j in range(27):bar(L*j/26,1.358,2.65,.034,.041,.88,bronze)
    for z in (2.31,3.08):bar(L/2,1.358,z,L,.052,.047,bronze)
    bar(7.4,.88,2.62,1.52,.46,.11,'775032')
    for t in (6.82,7.98):bar(t,.88,2.41,.08,.42,.4,bronze)
finish(key+'Site','site')
export(f'{key}-{osm}.blend',key+'Kit')
