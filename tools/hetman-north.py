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
assert osm in (284255048,284255054)
ten=osm==284255048
name='hetman10' if ten else 'hetman14'
start=2 if ten else 3
X,Z=points[start]
a=atan2(points[start-1][1]-Z,points[start-1][0]-X)
def local(x,z):
    return ((x-X)*cos(a)+(z-Z)*sin(a),(x-X)*sin(a)-(z-Z)*cos(a))
plan=[local(*points[(start-j)%len(points)]) for j in range(len(points))]
if not ten:plan.pop(1)
w=plan[1][0]
h=7.34 if ten else 6.42
white,red,grey,roof='eee9de','b7674e','89847b','656366'
def lace(t,z,r,count):
    # Narrow white scallops on a flat plaster band.
    for j in range(count):
        for k in range(5):
            def point(m,R):
                angle=pi*m/5
                return (t+R*sin(angle),.177,z+abs(r)*(2*j+1)-abs(R)*cos(angle))
            face([point(k,r),point(k+1,r),point(k+1,r*.62),point(k,r*.62)][::-1 if r>0 else 1],white)
def window(t,z,c,trim=False):
    width=1.14 if ten else 1.49
    bar(t,.058,z,width+.18,.155,1.86,c)
    bar(t,.153,z,width,.064,1.68,'45586a')
    for s in ([-.25,.25] if not ten else [0]):bar(t+s,.2,z,.06,.055,1.68,c)
    bar(t,.2,z+.393,width if ten else .5,.06,.062,c)
    bar(t,.14,z-.984,width+.31,.34,.1,white)
    if trim:
        for s in [-1,1]:lace(t+s*.824,z-.94,s*.094,10)
        for k in range(8):lace(t-.85+k*.225,z+1.07,.108,1)
        for dz in [1.01,1.35]:bar(t,.13,z+dz,1.98,.058,.052,white)
def porch(t):
    # Street view from the west. Positive X points to the viewer's left.
    wood,edge,dark='8c311d','a34b29','61241d'
    bar(t,.08,1.34,2.14,.20,2.65,grey)
    leaf=t+.36
    bar(leaf,.20,1.32,1.12,.14,2.37,dark)
    bar(leaf,.29,1.32,1.01,.066,2.25,wood)
    for z,height in [(.57,.47),(1.63,1.19)]:
        bar(leaf,.334,z,.76,.045,height,dark)
        bar(leaf,.365,z,.64,.035,height-.10,wood)
        for side in (-1,1):
            bar(leaf+side*.38,.376,z,.044,.054,height,edge)
            for k in range(6):
                def rim(j):
                    return (leaf-.38+j*.76/6,.38,z+side*height/2+.065*sin(j*pi/6))
                rod(rim(k),rim(k+1),.027,edge,n=5)
    bar(leaf-.42,.407,1.19,.056,.107,.24,'c7a86d')
    for x in [t-.83,t-.43]:
        bar(x,.20,1.83,.41,.13,1.29,wood)
        bar(x,.28,1.83,.33,.06,1.17,'46515a')
        bar(x,.33,2.08,.36,.065,.058,wood)
    bar(t-.63,.26,1.13,.91,.38,.085,white)
    bar(t,.75,2.76,2.55,1.68,.14,white)
    bar(t,1.57,2.71,2.57,.087,.22,white)
    for j in range(22):
        bar(t+(j-10.5)*.113,.75,2.84,.045,1.67,.053,'9f9992')
    for x in [t-1.10,t+1.10]:
        rod((x,.13,1.83),(x,1.32,2.6),.027,white,n=6)

def entrance(t):
    bar(t,.08,1.37,1.62,.21,2.52,white)
    bar(t,.23,1.33,1.4,.15,2.33,'813e28')
    for s in [-1,1]:
        bar(t+s*.333,.327,1.85,.56,.05,.97,'4c5051')
        bar(t+s*.333,.327,.83,.56,.05,.75,'994932')
    bar(t+.42,.39,1.31,.04,.12,.27,'e1c088')
    bar(t,.68,2.73,2.56,1.57,.14,'b5b3ab')
for i,(x,y) in enumerate(plan):
    u,v=plan[(i+1)%4]
    l=hypot(u-x,v-y)
    prior=set(bm.verts)
    for low,high,c in [(-2,.43,'756961'),(.43,3.79 if ten else h,'dfcba9' if ten else grey)]:
        face([(0,0,low),(0,0,high),(l,0,high),(l,0,low)],c)
    if ten:
        face([(0,0,3.79),(0,0,h),(l,0,h),(l,0,3.79)],red)
        for k in range(28):bar(l/2,.006,3.84+k*.123,l,.02,.009,'975948')
        for t in ([.29,l-.29,l/2-2.84,l/2+2.84] if i%2==0 else [.29,l/2,l-.29]):
            bar(t,.046,h/2,.52,.138,h,white)
        if i%2==0:
            for j,t in enumerate([1.95,4.99,7.36,8.86,11.67,14.52,17.33,18.83,21.2,24.24]):
                if i==2 and j==4:continue
                window(t,2.03,['42657a','42657a','42657a',white,'695042'][j%5])
            for j,t in enumerate([1.95,4.99,7.36,8.86,11.67,14.52,17.33,18.83,21.2,24.24]):
                window(t,5.63,[white,'714b3e','714b3e','714b3e',white][j%5])
            if not i:
                pipe=[(.37,.21,3.49),(l-1,.21,3.49),(l-.75,.21,3.21),(l-.75,.21,1.14)]
                for start,end in zip(pipe,pipe[1:]):rod(start,end,.044,'bf953c')
                bar(l-.75,.21,1.44,.15,.15,.18,'816e44')
                bar(l-.75,.32,1.44,.29,.06,.045,'954437')
            if i==2:entrance(11.67)
        else:
            for t in [l*.245,l*.755]:
                window(t,2.03,white)
                if i==1 and t<l/2:bar(t,.055,5.63,1.34,.16,1.86,'ab9080')
                else:window(t,5.63,white)
    else:
        for t in [.18,l-.18]:
            for s in [-1,1]:
                bar(t+s*.16,.062,h/2,.042,.08,h,white)
                if i in (0,3):lace(t,.38,s*.138,21)
        if not i:
            porch(10.39)
            for t in (1.91,2.83,3.18):
                z=2.14 if t<2 else 1.99
                bar(t,.105,z+.19,.35,.19,.04,white)
                bar(t,.066,z,.29,.101,.34,white)
                for k in range(6):
                    bar(t,.124,z-.12+k*.048,.24,.022,.024,'575655')
            window(4.96,1.72,white,True)
            rod((.39,.175,2.86),(l-.35,.175,2.86),.039,'d9b046')
        elif i==3:
            for t in [l*.28,l*.72]:window(t,1.72,white,True)
        else:
            window(l*.55,1.72,white)
        for t in [l*.28,l*.72]:window(t,4.85,white,i in (0,3))
        if i%2:
            face([(0,0,h),(l/2,0,h+2.67),(l,0,h)],grey)
            face([(l/2-.34,.06,h+1.79),(l/2,.06,h+2.13),(l/2+.34,.06,h+1.79),(l/2,.06,h+1.45)],'393e40')
            for s in [-1,1]:rod((l/2,.04,h+2.69),(l/2+s*l/2,.04,h),.085,white)
    bar(l/2,.066,h-.073,l+.2,.37,.15,'62493c' if ten else white)
    rotate(prior,atan2(v-y,u-x),x,y)
if ten:
    verts,faces,pitch,_=json.loads((root/'maps/roof-data.js').read_text().split('=',1)[1])[str(osm)]
    check_eaves(plan,verts,local)
    for indices in faces:
        p=[(*local(*verts[k][:2]),h+verts[k][2]*pitch) for k in indices]
        face(p[::-1],roof)
    mid=w/2
    face([(mid-3.68,.17,h-.17),(mid,.17,h+1.54),(mid+3.68,.17,h-.17)],red)
    rod((mid,.16,h+.51),(mid,.23,h+.51),.32,'362f2d',n=8)
    for s in [-1,1]:
        p,q=(mid,.52,h+1.65),(mid+s*3.94,.52,h-.13)
        face([p,q,(q[0],-4,q[2]),(mid,-4,p[2])][::-s],roof)
        rod(p,q,.107,'864a36',n=6)
    for t in [5,21]:bar(t,-5,h+1.78,.74,.67,3.66,'946144')
else:
    for s in [0,2]:
        A,B,C,D=[plan[(j+s)%4] for j in range(4)]
        def ridge(a,b):return ((a[0]+b[0])/2,(a[1]+b[1])/2,h+2.67)
        face([(*A,h),ridge(A,D),ridge(B,C),(*B,h)],roof)
finish(name+'House','building')
if ten:
    for k in range(128):
        t=w*(k+.5)/128
        bar(t,2.93,.61,.104,.073,1.68+.037*sin(k*7.1),'83846c')
    for z in [.27,1.24]:bar(w/2,2.93,z,w,.09,.078,'626753')
    for k in range(10):bar(w*k/9,2.93,.65,.133,.16,1.75,'686e57')
    x,y=plan[2]
    u,v=plan[3]
    prior=set(bm.verts)
    bar(11.67,.68,-.15,2.35,1.36,.55,'918977')
    rotate(prior,atan2(v-y,u-x),x,y)
else:
    bar(10.75,1.02,.134,.96,.52,.017,"53634c")
    bar(10.39,.72,-.16,2.44,1.44,.57,'87847e')
    for k in range(7):
        bar(1.05+k*1.12,1.79,.47,1.14,.91,1.17+.28*sin(k*1.92),'687341')
    bar(4.41,2.34,.12,8.08,.14,.32,'979383')
finish(name+'Site','site')
export(f'{name}-{osm}.blend',name+'Kit')
