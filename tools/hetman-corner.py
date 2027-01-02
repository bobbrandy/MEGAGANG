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
X,Z=points[2]
a=atan2(points[1][1]-Z,points[1][0]-X)
def local(x,z):
    return ((x-X)*cos(a)+(z-Z)*sin(a),(x-X)*sin(a)-(z-Z)*cos(a))
assert osm in (284255046,284255050)
villa=osm==284255050
name='hetman8' if villa else 'sotni74'
plan=[local(*points[(2-j)%len(points)]) for j in range(len(points))]
cream,white,wood,iron='efdccb','edece3','884627','525451'
tile='ad4830' if villa else '92999c'
door=5.94 if villa else 2.45
def window(t,z,w,h,y=0):
    c=wood if villa else white
    bar(t,y+.056,z,w+.19,.15,h+.18,c)
    bar(t,y+.15,z,w,.071,h,'486070')
    bar(t,y+.21,z,w,.07,.07,c)
    bar(t,y+.21,z,.063,.071,h,c)
    bar(t,y+.15,z-h/2-.117,w+.33,.34,.087,white)
    if villa:
        for j in range(5):bar(t,y+.216,z+h/2-.044-.089*j,w,.078,.084,'ccc9bf')
for i,(x,y) in enumerate(plan):
    u,v=plan[(i+1)%len(plan)]
    l=hypot(u-x,v-y)
    prior=set(bm.verts)
    face([(0,0,-1),(0,0,3.49),(l,0,3.49),(l,0,-1)],cream if villa else 'c48561')
    bar(l/2,.017,.106,l,.08,.54,'746d62')
    bar(l/2,.08,3.41,l+.23,.34,.17,white)
    if not villa:
        start=8.9 if i==0 else 0
        if i in (0,1,2):
            for j in range(19):bar((l+start)/2,.046,.43+j*.16,l-start,.117,.154,'e6e1d4')
        else:
            for j in range(23):bar(l/2,.006,.42+j*.126,l,.02,.012,'b7795e')
    if not i:
        bar(door,.13,1.35,1.52,.29,2.52,white)
        bar(door,.31,1.33,1.29,.108,2.37,wood)
        for s in [-1,1]:
            bar(door+s*.32,.379,1.88,.5,.049,1,'4c5a5a')
            bar(door+s*.32,.379,.81,.5,.049,.79,'713a23')
        bar(door+.48,.44,1.3,.047,.09,.29,'e2c481')
        if villa:
            window(2,1.77,1.24,1.71)
            bar(9.78,.075,1.38,3.86,.22,2.79,'897d70')
            for j in range(13):bar(9.78,.17,.18+j*.201,3.63,.085,.189,'ddd9cf')
        else:
            for t in (5.55,10.73,15.01):window(t,1.73,1.78,1.56)
            bar(2.45,.67,2.74,4.51,1.64,.114,'8f8174')
    else:
        for j in range(int(l/3.3)):
            window(l*(j+.5)/int(l/3.3),1.81,1.09 if villa else 1.44,1.53)
    if villa and l>6:
        rod((.22,.21,3.44),(.22,.48,3.69),.067,white)
        rod((.22,.21,.23),(.22,.39,.14),.067,white)
    if l>6:rod((.22,.21,.23),(.22,.21,3.44),.067,white)
    rotate(prior,atan2(v-y,u-x),x,y)
verts,faces,pitch,_=json.loads((root/'maps/roof-data.js').read_text().split('=',1)[1])[str(osm)]
check_eaves(plan,verts,local)
def slope(poly):
    if (poly[1][0]-poly[0][0])*(poly[2][1]-poly[0][1])<(poly[2][0]-poly[0][0])*(poly[1][1]-poly[0][1]):poly=poly[::-1]
    face(poly,tile)
if villa:
    # Broken hip slopes over the attic and lower garage wing.
    for left,right,rise in [(-.16,7.88,3.75),(7.88,12.34,1.68)]:
        def ring(d,z):
            return [(left+d,.18-d,z),(right-d,.18-d,z),(right-d,-10.65+d,z),(left+d,-10.65+d,z)]
        rings=[ring(0,3.49),ring(1.71,3.49+rise*.78),ring(3.21 if left<0 else 2.18,3.49+rise)]
        for low,high in zip(rings,rings[1:]):
            for j in range(4):
                slope([low[j-1],high[j-1],high[j],low[j]])
                rod(low[j],high[j],.074,'9d402c')
        slope(rings[-1])
    bar(4,-1.39,5.08,4.27,2.76,2.37,cream)
    bar(4,-1.29,6.32,4.61,2.92,.17,tile)
    for t in [2.91,5.09]:window(t,5.16,1.06,1.68,-.01)
    bar(6.39,-5.1,6.54,.73,.75,2.54,white)
    bar(6.39,-5.1,7.85,.88,.92,.16,tile)
else:
    for indices in faces:
        poly=[(*local(*verts[k][:2]),3.49+verts[k][2]*pitch) for k in indices]
        slope(poly)
        for j in range(len(poly)):rod(poly[j-1],poly[j],.026,'757e82',n=5)
    for t in [5,13]:
        bar(t,-2.61,5,.64,.61,2.14,'d8d5c7')
        bar(t,-2.61,6.09,.73,.75,.084,'646866')
finish(name+'House','building')
bar(door,.77,-.126,2.12,1.54,.51,'948e83')
if villa:
    for t in [-.45,2.18,4.49,7.39,12.22]:
        bar(t,5,.76,.44,.47,2.31,'948674')
        bar(t,5,1.96,.6,.62,.135,'746655')
    for lo,hi in [(-.45,4.49),(7.39,12.22)]:
        garage=lo>5
        if not garage:bar((lo+hi)/2,5,.24,hi-lo,.27,1.32,'958976')
        for k in range(16 if garage else 8):
            bar((lo+hi)/2,5,1.792-k*.116,hi-lo,.14,.104,'773e34')
    bar(door,3.22,-.077,1.94,3.45,.17,'95887c')
else:
    for lo,hi,c in [(-7,1.14,'aaa79c'),(3.76,6.42,'bc6946'),(6.42,12,'387565'),(12,18,'376751')]:
        n=round((hi-lo)/.17)
        for j in range(n):
            bar(lo+(hi-lo)*(j+.5)/n,3.04,.68,(hi-lo)/n*(.76 if lo>=12 else .99),.11,2.19,c)
        for z in [.26,1.51]:bar((lo+hi)/2,3.04,z,hi-lo,.158,.062,iron)
    bar(5.09,3.04,1.81,2.71,.23,.09,'a48a78')
    for j in range(15):bar(5.09,3.098,.09+j*.11,2.66,.018,.012,'cf9980')
    bar(12.21,3.04,1.79,11.58,.16,.045,'40665a')
    for j in range(6):bar(-7,-7.96+j*2,.68,.15,1.99,2.19,'aaa79c')
    bar(door,2.38,-.085,2.17,1.73,.19,'9c968d')
finish(name+'Site','site')
export(f'{name}-{osm}.blend',name+'Kit')
