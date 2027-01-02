import json,sys
from math import hypot,atan2,cos,sin,pi
from mesh_kit import bm,bar,rod,slot_for
from site_export import root,scene,finish,export,check_eaves
from square_kit import face,rotate
num=sys.argv[1]
osm={"70":284135121,"27":284139288,"27a":284139289}[num]
scene["osm"]=str(osm)
rows=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
points=next(r[1] for r in rows if len(r)>4 and r[4]==osm)
points=[tuple(map(float,s.split(','))) for s in points[1:].split()[:-1]]
corner=num=='70'
bank=num=='27'
step=1 if corner else -1
X,Z=points[3]
a,b=points[3+step]
orientation=atan2(b-Z,a-X)
def local(x,z):
    return ((x-X)*cos(orientation)+(z-Z)*sin(orientation),(x-X)*sin(orientation)-(z-Z)*cos(orientation))
plan=[local(*points[(3+step*j)%len(points)]) for j in range(len(points))]
w=plan[1][0]
mid=w/2
h=7.65 if corner else 7.24 if bank else 3.74
white,wood,iron='eeeae1','533b34','353b42'
wall,roof={'70':('d7be99','777c80'),'27':('b1d6c1','28554c'),'27a':('bbc3dd','2557a1')}[num]
doors=[12.94] if corner else [2.65,w-2.65] if bank else [mid]
def window(t,z,width,height,c,offset=0,n=2):
    bar(t,offset+.056,z,width+.2,.14,height+.2,c)
    bar(t,offset+.14,z,width,.045,height,'415566')
    for j in range(1,n):bar(t+width*(j/n-.5),offset+.18,z,.065,.064,height,c)
    bar(t,offset+.18,z+height*.21,width,.06,.073,c)
    bar(t,offset+.14,z-height/2-.117,width+.36,.34,.09,white)
def pediment(t,y,z,r,rise,depth):
    face([(t-r,y,z),(t,y,z+rise),(t+r,y,z)],white)
    for s in (-1,1):
        p,q=(t,y+.06,z+rise),(t+r*s,y+.06,z)
        rod(p,q,.076,white,n=6)
        face([p,q,(q[0],y-depth,z),(t,y-depth,z+rise)][::-s],roof)
    bar(t,y-.05,z,r*2,.24,.14,white)
for i,(x,y) in enumerate(plan):
    u,v=plan[(i+1)%len(plan)]
    l=hypot(u-x,v-y)
    prior=set(bm.verts)
    for low,high,c in [(-2,.55,'726a63'),(.55,h,wall)]:
        face([(0,0,low),(0,0,high),(l,0,high),(l,0,low)],c)
    bar(l/2,.055,h-.1,l+.23,.37,.22,white)
    if bank:
        for j in range(1,7):bar(l/2,.016,j+.45,l,.064,.061,white)
        if not i:
            bar(mid,.12,4.52,5.65,.32,8.06,white)
            bar(mid,.13,8.68,4.62,.35,.4,white)
            pediment(mid,.34,8.88,2.24,.59,3.8)
            for s in (-1,1):
                for z in [2.08,5.47]:
                    window(mid+s*1.14,z,1.27,2.24,'aaa798',.29)
                    bar(mid+s*2.35,.49,z-.68,.71,.44,.49,'cdcfc9')
                    for k in range(-2,3):bar(mid+s*2.35,.74,z-.68+k*.07,.36,.025,.02,white)
                    rod((mid+s*2.35,.69,z-.68),(mid+s*2.35,.73,z-.68),.2,'818888')
    if corner:
        bar(l/2,.033,3.96,l,.2,.17,'ead4b5')
        for t in [.37,l-.37]:bar(t,.046,4.03,.47,.16,6.94,'e2cba8')
        for j in range(int(l/.52)):bar(j*.52+.2,.105,h-.31,.21,.23,.23,'ebd9b8')
    count=10 if corner and not i else round(l/4) if l>6 else 0
    if not i and not corner:count=0 if bank else 5
    for j in range(count):
        t=l*(j+.5)/count
        if not i and num=='27a' and j==2:continue
        for z in ([2.07,5.66] if corner or bank else [1.97]):
            if corner and z<3 and ((not i and j in [2,3]) or (i==1 and j==count-1)):continue
            window(t,z,1.55,1.92 if corner else 1.68,wood if corner and j<7 else white)
            if corner and i<2:
                for k in range(-3,4):bar(t+k*.26,.08,z+1.24-.01*k*k,.25,.19,.16,'e6cfae')
    if not i:
        for t in doors:
            window(t,1.52,1.55,2.35,white if corner else wood)
            for s in [-1,1]:bar(t+s*.13,.253,1.5,.04,.074,.43,'c7b995')
            if not corner:
                pediment(t,2.08,3.03,1.82,.88,2.19)
                for s in [-1,1]:
                    rod((t+s*1.55,1.84,.28),(t+s*1.55,1.84,3.07),.13 if bank else .073,white)
                    bar(t+s*1.55,1.84,2.88,.37,.39,.2,white)
        if corner:
            window(16.4,1.59,3.65,2.39,wood,n=4)
            for k in range(17):bar(14.65+k*.219,.24,1.59,.028,.04,2.38,iron)
            bar(15.1,.2,3.54,8.95,.43,.84,wood)
            bar(15.1,.54,3.06,9.12,1.17,.119,'643e38')
            rod((8,.61,2.72),(8,.65,2.72),.2,iron,n=12)
            for k in range(-2,3):bar(8,.657,2.72+k*.07,.38,.021,.018,white)
            bar(8,.32,2.72,.84,.59,.56,white)
            for t in [1,20,42]:rod((t,.2,.26),(t,.2,h),.081,'847d75')
        if bank:bar(w-3.99,.24,1.5,.74,.5,1.54,iron)
    if corner and i==1:
        bar(l-2.07,1.1,1.4,3.94,2.2,3.42,white)
        bar(l-2.07,1.1,3.18,4.21,2.53,.17,'993d37')
        window(l-2.07,1.4,1.87,2.46,white,2.2)
    rotate(prior,atan2(v-y,u-x),x,y)
verts,faces,pitch,_=json.loads((root/'maps/roof-data.js').read_text().split('=',1)[1])[str(osm)]
check_eaves(plan,verts,local)
for indices in faces:
    f=bm.faces.new([bm.verts.new((*local(*verts[k][:2]),h+verts[k][2]*pitch)) for k in indices])
    f.normal_update()
    if f.normal.z<0:f.normal_flip()
    f.material_index=slot_for(roof)
if corner:
    for t in range(5,41,7):
        bar(t,-4,h+1.45,.81,.77,2.98,'ac8066')
        bar(t,-4,h+2.96,1,.97,.16,'675b52')
finish('row'+num+'House','building')
for t in doors:
    count=5 if bank and t>mid else 2
    for j in range(count):
        d=(1.34 if corner else 2.67)-j*.32
        bar(t,d/2,.3/count*(j+1)-.35,3.48,d,.7,'948c80')
for x1,x2 in ([(1,9),(21,41)] if corner else [(4.6,8)] if bank else [(0,7),(11,w)]):
    length=x2-x1
    t=(x1+x2)/2
    bar(t,2.1,-.16,length,1.67,.43,'73834c')
    if corner:
        for j in range(round(length)):
            bar(x1+j+.5,2.47,.38,1.02,.73,.77+.11*sin(j*3.8),'526438')
    else:
        c=iron if bank else white
        bar(t,2.94,.09,length,.21,.46,'928f89')
        bar(t,2.94,1,length,.066,.066,c)
        n=round(length/.64)
        for j in range(n):
            x=x1+j*length/n
            rod((x,2.94,.25),(x,2.94,1.03),.028,c)
            rod((x,2.94,.31),(x+length/n,2.94,.98),.019,c)
            if not bank:
                for f in (1/3,2/3):
                    a=x+length*f/n
                    rod((a,2.94,.25),(a,2.94,1.17),.016,c,n=5)
                for k in range(5):
                    def arc(m):return (x+length/n*(1-cos(m*pi/5))/2,2.94,1+.21*sin(m*pi/5))
                    rod(arc(k),arc(k+1),.023,c,n=5)
finish('row'+num+'Site','site')
export(f'brigade-{num}-{osm}.blend','row'+num+'Kit')
