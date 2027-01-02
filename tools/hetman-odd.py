import json,sys
from math import hypot,atan2,cos,sin,pi
from mesh_kit import bm,bar,rod
from site_export import root,scene,finish,export,check_eaves
from square_kit import face,rotate
osm=int(sys.argv[1])
scene['osm']=str(osm)
rows=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
points=next(r[1] for r in rows if len(r)>4 and r[4]==osm)
points=[tuple(map(float,s.split(','))) for s in points[1:].split()[:-1]]
num,door,d,wall,roof={
 284275894:(7,25.02,4.2,'dfdacd','777475'),
 284275892:(9,8.64,2.13,'dcdedb','686769'),
 284275893:(11,1.6,3.54,'f0dfb8','3e584b')
}[osm]
name='hetman'+str(num)
X,Z=points[0]
a=atan2(points[-1][1]-Z,points[-1][0]-X)
def local(x,z):
    return ((x-X)*cos(a)+(z-Z)*sin(a),(x-X)*sin(a)-(z-Z)*cos(a))
plan=[local(*points[-j]) for j in range(len(points))]
w=plan[1][0]
white,iron,stone,brick='efece4','393e3d','827d72','be704a'
def pane(t,width,trim,grille=False):
    bar(t,.05,1.86,width+.16,.17,1.76,trim)
    bar(t,.15,1.86,width,.048,1.61,'475a67')
    bar(t,.2,2.27,width,.071,.07,trim)
    for k in ([-.33,.33] if width>1.55 else [0]):bar(t+k,.2,1.86,.065,.069,1.61,trim)
    bar(t,.14,.95,width+.28,.34,.087,white)
    if grille:
        for j in range(7):bar(t+width*(j/6-.5),.26,1.86,.023,.04,1.63,iron)
        for z in [1.32,2.42]:bar(t,.27,z,width,.04,.031,iron)
for i,(x,y) in enumerate(plan):
    u,v=plan[(i+1)%len(plan)]
    l=hypot(u-x,v-y)
    prior=set(bm.verts)
    for lo,hi,c in [(-1,.47,stone),(.47,3.49,wall)]:
        face([(0,0,lo),(0,0,hi),(l,0,hi),(l,0,lo)],c)
    bar(l/2,.083,3.42,l+.32,.42,.18,'a45b33' if num==9 else 'e6d9bb')
    rod((.16,.228,.18),(.16,.228,3.39),.057,iron)
    if num==11:
        rod((.16,.228,3.39),(.16,.37,3.52),.057,iron)
        rod((.16,.228,.18),(.16,.45,.11),.057,iron)
    if i:
        for j in range(int(l/3.2)):
            pane((j+.5)*l/int(l/3.2),.82 if num==11 else 1.27,white,num==11)
    else:
        bar(door,.088,1.33,1.41,.2,2.54,white)
        bar(door,.226,1.31,1.18,.12,2.35,'644332' if num!=9 else '52718e')
        bar(door,.301,1.85,.94,.055,.92,'435563')
        bar(door+.43,.378,1.15,.046,.069,.29,'dab682')
        bar(door,.63,2.72,2.14,1.37,.13,roof)
        if num==7:
            for t in (2,5.25,9.21,15.46,19.5,22.07):pane(t,1.79,white)
            bar(12.32,-1.23,3.91,4.02,3.32,1.37,wall)
            face([(10.31,.43,4.59),(10.31,.43,4.85),(12.32,.43,6.06),(14.33,.43,4.85),(14.33,.43,4.59)],wall)
            bar(12.32,.47,5.01,.76,.11,.84,'775948')
            for s in [-1,1]:
                p,q=(12.32,.71,6.11),(12.32+s*2.39,.71,4.45)
                face([p,q,(q[0],-5,q[2]),(12.32,-5,6.11)][::-s],roof)
                rod(p,q,.064,white)
                face([(12.32+s*2.01,.43,4.59),(12.32+s*2.01,-4,4.59),(12.32+s*2.01,-4,4.89),(12.32+s*2.01,.43,4.89)][::-s],wall)
        if num==9:
            bar(14.03,.026,1.91,6.48,.085,3.05,'a3a09b')
            for j in range(24):bar(5.4,.01,.52+j*.116,10.8,.019,.013,'bfc0b9')
            pane(6.43,1.23,'4777a3')
            for t in (12.07,15.92):pane(t,1.33,white)
            for x1,x2,z in [(.15,4.7,2.53),(4.7,10.6,3.02)]:
                rod((x1,.19,z),(x2,.19,z),.044,'c9a245')
            rod((3.15,.016,2.22),(3.15,.12,2.22),.115,'423d38',n=12)
            for z in (.61,1.78,2.86):bar(4.7,.13,z,.128,.26,.055,iron)
            rod((4.7,.19,.3),(4.7,.19,3.02),.044,'c9a245')
        if num==11:
            for t in (5.1,8.5,11.31):pane(t,1.15,white,True)
            face([(.08,1.52,2.76),(1.6,1.52,3.83),(3.12,1.52,2.76)],wall)
            for s in [-1,1]:
                p,q=(1.6,1.65,3.96),(1.6+s*1.72,1.65,2.75)
                face([p,q,(q[0],-1,q[2]),(1.6,-1,3.96)][::-s],roof)
                rod(p,q,.063,iron)
                bar(1.6+s*1.41,1.44,1.36,.15,.17,2.82,white)
    rotate(prior,atan2(v-y,u-x),x,y)
verts,faces,pitch,_=json.loads((root/'maps/roof-data.js').read_text().split('=',1)[1])[str(osm)]
check_eaves(plan,verts,local)
for indices in faces:
    poly=[(*local(*verts[k][:2]),3.49+verts[k][2]*pitch) for k in indices]
    face(poly[::-1],roof)
    for j in range(len(poly)):rod(poly[j-1],poly[j],.041,roof,n=5)
for t in ([5,18,21] if num==7 else [w*.56]):
    bar(t,-3.66,5.25,.51,.49,3.5,stone)
    bar(t,-3.66,7.02,.65,.64,.14,roof)
if num==7:
    for t,z in [(5.67,6.58),(8,6.45),(15.7,6.82),(18.66,6.61)]:
        rod((t,-2,3.4),(t,-2,z),.082,iron)
        rod((t,-2,z),(t,-2,z+.09),.13,roof)
finish(name+'House','building')
bar(door,.76,-.133,2.24,1.52,.51,stone)
bar(door,(d+1.53)/2,-.067,1.94,d-1.53,.152,'aaa199')
def fence(lo,hi):
    length=hi-lo
    n=max(1,round(length/2.63))
    for j in range(n+1):
        t=lo+length*j/n
        if num==9:
            bar(t,d,.61,.12,.15,1.78,'766f60')
        else:
            bar(t,d,.78,.36,.38,2.24,brick if num==11 else white)
            bar(t,d,1.94,.52,.52,.139,stone)
            if num==11:rod((t,d,2.01),(t,d,2.19),.35,stone,.012,n=4)
            for k in range(10):bar(t,d,.63+.126*k,.385,.39,.015,'968472')
        if j==n:break
        width=length/n
        m=t+width/2
        if num==9:
            for k in range(15):bar(t+width*(k+.5)/15,d,.63,.091,.063,1.5+.05*sin(t+k),'857e70')
            for z in [.21,1.12]:bar(m,d,z,width,.077,.071,'696459')
        else:
            bar(m,d,.14,width,.28,.84,stone)
            bar(m,d,1.17,width,.095,1.16,'235449' if num==11 else 'b2afa6')
            for k in range(12):bar(t+width*k/12,d,1.18,.029,.142,1.25,iron if num==11 else 'aaa9a1')
if num==11:fence(3.21,w)
else:fence(0,door-1.56)
if num==9:fence(door+1.56,11.44)
if num in [7,11]:
    start=set(bm.verts)
    if num==11:
        d=0
        fence(0,10.6)
        rotate(start,-pi/2,w+.42,3.54)
    else:
        for s in [-1,1]:
            bar(2.16+s*1.07,0,.81,2.1,.14,1.89,'953f3a')
            for z in [.28,1.56]:bar(2.16+s*1.07,.09,z,2.05,.08,.07,'642b28')
        d=0
        fence(4.32,11.92)
        rotate(start,-pi/2,w+.41,4.2)
finish(name+'Site','site')
export(f'{name}-{osm}.blend',name+'Kit')
