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
from square_kit import window
from brick_courses import brickwork,horizontal_joint
def table(file,marker):
    return json.loads((root/file).read_text().split(marker,1)[1].splitlines()[0])
# Oblique views from Miniaila and Hrodzynskykh. Street elevations estimated.
num,door,depth,wall,roof,fence=table('maps/boulevard.js','const halOdd=')[str(osm)]
name='hal'+str(num)
start,step,h=(2 if num in (4,6,8,"Court") else 0),(1 if num==5 else -1),3.49
X,Z=points[start]
U,V=points[(start+step)%4]
a=atan2(V-Z,U-X)
def local(x,z):
    return ((x-X)*cos(a)+(z-Z)*sin(a),(x-X)*sin(a)-(z-Z)*cos(a))
plan=[local(*points[(start+step*j)%len(points)]) for j in range(len(points))]
assert all(y<0 for x,y in plan[2:]), "footprint extends into street"
w=plan[1][0]
white,iron,stone,green='f3eee6','434849','888279','324b41'
trim={"Court":"56726c",4:"6d4f42",6:"50565b",8:"f1e7d4",3:'f1e6d1',5:'ecd1b6',7:'8e7158',11:'f1e7d4',13:'e8e4d7',15:'b4afa1'}[num]
gable=num in (5,8,11)
rise=2.13 if num==8 else 2.48 if num==5 else 3.12
front={"Court":[4.18,6.42,8.69],4:[1.78,4.23,6.54],6:[1.62,4.14,6.65],8:[4.26,7.36],3:[1.88,8.16],5:[1.56,3.87,6.14],7:[4.11,7.65],11:[4.21,6.51,8.81],13:[1.69,4.13],15:[1.72,4.52,7.23]}
for i,(x,y) in enumerate(plan):
    u,v=plan[(i+1)%len(plan)]
    l=hypot(u-x,v-y)
    prior=set(bm.verts)
    for lo,hi,c in [(-1,.47,'786e61'),(.47,h,wall)]:
        face([(0,0,lo),(0,0,hi),(l,0,hi),(l,0,lo)],c)
    if num==5 and i in (0,2):brickwork(l,.51,20,'965338')
    if num==7:
        for j in range(10):horizontal_joint(l,.66+.26*j,'a69785',thickness=.019)
    if num==8:brickwork(l,.51,20,"9d6652")
    if num==13 and i%2==0:brickwork(l,.51,20,'96644c')
    if num==15:
        for j in range(19):horizontal_joint(l,.61+.144*j,'b7aa91')
    if gable and i%2==0:
        face([(0,0,h),(l*.5,0,h+rise),(l,0,h)],'926347' if num==5 else 'af7155')
        for j in range(1,39):
            ht=min(j,39-j)*rise/19.5
            bar(j*l/39,.023,h+ht/2,.033,.052,ht,'825644')
        if num==8:
            window(l/2,h+.93,1.09,1.06)
        else:
            window(l/2,h+1.15,1.3,1.58)
        for end in [0,l]:rod((end,.1,h),(l/2,.1,h+rise),.105,roof)
    bar(l/2,.055,h-.1,l+.29,.37,.2,trim)
    for t in [.17,l-.17]:bar(t,.046,h*.5,.34,.124,h,trim)
    bays=front[num] if i==0 else [l*.21,l*.5,l*.79] if i==2 and num==11 else [l*.24,l*.71]
    for t in bays:
        width={"Court":1.37,4:1.26,6:1.55,8:1.81,3:2.24,5:1.16,7:1.84,11:1.26,13:1.51,15:1.75}[num]
        window(t,1.77,width,1.69)
        if num=="Court":
            for s in (-1,1):
                bar(t+s*.777,.103,1.77,.135,.18,1.9,trim)
            bar(t,.128,2.77,1.84,.26,.115,trim)
            bar(t,.132,2.88,1.51,.22,.102,white)
            bar(t,.138,.81,1.81,.32,.107,trim)
        elif num==4:
            for s in (-1,1):
                bar(t+s*.71,.103,1.78,.11,.21,1.92,trim)
            bar(t,.146,2.77,1.63,.32,.11,trim)
            bar(t,.16,.91,1.65,.4,.12,stone)
        elif num==6:
            bar(t,.14,.91,1.88,.41,.098,trim)
            for s in (-1,1):bar(t+s*.81,.095,1.77,.091,.18,1.82,trim)
        elif num==8:
            for j in range(7):
                bar(t+(j-3)*.29,.081,2.77,.27,.15,.23,trim)
        elif num==5:
            bar(t,.08,2.74,1.62,.21,.17,trim)
            for s in [-1,1]:bar(t+s*.71,.081,1.84,.086,.173,1.85,trim)
        elif num==7:
            bar(t,.12,2.72,2.19,.25,.13,'876b55')
            for s in [-1,1]:bar(t+s*.46,.16,1.77,.04,.055,1.69,white)
        elif num==11:
            bar(t,.14,2.78,1.91,.24,.14,trim)
            for sign in [-1,1]:bar(t+sign*.82,.115,1.77,.16,.193,1.97,'7b5946')
        elif num==13:
            bar(t,.08,2.77,width+.42,.18,.17,trim)
            for z in (1.19,2.37):bar(t,.212,z,width,.045,.032,iron)
            for k in range(4):bar(t+(k-1.5)*.33,.2,1.77,.026,.038,1.69,iron)
        else:
            for sign in [-1,1]:bar(t+sign*.43,.154,1.77,.054,.06,1.69,white)
            bar(t,.18,2.79,2.28,.42,.12,'826a52')
    rotate(prior,atan2(v-y,u-x),x,y)
if gable:
    for s in (1,3):
        A,B,C,D=[plan[(j+s)%4] for j in range(4)]
        def apex(p,q):return ((p[0]+q[0])/2,(p[1]+q[1])/2,h+rise)
        face([(*A,h),apex(A,D),apex(B,C),(*B,h)],roof)
        rod((*A,h),(*B,h),.105,'68696b')
    rod(apex(plan[0],plan[1]),apex(plan[2],plan[3]),.104,roof)
else:
    verts,faces,pitch,_=table('maps/roof-data.js','=')[str(osm)]
    check_eaves(plan,verts,local)
    for indices in faces:
        face([(*local(*verts[k][:2]),h+verts[k][2]*({15:.84,7:.74,3:.51}.get(num,.6))) for k in indices[::-1]],roof)
bar(w*.32,-3.22,5.02,.46,.49,2.87,'885a48')
bar(w*.32,-3.22,6.51,.61,.63,.1,iron)
for t in [.26,w-.26]:
    rod((t,.23,.31),(t,.23,h-.14),.071,'827d76')
    rod((t,.23,.31),(t,.44,.21),.074,'827d76')
    rod((t,.23,h-.14),(t,.12,h-.02),.073,'827d76')
    for z in (.54,2.69):bar(t,.18,z,.19,.3,.054,iron)
if gable:
    # Form corrugations on the same roof planes as the existing sheets.
    for side in (1,3):
        A,B,C,D=[plan[(j+side)%4] for j in range(4)]
        u,v=apex(A,D),apex(B,C)
        count=round(hypot(B[0]-A[0],B[1]-A[1])/.32)
        for j in range(1,count):
            f=j/count
            rod((A[0]+f*(B[0]-A[0]),A[1]+f*(B[1]-A[1]),h),
                (u[0]+f*(v[0]-u[0]),u[1]+f*(v[1]-u[1]),h+rise),.028,roof,n=5)
else:
    rod((0,.19,h-.08),(w,.19,h-.08),.074,'8c8881')
    for j in range(int(w)):bar(j+.45,.15,h-.15,.063,.24,.15,iron)
bar(door,.07,1.32,1.49,.18,2.62,trim)
bar(door,.19,1.32,1.28,.116,2.44,'755446' if num==11 else '534b3e')
bar(door,.28,1.69,1.06,.08,1.24,'41505a')
bar(door+.5,.35,1.11,.052,.11,.31,white)
bar(door,.73,2.77,2.48,1.68,.14,roof)
for s in [-1,1]:rod((door+s*.95,.18,2.22),(door+s*.95,1.22,2.72),.048,iron)
finish(name+'House','building')
bar(door,.71,-.18,2.13,1.42,.59,stone)
sections=[(0,door-1.42),(door+1.42,w)] if num==3 else [(door+1.42,w) if door<3 else (0,door-1.42)]
for a,b in sections:
    length=b-a
    if num=="Court":
        for j in range(3):
            mid=a+(j+.5)*length/3
            bar(mid,depth,.56,length/3-.16,.091,1.82,fence)
            for k in range(9):
                bar(mid+(k-4)*length/30,depth+.065,.56,.043,.053,1.82,trim)
            bar(mid,depth,1.51,length/3-.1,.18,.093,iron)
        for j in range(4):
            t=a+length*j/3
            bar(t,depth,.76,.34,.34,2.24,'a15e48')
            bar(t,depth,1.94,.43,.43,.12,white)
            for k in range(10):bar(t,depth,.44+k*.147,.35,.35,.014,'bb947d')
    elif num==3:
        bar((a+b)/2,depth,.63,length,.09,1.83,fence)
        for k in range(18):bar(a+(k+.5)*length/18,depth+.065,.63,.043,.05,1.83,'8c8a83')
    elif num==4:
        bar((a+b)/2,depth,.46,length,.12,1.54,fence)
        for k in range(24):
            bar(a+(k+.5)*length/24,depth+.07,.51,.049,.05,1.59,trim)
    elif num==6:
        for j in range(9):bar((a+b)/2,depth,.08+j*.17,length,.085,.15,fence)
    elif num==8:
        bar((a+b)/2,depth,.31,length,.14,1.18,fence)
        for j in range(30):
            t=a+(j+.5)*length/30
            rod((t,depth,.84),(t,depth,1.64),.034,iron,n=5)
        bar((a+b)/2,depth,1.56,length,.08,.08,iron)
    elif num==5:
        for k in range(12):bar((a+b)/2,depth,.05+k*.13,length,.073,.109,fence)
    elif num==7:
        for k in range(33):bar(a+(k+.5)*length/33,depth,.59,.117,.072,1.81,fence)
        bar((a+b)/2,depth,1.54,length,.13,.09,iron)
    elif num==15:
        bar(length/2,depth,.58,length,.104,1.86,fence)
        for j in range(45):bar((j+.5)*length/45,depth+.065,.58,.046,.057,1.86,'526e78')
    elif num==13:
        for j in range(26):
            t=a+(j+.5)*length/26
            bar(t,depth,.56,.091,.084,1.75,fence)
            rod((t,depth,1.43),(t,depth,1.56),.065,iron,r2=.005,n=4)
    else:
        for j in range(41):
            bar(a+(j+.5)*length/41,depth,.65,.133,.067,1.88,fence if j%4 else '725c46')
    if num in (3,4,5,6,7,15):
        rail={3:1.55,4:1.31,5:1.54,6:1.5,7:1.49,15:1.52}[num]
        bar((a+b)/2,depth,rail,length,.16,.054,iron)
    for z in [.26,1.22]:bar((a+b)/2,depth-.069,z,length,.09,.09,iron)
    for j in range(0 if num=="Court" else 4):
        t=a+length*j/3
        bar(t,depth,.72,.24,.25,2.11,trim)
        bar(t,depth,1.81,.32,.33,.109,stone)
        if num in (8,11,13):rod((t,depth,1.86),(t,depth,2.01),.22,stone,.03,n=4)
    for t in [a+1,b-1]:
        bar(t,1.69,-.056,1.8,1.04,.21,'564636')
        for end in (-1,1):bar(t+end*.92,1.69,.012,.085,.96,.23,stone)
        for sign in [-1,1]:bar(t,1.69+sign*.52,.012,1.93,.085,.23,stone)
finish(name+'Site','site')
export(f'{name}-{osm}.blend',name+'Kit')
