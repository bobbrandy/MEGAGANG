"""Nebesnoi Sotni 54. Local +Y faces the lane, in metres."""
import json
from math import atan2, cos, sin, pi, hypot
from mesh_kit import bm,slot_for,bar,rod
from site_export import root,scene,finish,export,check_eaves

scene['osm']='288154266'
a=atan2(15.6,-18.8)
def local(x,z):
    return ((x-536.5)*cos(a)+(z-41.7)*sin(a),(x-536.5)*sin(a)-(z-41.7)*cos(a))
verts,faces,slope,tone=json.loads((root/'maps/roof-data.js').read_text().split('=',1)[1])[scene['osm']]
rows=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
path=next(r[1] for r in rows if len(r)>4 and r[4]==288154266)
plan=[local(*map(float,s.split(','))) for s in path[1:].split()[:-1]]
from square_kit import face,rotate
plan=[plan[i] for i in [2,1,0,3]]
stone='e1d6c3'
shade='b2927e'
salmon='c88165'
iron='51494a'
mid=hypot(18.8,15.6)/2
for i,(x,y) in enumerate(plan):
    u,v=plan[(i+1)%4]
    l=hypot(u-x,v-y)
    prior=set(bm.verts)
    for low,high,c in [(-2,.55,'654742'),(.55,4.08,salmon)]:
        face([(0,0,low),(0,0,high),(l,0,high),(l,0,low)],c)
    for h,b,d,c in [(.52,.09,.19,'825d53'),(3.76,.08,.23,shade),(3.88,.18,.3,stone),(4.03,.13,.5,'c6b8a5')]:
        bar(l/2,.01,h,l+.12,d,b,c)
    if i==0:
        for j in range(41):
            t=(j+.5)*l/41
            for z,w in [(3.69,.32),(3.59,.18),(3.49,.098)]:bar(t,.103,z,w,.135,.111,stone)
        for t in [.36,5.04,mid-1.42,mid+1.42,l-5.04,l-.36]:
            for j in range(10):bar(t,.079,.72+j*.306,.55,.18,.243,stone)
            for z in [3.58,3.72]:bar(t,.113,z,.71,.22,.11,stone)
        bar(mid,.12,1.56,2.13,.31,3.13,'573f38')
        bar(mid,.294,1.44,1.65,.115,2.83,stone)
        for s in [-1,1]:
            bar(mid+s*.386,.357,1.31,.699,.055,2.37,'354452')
            bar(mid+s*.103,.421,1.19,.042,.083,.46,'b9babc')
            rod((mid+s*1.95,.49,4.05),(mid,.49,4.92),.093,stone,n=6)
        face([(mid-1.92,.41,4),(mid,.41,4.86),(mid+1.92,.41,4)],stone)
        bar(mid,.2,3.99,3.91,.64,.18,stone)
        for s in [-1,1]:
            a0=(mid+s*1.98,.52,4.12)
            b0=(mid,.52,5)
            poly=[a0,b0,(mid,-2.16,5),(mid+s*1.98,-2.16,4.12)]
            face(poly if s>0 else poly[::-1],tone)
            bar(mid+s*1.44,.274,2.12,.18,.29,3.51,stone)
        for j in range(-7,8):
            x=mid+j*.22
            bar(x,.512,4.68-.1*abs(j),.13,.14,.106,stone)
        centers=[mid+s*k for s in [-1,1] for k in (2.51,4.57,6.39,8.48,10.71)]
    else:
        centers=[l*(j+.5)/6 for j in range(6)] if i==2 else []
    for t in centers:
        bar(t,.05,2.02,1.34,.145,2.09,shade)
        bar(t,.14,2.02,1.12,.071,1.93,stone)
        if i==0:
            for k in range(-4,5):bar(t+.096*k,.218,2.02,.024,.016,1.74,'555d60')
            bar(t,.235,2.59,1.04,.061,.052,stone)
        bar(t,.185,2.02,.977,.053,1.78,'39434e')
        for s in [-1,1]:
            bar(t+s*.625,.151,2.04,.168,.17,1.96,stone)
            bar(t+s*.215,.073,.81,.279,.124,.18,stone)
        bar(t,.14,1.024,1.6,.33,.13,stone)
        for j in range(-2,3):
            bar(t+j*.31,.144,3.11,.295,.242,.292+.055*(2-abs(j)),stone if j%2 else 'd5c7b1')
    rotate(prior,atan2(v-y,u-x),x,y)
check_eaves(plan,verts,local)
for indices in faces:
    f=bm.faces.new([bm.verts.new((*local(*verts[i][:2]),4.08+verts[i][2]*slope)) for i in indices])
    f.normal_update()
    if f.normal.z<0:f.normal_flip()
    f.material_index=slot_for(tone)
for t in [5,10,16,20]:
    bar(t,-3.95,5.75,.635,.7,1.86,'9e5943')
    bar(t,-3.95,6.69,.766,.84,.14,'774c3c')
finish('sotni54House','building')
for j in range(6):
    for k in range(6):bar(mid+(k-2.5)*.51,.59+j*.5,-.051,.502,.49,.136,'ab8271' if (j+k)%2 else 'a07a6a')
for t in [8,16.3]:
    for s in [-1,1]:
        bar(t+s*.61,1.18,.036,.089,1.31,.102,stone)
        bar(t,1.18+s*.61,.036,1.12,.089,.102,stone)
    bar(t,1.18,-.04,1.14,1.14,.095,'615340')
finish('sotni54Walk','site')
export('sotni-54-288154266.blend','sotni54Kit')
