"""One independent Blender file per lot, one browser bundle for the street."""
import json,sys
from math import hypot,atan2,pi,cos,sin
from mesh_kit import bm,bar,rod
from square_kit import face,rotate
from site_export import root,scene,finish,export
spec=json.loads((root/'maps/smoliana.js').read_text().split('const smoliana=')[1].split('\nfunction')[0])
osm=sys.argv[1]
scene['osm']=osm
n,i,j,h,levels,wall,roof,door,d,fence=spec[osm]
key='smoliana'+str(n)
rows=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
path=next(r[1] for r in rows if len(r)>4 and r[4]==int(osm))
p=[tuple(map(float,s.split(','))) for s in path[1:].split()[:-1]]
x,z=p[i]
u,v=p[j]
a=atan2(v-z,u-x)
plan=[((u-x)*cos(a)+(v-z)*sin(a),(u-x)*sin(a)-(v-z)*cos(a)) for u,v in p]
L=hypot(u-x,v-z)
D=-sum(y for x,y in plan)/2
assert D>5 and len(plan)==4
trim='f3eee1' if n in [2,4,5,7] else '594539'
glass='39525d'
wood='71442e'
def pane(t,y,w=1.48,H=1.53):
    bar(t,.064,y,w+.19,.14,H+.2,trim)
    bar(t,.159,y,w,.08,H,glass)
    for k in (-1,1):bar(t+k*w/6,.22,y,.068,.07,H,trim)
    if n in (1,3,6,9):bar(t,.229,y+.29,w,.07,.07,trim)
    bar(t,.13,y-H/2-.12,w+.31,.35,.1,trim)
    if n==2:
        for s in [-1,1]:bar(t+s*.57,.117,y-H/2-.24,.22,.21,.17,'99452e')

for k in range(4):
    q=(i+k*(j-i))%4
    x,y=plan[q]
    u,v=plan[(q+j-i)%4]
    l=hypot(u-x,v-y)
    before=set(bm.verts)
    face([(0,0,-2),(0,0,h),(l,0,h),(l,0,-2)],wall)
    bar(l/2,0,-.52,l,.14,2.05,'80766b')
    bar(l/2,0,h-.065,l,.28,.18,roof)
    if n in (2,3,4,5,7) and k in (0,3):
        mortar={2:'b77a65',3:'c09877',4:'bd856c',5:'d79261',7:'d8b99b'}[n]
        for course in range(5,int(h/.108)):
            z0=course*.108
            face([(0,.009,z0),(0,.009,z0+.009),(l,.009,z0+.009),(l,.009,z0)],mortar)
    if not k:
        for t in {1:[2,5.32,11.9],2:[3.5,12.92],3:[2.24,5.05,9.42],4:[7.97],5:[2.7,5.8],6:[2,8.48,11.62],7:[3.99],9:[7.46]}[n]:
            pane(t,1.84,2.28 if n in (2,7,9) else 1.49)
        if levels==2:
            for t in ([3.5,8.2,12.92] if n==2 else [2.4,5.5,8.6]):pane(t,4.98,1.89)
        bar(door,.09,1.27,1.57,.22,2.58,wood)
        bar(door,.25,1.24,1.33,.16,2.43,{7:'9a3731',2:'b57445',4:'464849'}.get(n,'5e4034'))
        bar(door+.5,.371,1.1,.063,.081,.29,'c0aa71')
        if n in (2,7):
            for m in range(12):
                def pt(k,b):
                    t=(k-6)*.22
                    return (door+t,b,3.05-.23*t*t)
                face([pt(m,.04),pt(m+1,.04),pt(m+1,1.32),pt(m,1.32)],'726b66')
                rod(pt(m,1.32),pt(m+1,1.32),.041,'494446')
            for s in (-1,1):rod((door+s*.98,.04,2.05),(door+s*.98,1.14,2.81),.036,'413c38')
        else:bar(door,.56,2.67,1.95,1.19,.12,roof)
        if n==2:
            for y0 in (2.96,3.24):bar(l/2,.095,y0,l,.19,.085,'89472f')
            for m in range(44):bar((m+.5)*l/44,.12,3.1,.26,.23,.13,'b46542')
            for t in (3.5,12.92):
                for k in range(15):bar(t+(k-7)*.17,.083,2.81,.163,.18,.27,'b56848',(7-k)*.023)
            for t in (3.5,8.2,12.92):
                for j0 in (-1,0,1):
                    bar(t+j0*.66,.142,3.94,.26,.25,.09,'aa573b')
        if n==3:
            bar(l-1.86,.19,1.91,3.72,.41,4.4,'c68f6a')
            for m in range(7):bar(l-.28-m*.52,.44,3.55,.18,.16,.68,'a97550')
            for y0 in (3.15,4.03):bar(l-1.86,.42,y0,3.78,.24,.14,'b27a55')
            for t in (l-3.54,l-.18):rod((t,.57,3.05),(t,.57,4.76),.041,'443c37')
            for y0 in [3.05,4.76]:rod((l-3.54,.57,y0),(l-.18,.57,y0),.041,'443c37')
            for t in (l-3.54,l-.18):rod((t,.57,4.76),(t,-.48,4.05),.036,'443c37')
    elif n==5 and k==3:
        for t in (1.72,4.91,8.22):pane(t,5.08,1.23,1.44)
        for t,y0,r,c in [(4.35,1.74,7,2),(1.6,2.57,2,5)]:
            bar(t+.1*(c-1),.043,y0+.1*(r-1),.2*c+.08,.075,.2*r+.08,'baada1')
            for dy in range(r):
                for dx in range(c):bar(t+dx*.2,.04,y0+.2*dy,.184,.12,.184,'849da0')
    else:
        count=max(2,round(l/3.6))
        for m in range(count):
            if k!=2 and n in (1,4,7) and m==0:continue
            for floor in range(levels):pane(l*(m+.5)/count,1.76+3.16*floor,1.22,1.41)
    rotate(before,atan2(v-y,u-x),x,y)
rise={1:1.75,2:2.48,3:1.97,4:1.33,5:1.79,6:1.92,7:2.91,9:1.74}[n]
# Eaves overhang all four measured corners.
corner=[(x+(.25 if x>L/2 else -.25),y+(.31 if y>-D/2 else -.31),h) for x,y in plan]
A,B,C,E=[corner[(i+k*(j-i))%4] for k in range(4)]
r=L*.32 if n in (1,5,9) else 0
P,Q=(r,-D/2,h+rise),(L-r,-D/2,h+rise)
for f in [[B,A,P,Q],[C,B,Q],[E,C,Q,P],[A,E,P]]:face(f,roof if r or len(f)==4 else wood)
rod(P,Q,.085,roof)
for k in range(2 if n in (1,7) else 1):
    t=L*(.34+.32*k)
    bar(t,-D*.43,h+rise-.09,.52,.57,1.86,'a0664d')
    bar(t,-D*.43,h+rise+.89,.68,.71,.13,'5d554e')
if n in (4,7):
    for s in (-1,1):bar(door+s*.84,.78,3.14,2.08,2.31,.14,'9da6ad' if n==4 else roof,s*.55)
    face([(door-1.69,1.85,2.61),(door,1.85,3.66),(door+1.69,1.85,2.61)],wood)
for t in [.14,L-.14]:rod((t,.12,.23),(t,.12,h),.064,'887e73')
if n in (1,3,4,6,7,9):
    for k in range(1,round(L/.31)):
        f=k/round(L/.31)
        rod((A[0]+f*(B[0]-A[0]),A[1]+f*(B[1]-A[1]),h),
            (P[0]+f*(Q[0]-P[0]),P[1],h+rise),.029,roof,n=5)
    rod(A,B,.077,'777675')
for t in (.14,L-.14):
    rod((t,.12,h-.18),(t,.32,h),.066,'887e73')
    for z in (.52,h-.52):bar(t,.114,z,.17,.22,.056,'64605b')
finish(key+'House','building')
if d:
    low,high={2:(-2.7,L+2.44),3:(-4.1,L),7:(-2.85,L),9:(0,L+2.36)}.get(n,(0,L))
    for lo,hi in [(low,door-1.08),(door+1.08,high)]:
        if hi-lo<.24:continue
        w=hi-lo
        height={1:2.24,2:1.54,3:1.64,4:1.42,6:1.9,7:1.33,9:1.77}[n]
        if n!=7:bar((lo+hi)/2,d,height/2-.13,w,.09,height+.26,fence)
        pieces=max(1,round(w/2.42))
        for m in range(pieces+1):
            t=lo+w*m/pieces
            bar(t,d,height/2,.31 if n==2 else .082,.3 if n==2 else .15,height+.14,'99533d' if n==2 else fence)
            if n==2:bar(t,d,height+.11,.47,.45,.115,'cec3b7')
        for z0 in [.14,height]:bar((lo+hi)/2,d,z0,w,.153,.069,fence)
        if n==7:
            for m in range(round(w/.16)):bar(lo+.08+m*.16,d,.69,.038,.038,1.24,fence)
        elif n in (1,2,3,6,9):
            for m in range(round(w/.32)):bar(lo+.15+m*.32,d+.06,height/2,.03,.044,height,fence)
for j in range(max(1,round(d/.43))):
    bar(door,.26+j*.43,.01,1.65,.42,.055,'a7a094')
if not d:
    for k in range(7):bar(k*1.41+.7,.43,.01,1.39,.82,.065,'999188')
if n==1:
    # Continue the green street fence around the corner towards the service yard.
    bar(L+.94,d,.91,1.88,.11,2.52,fence)
    bar(L+1.85,d-6.02,.91,.12,12.04,2.52,fence)
    for k in range(39):bar(L+1.92,d-.16-.31*k,.97,.05,.044,2.39,'497e52')
if n==2:
    # Sheet-metal garage facing the approach to the square.
    bar(-5.32,-.86,.94,4.82,5.86,2.67,'969894')
    for s in (-1,1):
        bar(-5.32+s*1.17,2.11,1.05,2.29,.115,2.14,'586c51')
        bar(-5.32+s*1.28,-.87,2.68,2.77,6.32,.11,'838a8b',s*.31)
    face([(-7.73,2.09,2.23),(-5.32,2.09,3.09),(-2.91,2.09,2.23)],'b3b0a7')
    # Garage hinge plates on both leaves.
    for s in (-1,1):
        for z in (.34,1.82):bar(-5.32+s*2.11,2.2,z,.36,.078,.083,'444b40')
if n in (3,6,9):
    for s in (-1,1):
        for z in (.36,1.19):bar(door+s*1.2,d+.107,z,.27,.078,.071,'4b524b')
finish(key+'Site','site')
export(f'{key}-{osm}.blend',key+'Kit')
