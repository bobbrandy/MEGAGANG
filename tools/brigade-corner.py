"""Rosеva 2/17, street frontage numbered 19 in P1920927/8 (2021)."""
from math import atan2,hypot,sin,cos,pi
from random import Random
import json
from mesh_kit import bar,bm,rod
from square_kit import rotate,face
from site_export import root,scene,finish,export

scene['osm']='132151667'
rows=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
path=next(r[1] for r in rows if len(r)>4 and r[4]==132151667)
p=[tuple(map(float,s.split(','))) for s in path[1:].split()]
X,Z=p[0]
brick,stone,cream,iron,glass='9d5842','bba899','ebe2d5','473d37','526b78'
h=8.09
rng=Random(19)

def opening(t,y,w,door=False,dark=False,grate=False):
    height=2.54 if door else 2.08
    frame=iron if dark else cream
    mid=y+height/2
    bar(t,.05,mid,w+.2,.13,height+.21,'533f37')
    bar(t,.14,mid,w,.085,height,frame)
    for s in (-1,1):bar(t+s*w*.236,.2,mid,w*.416,.047,height-.17,glass)
    bar(t,.236,y+height-.51,w,.078,.057,frame)
    bar(t,.195,y-.066,w+.25,.38,.12,stone)
    bar(t,.141,y+height+.18,w+.34,.17,.23,stone)
    for j in range(-4,5):bar(t+j*w/9,.24,y+height+.18,.063,.041,.118,'745543')
    if grate:
        for j in range(-3,4):bar(t+j*.2,.295,mid,.028,.034,2.07,iron)
        for z in (1.43,2.52):bar(t,.3,z,w+.06,.045,.032,iron)
    if door:bar(t+.17,.307,y+1.11,.056,.084,.45,'c8ad77')

def masonry(lo,hi):
    for y in (.84,3.98,7.65,7.91):
        bar((lo+hi)/2,.094,y,hi-lo,.27,.12,'8d4a39')
    n=round((hi-lo)/.42)
    for j in range(n):bar(lo+(j+.5)*(hi-lo)/n,.17,7.39,.19,.24,.31,brick)
    # Individual brick faces, grouped by material at export.
    for j in range(60):
        z=.86+j*.118
        for k in range(int((hi-lo)/.34)):
            if rng.random()>.23:continue
            t=lo+.34*(k+.5*(j%2))
            if t-.157<lo:continue
            face([(t-.157,.036,z),(t-.157,.036,z+.102),(t+.157,.036,z+.102),(t+.157,.036,z)],rng.choice(('a7634b','954f3d','ae6b51')))

def lettering(t,y):
    # А-БАНК, local X points south when viewed from the street.
    for j,g in enumerate(('00284840 0444','0444','480800404404','00284840 0444','0800 0444 4840','0800 480440')):
        for line in g.split():
            points=[(t+1.36-j*.46-int(u)*.084,.665,y-.31+int(v)*.077) for u,v in zip(line[::2],line[1::2])]
            for a,b in zip(points,points[1:]):rod(a,b,.043,cream,n=5)

def label(text,t,y,width,height,color):
    glyphs={'А':'00284840 0444','В':'000838473404 34413000',
            'С':'48080040','Т':'0848 2820','Р':'0008484404',
            'Х':'0840 0048','О':'0008484000','К':'0800 480440',
            'М':'0008244840','П':'00084840','Н':'0008 0444 4840',
            'І':'2820','Я':'4048080444 2400','Ї':'2620 0818 3848'}
    step=width/len(text)
    for j,g in enumerate(text):
        for line in glyphs[g].split():
            pts=[(t+width/2-step*(j+.14+.18*int(u)),.675,y+height*(int(v)/8-.5)) for u,v in zip(line[::2],line[1::2])]
            for a,b in zip(pts,pts[1:]):rod(a,b,.014,color,n=4)

def street():
    for t in (1.62,4.04,9.42,12.58,15.46,18.05):
        opening(t,4.98,1.48)
        if t<11:opening(t,.38 if t==4.04 else 1.03,1.42,t==4.04,False,t!=4.04)
    for t in (.29,5.75,8.74):
        bar(t,.16,4.21,.56,.42,8.39,brick)
        bar(t,.21,8.44,.75,.56,.19,brick)
    bar(7.25,.17,4.47,3.02,.47,8.94,brick)
    bar(7.25,.44,4.44,1.23,.1,5.34,cream)
    for j in range(5):bar(7.25,.53,2.34+j*1.04,1.09,.08,.91,'344743')
    rod((7.25,.4,8.04),(7.25,.5,8.04),.4,'503a2d',n=16)
    bar(7.25,.21,8.94,3.58,.63,.17,brick)
    for t in (5.75,8.74):
        bar(t,.56,2.38,.84,.56,.64,iron)
        bar(t,.87,2.38,.82,.1,.59,'d8d0bc')
        for k in range(6):bar(t-.29+k*.11,.935,2.38,.04,.03,.47,'92877c')
    bar(14.86,.091,1.65,8.32,.15,3.7,cream)
    for t in (10.84,12.93,15.1,17.14,18.99):
        bar(t,.18,1.86,.135,.18,3.23,cream)
        bar(t,.19,3.29,.29,.23,.26,cream)
    for t in (11.84,14.01,16.18):opening(t,.93,1.67)
    opening(18.08,.38,1.52,True,True)
    for t in (4.04,18.08):
        bar(t,.98,3.16,2.1,1.8,.135,iron)
        for s in (-1,1):rod((t+s*.94,.3,2.44),(t+s*.94,1.67,3.1),.033,iron)
    bar(14.96,.4,3.68,8.64,.45,.97,'739b42')
    lettering(14.96,3.68)
    bar(9.15,.39,3.68,1.53,.47,.97,'b9473d')
    bar(10.73,.39,3.68,1.62,.47,.97,cream)
    label('СТРАХОВА',9.15,3.88,1.36,.24,cream)
    label('КОМПАНІЯ',9.15,3.48,1.36,.24,cream)
    label('КРАЇНА',10.73,3.68,1.37,.37,'586473')
    bar(3.21,.38,3.73,4.95,.49,.93,'732f32')
    for y in (3.31,4.15):bar(3.21,.64,y,4.94,.075,.05,'c6a575')
    rod((3.21,.64,3.74),(3.21,.7,3.74),.36,'bc9654',n=12)

for i,((u,v),(x,z)) in enumerate(zip(p,p[1:])):
    L=hypot(u-x,v-z)
    lo,hi=(3.46 if i==7 else 0),(L-3.52 if i==8 else L)
    m=(lo+hi)/2
    prev=set(bm.verts)
    orient=atan2(z-v,u-x),x-X,Z-z
    bar(m,-.16,h/2-.85,hi-lo,.36,h+1.7,brick)
    bar(m,.1,.25,hi-lo,.24,.97,'84786d')
    for y in (h-.24,h+.08):bar(m,.1,y,hi-lo,.35,.16,brick)
    if i in (7,8):masonry(lo,hi)
    if i==8:
        street()
        front=orient
    else:
        n=max(1,int((hi-lo)/2.99))
        for j in range(n):
            t=lo+(hi-lo)*(j+.5)/n
            for y in (1.01,4.98):opening(t,y,1.43,False,i==7 and j%3==0,i==7 and y<2)
    rotate(prev,*orient)

cx,cz=322.12,253.96
for j in range(20):
    a=-.3+(j+.5)*1.87/20
    prev=set(bm.verts)
    bar(0,4.56,3.65,.49,.32,9.84,brick)
    bar(0,4.69,8.56,.485,.31,.19,'8e5e47')
    bar(0,5.19,4.12,.584,1.45,.22,stone)
    bar(0,5.79,4.69,.55,.04,.85,'a0b0ad')
    for y in (4.34,5.02,5.19):bar(0,5.84,y,.566,.083,.069,iron)
    for t in (-.18,0,.18):bar(t,5.84,4.69,.032,.031,.97,iron)
    for y in (.83,3.98,7.65,7.91):bar(0,4.79,y,.49,.29,.13,brick)
    bar(0,4.79,7.42,.21,.23,.31,brick)
    bar(0,4.77,.37,.48,.14,.74,'84786d')
    rotate(prev,pi+a,cx-X,Z-cz)
    face([(cx-X,Z-cz,8.49)]+[(cx-X+4.77*sin(b),Z-cz-4.77*cos(b),8.49) for b in (a-.047,a+.047)],'77695d')
for a in (-.058,.63,1.31):
    prev=set(bm.verts)
    opening(0,1.02,1.39)
    opening(0,4.31,1.42,True,True)
    rotate(prev,pi+a,cx-X+4.72*sin(a),Z-cz-4.72*cos(a))
plan=json.JSONDecoder().raw_decode((root/'maps/roof-data.js').read_text().split('"132151667":')[1])[0]
verts=[(x-X,Z-z,h+d*plan[2]) for x,z,d in plan[0]]
for ids in plan[1]:face([verts[j] for j in reversed(ids)],plan[3])
for k in (11,18):
    x,y,z=verts[k]
    bar(x,y,z,.73,.85,2.36,brick)
    bar(x,y,z+1.2,.89,1,.14,stone)
finish('round19House','building')
prev=set(bm.verts)
for t in (4.04,18.08):
    for j in range(3):bar(t,1.56-j*.27,.058+j*.105,3.16,3.18-j*.54,.116,'a49183')
    for s in (-1,1):
        for j in range(7):bar(t+s*1.49,.42+j*.34,.77,.037,.037,.89,iron)
        bar(t+s*1.49,1.46,1.22,.065,2.2,.069,iron)
    for s in (-1,1):
        bar(t+s*2.35,1.61,.22,1.22,1.77,.45,'968e83')
        for j in range(4):bar(t+s*2.35,.96+j*.41,.57,.99,.42,.33+.06*(j%2),'687b3a')
rotate(prev,*front)
finish('round19Site','site')
export('round19-132151667.blend','round19Kit',layout=True)
