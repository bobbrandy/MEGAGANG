import json,sys
from math import hypot,atan2,cos,sin,pi
from mesh_kit import bm,bar,rod
from site_export import root,scene,finish,export,check_eaves
from square_kit import face,rotate
from brick_courses import horizontal_joint
osm=int(sys.argv[1])
scene['osm']=str(osm)
rows=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
points=next(r[1] for r in rows if len(r)>4 and r[4]==osm)
points=[tuple(map(float,s.split(','))) for s in points[1:].split()[:-1]]
large=osm==284464250
num,start,h,wall,roof=(3,0,7.88,'a47760','605954') if large else (8,3,3.49,'b45d44','817e75')
name='gro'+str(num)
X,Z=points[start]
a=atan2(points[start-1][1]-Z,points[start-1][0]-X)
def local(x,z):
    return ((x-X)*cos(a)+(z-Z)*sin(a),(x-X)*sin(a)-(z-Z)*cos(a))
plan=[local(*points[(start-j)%len(points)]) for j in range(len(points))]
w=plan[1][0]
white,iron,stone,green='f3eee6','434849','888279','376747'
door=w/2 if large else 6.91
trim='ac9280' if large else white
def pane(t,z,c,height=2.04):
    bar(t,.063,z,1.39,.14,height+.22,trim)
    bar(t,.147,z,1.22,.058,height,c)
    bar(t,.19,z,1.07,.043,height-.15,'455663')
    bar(t,.22,z+.41,1.12,.05,.077,c)
    bar(t,.22,z-.24,.066,.052,height-.54,c)
    bar(t,.15,z-height/2-.07,1.55,.37,.11,c)
    bar(t,.11,z+height/2+.16,1.61,.26,.115,trim)
for i,(x,y) in enumerate(plan):
    u,v=plan[(i+1)%4]
    l=hypot(u-x,v-y)
    prior=set(bm.verts)
    for lo,hi,c in [(-1,.49,'695b53'),(.49,h,wall)]:
        face([(0,0,lo),(0,0,hi),(l,0,hi),(l,0,lo)],c)
    for z,b,d in [(h-.24,.21,.23),(h-.06,.16,.41),(.49,.08,.14)]:
        bar(l/2,.055,z,l+.14,d,b,trim)
    for t in [.24,l-.24]:
        bar(t,.045,h/2,.47,.19,h,trim)
    if i==0:
        for j in range(int(h*7)-5):
            horizontal_joint(l,.61+j*.142,'906753' if large else 'a35440')
        n=round(l/.35)
        for j in range(n):
            bar((j+.5)*l/n,.092,h-.42,.18,.19,.24,trim)
        if large:
            for s in [-1,1]:
                for off in [1.58,4.14]:
                    bar(door+s*off,.08,h/2,.34,.23,h,trim)
                for j in range(5):
                    t=door+s*(2.88+j*2.08)
                    pane(t,2.01,white)
                    pane(t,5.98,'644336' if (j+s)%3==0 else white)
                    bar(t,.041,4.03,1.48,.077,.67,'845e49')
                    bar(t,.088,4.03,1.34,.056,.53,'a77c63')
                    for z in (3.73,4.33):bar(t,.11,z,1.5,.092,.073,'cda884')
            pane(door,5.22,'613d32',3.24)
            bar(door,.79,2.94,3.17,1.69,.16,iron)
            bar(door+2,.36,3.14,.69,.45,.51,'adaeaa')
        else:
            for t in [1.94,4.39,11.44,14.32]:pane(t,1.73,'765045',1.72)
            bar(8,.63,1.51,4.9,1.39,3.82,'c9bba3')
            for j in range(20):bar(8,1.33,.36+j*.15,4.89,.025,.018,'948978')
            bar(8,.78,3.39,5.3,1.87,.15,iron)
            rod((9.95,1.53,2.47),(9.95,1.53,4.87),.093,'999993')
            for z in (2.68,3.36,4.63):rod((9.95,1.53,z),(9.95,1.53,z+.061),.12,'666969')
            rod((9.95,1.53,4.87),(9.95,1.53,5.01),.21,'737979',.018)
        d=.2 if large else 1.43
        for s in [-1,1]:
            bar(door+s*.434,d,1.26,.85,.23,2.34,'54312b' if large else '695042')
            bar(door+s*.43,d+.13,1.51,.65,.061,1.19,'633e34')
            bar(door+s*.13,d+.21,1.14,.04,.092,.29,'c8ad76')
        for t in [.54,l-.54]:rod((t,.24,.22),(t,.24,h-.13),.069,'877c71')
    else:
        n=int(l/3.55)
        for j in range(n):
            t=(j+.5)*l/n
            pane(t,1.87,white,1.75)
            if large:pane(t,5.87,white)
    rotate(prior,atan2(v-y,u-x),x,y)
verts,faces,pitch,_=json.loads((root/'maps/roof-data.js').read_text().split('=',1)[1])[str(osm)]
check_eaves(plan,verts,local)
for indices in faces:
    face([(*local(*verts[k][:2]),h+verts[k][2]*pitch) for k in indices[::-1]],roof)
bar(w*.57,-4.73,h+1,.7,.63,3.08,wall)
bar(w*.57,-4.73,h+2.55,.83,.76,.14,iron)
finish(name+'House','building')
depth=1.42 if large else 2.45
bar(door,depth/2,-.18,2.13,depth,.59,stone)
fence=3.12 if large else 4.12
paint='796c59' if large else '4d806a'
for a,b in [(0,door-1.42),(door+1.42,w)]:
    for z in [.26,1.07]:bar((a+b)/2,fence,z,b-a,.09,.08,paint)
    n=round((b-a)/.19)
    for j in range(n):
        bar(a+(j+.5)*(b-a)/n,fence,.55,.124,.056,1.49,paint)
    for t in [a,(a+b)/2,b]:bar(t,fence,.52,.15,.15,1.67,iron)
finish(name+'Site','site')
export(f'{name}-{osm}.blend',name+'Kit')
