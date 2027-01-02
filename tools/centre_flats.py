"""Жилые корпуса центра. Высоты по реестру, спорные фасады остаются в проверке."""
import sys,json
from math import hypot,atan2
from mesh_kit import bm,bar,rod
from square_kit import face,rotate
from flats_joinery import pane,balcony
from site_export import root,scene,finish,export

osm=scene['osm']=sys.argv[1]
key,levels,front,wall,cap,trim={
 '95928944':('ctEight',5,2,'c99eaa','5a5353','e9dbd2'),
 '96712877':('ctFive',5,2,'d7cfbf','62524e','e7d6bc'),
 '98616297':('ctNineteen',4,4,'aab3c0','305b52','e0dcd2'),
 '131542629':('ctTwentyFour',6,2,'d5a28e','695e58','75534a'),
 '284909388':('ctTwentySix',6,6,'e0dccc','676966','b36f50'),
 '284909390':('ctCastle',3,4,'e4e0d2','655e56','c8c0ab'),
 '1576361009':('ctNorth',9,1,'ded4c0','494b50','a78364')
}[osm]
rows=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
p=[tuple(map(float,v.split(','))) for v in next(r[1] for r in rows if len(r)>4 and r[4]==int(osm))[1:].split()]
X,Z=p[0]
first=3.64 if key in ('ctFive','ctNineteen','ctTwentySix') else 3.27
upper=3.21 if key=='ctCastle' else 2.98
h=first+(levels-1)*upper
white,iron='e9e6d9','514d49'
doors=[]
for i,((u,v),(x,z)) in enumerate(zip(p,p[1:])):
    if key=='ctNineteen':x,z,u,v=u,v,x,z
    prev=set(bm.verts)
    L=hypot(u-x,z-v)
    m=L/2
    axis=(atan2(z-v,u-x),x-X,Z-z)
    bar(m,-.13,h/2-1.6,L,.26,h+3.2,wall)
    bar(m,.05,.22,L,.17,.98,'81776f')
    for y in (first,h-.34,h-.1):bar(m,.098,y,L+.11,.29,.145,trim if key!='ctTwentyFour' else 'dec1ae')
    if key in ('ctFive','ctTwentySix','ctNineteen'):
        for t in (.38,L-.38):bar(t,.07,h/2,.61,.21,h,trim)
    if key=='ctCastle' and L>45:
        for j in range(6):bar(L*(j+.5)/6,.12,h/2,.42,.33,h,trim)
        for k in range(1,levels):bar(m,.12,first+(k-1)*upper,L,.25,.19,white)
    if key=='ctTwentySix':
        bar(m,.08,first/2,L,.2,first,'8c8881')
        rod((0,.26,first+.29),(L,.26,first+.29),.058,'b09950')
    if key=='ctTwentyFour' and i==2:
        bar(.78,.15,2.38,.54,.24,1.79,'2a4588')
        for j in range(8):bar(.78,.29,1.74+.184*j,.114,.025,.077,'e1c66c')
    n=max(1,round(L/(3.75 if key=='ctCastle' else 3.45)))
    if i==front and n%2==0:n+=1
    w=L/n
    for j in range(n):
        t=w*(j+.5)
        entry=i==front and (j in (int(n*.22),int(n*.71)) if key=='ctCastle' else j==n//2)
        if entry:
            doors.append((axis,t))
            bar(t,.15,1.43,2.23,.33,2.86,iron)
            for s in (-1,1):
                bar(t+s*.49,.36,1.51,.91,.12,2.51,'384649')
                bar(t+s*.11,.45,1.33,.047,.09,.38,'c5b495')
            bar(t,.78,2.93,2.98,1.66,.19,cap)
            if key=='ctFive':
                for a in range(18):rod((t-1.44+.17*a,.11,3.26),(t-1.44+.17*a,1.69,3.04),.073,cap,n=6)
        elif key=='ctTwentySix' and i in (5,6):
            bar(t,.17,1.44,w-.18,.13,2.74,'625e59')
            for q in range(14):bar(t,.25,.24+q*.18,w-.23,.036,.023,'494843')
        else:
            pane(t,1.76,min(1.59,w-.47),iron if key=='ctCastle' or (key=='ctTwentyFour' and j%2) else white,1.64,2)
            if key=='ctNineteen':
                for q in range(-3,4):bar(t+.25*q,.145,2.74-.014*q*q,.23,.27,.25,trim)
        for k in range(1,levels):
            z=first+(k-1)*upper
            if (key=='ctNorth' and i==1) or (key=='ctTwentySix' and i in (1,2,5)):
                bar(t,.22,z+1.49,w,.51,2.51,'4f6269')
                for a in (-.48,0,.48):bar(t+w*a,.51,z+1.5,.086,.13,2.52,white)
                bar(t,.52,z+.25,w,.18,.39,trim)
            elif key!='ctCastle' and L>12 and j in (1,n-2):
                closed=key not in ('ctTwentyFour','ctEight') or (j+k)%3==1
                balcony(t,z+.14,min(w-.49,2.84),wall,iron if not closed else white,closed,cap=cap,nine=True)
            else:
                pane(t,z+1.49,min(w-.52,1.77),white if key!='ctCastle' else '756956',1.64,2)
    if key=='ctNineteen':
        for j in range(int(L/2.1)):
            t=(j+.5)*L/int(L/2.1)
            bar(t,.22,h-.58,.16,.35,1.16,'67877e')
    rotate(prev,*axis)
if key=='ctNorth':
    face([(x-X,Z-z,h-.025) for x,z in p[:-1]],cap)
else:
    verts,faces,slope,_=json.loads((root/'maps/roof-data.js').read_text().split('=',1)[1])[osm]
    for tri in faces:face([(verts[q][0]-X,Z-verts[q][1],h+verts[q][2]*slope) for q in reversed(tri)],cap)
    if key in ('ctEight','ctFive'):
        x,z,r=max(verts,key=lambda v:v[2])
        bar(x-X,Z-z,h+r*slope,.61,.87,1.86,'985e43')
assert doors
finish(key+'House','building')
for axis,t in doors:
    prev=set(bm.verts)
    for j in range(6):
        bar(t,.4+.77*j,-.015,2.46,.75,.084,'a2998a')
    for s in (-1,1):
        bar(t+s*1.25,2.32,.031,.067,4.64,.148,'c6bcab')
        bar(t+s*1.54,.8,.18,.57,1.57,.44,'888070')
        for k in range(4):bar(t+s*1.54,.21+k*.38,.48,.46,.39,.27,'536642' if k%2 else '697656')
    rotate(prev,*axis)
finish(key+'Site','site')
export(key+'-'+osm+'.blend',key+'Kit')
