"""No. 68. South, west and north elevations observed from the street."""
import json
from math import hypot,atan2,cos,sin,pi
from mesh_kit import bm,bar,rod,slot_for
from site_export import root,scene,finish,export,check_eaves
from square_kit import face,rotate
osm=108637079
scene['osm']=str(osm)
rows=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
points=next(r[1] for r in rows if len(r)>4 and r[4]==osm)
points=[tuple(map(float,s.split(','))) for s in points[1:].split()[:-1]]
X,Z=points[2]
orientation=atan2(points[1][1]-Z,points[1][0]-X)
def local(x,z):
    return ((x-X)*cos(orientation)+(z-Z)*sin(orientation),(x-X)*sin(orientation)-(z-Z)*cos(orientation))
plan=[local(*points[(2-j)%len(points)]) for j in range(len(points))]
w=plan[1][0]
h=10.42
cream='eee6d9'
sand='ceb291'
gold='bb8541'
clay='904b36'
glass='425263'
slate='555453'
def path(p,d,r,c):
    # Continuous moulding, sharing rings and omitting internal end caps.
    closed=hypot(p[0][0]-p[-1][0],p[0][1]-p[-1][1])<1e-6
    if closed:p=p[:-1]
    rings=[]
    for j,(x,z) in enumerate(p):
        a,b=p[j-1] if j or closed else p[j]
        u,v=p[(j+1)%len(p)] if closed or j+1<len(p) else p[j]
        phi=atan2(v-b,u-a)
        rings.append([bm.verts.new((x-r*sin(phi)*cos(k*pi/2),d+r*sin(k*pi/2),z+r*cos(phi)*cos(k*pi/2))) for k in range(4)])
    for prev,nxt in zip(rings,rings[1:]+(rings[:1] if closed else [])):
        for k in range(4):
            bm.faces.new([prev[k-1],nxt[k-1],nxt[k],prev[k]]).material_index=slot_for(c)
def arc(t,z,a,b,d,r,c,full=False):
    n=32 if full else 8
    step=pi*(2 if full else 1)/n
    path([(t+a*cos(i*step),z+b*sin(i*step)) for i in range(n+1)],d,r,c)
def window(t,z,b=1.38,ornate=True):
    bar(t,.076,z,b+.19,.17,2.52,cream)
    bar(t,.181,z,b,.052,2.36,glass)
    for k in (-1,1):bar(t+k*b*.187,.234,z,.049,.048,2.36,cream)
    bar(t,.235,z+.51,b,.05,.058,cream)
    if not ornate:return
    arc(t,z+1.14,b/2+.088,.241,.205,.101,cream)
    bar(t,.214,z-1.26,b+.39,.25,.128,cream)
    if z<5 and ornate:
        for j in range(-4,5):bar(t+j*b*.098,.294,z-.34,.018,.026,1.58,'786f62')
        for d in (-.91,.37):bar(t,.301,z+d,b,.035,.038,'817765')
    if z<5:
        for j in range(5):bar(t,.171,z-1.39-.113*j,b+.29-.26*j,.267,.114,cream)
        bar(t,.189,z+1.4,.29,.215,.34,cream)
    else:
        bar(t,.161,z-1.73,1.22,.19,.61,cream)
        bar(t,.27,z-1.73,1.065,.047,.46,gold)
        path([(t-.48,z-1.73),(t,z-1.49),(t+.48,z-1.73),(t,z-1.97),(t-.48,z-1.73)],.318,.042,clay)
def crest(m):
    top=[(-3.04,0),(-2.97,.83),(-2.62,1.11),(-2.07,1.34),(-1.41,1.43),(-.81,1.43),(-.44,1.78),(-.26,1.92),(0,1.98)]
    top+= [(-x,z) for x,z in reversed(top[:-1])]
    for (x,z),(u,v) in zip(top,top[1:]):
        face([(m+x,.29,h-.08),(m+x,.29,h+z),(m+u,.29,h+v),(m+u,.29,h-.08)],sand)
        face([(m+x,.29,h+z),(m+x,-.21,h+z),(m+u,-.21,h+v),(m+u,.29,h+v)],cream)
        face([(m+u,-.21,h-.08),(m+u,-.21,h+v),(m+x,-.21,h+z),(m+x,-.21,h-.08)],sand)
    path([(m+x,h+z) for x,z in top],.331,.085,cream)
    for s in (-1,1):
        tri=[(m,.345,h+.08),(m+s*.79,.345,h+1.16),(m+s*1.48,.345,h+.08)]
        face(tri if s>0 else tri[::-1],glass)
        path([(m,h+.08),(m+s*.25,h+.6),(m+s*.79,h+1.23),(m+s*1.21,h+.64),(m+s*1.48,h+.08)],.401,.081,cream)
        path([(m+s*.79,h+1.23),(m+s*1.52,h+1.26),(m+s*2.26,h+1.06),(m+s*2.92,h+.61)],.403,.062,cream)
    arc(m,h+1.64,.211,.211,.416,.065,cream,True)
def pier(t):
    bar(t,.14,h/2,.61,.388,h,cream)
    bar(t,.352,7.53,.32,.067,4.24,gold)
    bar(t,.328,4.69,.756,.21,1.21,cream)
    bar(t,.446,4.69,.364,.088,.78,gold)
    rod((t,.29,.77),(t,.29,4.12),.277,cream,n=10)
    for z in (.87,1.04,4.04,5.25,9.95,10.26):bar(t,.256,z,.765,.559,.115,cream)
    bar(t,.14,h+.56,.54,.49,1.22,clay)
    for k in range(5):bar(t,.31,h+.14+k*.15,.584,.19,.068,gold)
def door(t,b):
    bar(t,.211,2.71,b+.44,.39,3.54,cream)
    bar(t,.433,2.84,b,.086,3.04,glass)
    for j in range(5):bar(t+b*(j/4-.5),.50,2.77,.079,.065,3.19,cream)
    for z in (2.31,3.49,4.06):bar(t,.531,z,b,.075,.069,cream)
    bar(t,.519,1.69,b,.09,1.24,cream)
    for s in [-1,1]:rod((t+s*.123,.636,2.16),(t+s*.123,.636,2.61),.033,gold,n=6)
for i,(x,y) in enumerate(plan):
    u,v=plan[(i+1)%4]
    l=hypot(u-x,v-y)
    m=l/2
    prior=set(bm.verts)
    for bottom,top,col in [(-2,.83,slate),(.83,h,sand)]:
        face([(0,0,bottom),(0,0,top),(l,0,top),(l,0,bottom)],col)
    for z,b,d in [(.85,.14,.26),(5.32,.19,.373),(9.28,.092,.331),(10.16,.172,.51),(10.36,.174,.67)]:
        bar(m,.04,z,l+.21,d,b,cream)
    if i<3:
        for t in [.37,m-3.23,m+3.23,l-.37]:pier(t)
        for j in range(24):
            t=.59+j*(l-1.18)/23
            bar(t,.125,9.65,.664,.153,.61,gold)
            arc(t,9.76,.366,.221,.245,.068,cream)
            bar(t-.367,.213,9.546,.122,.152,.49,cream)
            bar(t,.171,5.34,.72,.143,.268,gold)
            bar(t,.257,5.34,.48,.046,.128,clay)
        for s in [-1,1]:
            a=m+s*(m+3.23)/2
            span=m-3.61
            bar(a,.11,h+.45,span,.038,.045,slate)
            for k in range(24):bar(a+(k-11.5)*span/24,.11,h+.261,.023,.029,.53,slate)
            arc(a,h+.45,1.17,.54,.13,.033,clay)
        if i<2:crest(m)
    if i==0:
        for t in [m+s*d for s in (-1,1) for d in (4.72,6.83,8.94)]:
            for z in (3.03,7.57):window(t,z,1.24)
        door(m,3.71)
        for s in (-1,1):
            rod((m+s*2.21,.32,1),(m+s*2.21,.32,4.06),.21,cream,n=10)
            path([(m+s*2.46,3.94),(m+s*2.04,4.04),(m+s*1.81,4.52),(m+s*1.42,4.63),(m,4.63)],.488,.127,cream)
        for k in range(32):
            a,b=2*pi*k/32,2*pi*(k+1)/32
            face([(m,.202,7.63),(m+1.36*cos(b),.202,7.63+1.36*sin(b)),(m+1.36*cos(a),.202,7.63+1.36*sin(a))],glass)
        for r in (1.36,1.52):arc(m,7.63,r,r,.26,.091 if r<1.4 else .046,cream,True)
        for j in (-1,0,1):bar(m+j*.63,.263,7.63,.068,.071,2.69-.32*abs(j),cream)
    elif i==1:
        for t in [m+s*d for s in (-1,1) for d in (5.16,8.05)]:
            for z in (3.03,7.57):window(t,z)
        for s in (-1,1):window(m+s*.79,7.57,1.29,False)
        window(m,3.03,1.73)
        window(m-2.24,3.03,.63,False)
        bar(3.98,.149,2.93,1.02,.16,1.54,'574e44')
        for k in range(6):bar(3.98,.253,2.46+.085*k,.74-.046*k,.05,.021,'ae9876')
    elif i==2:
        for z in (3.03,7.57):window(3.92,z)
        for centre in (3.85,l-3.85):
            for j in range(15):
                b=.66+.71*(1-abs(j-7)/7)**2
                t=centre+(j-7)*.432
                bar(t,.05,h+b/2,.433,.355,b,sand)
                bar(t,.049,h+b,.448,.43,.075,slate)
        bar(17.02,1.16,3.77,6.04,2.41,8.16,'bcaa99')
        bar(17.02,1.19,7.89,6.22,2.55,.18,slate)
        for t in (15.66,18.31):
            for z in (3.16,7.07):
                bar(t,2.393,z,1.24,.11,.867,cream)
                bar(t,2.465,z,1.11,.066,.732,glass)
                bar(t,2.51,z,.061,.041,.72,cream)
        door(10.43,2.69)
        for t in (9.21,11.67):window(t,7.03,1.29,False)
        bar(10.43,1.07,5.14,5.86,2.16,.28,slate)
        for t in (8.14,12.72):rod((t,1.67,-.23),(t,1.67,5.08),.204,cream,n=9)
        for k in range(29):bar(7.7+k*.195,2.071,5.733,.036,.048,1.03,slate)
        bar(10.43,2.071,6.244,5.64,.093,.076,slate)
    else:
        for k in range(6):
            for z in (3.03,7.57):window(2.08+k*3.4,z,1.34,False)
    rotate(prior,atan2(v-y,u-x),x,y)
verts,faces,pitch,tone=json.loads((root/'maps/roof-data.js').read_text().split('=',1)[1])[str(osm)]
check_eaves(plan,verts,local)
for indices in faces:
    f=bm.faces.new([bm.verts.new((*local(*verts[k][:2]),h+verts[k][2]*pitch)) for k in indices])
    f.normal_update()
    if f.normal.z<0:f.normal_flip()
    f.material_index=slot_for(tone)
finish('sotni68House','building')
for i in [0,2]:
    x,y=plan[i]
    u,v=plan[i+1]
    prior=set(bm.verts)
    for j in range(6):
        d=(2.88 if not i else 2.64)-j*.32
        b=5.65 if not i else 3.25
        t=w/2 if not i else 10.43
        bar(t,d/2,.17*(j+1)-.49,b,d,.98,'807972')
        bar(t,d-.03,.17*(j+1)-.032,b+.027,.087,.063,'b2ada3')
    rotate(prior,atan2(v-y,u-x),x,y)
for t in (4.29,16.58):
    bar(t,1.39,-.051,4.39,1.59,.18,'6d7847')
    for s in (-1,1):bar(t,1.39+s*.82,.038,4.53,.094,.141,'b4a996')
    for s in (-1,1):bar(t+s*2.21,1.39,.038,.104,1.59,.141,'b4a996')
finish('sotni68Site','site')
export('sotni-68-108637079.blend','sotni68Kit')
