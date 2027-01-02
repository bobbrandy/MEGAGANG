"""Kurbasa 4, rear factory. Estimated service entrance on the northwest court."""
import json
from math import hypot,atan2
from mesh_kit import bm,bar,rod
from square_kit import face,rotate,iron
from site_export import root,scene,finish,export

osm='223252124'
scene['osm']=osm
rows=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
path=next(r[1] for r in rows if len(r)>4 and r[4]==int(osm))
p=[tuple(map(float,s.split(','))) for s in path[1:].split()]
X,Z=p[0]
h=11.86
brick,trim,sill='c69879','ddd8c9','8c6955'
for i,((u,v),(x,z)) in enumerate(zip(p,p[1:])):
    L=hypot(u-x,v-z)
    m=L/2
    axis=atan2(z-v,u-x),x-X,Z-z
    prev=set(bm.verts)
    bar(m,-.13,h/2-.85,L,.27,h+1.7,brick)
    bar(m,.04,.16,L,.12,.88,'836650')
    bar(m,.04,h-.23,L,.27,.25,sill)
    bar(m,.08,h-.065,L+.23,.39,.13,'575451')
    if L>6:
        rod((.29,.17,.41),(.29,.17,h),.083,'80756b',n=6)
    if i==8:
        dock=axis
        doors=[m-3.7,m+3.7]
        for j,t in enumerate(doors):
            w=4.2 if not j else 1.64
            bar(t,.08,1.63,w+.34,.23,3.26,iron)
            bar(t,.22,1.56,w,.09,3.12,'597169' if j else '706e66')
            if not j:
                for k in range(1,16):bar(t,.295,.192*k,w,.067,.034,iron)
                for k in (-1,0,1):bar(t+1.29*k,.34,2.18,1.14,.064,.39,'39434b')
            else:
                bar(t,.28,2.05,1.38,.064,1.54,'3f5156')
                bar(t,.34,1.58,.064,.08,3.12,trim)
                for s in (-1,1):bar(t+s*.13,.43,1.24,.043,.09,.46,trim)
            bar(t,1.02,3.46,w+.91,2.18,.15,'595a55')
            for s in (-1,1):
                a=t+s*(w/2+.24)
                rod((a,.1,2.57),(a,1.91,3.42),.059,iron)
    if i not in (0,1,4,5,9,10,11):
        n=max(1,round(L/3.77))
        for j in range(n):
            t=(j+.5)*L/n
            w=min(2.42,L/n-.92)
            for k,y in enumerate((2.12,5.91,9.71)):
                if not k and i==8:continue
                bar(t,.05,y,w+.24,.14,2.46,sill)
                bar(t,.14,y,w,.08,2.21,'435258' if (j+k)%3 else '536467')
                for s in (-1.5,-.5,.5,1.5):bar(t+s*w/3,.21,y,.073,.073,2.27,trim)
                for d in (-1.1,.42,1.1):bar(t,.21,y+d,w,.08,.07,trim)
                bar(t,.19,y-1.17,w+.31,.39,.093,'b6ac98')
    rotate(prev,*axis)

verts,planes,slope,_=json.loads((root/'maps/roof-data.js').read_text().split('=',1)[1])[osm]
pts=[(x-X,Z-z,h+d*slope) for x,z,d in verts]
tones='747672 767773 65696a 858785 959590 8d9190 979a97 a7a9a4 477152 b3b6b2 939993 698570'.split()
for ids in planes:
    face([pts[j] for j in reversed(ids)],tones[ids[0]])
    for a,b in zip(ids,ids[1:]+ids[:1]):
        if a<b and max(a,b)>=12:rod(pts[a],pts[b],.075,'514f4c',n=5)
finish('pressYardHouse','building')
prev=set(bm.verts)
rails=[]
areas=[]
for j,t in enumerate(doors):
    w=2.68 if j else 5.18
    d=4.63 if j else 6.46
    areas.append((t,d/2,w,d))
    # Vertices follow the terrain on export into the browser.
    cols,rows=(4,6) if j else (8,10)
    for k in range(rows):
        for q in range(cols):
            bar(t+w*((q+.5)/cols-.5),d*(k+.5)/rows,.026,w/cols-.007,d/rows-.007,.081,'a39b8d')
    for s in (-1,1):
        a=t+s*w/2
        rails.append((a,1.41,.28,.28))
        rod((a,1.41,0),(a,1.41,.97),.13,iron)
        for y in (.32,.68):rod((a,1.41,y),(a,1.41,y+.14),.137,'d4b24f')
    for q in range(cols):
        bar(t+(w-.33)*((q+.5)/cols-.5),d-.2,.078,(w-.33)/cols,.24,.022,iron)
    for k in range(23):bar(t+(k-11)*(w-.49)/23,d-.2,.099,.045,.22,.015,'817e71')
rotate(prev,*dock)
finish('pressYardSite','site')
export('pressYard-223252124.blend','pressYardKit',layout=True)
with (root/'maps/assets/pressYardKit.js').open('a') as f:
    f.write('const pressYardPlot='+json.dumps([doors,rails,areas])+'\n')
