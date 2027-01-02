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
num,wall,roof,h,door={
 284464261:(13,'e4a599','42454f',6.73,3.8),
 284464256:(15,'eae6dc','69645d',3.49,5.74),
 284464260:(17,'c6a691','4a4547',3.49,7.44)
}[osm]
start,step=(3,-1) if num==17 else (0,-1)
name='gro'+str(num)
X,Z=points[start]
U,V=points[(start+step)%4]
a=atan2(V-Z,U-X)
def local(x,z):
    return ((x-X)*cos(a)+(z-Z)*sin(a),(x-X)*sin(a)-(z-Z)*cos(a))
plan=[local(*points[(start+step*j)%4]) for j in range(4)]
assert all(y<0 for x,y in plan[2:]), "footprint extends into street"
w=plan[1][0]
white,iron,stone,green='f3eee6','434849','888279','324b41'
from square_kit import window
peak=h+(2.98 if num==13 else 2.26)
for i,(x,y) in enumerate(plan):
    u,v=plan[(i+1)%4]
    l=hypot(u-x,v-y)
    prior=set(bm.verts)
    for lo,hi,c in [(-1,.52,'655e56'),(.52,h,wall)]:
        face([(0,0,lo),(0,0,hi),(l,0,hi),(l,0,lo)],c)
    if num==13:
        bar(l/2,.045,3.49,l,.139,.23,'f6eee7')
        for t in [.18,l-.18]:bar(t,.032,h/2,.33,.13,h,'efbbae')
    if num!=17 and i%2==0:
        face([(0,0,h),(l*.5,0,peak),(l,0,h)],wall if num==13 else '685340')
        for s in [-1,1]:
            rod((l*.5,.12,peak),(l*.5+s*(l*.5+.17),.12,h-.11),.093,white)
        if num==13:window(l*.5,h+1.62,.92,1.13)
        else:
            for j in range(1,26):
                t=j/26
                z=2*min(t,1-t)*(peak-h)
                bar(l*t,.042,h+z/2,.027,.059,z,'594538')
            bar(l*.5,.087,h+.66,.94,.13,.71,'352f2d')
    else:
        bar(l/2,.06,h-.06,l+.28,.41,.13,white)
        rod((0,.24,h-.19),(l,.24,h-.19),.071,iron)
    count=3 if l>10 else 2
    for j in range(count):
        t=(j+.5)*l/count
        if not i and num==13:t=1.13 if j==0 else 6.96
        if i or abs(t-door)>1.55:window(t,1.8,1.26,1.45 if num==15 else 1.77)
        if num==13:window(t,5.08,1.31,1.68)
    rotate(prior,atan2(v-y,u-x),x,y)
if num==17:
    verts,faces,pitch,_=json.loads((root/'maps/roof-data.js').read_text().split('=',1)[1])[str(osm)]
    check_eaves(plan,verts,local)
    for indices in faces:
        face([(*local(*verts[k][:2]),h+verts[k][2]*.74) for k in indices[::-1]],roof)
    for t in [3.1,4.92,6.74]:
        face([(t-.36,-.73,h+.58),(t-.36,-1.7,h+1.30),(t+.36,-1.7,h+1.30),(t+.36,-.73,h+.58)],'829aa9')
        rim=[(t+s,y,z+h) for s,y,z in [(-.36,-.73,.58),(-.36,-1.7,1.30),(.36,-1.7,1.30),(.36,-.73,.58)]]
        for j in range(4):rod(rim[j-1],rim[j],.051,'474e51')
else:
    for s in (1,3):
        A,B,C,D=[plan[(j+s)%4] for j in range(4)]
        def ridge(p,q):return ((p[0]+q[0])/2,(p[1]+q[1])/2,peak)
        face([(*A,h),ridge(A,D),ridge(B,C),(*B,h)],roof)
        if num==15 and s==1:rod(ridge(A,D),ridge(B,C),.091,'797872')
        for j in range(50):
            t=j/50
            rod((A[0]*(1-t)+B[0]*t,A[1]*(1-t)+B[1]*t,h),tuple(m*(1-t)+n*t for m,n in zip(ridge(A,D),ridge(B,C))),.022,'575863' if num==13 else '797670',n=5)
if num==13:
    for d in [-3.35,-8.71]:
        bar(w/2,d,peak-.22,.44,.49,1.58,iron)
        bar(w/2,d,peak+.61,.59,.65,.1,white)
    bar(door,.78,3.22,3.32,1.7,6.46,wall)
    face([(door-1.66,1.63,6.45),(door,1.63,7.87),(door+1.66,1.63,6.45)],wall)
    bar(door,1.69,6.45,3.42,.19,.14,'ece5d9')
    for s in (-1,1):bar(door+s*1.66,.82,6.45,.14,1.66,.14,'ece5d9')
    for s in [-1,1]:
        t=door+s*1.82
        face([(t,1.79,6.31),(door,1.79,7.94),(door,-.2,7.94),(t,-.2,6.31)],roof)
        rod((t,1.79,6.31),(door,1.79,7.94),.088,white)
    prior=set(bm.verts)
    window(door,5.05,1.03,1.99)
    rotate(prior,0,0,1.64)
    bar(door,1.68,3.37,3.55,.18,.24,white)
d=1.65 if num==13 else 0
bar(door,d+.09,1.29,1.4,.22,2.52,'5f493e')
bar(door,d+.24,1.72,1.08,.085,1.26,'455260')
bar(door+.48,d+.36,1.07,.051,.081,.29,white)
bar(door,d+.71,2.81,2.74,1.57,.14,roof)
finish(name+'House','building')
bar(door,(d+1.42)/2,-.18,2.13,d+1.42,.59,stone)
def garage(t,y,b,depth,c,panels,top):
    bar(t,y-depth/2,.99,b,depth,3.04,c)
    for s in [-1,1]:
        bar(t+s*b*.204,y+.072,1.07,b*.4,.16,2.43,panels)
        bar(t+s*.15,y+.18,1.16,.047,.085,.29,iron)
        for dz in [.22,1.99]:bar(t+s*b*.39,y+.18,dz,.24,.08,.063,iron)
    if num==13:
        for j in range(18):
            bar(t,y+.012,.11+j*.133,b,.028,.012,'824f3b')
            for s in [-1,1]:bar(t+s*b*.5,y-depth/2,.11+j*.133,.028,depth,.012,'824f3b')
        for s in [-1,1]:
            for dx in [-.27,.27]:
                bar(t+s*(b/2+.03),y-depth*.5+dx*depth,1.31,.1,.91,1.12,panels)
                bar(t+s*(b/2+.09),y-depth*.5+dx*depth,1.31,.04,.74,.96,'3f505c')
        for j in range(29):
            dx=(j-14)*b/30
            height=(top-2.51)*(1-2*abs(dx)/b)
            bar(t+dx,y+.035,2.51+height/2,.029,.08,height,'526b76')
    for level in [y,y-depth]:
        face([(t-b/2,level,2.51),(t,level,top),(t+b/2,level,2.51)],panels)
    for s in [-1,1]:
        u=t+s*(b/2+.18)
        face([(u,y+.26,2.42),(t,y+.26,top),(t,y-depth-.19,top),(u,y-depth-.19,2.42)],'575758' if num==13 else '8e9497')
        rod((u,y+.26,2.42),(t,y+.26,top),.074,panels)
if num==13:
    for j in range(32):
        bar(13.53+j*.185,18.51,.64,.148,.085,1.79,'655343')
    for z in [.26,1.29]:bar(16.4,18.51,z,5.97,.151,.087,'574736')
    garage(11.16,18.55,4.55,6.23,'a07154','7293a0',3.82)
    for a,b in [(-2,2.45),(5.15,8.85)]:
        bar((a+b)/2,18.48,.21,b-a,.31,1.13,stone)
        bar((a+b)/2,18.48,1.35,b-a,.115,1.21,'50423d')
        for j in range(int((b-a)/.125)):bar(a+j*.125,18.55,1.35,.037,.061,1.19,'66544b')
        for t in [a,b]:
            bar(t,18.48,.91,.39,.39,2.44,white)
            for k in range(16):bar(t,18.48,.21+k*.116,.401,.401,.014,'acaaa3')
            rod((t,18.48,2.13),(t,18.48,2.37),.42,iron,.04,n=4)
elif num==15:
    garage(-.28,17.84,4.79,5.48,'aaa59b','a5a9ae',2.93)
    for j in range(10):
        bar(3.41,1.44+j*1.94,.46,.075,.082,1.93,iron)
    for z in [.21,1.28]:bar(3.41,10.17,z,.041,17.55,.048,iron)
    bar(3.41,10.17,-.08,.22,17.55,.56,stone)
else:
    garage(-17.2,4.26,4.06,6.44,'858c94','9099a0',3.07)
    for a,b in [(-14.9,6.04),(8.84,10.24)]:
        bar((a+b)/2,4.25,.44,b-a,.094,1.86,'805c54')
        n=round((b-a)/2.12)
        for j in range(n+1):bar(a+j*(b-a)/n,4.25,.51,.13,.142,2.09,iron)
finish(name+'Site','site')
export(f'{name}-{osm}.blend',name+'Kit')
