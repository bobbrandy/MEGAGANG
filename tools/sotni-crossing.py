"""Generate 50 or 52 in separate Blender runs. The front follows OSM edge 1."""
import json,sys
from math import hypot,atan2,cos,sin,pi
from mesh_kit import bm,bar,rod,slot_for
from site_export import root,scene,finish,export,check_eaves
from square_kit import face,rotate
num=sys.argv[1]
osm={'50':288204933,'52':288154267}[num]
scene['osm']=str(osm)
salon=num=='50'
rows=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
points=next(r[1] for r in rows if len(r)>4 and r[4]==osm)
points=[tuple(map(float,s.split(','))) for s in points[1:].split()[:-1]]
X,Z=points[2]
a=atan2(points[1][1]-Z,points[1][0]-X)
def local(x,z):
    return ((x-X)*cos(a)+(z-Z)*sin(a),(x-X)*sin(a)-(z-Z)*cos(a))
plan=[local(*points[(2-j)%len(points)]) for j in range(len(points))]
w=plan[1][0]
h=5.91 if salon else 3.84
white='e8e4d9'
brick='b96542'
blue='3468a1'
grey='88888b'
glass='384957'
red='843e36'
green='287857'
def pane(t,y,z,b,d,trim=white):
    bar(t,y+.056,z,b+.115,.139,d+.115,trim)
    bar(t,y+.142,z,b,.061,d,glass)
def slope(p,q,r,s,col):
    f=bm.faces.new([bm.verts.new(v) for v in (p,q,r,s)])
    f.normal_update()
    if f.normal.z<0:f.normal_flip()
    f.material_index=slot_for(col)
    lower=[(v.co.x,v.co.y,v.co.z-.055) for v in f.verts]
    face(lower[::-1],col)
    for k,j in enumerate([1,2,3,0]):
        face([lower[k],lower[j],tuple(f.verts[j].co),tuple(f.verts[k].co)],col)
for i,(x,y) in enumerate(plan):
    u,v=plan[(i+1)%len(plan)]
    l=hypot(u-x,v-y)
    prior=set(bm.verts)
    for low,high,c in [(-2,.46,'77726a'),(.46,h,brick if salon and i==0 else white)]:
        face([(0,0,low),(0,0,high),(l,0,high),(l,0,low)],c)
    bar(l/2,.016,h-.07,l+.11,.23,.14,grey)
    if i==0 and salon:
        for j in range(52):bar(l/2,.008,.51+.102*j,l,.024,.009,'d29a76')
        pane(1.02,.04,1.66,1.27,2.4)
        pane(3.21,.04,1.68,2.12,2.17)
        for t in (2.99,3.55):bar(t,.24,1.68,.041,.046,2.19,white)
        bar(.78,.28,1.56,.04,.067,.41,white)
        for t in (2.03,2.86,3.69):pane(t,.04,5.08,.742,1.14)
        bar(l/2,.47,3.46,l+.11,1.12,.39,'7789b0')
        bar(l/2,.57,3.21,l+.14,1.37,.11,white)
        for x,b in ((1.02,1.29),(3.21,2.18)):
            bar(x,.22,2.92,b+.12,.32,.174,'dedfd9')
            for k in range(3):bar(x,.392,2.873+.05*k,b,.023,.013,'9f9991')
        bar(w-.13,.31,4.76,.29,.76,.53,'a5a49c')
        for k in range(6):bar(w+.024,.34,4.58+k*.071,.036,.51,.025,'585859')
        bar(.83,.075,5.04,.78,.19,1.69,'555568')
    elif i==0:
        bar(7.43,.017,2,6.51,.062,3.37,'c38661')
        for k in range(30):bar(7.43,.066,.49+k*.106,6.51,.046,.014,'e8c799')
        for t in (1.66,6.37,9.52,12.41,15.41):
            pane(t,.13,1.89,1.13,1.92,'7e7973')
            bar(t,.334,1.88,.066,.053,1.91,grey)
            bar(t,.336,2.36,1.16,.06,.076,grey)
            for z in (.85,2.98):bar(t,.16,z,1.49,.33,.13,'988f84')
        for t in (3.84,10.87):rod((t,.29,.14),(t,.29,h),.075,grey,n=7)
    else:
        for j in range(int(l/4.2)):
            t=(j+.5)*l/int(l/4.2)
            pane(t,0,1.91,1.09,1.62,grey)
            if salon:pane(t,0,4.78,1.06,1.45)
    rotate(prior,atan2(v-y,u-x),x,y)
if salon:
    for d in (0,-12.52):
        tri=[(0,d,h-.07),(w/2,d,7.53),(w,d,h-.07)]
        face(tri if d==0 else tri[::-1],brick)
    face([(.38,.09,5.74),(w/2,.09,7.32),(w-.38,.09,5.74)],glass)
    for t,b in [(1.33,.79),(w/2,1.52),(3.3,.83)]:bar(t,.14,5.74+b/2,.06,.063,b,white)
    for t in (-.22,w+.22):
        slope((t,.39,5.84),(w/2,.39,7.61),(w/2,-12.85,7.61),(t,-12.85,5.84),blue)
        rod((t,.39,5.84),(w/2,.39,7.61),.106,blue,n=5)
else:
    verts,faces,pitch,tone=json.loads((root/'maps/roof-data.js').read_text().split('=',1)[1])[str(osm)]
    check_eaves(plan,verts,local)
    for indices in faces:
        f=bm.faces.new([bm.verts.new((*local(*verts[i][:2]),h+verts[i][2]*pitch)) for i in indices])
        f.normal_update()
        if f.normal.z<0:f.normal_flip()
        f.material_index=slot_for('686663')
    for t in (4.11,9.95):
        bar(t,-3.04,5.04,.56,.63,1.87,'946144')
        bar(t,-3.04,6,.64,.71,.12,'705045')
    for m,b,d,col in [(2.1,3.16,1.52,red),(14.6,4.64,1.91,white)]:
        bar(m,d/2,1.43,b,d,3.18,col)
        face([(m-b/2,d+.005,2.99),(m,d+.005,3.71),(m+b/2,d+.005,2.99)],col)
        pane(m,d,1.37,1.25,2.38,col)
        bar(m,d+.19,.49,1.23,.04,.62,col)
        bar(m-.47,d+.25,1.25,.04,.091,.37,'b9b8ab')
        for s in [-1,1]:
            bar(m+s*.64,d+.178,1.4,.06,.062,2.51,'bca88c')
        bar(m,d+.18,2.64,1.49,.12,.085,'bca88c')
        if m<10:
            for k in (-1,1):
                rod((m+k*1.14,d+.134,3.06),(m,d+.134,3.52),.047,'813832',n=5)
                rod((m+k*.76,d+.154,3.04),(m-k*.27,d+.154,3.46),.038,'9c5247',n=5)
        if m>10:
            for t in [13.13,16.07]:pane(t,d,1.85,1.31,1.24)
        for s in [-1,1]:
            t=m+s*(b/2+.17)
            slope((t,d+.28,3.07),(m,d+.28,3.71),(m,0,3.71),(t,0,3.07),red)
            rod((t,d+.28,3.07),(m,d+.28,3.71),.079,red,n=5)
finish('sotni'+num+'House','building')
if salon:
    # Rounded stair treads share the same radius and centre with the walking surface.
    for j in range(3):
        r=2.21-.34*j
        z=.136*(j+1)
        arc=[(2.27+r*cos(k*pi/24),.32+r*sin(k*pi/24)) for k in range(25)]
        for (x,y),(u,v) in zip(arc,arc[1:]):
            face([(2.27,.32,z),(x,y,z),(u,v,z)],'c7af80')
            face([(x,y,z-.14),(u,v,z-.14),(u,v,z),(x,y,z)],'818a9b')
        bar(2.27,.16,z-.07,2*r,.32,.14,grey)
    for j in range(5):
        for k in range(4):
            bar(2.27+(j-2)*.49,2.75+k*.44,-.066,.484,.43,.166,'a99e8e' if (j+k)%2 else 'b2ab9e')
    for t in (.85,3.69):
        for d in (.33,1.18,2.02):rod((t,d,.03),(t,d,1.51-.22*d),.035,blue,n=6)
        rod((t,.31,1.442),(t,2.12,1.044),.046,blue,n=7)
else:
    bar(7.34,1.04,1.14,4.71,2.01,2.61,'315589')
    for t in [5.82,7.34,8.86]:
        pane(t,2.05,1.32,1.36,1.64,'263c58')
        for k in range(4):
            bar(t,2.24,.67+k*.34,1.32,.031,.034,'aa9c88')
            for j in range(7):
                height=.15+.041*((k+j)%4)
                bar(t+(j-3)*.182,2.231,.69+k*.34+height/2,.132,.029,height,
                    ('a66b48','b49059','668678','a0514c','93866c')[(j+2*k+int(t))%5])
    slope((4.83,1.61,2.69),(9.85,1.61,2.69),(9.85,2.83,2.39),(4.83,2.83,2.39),'ad544d')
    for j in range(24):bar(4.94+.209*j,2.83,2.32,.211,.072,.16,red if j%2 else 'b96d65')
    for t in [10.22,11.27]:
        bar(t,1.91,1.1,.98,.89,2.29,green)
        pane(t,2.36,1.09,.79,1.82,white)
        for k in range(4):bar(t,2.55,.56+.31*k,.81,.04,.045,grey)
    for t,b in [(4.28,1.32),(12.48,1.21)]:
        for j in range(10):bar(t+b*(j-4.5)/10,2.49,.53,b*.082,.089,1.12,green)
        for z in (.19,.89):bar(t,2.44,z,b,.12,.071,green)
    for s in (-1,1):
        t=14.6+s*1.14
        for d in [2,3.18]:bar(t,d,.51,.047,.045,1.09,red)
        for z in [.15,1.04]:bar(t,2.59,z,.046,1.23,.045,red)
        for k in range(4):
            for d in [-1,1]:rod((t,2.02+.29*k,.59),(t,2.16+.29*k,.59+d*.34),.014,red,n=4)
finish('sotni'+num+'Site','site')
export(f'sotni-{num}-{osm}.blend','sotni'+num+'Kit')
