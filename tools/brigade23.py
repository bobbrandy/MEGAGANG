"""Exchange at 23/1. Street elevation from the operator's letting sheet, page 1."""
from math import atan2,hypot,sin,cos,pi
import json
from mesh_kit import bar,bm,rod
from square_kit import rotate,face
from site_export import root,scene,finish,export

scene['osm']='95930361'
rows=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
path=next(r[1] for r in rows if len(r)>4 and r[4]==95930361)
p=[tuple(map(float,s.split(','))) for s in path[1:].split()]
X,Z=p[0]
stone,rib,metal,blue='d2d1cc','e4e3df','777f83','265c95'
def pane(t,y,w,h):
    bar(t,.08,y,w+.19,.18,h+.2,'8b8b88')
    bar(t,.19,y,w,.08,h,'485b6b')
    bar(t,.25,y,.065,.06,h,rib)
    bar(t,.24,y-h/2,w+.17,.24,.08,metal)

def vault(t,d,y,r,length):
    for j in range(12):
        a,b=j*pi/12,(j+1)*pi/12
        def at(q,s):return (t+r*cos(q),d+s,y+r*sin(q))
        shell=[at(a,0),at(a,length),at(b,length),at(b,0)]
        face(shell,blue)
        face(shell[::-1],'477baa')
        for s in (0,length):rod(at(a,s),at(b,s),.068,rib)
        if j%3==0:rod(at(a,0),at(a,length),.034,'799abd')

for i,((u,v),(x,z)) in enumerate(zip(p,p[1:])):
    before=set(bm.verts)
    L=hypot(u-x,v-z)
    a=atan2(z-v,u-x)
    m=L/2
    tower=i in (13,14,15)
    h=18.49 if tower else 14.93
    bar(m,-.09,h/2-.6,L,.21,h+1.2,stone)
    bar(m,.04,.32,L,.18,1.39,'433e3c')
    bar(m,.04,h+.24,L+.16,.32,.5,rib)
    bar(m,.05,h+.53,L+.23,.42,.09,metal)
    if tower:
        bar(m,.06,16.75,L,.16,3.55,'a39f94')
        for k in range(round(L/.5)):
            bar((k+.5)*L/round(L/.5),.18,16.75,.084,.14,3.52,'656867')
    if i==14:
        bar(m,-7.75,16.75,L,.17,3.55,metal)
    if i==12:
        front=(a,x-X,Z-z)
        for s in (-1,1):
            for j in range(3):
                t=m+s*(4.05+2.42*j)
                pane(t,7.04,1.34,1.91)
                pane(t,10.96,1.32,.68)
                bar(t+s*1.17,.16,8.94,.27,.39,11.9,rib)
            for t in (m+s*3.23,m+s*9.95):
                rod((t,.29,5.84),(t,2.92,4.71),.038,metal,n=6)
            bar(m+s*6.62,1.43,4.36,7.39,3.02,.16,metal)
            for k in range(8):
                bar(m+s*(3.46+k*.91),1.46,4.88,.89,2.95,.09,blue)
            bar(m+s*6.62,2.94,4.58,7.39,.15,.69,blue)
            for k in range(2):
                bar(m+s*(2.45-k*.48),.22,9.54,.23,.55,10.95,rib)
        for k in range(14):
            if k not in (6,7):pane((k+.5)*L/14,1.96,1.34,3.53)
        for side in (-1,1):
            t=m+.72*side
            bar(t,.25,1.54,1.41,.2,3.08,'324655')
            bar(t,.38,1.46,1.41,.08,.105,metal)
            bar(m+.16*side,.44,1.38,.058,.075,.68,rib)
            bar(t,.25,3.49,1.4,.21,.69,'52677b')
        vault(m,.25,3.9,2.97,2.79)
        bar(m,.29,14.79,7.32,.68,1.35,rib)
        # Letter strokes read right-to-left along the local south-pointing axis.
        alphabet=['082448 2420','0800 480440','0800 08484404','0848 2820','48080040 0444','00284840','48080040 0444','0800 480440','0008484000','0008244840']
        for k,g in enumerate(alphabet):
            for stroke in g.split():
                pts=[(m+3.01-k*.61-int(i)*.111,.69,14.43+int(j)*.09) for i,j in zip(stroke[::2],stroke[1::2])]
                for b,c in zip(pts,pts[1:]):
                    if b!=c:rod(b,c,.048,'214777',n=5)
    elif L>6:
        n=max(2,round(L/3.6))
        for k in range(n):
            t=(k+.5)*L/n
            for y,dh in [(2.32,.67),(5.93,1.89),(9.46,1.92),(13.14,.73)]:
                pane(t,y,1.42,dh)
            bar(k*L/n,.1,7.79,.31,.32,13.98,rib)
    rotate(before,a,x-X,Z-z)
face([(p[j][0]-X,Z-p[j][1],18.49) for j in (13,14,15,16)],metal)
finish('exchangeHouse','building')
before=set(bm.verts)
m=hypot(p[12][0]-p[13][0],p[12][1]-p[13][1])/2
for k in range(22):
    bar(m,1.02+2*k,.019,20.36 if k<10 else 11.6,1.984,.048,'a9a39b' if k%2 else 'aca7a0')
bar(m,44.82,.019,11.6,1.644,.048,"aca7a0")
for s in (-1,1):
    for d in (6.6,11.9):
        bar(m+s*7,d,.16,2.2,4.3,.31,'878477')
        bar(m+s*7,d,.31,2.08,4.18,.08,'5f5946')
        for k in range(5):
            bar(m+s*7,d+(k-2)*.79,.62,1.98,.83,.77+.11*(k%2),'475733' if k%2 else '52643b')
# Double arch at the stop, separate from the canopy on the building.
for t in (m-3,m,m+3):
    bar(t,40,1.26,.43,1.47,2.52,rib)
    bar(t,40,.17,.62,1.61,.34,'797872')
for t in (m-1.5,m+1.5):
    vault(t,38.86,2.48,1.5,2.32)
    bar(t,40,.48,2.58,.48,.12,'665346')
rotate(before,*front)
finish('exchangeSite','site')
export('exchange-95930361.blend','exchangeKit',layout=True)
