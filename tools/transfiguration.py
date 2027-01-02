"""Mlynova 10. Run once per OSM way. All five scenes share a single datum."""
from math import sin,cos,pi,hypot,atan2
import sys,json
from mesh_kit import bar,bm,rod
from square_kit import face,rotate
from site_export import root,scene,finish,export

osm=sys.argv[1]
scene['osm']=osm
key={'95928875':'transfiguration','154284455':'soborSW','154284456':'soborSE',
     '154284457':'soborNE','154284460':'soborNW'}[osm]
main=key=='transfiguration'
X,Z,A=725.65,497.65,.563
data=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
points=next(r[1] for r in data if len(r)>4 and r[4]==int(osm))
p=[((x-X)*cos(A)-(z-Z)*sin(A),-(x-X)*sin(A)-(z-Z)*cos(A))
   for x,z in (map(float,s.split(',')) for s in points[1:].split())]
assert p[0]==p[-1]
white,trim,shade='f5f2ea','fff9f0','dbdcd8'
stone,slate,green,gold='88888b','65656b','617b4e','d5a636'
glass,wood='334451','75432b'

def circle(x,y,z,r,h,c,n=20,top=None):
    rod((x,y,z),(x,y,z+h),r,c,top,n)

def panel(x,z,w,h):
    bar(x,.124,z,w+.32,.24,h+.29,trim)
    bar(x,.26,z,w,.06,h,glass)
    for i in range(1,4):bar(x+w*(i/4-.5),.31,z,.047,.06,h,shade)
    for j in range(1,7):bar(x,.31,z+h*(j/7-.5),w,.06,.053,shade)
    bar(x,.23,z-h/2-.12,w+.54,.47,.19,slate)

def fan(x,z,r,spokes):
    for j in range(16):
        def pt(i,b,d):return x+b*cos(i*pi/16),d,z+b*sin(i*pi/16)
        face([pt(j,r,.31),(x,.31,z),pt(j+1,r,.31)],glass)
        face([pt(j,r,.34),pt(j+1,r,.34),pt(j+1,r+.29,.34),pt(j,r+.29,.34)],trim)
        rod(pt(j,r+.28,.34),pt(j+1,r+.28,.34),.064,shade,n=5)
        if spokes:rod(pt(j,.59*r,.36),pt(j+1,.59*r,.36),.042,trim,n=4)
    for k in range(1,spokes):rod((x,.36,z),pt(k*16/spokes,r,.36),.043,trim,n=4)
    bar(x,.32,z,2*r+.57,.33,.13,trim)

def pilaster(x):
    bar(x,.088,5.04,.83,.3,8.05,white)
    for z in (1.2,8.75,9.03):bar(x,.18,z,1.08,.41,.19,trim)

def trimwork(m,w):
    for z,d,h,c in [(1.04,.39,.18,slate),(9.05,.45,.18,trim),(9.4,.51,.49,white),
                    (9.83,.81,.21,trim),(10.05,1.02,.16,shade),(10.19,1.06,.107,green)]:
        bar(m,.03,z,w+d*.22,d,h,c)

def pediment(w,d,mark):
    z=10.22
    rise=w*.156
    for v in (d,-.32):
        face([(-w/2,v,z),(0,v,z+rise),(w/2,v,z)],white)
    bar(0,(d-.32)/2,z-.38,w,d+.32,.81,white)
    for side in (-1,1):
        a=side*w/2
        face([(a,-.4,z),(a,d+.36,z),(0,d+.36,z+rise),(0,-.4,z+rise)][::side],green)
        for h,r,c in [(0,.129,green),(-.21,.145,trim),(-.42,.087,shade)]:
            rod((a,d+.33,z+h),(0,d+.33,z+rise+h),r,c,n=6)
    bar(0,d+.13,z,w,.52,.25,trim)
    if mark:
        face([(-w*.37,d+.05,z+.1),(0,d+.05,z+rise-.48),(w*.37,d+.05,z+.1)],'33514a')
        for r,y,c in [(.67,.14,gold),(.575,.2,'803f28'),(.31,.26,'c58e4a')]:
            rod((0,d+y,z+.91),(0,d+y+.067,z+.91),r,c,n=20)
        for s in (-1,1):
            for j in range(5):bar(s*(1.12+j*.29),d+.14,z+.85-j*.088,.16,.12,.17,gold,s*.43)
        bar(0,d+.08,9.49,w-.52,.11,.73,'255456')
        for s in (-1,1):bar(0,d+.16,9.49+s*.35,w-.54,.08,.048,gold)

def portico(w,columns):
    bar(0,.15,4,2.77,.33,5.83,'4b3329')
    for s in (-1,1):
        for j in range(4):bar(s*.64,.365,1.9+j*1.35,1.14,.11,1.22,wood)
        bar(s*.136,.48,2.39,.05,.11,.55,gold)
    for t in (-w/2+.63,w/2-.63):pilaster(t)
    if columns:
        for t in columns:
            circle(t,3.15,1.33,.58,7.44,white,16,.47)
            for z,r,h,c in [(1.11,.76,.25,stone),(1.36,.653,.17,trim),(8.62,.61,.23,trim),(8.85,.71,.16,white)]:
                circle(t,3.15,z,r,h,c,16)
            bar(t,3.15,9.04,1.4,1.4,.27,trim)
        bar(0,1.91,9.37,w+.14,4.35,.76,white)
        bar(0,2,9.08,w+.35,4.33,.21,trim)
        for t in (-3.81,3.81):
            bar(t,.18,2.64,1.06,.15,1.77,wood)
            bar(t,.28,2.64,.92,.07,1.56,'e7d9ba')
        pediment(w+.57,4.12,True)
    else:
        for t in (-4.65,4.65):
            panel(t,4.55,1.62,4.27)
            bar(t,.21,7.16,2.21,.47,.21,trim)
            pilaster(t*.6)
        pediment(w+.38,.58,False)

def dome():
    for z,r,h,c in [(14,8.53,2.64,white),(16.6,8.01,6.12,white),(17.05,8.16,.22,shade),
                    (21.35,8.23,.26,trim),(21.72,8.47,.36,shade),(22.18,8.61,.39,trim),(22.64,8.85,.18,slate)]:
        circle(0,0,z,r,h,c,48)
    for i in range(16):
        a=i*pi/8
        prev=set(bm.verts)
        panel(0,18.36,1.49,3.36)
        fan(0,20.04,.76,4)
        for t in (-1.25,1.25):bar(t,.043,18.35,.22,.21,3.24,trim)
        rotate(prev,a,-7.95*sin(a),7.95*cos(a))
    rings=[(7.59,22.72),(7.22,23.57),(6.56,24.53),(5.49,25.55),(4.23,26.37),(2.81,27.01),(1.39,27.42),(.78,27.51)]
    for j,((r,h),(rr,hh)) in enumerate(zip(rings,rings[1:])):
        def pt(i,r,z):return r*cos(i*pi/24),r*sin(i*pi/24),z
        for i in range(48):
            face([pt(i,r,h),pt(i+1,r,h),pt(i+1,rr,hh),pt(i,rr,hh)],
                 ('deb344','e3b944','e8bf51','dfb542')[(i+3*j)%4])
    circle(0,0,27.39,1.16,.26,slate,12)
    circle(0,0,27.54,.91,2.44,trim,12)
    for i in range(8):
        a=i*pi/4
        prev=set(bm.verts)
        bar(0,.94,28.64,.34,.044,1.56,glass)
        rotate(prev,a,0,0)
    circle(0,0,29.88,1.29,.19,slate,12)
    circle(0,0,30,1.16,.95,gold,16,.23)
    circle(0,0,30.74,.083,2.98,gold)
    bar(0,0,32.75,.136,1.96,.14,gold)

# CCW building plan in Blender. Reverse each edge so +Y faces outside.
for i,((u,v),(x,y)) in enumerate(zip(p,p[1:])):
    w=hypot(u-x,v-y)
    prev=set(bm.verts)
    bar(0,-.16,-.48,w+.04,.33,3.04,stone)
    bar(0,-.16,5.49,w+.04,.33,8.95,white)
    trimwork(0,w)
    if main:
        if i in (2,5,7,10,12,15,17,20):
            count=2 if w>11 else 1
            for j in range(count):
                t=w*((j+.5)/count-.5)
                panel(t,4.66,1.58,4.18)
                bar(t,.21,7.36,2.05,.44,.17,trim)
            for t in (-w/2+.54,w/2-.54):pilaster(t)
        if i==16:
            for t in (-4.67,0,4.67):panel(t,4.56,1.69,4.36)
        if i in (0,1,6,11,16):
            bar(0,-.14,12.39,w+.08,.28,4.92,white)
    elif i>=2:
        if w>2.18:
            panel(0,4.63,min(1.59,w*.55),4.12)
            bar(0,.16,7.47,2,.34,.21,trim)
            bar(0,.086,8.17,1.57,.14,.53,shade)
        if w>1.3:pilaster(w/2-.08)
    rotate(prev,atan2(v-y,u-x),(x+u)/2,(y+v)/2)

def columns(width):
    edge=width/2-.8
    return [-edge,-(edge+2.06)/2,-2.06,2.06,(edge+2.06)/2,edge]

fronts=[(-28.56,0,pi/2,16.58,columns(16.58),5.9),
        (18.69,-.56,-pi/2,15.92,[],3.04),
        (-.19,-20.88,pi,15.4,columns(15.4),5.9)]
if main:
    for x,y,a,w,n,d in fronts:
        prev=set(bm.verts)
        portico(w,n)
        rotate(prev,a,x,y)
    # Intersecting nave and transept with clerestory fanlights.
    for a,left,right,b in [(0,-28.56,18.69,8.18),(pi/2,-20.88,19.37,7.54)]:
        prev=set(bm.verts)
        m=(left+right)/2
        bar(m,0,12.09,right-left,b*2,4.34,white)
        for s in (-1,1):
            bar(m,s*b,14.24,right-left+.61,.73,.28,trim)
            face([(left-.31,s*(b+.43),14.44),(right+.31,s*(b+.43),14.44),(right+.31,0,16.53),(left-.31,0,16.53)][::-s],green)
            for j in range(28):
                t=left+(right-left)*j/27
                rod((t,s*(b+.43),14.47),(t,0,16.55),.034,'496447',n=4)
            for t in (left,right):
                if s<0:continue
                face([(t,-b,14.23),(t,b,14.23),(t,0,16.55)][::1 if t>0 else -1],white)
                for side in (-1,1):rod((t,b*side,14.35),(t,0,16.57),.138,green)
        for sign in (-1,1):
            for t in (-11.89,11.89):
                old=set(bm.verts)
                fan(0,10.49,2.46,10)
                rotate(old,pi if sign<0 else 0,t,sign*b)
        rotate(prev,a,0,0)
    # Two short roof returns over the transept.
    for sign in (-1,1):
        for x in (-7.92,7.53):
            bar(x,sign*16.84,10.18,1.43,8.29,.19,green)
    dome()
else:
    for q,r in zip(p[2:],p[3:]):
        face([(*p[1],10.21),(*q,10.21),(*r,10.21)],green)
finish(key+'House','building')
if main:
    for x,y,a,w,n,d in fronts:
        prev=set(bm.verts)
        for j in range(7):
            depth=d-j*.315
            bar(0,depth/2,.16*(j+1)-.88,w+1,depth,1.76,stone)
            bar(0,depth,.16*(j+1)-.033,w+1,.068,.063,'bcb4a7')
        for s in (-1,1):
            t=s*(w/2+.08)
            bar(t,d-.98,.42,.81,2.07,1.44,slate)
            if n:
                circle(t,d-.58,1.14,.21,.56,'d5c5a5',10,.49)
                circle(t,d-.58,1.68,.46,.21,'577445',9,.25)
        rotate(prev,a,x,y)
    finish(key+'Stairs','site')
    # Brick gate piers and spearhead rails. Keep the centre open.
    gateX=-51.28
    fences=[]
    for side in (-1,1):
        for j in range(4):
            t=side*(4.56+3.26*j)
            bar(gateX,t,1.14,.66,.66,2.52,'ad654b')
            for k in range(12):bar(gateX,t,.16+k*.19,.68,.68,.023,'cc9278')
            bar(gateX,t,2.33,.81,.81,.18,'754639')
            bar(gateX,t,2.49,.89,.89,.14,stone)
            if j==3:continue
            u=t+side*1.63
            bar(gateX,u,.19,.37,3.26,.53,'a2634c')
            for z in (.61,1.59):bar(gateX,u,z,.071,3.26,.076,'45423c')
            for k in range(10):
                v=u-.27*4.5+.27*k
                bar(gateX,v,1.17,.039,.045,1.51,'45423c')
                circle(gateX,v,1.91,.083,.176,'a78443',4,.012)
                if k<9:
                    for m in (-1,1):
                        rod((gateX,v,1.08),(gateX,v+.135,1.08+m*.42),.019,'45423c',n=4)
                        rod((gateX,v+.27,1.08),(gateX,v+.135,1.08+m*.42),.019,'45423c',n=4)
        fences.append([gateX,-side*9.45,.66,10.44])
    for s in (-1,1):
        # Lanterns and rose beds flank the main approach.
        x,y=-36.81,s*10.67
        iron='304035'
        circle(x,y,0,.19,.53,iron,10,.126)
        circle(x,y,.5,.097,4.01,iron,10,.064)
        for k in (-1,0,1):
            t=y+k*.68
            z=4.11 if k else 4.5
            if k:rod((x,y,3.28),(x,t,z),.046,iron,n=6)
            circle(x,t,z,.148,.56,'f1dfab',6,.255)
            circle(x,t,z+.56,.342,.26,iron,6,.053)
        for j in range(10):
            t=-32+j*.72
            circle(t,y,.01,.45,.62+.08*(j%3),'50693d',7,.29)
            for k in (-1,1):circle(t+k*.17,y,.63+.08*(j%3),.119,.12,'b63751' if j%3 else 'eccdb8',6)
    for x,y,a,w,n,d in fronts:
        prev=set(bm.verts)
        for j in range(12):bar((j-5.5)*w/12,d+1.23,.021,w/12-.014,2.45,.055,'a27a69')
        rotate(prev,a,x,y)
else:
    # Each quadrant has an independent curved apron and planting strip.
    for j,((x,y),(u,v)) in enumerate(zip(p[2:],p[3:])):
        prev=set(bm.verts)
        w=hypot(u-x,v-y)
        bar(0,1.47,.027,w+.31,2.94,.063,'aa806f')
        bar(0,3.06,.083,w+.43,.16,.19,stone)
        for k in range(round(w/.54)):
            t=(k+.5)*w/round(w/.54)-w/2
            rod((t,3.59,.01),(t,3.59,.46+.1*(k%3)),.37,'5e753f',.21,n=6)
            for s in (-1,1):circle(t+s*.137,3.59,.47+.1*(k%3),.119,.135,('ac4250','ead5bf','dba13f')[(j+k)%3],6)
        rotate(prev,atan2(y-v,x-u),(x+u)/2,(y+v)/2)
finish(key+'Site','site')
export(f'{key}-{osm}.blend',key+'Kit',layout=True)
with (root/'maps/assets'/f'{key}Kit.js').open('a') as f:
    f.write('const '+key+'Placement='+json.dumps([X,Z,A])+'\n')
    if main:
        f.write('const cathedralRails='+json.dumps(fences)+'\n')
        f.write('const cathedralFronts='+json.dumps([[X+x*cos(A)-y*sin(A),Z-x*sin(A)-y*cos(A),A+a+pi,w,n,d] for x,y,a,w,n,d in fronts])+'\n')
