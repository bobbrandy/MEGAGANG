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
num,door,depth,wall,roof,fence,_=table('maps/boulevard.js','const minNorth=')[str(osm)]
name='min'+str(num)
start,step=(0,-1) if num==5 else (2 if num%2==0 else 0,1)
h=6.26 if num==6 else 3.49
X,Z=points[start]
U,V=points[(start+step)%4]
a=atan2(V-Z,U-X)
def local(x,z):
    return ((x-X)*cos(a)+(z-Z)*sin(a),(x-X)*sin(a)-(z-Z)*cos(a))
plan=[local(*points[(start+step*j)%4]) for j in range(4)]
assert all(y<0 for x,y in plan[2:]), "footprint extends into street"
w=plan[1][0]
white,iron,stone,green='f3eee6','434849','888279','324b41'
trim={4:'e9d8c4',5:'827567',6:white,7:'efe5ce',8:'eae7d5',9:'eeeada'}[num]
gable=num in (5,6,8,9)
rise={5:1.75,6:2.06,8:2.31,9:2.59}.get(num)
front={4:[1.54,4.63],5:[1.45,3.98],6:[1.36,4.16],7:[3.94,6.18],8:[4.28,6.58,8.92],9:[4.25,7.53]}
for i,(x,y) in enumerate(plan):
    u,v=plan[(i+1)%4]
    l=hypot(u-x,v-y)
    prior=set(bm.verts)
    for lo,hi,c in [(-1,.47,'786e61'),(.47,h,wall)]:
        face([(0,0,lo),(0,0,hi),(l,0,hi),(l,0,lo)],c)
    if num==6:
        if i in (0,1):brickwork(l,.51,39,'948d86')
        else:
            for j in range(39):horizontal_joint(l,.51+j*.144,'a7a29c')
    elif num in (7,9) and i==0:brickwork(l,.51,20,'944f3b' if num==9 else 'ae6a52')
    if gable and i%2==0:
        color={5:'96765c',6:wall,8:'51734d',9:'626d79'}[num]
        face([(0,0,h),(l*.5,0,h+rise),(l,0,h)],color)
        if num!=6:
            for j in range(1,40):
                ht=min(j,40-j)*rise/20
                bar(j*l/40,.023,h+ht/2,.033,.052,ht,'444c58' if num==9 else '605d47')
            window(l/2,h+.79,.82,.86)
        else:
            for j in range(1,14):
                dx=j*.144*l/(2*rise)
                z=h+j*.144
                face([(dx,.012,z),(dx,.012,z+.013),(l-dx,.012,z+.013),(l-dx,.012,z)],'948d86')
        for end in [0,l]:rod((end,.1,h),(l/2,.1,h+rise),.105,roof)
    bar(l/2,.055,h-.1,l+.29,.37,.2,trim)
    if num!=6:
        for t in [.17,l-.17]:bar(t,.046,h*.5,.34,.124,h,trim)
    if num==9 and not i:
        for j in range(29):bar((j+.5)*l/29,.096,h-.24,.16,.18,.12,white)
    for level in range(2 if num==6 else 1):
        bays=([1.54,4.04,7.61] if level else front[num]) if not i else [l*.23,l*.74]
        for t in bays:
            width=2.16 if num==6 and not level and t==4.16 else 1.16 if num in (8,9) else 1.41
            z=1.77+level*3.1
            window(t,z,width,1.53 if num!=9 else 1.87)
            if num in (7,8,9):
                bar(t,.08,2.83,width+.46,.17,.15,trim)
                for side in [-1,1]:bar(t+side*(width/2+.116),.081,1.8,.12,.17,1.98,trim)
            if num==9 and not i:
                for j in range(5):bar(t+(j-2)*.22,.21,z,.023,.032,1.85,iron)
                for b in [1.13,2.41]:bar(t,.21,b,width,.032,.026,iron)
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
        face([(*local(*verts[k][:2]),h+verts[k][2]*(.84 if num==7 else .6)) for k in indices[::-1]],roof)
if num!=6:
    bar(w*.36,-3.73,5.08,.46,.49,2.96,'885a48')
    bar(w*.36,-3.73,6.59,.61,.63,.1,iron)
for t in [.26,w-.26]:
    rod((t,.23,.31),(t,.23,h-.14),.071,'827d76')
    rod((t,.23,.31),(t,.44,.21),.074,'827d76')
    for z in (.54,h-1):bar(t,.18,z,.19,.3,.054,white if num==6 else iron)
    rod((t,.23,h-.14),(t,.1,h),.071,'827d76')
if num==6:
    line=[(.54,.42,.14),(.54,.42,2.29),(2.31,.42,2.29),(2.31,.42,.14)]
    for p,q in zip(line,line[1:]):rod(p,q,.038,'bc902b')
    for t in (.54,2.31):rod((t,0,.68),(t,.42,.68),.03,iron)
elif num==8:
    for s in (-1,1):
        rod((w/2,.17,h+rise),(w/2+s*w/2,.17,h),.064,'a19061')
elif num==9:
    bar(w/2,.151,h-.14,w,.17,.078,white)
    for t in (.29,w-.29):
        for j in range(6):bar(t,.102,.68+j*.445,.56 if j%2 else .41,.14,.22,white)
elif num==7:
    for z in (6.28,6.42):bar(w*.36,-3.73,z,.55,.57,.084,'ac8062')
elif num==5:
    for s in (-1,1):rod((w/2,.17,h+rise),(w/2+s*w/2,.17,h),.057,trim)
elif num==4:
    for t in front[num]:bar(t,.195,.94,1.73,.42,.081,trim)
bar(door,.07,1.32,1.49,.18,2.62,trim)
bar(door,.19,1.32,1.28,.116,2.44,'755446' if num in (5,8,9) else '534b3e')
bar(door,.28,1.69,1.06,.08,1.24,'41505a')
bar(door+.5,.35,1.11,.052,.11,.31,white)
bar(door,.73,2.77,2.48,1.68,.14,roof)
for s in [-1,1]:rod((door+s*.95,.18,2.22),(door+s*.95,1.22,2.72),.048,iron)
finish(name+'House','building')
bar(door,.71,-.18,2.13,1.42,.59,stone)
a,b=(door+1.42,w) if door<3 else (0,door-1.42)
length=b-a
if num in (6,7):
    bar((a+b)/2,depth,.63,length,.09,1.79,fence)
    if num==6:
        for j in range(19):
            t=a+length*j/18
            bar(t,depth,1.78,.036,.045,.57,white)
        for t in (a,b):rod((t,depth,2.06),((a+b)/2,depth,1.6),.033,white)
    else:
        for j in range(35):bar(a+j*length/35,depth+.059,1.36,.038,.043,.6,green)
else:
    count=round(length/.147)
    for j in range(count):
        bar(a+(j+.5)*length/count,depth,.68,length/count*(.48 if num==8 else .85),.055,1.88,fence)
    for z in [.26,1.22]:bar((a+b)/2,depth-.069,z,length,.09,.09,iron)
for j in range(4):
    t=a+length*j/3
    if num==8:
        bar(t,depth,.77,.44,.44,2.09,'ddd9cb')
        for k in range(11):bar(t,depth,.26+.14*k,.454,.454,.016,'94958f')
        bar(t,depth,1.85,.54,.54,.096,'a5a59d')
        continue
    if num in (4,5,7):bar(t,depth,1.8,.19,.2,.08,stone)
    if num==9 and j in [0,3]:
        bar(t,depth,.81,.39,.39,2.31,'b45f41')
        for k in range(14):bar(t,depth,.22+k*.119,.401,.401,.014,'d4b28d')
        rod((t,depth,1.96),(t,depth,2.18),.34,stone,r2=.091,n=4)
        rod((t,depth,2.18),(t,depth,2.41),.13,stone)
    else:bar(t,depth,.73,.11,.14,2.06,white if num in (6,7) else iron)
for t in [a+1,b-1]:
    bar(t,1.64,-.075,1.46,1.04,.22,'554b3b')
    for s in [-1,1]:bar(t,1.64+s*.52,.012,1.55,.085,.23,stone)
if num==7:
    # Oblique panorama, 2011. Ridge parallel to street, dimensions estimated.
    left,right=-10.56,-4.24
    center=(left+right)/2
    length=right-left
    bar(center,.8,-.13,length+.16,3.8,.56,'767269')
    bar(center,.8,1.22,length,3.66,2.2,'395b40')
    for j in range(24):
        bar(left+.13+j*.263,2.645,1.24,.028,.04,2.16,'334f38')
    for x,sign in [(left,-1),(right,1)]:
        triangle=[(x,-1.03,2.32),(x,2.63,2.32),(x,.8,3.29)]
        face(triangle[::sign],'476642')
        bar(x,.8,2.31,.087,3.7,.105,'395538')
        for y in [-1.03,2.63]:bar(x,y,1.23,.093,.092,2.34,'304e38')
    for s in [-1,1]:
        y=.8+2*s
        panel=[(left-.17,.8,3.29),(right+.17,.8,3.29),(right+.17,y,2.23),(left-.17,y,2.23)]
        face(panel[::s],'838586')
        bar(center,y,2.21,length+.38,.083,.11,'555958')
        for j in range(13):
            x=left-.17+j*(length+.34)/12
            rod((x,.8,3.3),(x,y,2.24),.029,'62696b',n=5)
    rod((left-.2,.8,3.31),(right+.2,.8,3.31),.075,'525b59')
    # Estimated yard access. The panorama does not show the back.
    bar(-5.64,-1.08,1.14,1.41,.12,2.25,'2c4136')
    bar(-5.64,-1.156,1.14,1.21,.05,2.05,'53735a')
    for z in [.31,1.91]:
        bar(-5.64,-1.2,z,1.21,.055,.091,'374d3c')
        bar(-6.07,-1.24,z,.34,.033,.061,iron)
    bar(-5.17,-1.24,1.06,.07,.092,.23,iron)
    bar(-5.64,-1.26,.014,1.68,.54,.24,stone)
    # Gate next to the green gable. Leave the existing walk to the porch open.
    for t in [-4.24,-.38]:
        bar(t,depth,.82,.16,.17,2.26,'cccac2')
        bar(t,depth,1.97,.2,.2,.09,stone)
    for t in [-3.26,-1.36]:
        bar(t,depth,.69,1.87,.095,1.94,'3e7464')
        bar(t,depth+.057,1.59,1.87,.041,.45,'395949')
        for z in [.14,1.36,1.82]:bar(t,depth+.087,z,1.9,.05,.052,green)
        for k in range(9):bar(t+(k-4)*.205,depth+.054,.74,.018,.02,1.18,'346854')
    bar(-2.31,depth+.11,.86,.21,.057,.086,iron)
    bar(-4.24,3.07,.75,.084,.88,1.98,'3f6344')
finish(name+'Site','site')
export(f'{name}-{osm}.blend',name+'Kit')
