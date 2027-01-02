"""West-facing buildings beside the 72nd Brigade bus stop. Run with 8 or 8a."""
import json,sys
from math import hypot,atan2,cos,sin,pi
from mesh_kit import bm,bar,rod,slot_for
from site_export import root,scene,finish,export,check_eaves
from square_kit import face,rotate
num=sys.argv[1]
osm={'8':288204930,'8a':287906999}[num]
scene['osm']=str(osm)
bank=num=='8a'
rows=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
points=next(r[1] for r in rows if len(r)>4 and r[4]==osm)
points=[tuple(map(float,s.split(','))) for s in points[1:].split()[:-1]]
X,Z=points[1]
orientation=atan2(points[0][1]-Z,points[0][0]-X)
def local(x,z):
    return ((x-X)*cos(orientation)+(z-Z)*sin(orientation),(x-X)*sin(orientation)-(z-Z)*cos(orientation))
plan=[local(*points[(1-j)%4]) for j in range(4)]
w=plan[1][0]
mid=w/2
h=7.73 if bank else 11.02
cream='e8e4d9'
grey='82878b'
slate='404650'
dark='513931'
glass='425566'
def pane(t,z,b,height,splits,trim,off=0):
    bar(t,off+.07,z,b+.14,.173,height+.14,trim)
    bar(t,off+.166,z,b,.057,height,glass)
    for k in range(1,splits):bar(t+b*(k/splits-.5),off+.21,z,.063,.071,height,trim)
    if not bank:bar(t,off+.21,z,b,.068,.059,trim)
    bar(t,off+.12,z-height/2-.117,b+.31,.31,.095,grey if bank else cream)
def entrance(t,off,trim):
    pane(t,1.96,1.98,2.88,2,trim,off)
    bar(t,off+.248,2.89,2.02,.06,.091,trim)
    for s in (-1,1):
        bar(t+s*.49,off+.24,.84,.91,.068,.42,trim)
        bar(t+s*.13,off+.32,1.71,.053,.085,.49,'bab9ac')
for i,(x,y) in enumerate(plan):
    u,v=plan[(i+1)%4]
    l=hypot(u-x,v-y)
    prior=set(bm.verts)
    for low,high,c in [(-2,.53,'706b67'),(.53,h,'a9aba9' if bank else 'd5c6ae')]:
        face([(0,0,low),(0,0,high),(l,0,high),(l,0,low)],c)
    if bank:
        bar(l/2,.045,h-.22,l+.18,.42,.49,'c9cbcb')
        bar(l/2,.065,3.98,l,.185,.21,'939799')
        if i==0:
            bar(mid,.08,4.2,l-.56,.17,6.37,'8f9394')
            for t in [.36,l-.36]:bar(t,.38,4.01,.36,.83,6.96,cream)
            for t in [8.98,12.41]:pane(t,5.48,2.61,2.58,2,cream,.08)
            bar(2.94,.37,4.18,3.95,.81,5.89,'646a70')
            pane(2.99,5.41,1.49,2.53,1,slate,.77)
            pane(2.99,2.07,1.89,2.74,2,cream,.77)
            entrance(mid,.12,cream)
            for t,b in [(5.66,1.32),(9.83,2.36),(12.71,2.96)]:
                pane(t,2.07,b,2.98,2,cream,.12)
                bar(t,.37,2.86,b,.058,.068,cream)
            bar(9.71,1.04,3.83,9.52,2.17,.145,'d7d4d0')
            bar(mid,2.08,4.01,2.44,.17,1.02,'af2533')
        else:
            for j in range(4):
                t=l*(j+.5)/4
                for z in [2.19,5.61]:pane(t,z,2.09,2.05,2,cream)
    else:
        for z,b,d in [(3.96,.29,.45),(4.19,.115,.39),(7.94,.24,.51),(8.57,.14,.42),(10.82,.38,.54)]:
            bar(l/2,.063,z,l+.12,d,b,cream)
        if i==0:
            for t in [.41,mid-1.73,mid+1.73,l-.41]:
                for j in range(19):bar(t,.12,.75+j*.394,.76,.34,.359,cream)
                bar(t,.126,9.59,.66,.29,2.03,cream)
                bar(t,.261,4.23,.99,.38,.242,cream)
            for t in [1.86,4.29,mid,mid+3.06,mid+5.43]:
                if t==mid:entrance(mid,0,dark)
                else:pane(t,2.27,1.87,2.2,2,dark)
                bar(t,.336,3.54,.21,.103,.38,cream)
                if t!=mid:bar(t,.07,.86,1.52,.16,.38,cream)
                pane(t,6.1,1.61,2.19,2,dark)
                for k in range(3):bar(t+(k-1)*.52,.194,4.609,.39,.255,.605,cream)
                for j in range(9):bar(t+(j-4)*.23,.196,3.56-.012*(j-4)**2,.221,.24,.285,cream,.024*(j-4))
            for t in [3.41,l-3.41]:pane(t,9.58,1.56,1.65,2,dark)
            for j in range(32):
                bar(.31+j*.45,.195,8.28,.208,.271,.32,cream)
            for j in [-1,0,1]:
                t=mid+j*1.03
                b=1.74-.55*abs(j)
                bar(t,.13,8.64+b/2,.91,.31,b,cream)
                bar(t,.296,8.64+b/2,.53,.066,b-.29,'ae9f8c')
                for s in [-1,1]:rod((t,.255,8.92+b),(t+s*.59,.255,8.62+b),.087,cream,n=5)
            rod((.97,.294,.49),(.97,.294,10.64),.057,grey,n=6)
        else:
            for j in range(5):
                t=(j+.5)*l/5
                for z in [2.24,6.12,9.54]:pane(t,z,1.16 if z<8 else .76,2 if z<8 else 1.33,2,dark)
    rotate(prior,atan2(v-y,u-x),x,y)
if bank:
    bar(mid,.08,h+.07,w,.29,.15,'b2b7ba')
    for j in range(1,12):bar(w*j/12,.23,h+.07,.034,.045,.16,'797f82')
    bar(mid,-11.06,h,w,22.12,.16,'787a7a')
    bar(5,-16,h+.51,.85,.67,.95,'999996')
else:
    verts,faces,pitch,tone=json.loads((root/'maps/roof-data.js').read_text().split('=',1)[1])[str(osm)]
    check_eaves(plan,verts,local)
    for indices in faces:
        f=bm.faces.new([bm.verts.new((*local(*verts[k][:2]),h+verts[k][2]*pitch)) for k in indices])
        f.normal_update()
        if f.normal.z<0:f.normal_flip()
        f.material_index=slot_for(tone)
finish('brigade'+num+'House','building')
for j in range(4):
    depth=(3.61 if bank else 2.4)-j*.32
    width=5.1 if bank else 3.08
    bar(mid,depth/2,.14*(j+1)-.37,width,depth,.74,'827c71')
    bar(mid,depth-.037,.14*(j+1)-.024,width+.04,.099,.048,'c3bcaf')
if bank:
    for s in (-1,1):
        t=mid+2.38*s
        for d in [1,2.51,3.55]:rod((t,d,.11),(t,d,1.57-max(0,d-2.51)*.39),.035,grey,n=6)
        rod((t,1,1.57),(t,2.51,1.57),.048,grey,n=6)
        rod((t,2.51,1.57),(t,3.55,1.164),.048,grey,n=6)
        bar(mid+s*4.85,2.57,-.042,3.81,2.48,.21,'837945')
    # Three arched bays along the kerb, with open access on both sides.
    t0,d0=local(359.7,49.5)
    for k in [-1.5,-.5,.5,1.5]:
        t=t0+3.16*k
        bar(t,d0,1.38,.49,.79,2.98,'c1bbb0')
        bar(t,d0,.095,.77,1.06,.23,slate)
    for j in [-1,0,1]:
        t=t0+j*3.16
        bar(t,d0,2.89,3.16,2.73,.24,slate)
        bar(t,d0-.34,.394,2.57,.66,.156,slate)
        for s in [-1,1]:bar(t+s*.96,d0-.34,.149,.22,.59,.409,grey)
        for k in range(16):
            ang=(k+.5)*pi/16
            bar(t+1.54*cos(ang),d0,3.01+1.54*sin(ang),.309,2.76,.123,'54575c',pi/2-ang)
            for s in [-1,1]:
                bar(t+1.45*cos(ang),d0+1.37*s,3.01+1.45*sin(ang),.302,.122,.332,'73767c',pi/2-ang)
        for k in [-1,0,1]:
            rod((t+k*.51,d0+1.31,3.02),(t+k*.51,d0+1.43,3.02),.157,cream,n=10)
else:
    for j in range(6):
        for k in range(6):bar(mid+(k-2.5)*.49,2.64+j*.49,-.048,.484,.485,.157,'a39b93' if (j+k)%2 else 'b4aba2')
finish('brigade'+num+'Site','site')
export(f'brigade-{num}-{osm}.blend','brigade'+num+'Kit')
