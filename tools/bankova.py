"""Bankova and Komendantska. Estimated designs on measured outlines, pending photographs."""
import json,sys
from math import hypot,atan2,sin,pi
from mesh_kit import bar,bm,rod
from square_kit import face,rotate
from site_export import root,scene,finish,export

osm=sys.argv[1]
scene['osm']=osm
key,h,wall,cap,frontIndex,nfront,entry,frame={
 '288154271':('bankOffice',4.24,'e8d5ae','597067',3,5,2,'f2eddb'),
 '288154272':('bankThree',3.92,'d9c9ae','85746a',3,8,2,'644940'),
 '288154273':('bankTwelve',3.67,'cfab96','685d57',1,6,4,'e4d8c6'),
 '288156454':('bankEight',3.42,'b8cab9','89584c',1,3,0,'ebe7de'),
 '288156455':('bankTen',3.74,'d5c9b0','5e686b',1,2,1,'496967'),
 '288204936':('bankSix',3.25,'bdc9d1','655952',1,3,1,'efe6db'),
 '288092139':('komFour',4.05,'cd9e81','736861',3,6,3,'f3e5cd'),
 '288092140':('komSix',7.31,'d6c6b7','817b71',6,6,3,'e2ded1'),
 '288092141':('komThree',3.65,'edcfab','806b62',3,3,2,'635747'),
 '288092142':('komFive',3.87,'e7e5df','815750',1,5,1,'5d6e65'),
 '431283796':('komSeven',3.43,'d4ad8e','765e54',2,2,1,'e6e1d7'),
 '1058013868':('komSevenEast',3.52,'cabda4','555950',1,4,3,'e7ddc9')
}[osm]
office=key=='bankOffice'
cottage=key not in ('bankOffice','bankThree','komFour','komSix')
data=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
path=next(r[1] for r in data if len(r)>4 and r[4]==int(osm))
p=[tuple(map(float,s.split(','))) for s in path[1:].split()]
X,Z=p[0]
white,iron,stone,glass='f0eee3','413934','97836d','657782'

def pane(t,y,w,H,frame,grate=False):
    bar(t,.05,y,w+.2,.16,H+.16,stone)
    bar(t,.15,y,w,.08,H,frame)
    for s in (-1,1):bar(t+s*w*.24,.2,y,w*.426,.05,H-.14,glass)
    bar(t,.24,y+H*.23,w,.06,.073,frame)
    bar(t,.18,y-H/2,w+.22,.36,.076,'aa9782')
    if grate:
        for j in range(7):bar(t+(j-3)*w/7,.32,y,.029,.035,H,iron)
        for s in (-1,1):bar(t,.32,y+s*.57,w,.045,.033,iron)

for i,((u,v),(x,z)) in enumerate(zip(p,p[1:])):
    prev=set(bm.verts)
    L=hypot(u-x,v-z)
    m=L/2
    axis=atan2(z-v,u-x),x-X,Z-z
    bar(m,-.13,h/2-.85,L,.28,h+1.7,wall)
    bar(m,.05,.07,L,.16,.96,stone)
    bar(m,.07,h-.12,L+.36,.43,.21,cap)
    bar(.27,.18,h/2,.12,.15,h,'706b61')

    street=i==frontIndex
    if street:
        front=axis
        span=L
        doors=[]
    n=nfront if street else max(1,int(L/3.5))
    for j in range(n):
        t=L*(j+.5)/n
        if street and (j==entry or (n==8 and j==6)):
            doors.append(t)
            width=2.16 if office else 1.16
            bar(t,.08,1.24,width+.32,.26,2.48,stone)
            bar(t,.25,1.18,width,.15,2.36,iron)
            for k in (-1,1):
                bar(t+k*width*.24,.34,1.58,width*.41,.05,1.28,glass)
                bar(t+k*width*.24,.34,.51,width*.4,.04,.62,frame)
            bar(t+.13,.39,1.08,.055,.11,.31,white)
            bar(t,.77,2.61,width+1,1.62,.14,cap)
            for k in (-1,1):
                a=t+k*(width/2+.24)
                rod((a,.1,2.04),(a,1.33,2.55),.037,iron)
            if office:
                bar(t,.18,3.21,4.84,.32,.71,'193757')
                bar(t-1.76,.18,1.87,.73,.32,.43,'193757')
        else:
            w=min(1.59,L/n-.92)
            pane(t,1.8,w,1.72 if h>3.5 else 1.49,frame,street and office)
            if street:
                bar(t,.21,2.79,w+.39,.34,.13,white)
                if nfront in (6,3):
                    for k in (-1,1):bar(t+k*(w/2+.14),.15,1.82,.15,.25,1.85,white)
        if h>6:
            pane(t,5.38,1.81,1.87,frame)
            if street:bar(t,.21,6.52,2.29,.43,.15,white)
    if h>6:bar(m,.12,3.55,L,.33,.2,white)
    if key in ('komFour','komSix'):
        for t in (.36,L-.36):
            bar(t,.08,h/2,.51,.28,h,white)
            rod((t,.29,0),(t,.29,h),.075,'737573')
        if street:
            bar(m,.12,.43,L,.27,.15,stone)
    if key=='komFive':
        for t in (.43,L-.43):
            for j in range(9):bar(t,.09,.63+j*.35,.72 if j%2 else .53,.24,.31,white)
    if nfront==6:
        for j in range(7):bar(m,.022,2.93+j*.09,L,.08,.019,stone)
    rotate(prev,*axis)

plan=json.JSONDecoder().raw_decode((root/'maps/roof-data.js').read_text().split('"'+osm+'":')[1])[0]
verts=[(x-X,Z-z,h+d*plan[2]) for x,z,d in plan[0]]
for ids in plan[1]:face([verts[j] for j in reversed(ids)],cap)
rod(verts[4],verts[5],.084,cap)

x,y,z=verts[4]
bar(x,y,z+.23,.62,.54,1.3,stone)
bar(x,y,z+.91,.78,.71,.13,cap)
finish(key+'House','building')
prev=set(bm.verts)
rails=[]
areas=[]
depth=2.25 if not cottage else 1.82
for t in doors:
    w=3.48 if office else 2
    areas.append((t,depth/2,w,depth))
    for j in range(4):bar(t,depth*(j+.5)/4,.033,w,depth/4-.013,.066,'a09789')
if cottage:
    t=doors[0]
    for a,b in [(.15,t-1.25),(t+1.25,span-.15)]:
        if b-a<.53:continue
        mid=(a+b)/2
        rails.append((mid,1.57,b-a,.16))
        bar(mid,1.57,.14,b-a,.16,.28,stone)
        for z in (.48,1.07):bar(mid,1.57,z,b-a,.067,.078,iron)
        count=round((b-a)/.19)
        for j in range(count+1):bar(a+j*(b-a)/count,1.57,.74,.071,.091,1.1,cap)
        for end in (a,b):bar(end,1.57,.71,.19,.23,1.42,stone)
        if b-a>2:
            for j in range(4):
                rod((mid+j*.32-.48,.84,0),(mid+j*.32-.48,.84,.83+.17*(j%2)),.32,'526740',.12,7)
else:
    for t in (1,span-1):
        rails.append((t,1.12,1.06,.82))
        bar(t,1.12,.24,1.06,.82,.48,'957b61')
        for k in (-1,1):rod((t+k*.23,1.12,.47),(t+k*.23,1.12,1.08),.26,'465b38',.18,7)
rotate(prev,*front)
finish(key+'Site','site')
export(f'{key}-{osm}.blend',key+'Kit',layout=True)
with (root/'maps/assets'/f'{key}Kit.js').open('a') as f:
    f.write('const '+key+'Plot='+json.dumps([doors,rails,areas])+'\n')
