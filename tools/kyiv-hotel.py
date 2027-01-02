"""Hotel Kyiv, Torhova Square. Local +Y faces the square, in metres."""
import json
from math import atan2, cos, sin, pi, hypot
from mesh_kit import bm,slot_for,bar,rod,Matrix,Vector
from site_export import root,scene,finish,export

scene['osm']='107843310'
a=atan2(37.11,36)
def local(x,z):
    return ((x-670.61)*cos(a)+(z-106.565)*sin(a),(x-670.61)*sin(a)-(z-106.565)*cos(a))
verts,faces,slope,tone=json.loads((root/'maps/roof-data.js').read_text().split('=',1)[1])[scene['osm']]
rows=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
path=next(r[1] for r in rows if len(r)>4 and r[4]==107843310)
plan=[local(*map(float,s.split(','))) for s in path[1:].split()[:-1]]
cream='efe8d7'
ochre='d9b677'
blue='465460'
base='756f69'
def face(points,c):
    bm.faces.new([bm.verts.new(p) for p in points]).material_index=slot_for(c)

def rotate(prior,angle,x,y):
    matrix=Matrix.Rotation(angle,3,'Z')
    for v in set(bm.verts)-prior:v.co=matrix@v.co+Vector((x,y,0))

def window(x,z,w=1.38,h=1.91):
    bar(x,.046,z,w+.19,.11,h+.16,cream)
    bar(x,.111,z,w,.051,h,('51616b','4a5861','617078')[round(x*4+z)%3])
    bar(x,.151,z,.061,.05,h,cream)
    bar(x,.152,z+h*.22,w,.05,.065,cream)
    bar(x,.13,z-h/2-.078,w+.34,.33,.109,cream)

# Retain the courtyard recesses and the hipped roof of the mapped footprint.
for i,(x,y) in enumerate(plan):
    u,v=plan[(i+1)%len(plan)]
    length=hypot(u-x,v-y)
    before=set(bm.verts)
    for z,h,c in ((-.69,2.52,base),(6.05,10.96,ochre)):
        face([(0,0,z-h/2),(0,0,z+h/2),(length,0,z+h/2),(length,0,z-h/2)],c)
    for z,w,h,c in ((.56,.19,.12,'9a9287'),(4.05,.14,.12,'eee0c2'),(11.13,.32,.18,cream),
                    (11.39,.53,.2,cream),(11.62,.73,.23,blue)):
        bar(length/2,.016,z,length+w*.65,w,h,c)
    if i!=1:
        n=max(1,round(length/3.37))
        for j in range(n):
            t=length*(j+.5)/n
            for z in (2.31,5.91,9.43):window(t,z,1.22 if i!=2 else 1.4)
            if i==2 and j in (1,2,3,5,6):
                vs=set(bm.verts)
                bar(t,.57,1.21,1.84,1.34,.075,'465c71')
                for q in set(bm.verts)-vs:q.co.z-=(q.co.y-.57)*.44
                for k in range(-5,6):
                    rod((t+k*.16,0,1.51),(t+k*.16,1.23,.97),.019,'627b90',n=5)
                for k in (-1,1):rod((t+k*.84,.12,.43),(t+k*.84,1.13,.93),.034,'534d45',n=6)
        if i==2:
            rod((1,.215,4.52),(25,.215,4.52),.038,'b98340',n=7)
            for t in (6,14,20,22):rod((t,.215,4.52),(t,.215,5.05),.036,'b98340',n=7)
        if length>6:rod((.35,.17,.22),(.35,.17,11.44),.073,blue,n=7)
    rotate(before,atan2(v-y,u-x),x,y)
for indices in faces:
    f=bm.faces.new([bm.verts.new((*local(*verts[i][:2]),11.72+verts[i][2]*slope)) for i in indices])
    f.normal_update()
    if f.normal.z<0:f.normal_flip()
    f.material_index=slot_for('475b74')

# 2011 panorama. The projecting portico contains a glazed third floor.
for s in (-1,1):
    for j in range(7):
        x=s*(7.75+j*2.71)
        for h in (2.32,5.91,9.43):window(x,h,1.34)
        for h in (5.91,9.43):
            bar(x,.125,h+1.11,1.81,.23,.13,cream)
            for k in (-1,1):bar(x+.69*k,.136,h+.977,.17,.22,.21,'dfd6bf')
    rod((s*24.99,.19,.24),(s*24.99,.19,11.4),.077,blue,n=8)
    for j in range(12):bar(s*25.41,.054,.78+j*.26,.85,.14,.237,cream)
    for x in (2.26,3.54,4.7):
        window(s*x,5.7,.86,1.95)
    window(s*3.59,2.38,1.32,1.95)
    bar(s*3.59,.195,1,1.75,.28,.54,cream)
    for x in (2.04,5.78):
        t=s*x
        bar(t,1.43,4.13,.69,.74,7.23,cream)
        for z,w,h in ((.57,1,.21),(.75,.85,.15),(7.16,.83,.14),(7.36,.98,.25),(7.57,1.12,.18)):
            bar(t,1.43,z,w,w,h,cream)
        for k in (-1,0,1):bar(t+k*.218,1.825,7.36,.115,.14,.185,'d6cdb6')
    bar(s*3.26,1,13.04,7.04,2.55,.18,cream,s*.39)
    bar(s*3.26,1.11,13.24,7.19,2.82,.16,blue,s*.39)
    # Small attic dormers on each side of the pediment.
    bar(s*17.4,-2.36,12.95,1.81,1.72,1.27,cream)
    bar(s*17.4,-1.47,13.1,.59,.11,.73,blue)
    for k in (-1,1):bar(s*17.4+k*.51,-2.25,13.78,1.27,2.33,.12,blue,k*.49)
for t in (-.68,.68):window(t,5.7,1.15,1.95)
for z,w,h,c in ((7.72,12.97,.28,cream),(8.29,12.87,1.04,'e0d2b7'),(8.86,13.08,.14,cream),
                (10.91,13.2,.23,cream),(11.12,13.52,.17,blue)):
    bar(0,1,z,w,2.42,h,c)
bar(0,1,9.87,12.69,2.19,1.99,cream)
for j in range(-5,6):
    bar(j*1.14,2.11,9.88,1.016,.098,1.64,'697676')
    bar(j*1.14,2.18,10.22,1.02,.054,.074,cream)
for y in (2.14,-.27):
    tri=[(-6.48,y,11.18),(6.48,y,11.18),(0,y,14.01)]
    face(tri[::-1] if y>0 else tri,ochre)
for r,y,c in ((.76,2.18,cream),(.55,2.22,'a89172'),(.43,2.26,'465360')):
    rod((0,y-.06,12.39),(0,y+.045,12.39),r,c,n=24)
# Carved double doors and surround.
bar(0,.15,2.03,3.27,.36,3.39,cream)
bar(0,.341,1.96,2.63,.105,3.06,'593b27')
for s in (-1,1):
    for j in range(2):
        x=s*(.34+j*.58)
        bar(x,.416,2.41,.49,.068,1.74,'444a44')
        bar(x,.419,1.01,.5,.065,.69,'835d37')
    rod((s*.14,.506,1.33),(s*.14,.506,1.88),.035,'c89e59')
bar(0,2.245,8.29,12.48,.144,.99,'398754')
bar(0,2.34,8.54,4.39,.14,1.52,'398754')
rod((0,2.35,9.38),(0,2.52,9.38),.376,'914333',n=12)
# Relief around the entrance and the painted timber doors.
for s in (-1,1):
    for j in range(7):
        bar(s*1.482,.364,.69+j*.39,.25,.082,.36,'ddd4bf')
    for j in range(4):
        t=s*(.22+j*.294)
        bar(t,.462,3.012,.259,.033,.29,'96724e')
        for k in (-1,1):bar(t,.489,3.012,.033,.027,.337,'d0ad76',k*.67)
    for j in (0,1):
        t=s*(.34+j*.58)
        bar(t,.462,1.02,.424,.04,.58,'69432b')
        bar(t,.487,1.02,.33,.024,.48,'886343')
        bar(t,.469,2.77,.5,.067,.042,'9c7344')
    for j in range(-2,3):
        t=s*3.59+j*.297
        for k in (-1,1):bar(t,.359,1,.038,.038,.43,'fff4db',k*.78)
    for j in range(22):
        bar(s*(j+.45)*.278,2.283,13.89-j*.114,.145,.16,.128,cream)
for j in range(16):
    t=j*pi/8
    bar(.674*cos(t),2.265,12.39+.674*sin(t),.215,.125,.17,'f8efda',t)
bar(0,.42,3.65,3.5,.4,.15,cream)
bar(0,.59,3.97,.45,.35,.15,'605846')
bar(0,.59,3.848,.32,.28,.092,'e7c983')
# A narrow corner sign and facade service conduit seen from Kurbasa.
bar(22.36,.27,3.96,5.86,.23,.72,'4d7337')
# Plaque on the inner pier and the salon lightbox above the left window.
bar(2.04,1.82,2.14,.59,.075,.85,'32764a')
for h,w in ((2.34,.19),(2.18,.43),(2.06,.35)):
    bar(2.04,1.865,h,w,.02,.042,'d7bc79')
bar(3.59,.36,3.74,2.49,.22,.52,'285d39')
bar(3.59,.48,3.74,2.29,.033,.36,'479456')
for s in (-1,1):
    for t in (2.04,5.78):
        for j in (-1,0,1):
            x=s*t+j*.215
            rod((x,1.822,6.83),(x,1.869,7.1),.033,'d9d3c7',r2=.091,n=6)
    rod((s*3.59,.24,4.29),(s*3.86,1.54,5.29),.032,'54524c',n=6)
finish('kyivHotel','building')

for j in range(3):
    d=2.84-j*.31
    bar(0,d/2,.065*j-.092,12.9-j*.18,d,.444+j*.13,'8f8980')
    bar(0,d/2,.13*(j+1)-.023,12.95-j*.18,d+.05,.046,'b2aba0')
for s in (-1,1):
    bar(s*4.02,1.81,.43,3.98,.93,.1,base)
    for j in range(4):
        t=s*(8.1+4.41*j)
        bar(t,1.44,.023,4.4,2.85,.13,'a69f95')
    for j in range(2):
        x=s*(8.5+13*j)
        bar(x,1.31,.33,.74,.74,.7,'81766b')
        bar(x,1.31,.68,.82,.82,.09,'a89989')
        bar(x,1.31,.73,.66,.66,.03,'4e4636')
        for k in range(9):
            rod((x,1.31,.73),(x+.265*cos(2.4*k),1.31+.265*sin(2.4*k),1+.13*sin(k)),.098,'496039',r2=.15,n=6)
# Low retaining wall along the side street, estimated from panorama.
prior=set(bm.verts)
bar(14.5,2.22,.095,21,.36,.83,'6f655e')
for row in range(4):
    n=36+row%2
    for j in range(n):
        bar(4+(j+.5)*21/n,2.412,-.066+row*.16,21/n-.019,.055,.145,
            ('8d8276','716b61','968777','83756c')[(3*j+row)%4])
bar(14.5,2.22,.548,21.13,.495,.094,'a29888')
for j in (4,25):
    bar(j,1.24,.103,.38,2.18,.79,'81766b')
    bar(j,1.24,.544,.49,2.26,.105,'aa9e90')
x,y=plan[2]
rotate(prior,atan2(plan[3][1]-y,plan[3][0]-x),x,y)
finish('kyivApproach','site')
export('kyiv-hotel-107843310.blend','kyivHotelSite')
