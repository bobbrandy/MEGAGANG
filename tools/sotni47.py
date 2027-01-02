import json
from math import hypot,atan2,cos,sin
from mesh_kit import bm,bar,rod
from site_export import root,scene,finish,export,check_eaves
from square_kit import face,rotate
osm=284275895
scene['osm']=str(osm)
rows=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
points=next(r[1] for r in rows if len(r)>4 and r[4]==osm)
points=[tuple(map(float,s.split(','))) for s in points[1:].split()[:-1]]
X,Z=points[0]
a=atan2(points[1][1]-Z,points[1][0]-X)
def local(x,z):
    return ((x-X)*cos(a)+(z-Z)*sin(a),(x-X)*sin(a)-(z-Z)*cos(a))
plan=[local(*p) for p in points]
white,wood,brick,metal,grey='efece5','644437','aa6551','706f70','8b8380'
h=3.63
def window(t,b,y=0,c=white,n=2):
    bar(t,y+.064,1.87,b+.15,.155,1.91,c)
    bar(t,y+.151,1.87,b,.064,1.74,'445361')
    for j in range(1,n):bar(t+b*(j/n-.5),y+.21,1.87,.063,.078,1.74,c)
    if n>2:bar(t,y+.214,2.25,b,.085,.064,c)
    bar(t,y+.155,.854,b+.36,.34,.1,white)
def entry(t,y):
    bar(t,y+.084,1.33,1.47,.19,2.53,'e5d6be')
    bar(t,y+.211,1.31,1.27,.14,2.32,wood)
    for s in [-1,1]:
        bar(t+s*.3,y+.3,1.83,.48,.061,.9,'454c52')
        bar(t+s*.3,y+.3,.77,.48,.061,.76,'814934')
    bar(t+.42,y+.37,1.28,.042,.08,.28,'dbc29e')
for i,(x,y) in enumerate(plan):
    u,v=plan[(i+1)%4]
    prior=set(bm.verts)
    l=hypot(u-x,v-y)
    face([(0,0,-1),(0,0,h),(l,0,h),(l,0,-1)],brick)
    bar(l/2,.016,.081,l,.123,.79,'685955')
    bar(l/2,.098,h-.09,l+.34,.41,.18,'6d625a')
    if i==0:
        bar(7.76,.018,2,15.52,.054,3.04,'cfc4c1')
        for k in range(20):bar(7.76,.055,.55+k*.15,15.5,.04,.019,'aa9c99')
        for k in range(24):bar((l+15.52)/2,.01,.5+k*.124,l-15.52,.026,.012,'935440')
        for t in (4.62,6.83,9.53,11.86,14.18,16.98,19.36,21.74,29.52):window(t,1.19)
        entry(1.94,0)
        for t in (16.98,19.36,21.74,29.52):
            for j in range(11):bar(t+(j-5)*.148,.084,2.96,.14,.18,.22,'ad6449')
        bar(1.94,.76,2.78,3.73,1.77,.16,'77413a')
        for t in (.31,3.57):bar(t,1.43,1.38,.094,.1,2.76,wood)
        # Glazed porch recessed around the second door.
        for t in (23.09,26.67,28.28):bar(t,.88,1.41,.29,1.82,3.12,'bf996f')
        bar(25.71,.89,.32,5.43,1.8,.89,'ad805f')
        bar(25.71,1.69,2.84,5.44,.22,.38,'be976d')
        window(24.89,3.02,1.69,'ddd7cc',4)
        for t in (23.09,28.28):
            bar(t,.84,1.83,.31,1.47,1.72,'435161')
            for d in (.21,.85,1.49):bar(t,d,1.83,.36,.065,1.75,white)
        bar(27.5,1.69,1.36,1.49,.18,2.53,'b59067')
        entry(27.5,1.73)
        bar(27.49,1.13,3.09,9.33,2.48,.13,metal)
        for k in range(47):bar(22.91+k*.196,1.12,3.173,.073,2.47,.047,'888986')
        for t in (.25,8.05,15.48,30.96):rod((t,.255,.17),(t,.255,3.48),.066,'8d8a86')
        rod((20.5,.19,3.5),(20.5,.19,5.13),.04,metal)
        rod((20.5,.19,4.99),(20.5,.335,5.06),.5,'bbbcb9',.44,16)
    else:
        for j in range(round(l/4)):window(l*(j+.5)/round(l/4),1.38)
    rotate(prior,atan2(v-y,u-x),x,y)
verts,faces,_,_=json.loads((root/'maps/roof-data.js').read_text().split('=',1)[1])[str(osm)]
check_eaves(plan,verts,local)
for indices in faces:
    poly=[(*local(*verts[k][:2]),h+verts[k][2]*.278) for k in indices]
    # The roof data may use either winding.
    area=sum(p[0]*q[1]-p[1]*q[0] for p,q in zip(poly,poly[1:]+poly[:1]))
    face(poly if area>0 else poly[::-1],metal)
    for j in range(len(poly)):rod(poly[j-1],poly[j],.043,'5d5c59',n=5)
for t in (6,13,22,27):
    bar(t,-4.32,4.56,.74,.62,3.39,'955f4d')
    bar(t,-4.32,6.29,.87,.75,.115,'675e58')
finish('sotni47House','building')
for t,d in [(1.94,1.54),(27.5,2.91)]:
    bar(t,d/2,-.18,2.15,d,.59,grey)
    bar(t,(d+3.24)/2,-.069,1.71,3.24-d,.16,'a29688')
for lo,hi,c in [(3.46,9,'ba9c9b'),(9,15.54,'34664f'),(15.54,25.99,'6b726b'),(29.01,32,'777a72')]:
    span=hi-lo
    mid=(hi+lo)/2
    count=round(span/.187)
    if lo<9:
        bar(mid,2.28,.61,span,.17,1.54,c)
        for j in range(4):bar(mid,2.28,.26+j*.32,span,.2,.043,'947779')
    for j in range(count):
        z=1.36 if lo<9 else .64
        bar(lo+(j+.5)*span/count,2.28,z,.108,.072,.77 if lo<9 else 1.49,white if lo<9 else c)
    for z in ([1.42,1.68] if lo<9 else [.34,1.21]):bar(mid,2.28,z,span,.118,.074,white if lo<9 else c)
    for j in range(3):bar(lo+j*span/2,2.28,.72,.14,.15,1.73,c)
for j in range(6):
    bar(32.44,1.28-2*j,.68,.17,1.96,2.01,'99928c')
    bar(32.44,2.28-2*j,.69,.27,.25,2.12,'857f79')
finish('sotni47Site','site')
export('sotni47-284275895.blend','sotni47Kit')
