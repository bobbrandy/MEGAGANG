"""Western row on Nebesnoi Sotni. Run separately for 62, 64 and 66."""
import json,sys
from math import hypot,atan2,cos,sin,pi
from mesh_kit import bm,bar,rod,slot_for
from site_export import root,scene,finish,export,check_eaves
from square_kit import face,rotate
num=sys.argv[1]
osm={"62":288204931,"64":288204929,"66":288204928}[num]
scene['osm']=str(osm)
rows=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
points=next(r[1] for r in rows if len(r)>4 and r[4]==osm)
points=[tuple(map(float,s.split(','))) for s in points[1:].split()[:-1]]
X,Z=points[2]
a=atan2(points[1][1]-Z,points[1][0]-X)
def local(x,z):
    return ((x-X)*cos(a)+(z-Z)*sin(a),(x-X)*sin(a)-(z-Z)*cos(a))
plan=[local(*points[(2-j)%len(points)]) for j in range(len(points))]
w=plan[1][0]
h,entry,paint,metal={'62':(3.47,1.98,'ded391','776961'),
                     '64':(3.34,6.38,'e7e2d4','736c62'),
                     '66':(3.59,8.35,'b46e48','65655b')}[num]
cream='e5e0d2'
timber='624237'
glass='44505b'
green='38634f' if num=='64' else '556352'
def window(t,b,front):
    trim=cream if num!='66' else '7e5a44'
    bar(t,.08,1.88,b+.2,.19,1.67,trim)
    bar(t,.19,1.88,b,.065,1.48,'7f413a' if num=='64' and front else glass)
    bar(t,.244,1.88,.053,.064,1.5,trim)
    bar(t,.243,2.24,b,.064,.046,trim)
    bar(t,.13,1.02,b+.36,.34,.095,'aca399')
    if front and num=='62':
        for j in range(6):bar(t+b*(j/5-.5),.31,1.88,.026,.041,1.53,'bfc0b6')
        for z in [1.32,1.84,2.45]:bar(t,.316,z,b,.045,.032,'bfc0b6')
    if front and num=='64':
        for k in (-1,1):
            bar(t+k*.51,.234,1.88,.085,.097,1.62,cream)
        for k in range(-3,4):bar(t+k*.124,.235,1.88,.019,.027,1.39,'643730')
    if front and num=='62':
        bar(t,.19,2.72,b+.26,.33,.09,'c1b697')
        for s in (-1,1):bar(t+s*b*.41,.24,1.12,.085,.34,.102,'a79c8c')
    if front and num=='66':
        for j in range(-3,4):bar(t+j*.21,.143,2.81-.009*j*j,.203,.22,.187,'c88055')
def door(t):
    bar(t,.058,1.29,1.34,.235,2.42,'473633')
    for j in range(8):bar(t+(j-3.5)*.142,.19,1.28,.136,.092,2.26,timber)
    for z in [.54,1.96]:bar(t,.25,z,1.13,.061,.092,'765044')
    bar(t+.42,.305,1.24,.044,.107,.28,'b0a081')
for i,(x,y) in enumerate(plan):
    u,v=plan[(i+1)%len(plan)]
    l=hypot(u-x,v-y)
    prior=set(bm.verts)
    for low,high,c in [(-2,.41,'886854'),(.41,h,cream if i and num=='62' else paint)]:
        face([(0,0,low),(0,0,high),(l,0,high),(l,0,low)],c)
    bar(l/2,.01,h-.095,l+.19,.41,.19,'d1d0c4')
    bar(l/2,.01,h,l+.27,.49,.077,metal)
    if i==0:
        if num=='66':
            for j in range(30):bar(l/2,.009,.49+j*.099,l,.028,.008,'d59a70')
        door(entry)
        plate={'62':4.64,'64':7.45,'66':9.55}[num]
        bar(plate,.043,2.4,.554,.098,.342,'314052')
        for t in {'62':[.65,3.41,6.38,8.62],'64':[1.25,4.52,8.26],'66':[1.38,3.79,6.11]}[num]:
            window(t,.83 if num=='62' else 1.07,True)
        if num=='64':
            face([(3.12,.01,3.12),(entry,.01,4.75),(9.64,.01,3.12)],timber)
            for j in range(-14,15):
                height=1.51-.103*abs(j)
                bar(entry+j*.215,.27,3.22+height/2,.204,.065,height,'814637' if j%2 else '713e34')
            for s in [-1,1]:
                t=entry+s*3.43
                pts=[(t,.52,3.12),(entry,.52,4.81),(entry,-3.39,4.81),(t,-3.39,3.12)]
                face(pts if s>0 else pts[::-1],metal)
                rod((t,.53,3.11),(entry,.53,4.8),.079,'413832',n=5)
        if num=='66':
            for j in range(12):bar(entry-.92+j*.168,.69,2.718,.036,1.34,.038,'83503e')
            bar(entry,1.334,2.612,2.08,.109,.183,'90533b')
        if num!='62':
            bar(entry,.64,2.66,1.98,1.43,.101,'51352c')
            for s in [-1,1]:rod((entry+s*.79,.19,2.11),(entry+s*.79,1.22,2.62),.041,timber,n=5)
        rod((.14,.287,.31),(.14,.287,h),.063,'958e82',n=6)
    elif l>5 and (num!='62' or i==2):
        n=int(l/3.9)
        for k in range(n):window(l*(k+.5)/n,1.01,False)
    rotate(prior,atan2(v-y,u-x),x,y)
verts,faces,pitch,_=json.loads((root/'maps/roof-data.js').read_text().split('=',1)[1])[str(osm)]
check_eaves(plan,verts,local)
for indices in faces:
    f=bm.faces.new([bm.verts.new((*local(*verts[i][:2]),h+verts[i][2]*pitch)) for i in indices])
    f.normal_update()
    if f.normal.z<0:f.normal_flip()
    f.material_index=slot_for(metal)
if num=='62':
    bar(3.85,-3.81,5.08,.44,.58,1.71,'a0684c')
    bar(3.85,-3.81,5.96,.55,.69,.1,'865747')
finish('sotni'+num+'House','building')
for k in range(2):bar(entry,.55+k*.43,.057,1.61,.425,.114,'9c9285')
if num=='62':
    for k in range(6):
        bar(entry,1.27+.46*k,-.045,1.31,.45,.144,'918779')
    for t in (4.39,7.66):
        bar(t,1.92,-.059,2.66,2.75,.15,'826d4b')
        for j in range(13):
            bar(t+1.12*cos(j*4),1.92+1.2*sin(j*6),.084,.34,.41,.195+.11*sin(j),'757043')
else:
    for start,end in [(-.32,entry-.99),(entry+.99,w+.36)]:
        l=end-start
        for z in (.27,.95):bar((start+end)/2,3.07,z,l,.083,.086,green)
        for k in range(round(l/.178)):
            t=start+l*(k+.5)/round(l/.178)
            bar(t,3.14,.57,.119,.074,1.24+.07*sin(5*k),green if k%4 else '486554')
        n=1+int(l/2.5)
        for j in range(n+1):bar(start+l*j/n,3.05,.59,.117,.127,1.38,'4a5141')
    for j in range(7):
        bar(entry,1.27+j*.466,-.049,1.57,.46,.164,'938876' if j%2 else 'a29681')
    for t in (1.45,3.37):
        for j in range(7):bar(t+.62*cos(j),1.88+.34*sin(j),.25,.55,.56,.58+.23*sin(j*4),'616138')
finish('sotni'+num+'Site','site')
export(f'sotni-{num}-{osm}.blend','sotni'+num+'Kit')
