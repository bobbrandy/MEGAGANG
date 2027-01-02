"""Heroiv Nebesnoi Sotni 60 and two rear buildings. 2011 street elevation."""
import json,sys
from math import hypot,atan2,sin,pi
from mesh_kit import bar,bm,rod
from square_kit import face,rotate
from site_export import root,scene,finish,export

osm=sys.argv[1]
scene['osm']=osm
key,h,wall,cap,gates={
 '288204927':('sotni60',7.34,'eee6d4','625d57',0),
 '288204934':('sotniYard34',3.49,'b4b1a3','847d73',2),
 '288204935':('sotniYard35',3.49,'d6c6b7','8e8578',4)
}[osm]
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

def sign(t,d,y,scale):
    bar(t,d,y,6.53*scale,.14,.95*scale,'a32f4c')
    for j,glyph in enumerate(('480800404404','0008484000','4048080444 2400','0008484404','08004840','0800 0444 4840','4048080444 2400')):
        for line in glyph.split():
            points=[(t+scale*(2.43-j*.73-int(u)*.124),d+.106,y+scale*(int(v)-4)*.078) for u,v in zip(line[::2],line[1::2])]
            for a,b in zip(points,points[1:]):rod(a,b,.042*scale,white,n=5)

for i,((u,v),(x,z)) in enumerate(zip(p,p[1:])):
    prev=set(bm.verts)
    L=hypot(u-x,v-z)
    m=L/2
    axis=atan2(z-v,u-x),x-X,Z-z
    bar(m,-.13,h/2-.85,L,.28,h+1.7,wall)
    bar(m,.05,.07,L,.16,1.31 if not gates else .66,stone)
    bar(m,.07,h-.12,L+.36,.43,.21,cap)
    bar(.27,.18,h/2,.12,.15,h,'706b61')
    if i==1:
        front=axis
        span=L
        if gates:
            doors=[(j+.5)*L/gates for j in range(gates)]
            for t in doors:
                w=3.68 if gates==2 else 3.17
                bar(t,.11,1.37,w+.24,.22,2.77,'504f48')
                for s in (-1,1):
                    bar(t+s*w/4,.24,1.32,w/2-.048,.12,2.62,'5d7269' if gates==2 else '74645e')
                    bar(t+s*.1,.34,1.23,.041,.078,.32,iron)
                bar(t,.43,2.86,w+.4,1.17,.12,cap)
            if gates==2:pane(m,1.94,1.52,1.18,white)
        else:
            doors=[L-1.68]
            for j in range(44):bar(m,.022, .79+j*.144,L,.026,.014,'d6cdb9')
            for j in range(9):
                t=1.42+j*(L-2.84)/8
                pane(t,5.51,1.24,2.05,white if j in (3,5,6,7,8) else '795548')
                if 0<j<8:pane(t,2.06,1.23,1.79,iron,True)
            bar(m,.155,6.96,L+.1,.33,.15,white)
            t=doors[0]
            bar(t,.13,2.2,2.81,.32,2.93,'503e36')
            pane(t,2.21,1.53,2.68,white)
            bar(t-.29,.38,1.98,.058,.11,.44,white)
            bar(t,1.01,3.83,3.38,2.25,.16,iron)
            for s in (-1,1):rod((t+s*1.41,.2,3.13),(t+s*1.41,1.91,3.76),.05,iron)
            sign(m+.92,.19,3.72,1)
            for j in range(1,9):
                bar(m,.142,h+j*.144,4.49-j*.476,.038,.022,'c3b9ab')
            for j in (0,3,5,7,8):
                x=1.42+j*(L-2.84)/8
                bar(x,.259,4.47,1.57,.32,.082,'79766e')
            face([(m-2.25,.12,h),(m,.12,h+1.36),(m+2.25,.12,h)],wall)
            for s in (-1,1):
                a=(m+s*2.25,.16,h)
                b=(m,.16,h+1.36)
                rod(a,b,.066,iron)
                q=[a,b,(m,-3,h+1.36)]
                face(q,cap)
                face(q[::-1],cap)
    else:
        n=max(2,round(L/(4.8 if gates else 3.35)))
        for j in range(n):
            t=(j+.5)*L/n
            if gates:pane(t,2.35,1.54,.72,iron)
            else:
                pane(t,5.46,1.41,1.93,white)
                if i==3 and j==n//2:
                    bar(t,.18,1.29,1.55,.37,2.58,'6e5545')
                    bar(t,.62,2.7,2.03,1.41,.12,cap)
                else:pane(t,1.98,1.41,1.92,white)
    rotate(prev,*axis)

plan=json.JSONDecoder().raw_decode((root/'maps/roof-data.js').read_text().split('"'+osm+'":')[1])[0]
verts=[(x-X,Z-z,h+d*plan[2]) for x,z,d in plan[0]]
for ids in plan[1]:face([verts[j] for j in reversed(ids)],cap)
rod(verts[4],verts[5],.084,cap)
if not gates:
    for x,y,z in verts[4:]:
        bar(x,y,z,.63,.63,1.35,'cfc2ae')
        bar(x,y,z+.7,.72,.72,.095,stone)
finish(key+'House','building')
prev=set(bm.verts)
m=span/2
rails=[]
areas=[]
if not gates:
    t=doors[0]
    for j in range(5):
        d=3.63-.32*j
        bar(t,d/2,.16*(j+1)-.5,2.49,d,1,stone)
        bar(t,d-.06,.16*(j+1),2.52,.13,.025,'c6b79f')
    for s in (-1,1):
        for d in (.55,2.16,3.55):
            bar(t+s*1.18,d,1.24 if d<3 else .6,.055,.055,.94,iron)
        rod((t+s*1.18,.55,1.71),(t+s*1.18,2.16,1.71),.038,iron)
        rod((t+s*1.18,2.16,1.71),(t+s*1.18,3.55,1.07),.038,iron)
        rails.append([t+s*1.18,2.05,.08,3.06])
    rotate(prev,*front)
    finish(key+'Stairs','site')
    prev=set(bm.verts)
    for lo,hi in ((-.2,t-1.48),(t+1.48,span+1.5)):
        l=hi-lo
        rails.append([(lo+hi)/2,3.37,l,.29])
        bar((lo+hi)/2,3.37,.18,l,.31,.52,'978976')
        n=round(l/3.3)
        for j in range(n+1):
            u=lo+l*j/n
            bar(u,3.37,.73,.38,.42,1.42,wall)
            bar(u,3.37,1.46,.49,.5,.12,stone)
        for j in range(n):
            for k in range(15):
                u=lo+l*(j+(k+.5)/15)/n
                H=.68+.21*sin(pi*(k+.5)/15)
                bar(u,3.37,.42+H/2,l/n/15*.83,.14,H,'2e6750')
    sign(m+.92,3.56,.87,.51)
    for t in (6.19,12.7):
        for k in range(4):rod((t,1.65,.21+k*.7),(t,1.65,1.47+k*.7),.67-.12*k,'53672f',.17,9)
    areas.append((doors[0],4.65,2.75,2.1))
else:
    for t in doors:areas.append((t,1.83,3.95,3.66))
for t,d,w,b in areas:
    for j in range(3):bar(t,d+b*((j+.5)/3-.5),.03,w,b/3-.016,.057,'a49d92')
rotate(prev,*front)
finish(key+'Site','site')
export(f'{key}-{osm}.blend',key+'Kit',layout=True)
with (root/'maps/assets'/f'{key}Kit.js').open('a') as f:
    f.write('const '+key+'Plot='+json.dumps([doors,rails,areas])+'\n')
