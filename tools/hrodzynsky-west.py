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
num={284303712:16,284303749:18}[osm]
corner=num==16
start,step=(1,1) if corner else (3,-1)
wall,roof,h,door=('ab5944','545253',3.49,2) if corner else ('c69a72','ac3730',3.49,1.44)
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
def brickwork(l,z,rows,tone):
    # Only the outward mortar surface is visible. Keep vertical joints
    # inside each course so there are no coplanar overlaps.
    def strip(x,u,lo,hi):
        face([(x,.014,lo),(x,.014,hi),(u,.014,hi),(u,.014,lo)],tone)
    for j in range(rows):
        bottom=z+j*.144
        strip(0,l,bottom-.0065,bottom+.0065)
        for k in range(int(l/.49)):
            x=.1+.49*k+.24*(j%2)
            strip(x-.008,x+.008,bottom+.007,bottom+.137)
for i,(x,y) in enumerate(plan):
    u,v=plan[(i+1)%4]
    l=hypot(u-x,v-y)
    prior=set(bm.verts)
    for lo,hi,c in [(-1,.51,'70665e'),(.51,h,wall)]:
        face([(0,0,lo),(0,0,hi),(l,0,hi),(l,0,lo)],c)
    if i<2:brickwork(l,.51,20,'965039' if corner else 'aa805d')
    for t in [.14,l-.14]:
        for j in range(7):bar(t,.034,.74+.395*j,.36,.1,.181,'ba7258' if corner else 'b88965')
    if not corner and i%2:
        face([(0,0,h),(l/2,0,6.98),(l,0,h)],'afb0ad')
        for s in [-1,1]:
            rod((l*.5,.12,6.98),(l*.5+s*(l*.5+.2),.12,h-.12),.123,white)
        window(l*.5,4.87,1.64,1.58)
        window(l*.5-2.24,4.44,1.08,1.06)
        bar(l*.5+2.18,.06,4.41,1.91,.132,1.21,'a06136')
        for j in range(8):bar(l*.5+1.36+j*.23,.143,4.41,.039,.045,1.21,'81512c')
    else:
        bar(l/2,.06,h-.1,l+.32,.37,.19,'705549')
    if i==0:
        bays=[4.77,7.44,10.17] if corner else [4.23,8.35]
    elif not corner and i==1:bays=[l*.5]
    else:bays=[l*.21,l*.5,l*.79]
    for t in bays:
        window(t,1.75,1.39,1.64)
        bar(t,.187,1.75,.066,.059,1.61,white)
        bar(t,.19,2.14,1.3,.05,.058,white)
    rotate(prior,atan2(v-y,u-x),x,y)
bar(door,.12,1.27,1.4,.28,2.55,'553c33')
bar(door,.28,1.64,1.09,.064,1.25,'405566')
bar(door+.48,.35,1.14,.051,.07,.29,white)
bar(door,.68,2.72,2.36,1.52,.14,'76695d')
if corner:
    verts,faces,pitch,_=json.loads((root/'maps/roof-data.js').read_text().split('=',1)[1])[str(osm)]
    check_eaves(plan,verts,local)
    for indices in faces:
        face([(*local(*verts[k][:2]),h+verts[k][2]*pitch) for k in indices[::-1]],roof)
    bar(5,-4,5.51,.59,.63,2.68,'955745')
else:
    for s in (0,2):
        A,B,C,D=[plan[(j+s)%4] for j in range(4)]
        def peak(p,q):return ((p[0]+q[0])/2,(p[1]+q[1])/2,6.98)
        face([(*A,h),peak(A,D),peak(B,C),(*B,h)],roof)
        for j in range(55):
            t=j/55
            rod((A[0]*(1-t)+B[0]*t,A[1]*(1-t)+B[1]*t,h),tuple(a*(1-t)+b*t for a,b in zip(peak(A,D),peak(B,C))),.022,'c34135',n=5)
finish(name+'House','building')
bar(door,.71,-.18,2.13,1.42,.59,stone)
if corner:
    # Separate attic structure between the two mapped footprints.
    bar(18.9,.61,1.13,4.8,6.82,3.54,'bc7852')
    for j in range(18):bar(18.9,4.024,.23+j*.145,4.8,.019,.012,'955f43')
    bar(18.9,4.14,1.09,1.19,.25,2.31,'654533')
    profile=[(16.5,2.9),(17.04,5.26),(18.9,6.34),(20.76,5.26),(21.3,2.9)]
    for y in [4.02,-2.8]:
        face([(x,y,z) for x,z in profile],'cf9265')
    for (x,z),(u,v) in zip(profile,profile[1:]):
        face([(x,4.19,z),(x,-2.93,z),(u,-2.93,v),(u,4.19,v)],'4a4b4c')
        for j in range(40):
            y=4.18-j*.18
            rod((x,y,z),(u,y,v),.036,'626365',n=5)
    bar(18.9,4.08,4.29,1.17,.142,1.5,'927d65')
    bar(18.9,4.19,4.29,1,.093,1.34,'7f8a91')
    bar(18.9,4.25,4.29,.061,.055,1.37,iron)
    for a,b in [(-.6,.59),(3.41,17.42),(20.36,23.1)]:
        count=round((b-a)/.168)
        for j in range(count):
            bar(a+(j+.5)*(b-a)/count,6,.58,(b-a)/count*.87,.071,1.86,'766451' if j%3 else '685848')
        for z in [.26,1.32]:bar((a+b)/2,6,z,b-a,.136,.092,'594c43')
else:
    # Curved steel strips in the patterned street fence.
    for j in range(21):
        t=3.09+.36*j
        for k in range(6):
            z=.18+k*.23
            for s in [-1,1]:rod((t,3.03,z+.22),(t+s*.18,3.03,z),.026,'809273',n=4)
        bar(t,3.03,.76,.035,.057,1.54,'708569')
    for z in [.05,1.57]:bar(6.7,3.03,z,7.65,.09,.08,'77846a')
    for t in [2.91,6.7,10.49]:bar(t,3.03,.66,.099,.12,1.95,green)
    for j in range(18):bar(-.16-j*.179,3.03,.66,.168,.065,1.93,'4e865e')
    # Two distinct garage bays beyond the low patterned fence.
    for t,b,d,z,c in [(16.18,3.54,2.38,2.52,'76392e'),(20.13,4.36,2.77,2.94,'a74838')]:
        bar(t,d-2.95,z/2-.24,b,5.9,z+.48,'b27558')
        for j in range(1,round(z/.15)):bar(t,d+.008,.15*j,b,.02,.014,'97624a')
        for s in [-1,1]:
            bar(t+s*(b-.71)/4,d+.061,(z-.36)/2,(b-.76)/2,.106,z-.29,c)
            bar(t+s*.12,d+.16,1.1,.051,.089,.22,iron)
        bar(t,d+.06,1.12,b-.77,.14,.064,'73382f')
        bar(t,d-2.95,z+.07,b+.06,6.43,.14,'524f50')
        for j in range(22):bar(t+(j-10.5)*b/22,d-2.95,z+.156,.068,6.43,.059,'666361')
    for j in range(19):bar(10.68+j*.194,2.99,.53,.127,.072,1.63,'8f795c')
    for z in [.21,1.1]:bar(12.43,2.93,z,3.78,.09,.08,iron)
finish(name+'Site','site')
export(f'{name}-{osm}.blend',name+'Kit')
