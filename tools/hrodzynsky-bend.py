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
num={284291885:14,284464255:11}[osm]
loft=num==14
start,step=(2,-1) if loft else (3,1)
wall,roof,h,door=('bf6748','385d54',3.49,4.90) if loft else ('924e40','545353',3.49,8.1)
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
section=[(0,h),(.139,6.43),(.5,7.36),(.861,6.43),(1,h)]
def gable(l):
    face([(t*l,0,z) for t,z in section],'ce8a4c')
    for j in range(1,8):
        t=j/8
        top=6.43+.93*(1-abs(.5-t)/.361) if j not in (1,7) else 6.05
        bar(t*l,.012,(h+top)/2,.023,.025,top-h,'b9773d')
    for (t,z),(u,v) in zip(section,section[1:]):
        rod((t*l,.06,z),(u*l,.06,v),.112,'674b38')
    # The two outer panes taper with the pitch.
    bot,top=4.23,5.86
    xs=[-.24,-.144,-.048,.048,.144,.24]
    def pt(k,upper):
        t=xs[k]*(.695 if upper and k in [0,5] else 1)
        return (l*(.5+t),.089,top if upper else bot)
    for k in range(5):
        face([pt(k,0),pt(k,1),pt(k+1,1),pt(k+1,0)],'404c55' if k%2 else '4b5c69')
    for k in range(6):rod(pt(k,0),pt(k,1),.049,white)
    for side in [0,1]:rod(pt(0,side),pt(5,side),.068,white)
for i,(x,y) in enumerate(plan):
    u,v=plan[(i+1)%4]
    l=hypot(u-x,v-y)
    prior=set(bm.verts)
    end=loft and i%2
    for lo,hi,c in [(-1,.46,'756f68'),(.46,h,'aaa59c' if end else wall)]:
        face([(0,0,lo),(0,0,hi),(l,0,hi),(l,0,lo)],c)
    if end:
        for j in range(10):
            bar(l/2,.01,.46+j*.302,l,.023,.019,'88857c')
            for k in range(11):
                bar(.31+k*.785+(j%2)*.39,.01,.61+j*.302,.016,.023,.28,'918e84')
        gable(l)
    else:
        bar(l/2,.07,h-.11,l+.28,.42,.18,white)
        for t in [.14,l-.14]:
            bar(t,.076,1.77,.27,.19,3.54,white)
        if i:
            for j in range(3):window(l*(j+.5)/3,1.74,1.25,1.53)
        elif loft:
            for t in [1.94,7.86]:
                bar(t,.066,1.54,2.96,.14,3.06,'8d4a36')
                for j in range(18):bar(t,.168,.13+j*.164,2.82,.092,.146,'ba563c')
                bar(t,.21,3.12,3.26,.51,.12,white)
        else:
            for t in [5.61,10.38,13.54]:window(t,1.68,1.36,1.66)
            bar(2.12,.07,1.32,3.18,.19,2.9,'ede7dc')
            for s in [-1,1]:
                bar(2.12+s*.739,.203,1.28,1.46,.12,2.63,'713c37')
            bar(7.84,.58,2.83,6.95,1.33,.16,'728075')
            for t in [4.56,11.12]:rod((t,1.16,.04),(t,1.16,2.84),.038,iron)
            for t in (4.56,11.12):
                rod((t,1.16,2.25),(t,.56,2.81),.043,iron)
                bar(t,1.16,.12,.17,.17,.24,iron)
    rotate(prior,atan2(v-y,u-x),x,y)
if loft:
    rod((0,.17,h),(w,.17,h),.08,white)
    rod((.16,.17,h),(.16,.32,h-.23),.065,white)
    rod((.16,.32,h-.23),(.16,.32,.27),.065,white)
bar(door,.13,1.29,1.4,.28,2.58,'513d35')
bar(door,.29,1.66,1.05,.069,1.34,'3d4c55')
bar(door+.48,.35,1.09,.054,.084,.29,white)
if loft:
    def at(i,t,z):
        x,y=plan[i]
        u,v=plan[3-i]
        return (x*(1-t)+u*t,y*(1-t)+v*t,z)
    for (t,z),(u,v) in zip(section,section[1:]):
        face([at(0,t,z),at(0,u,v),at(1,u,v),at(1,t,z)],roof)
        for j in range(20):
            def rib(q,r):
                return tuple(a+(b-a)*j/20 for a,b in zip(at(0,q,r),at(1,q,r)))
            rod(rib(t,z),rib(u,v),.025,'52776a',n=5)
else:
    verts,faces,pitch,_=json.loads((root/'maps/roof-data.js').read_text().split('=',1)[1])[str(osm)]
    check_eaves(plan,verts,local)
    for indices in faces:
        face([(*local(*verts[k][:2]),h+verts[k][2]*pitch) for k in indices[::-1]],roof)
    bar(5.42,-4.58,5.62,.65,.61,2.11,'835c4a')
    bar(5.42,-4.58,6.7,.78,.74,.13,iron)
finish(name+'House','building')
bar(door,.71,-.18,2.13,1.42,.59,stone)
if loft:
    for j in range(57):
        bar(w+1.16,3.51-j*.21,.65,.079,.186,1.88,'504a40' if j%3 else '594e43')
    for z in [.26,1.19]:bar(w+1.1,-2.36,z,.07,12,.07,iron)
    for t in [0,w]:
        bar(t,3.46,.62,.34,.34,2.18,'bb6444')
        bar(t,3.46,1.73,.46,.46,.11,white)
else:
    for a,b in [(0,door-1.42),(door+1.42,w)]:
        bar((a+b)/2,2.16,.66,b-a,.071,2.11,green)
        bar((a+b)/2,2.16,1.74,b-a,.14,.069,white)
        for j in range(round((b-a)/.148)):
            bar(a+.06+j*.148,2.21,.66,.042,.063,2.09,'3e5a50')
        for t in [a,b]:bar(t,2.16,.69,.129,.15,2.22,iron)
finish(name+'Site','site')
export(f'{name}-{osm}.blend',name+'Kit')
