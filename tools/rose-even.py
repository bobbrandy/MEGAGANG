"""Roseva north side. Local XY in metres, origin at the first OSM vertex."""
from math import hypot,atan2,ceil
import json,sys
from mesh_kit import bar,bm,rod
from square_kit import face,rotate
from site_export import root,scene,finish,export

osm=sys.argv[1]
scene['osm']=osm
# edge, bays, entrance, height, walls, roof, trim, fence, paving, pitch
edge,count,door,h,wall,cap,trim,depth,walk,pitch={
 420:(1,5,0,3.54,'b67b59','80776c','e0d9c5',4.5,15.95,.46),
 423:(0,5,0,3.25,'dbbd93','746e66','704835',0,1.48,.38),
 426:(3,3,0,3.13,'c9b9a2','87847b','ece7cf',3.85,7.24,.47),
 428:(1,3,1,3.37,'e5ddcb','62554a','845336',4.35,6.45,.42),
 430:(1,3,2,3.26,'d7b797','894b34','ebe4d9',0,16.28,.52),
 436:(1,3,2,3.03,'bd8368','814437','49413b',4.5,7.3,.44),
 438:(2,3,0,2.95,'b2ada3','887f74','624839',0,2.52,.38),
 411:(2,8,3,3.35,'b1aea3','756859','566462',0,2.1,.24),
 412:(1,5,2,4.38,'b4b1a3','777875','515454',0,3.5,0)
}[int(osm[-3:])]
code=int(osm[-3:])
key='roseEven'+str(code)
rows=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
path=next(r[1] for r in rows if len(r)>4 and r[4]==int(osm))
p=[tuple(map(float,s.split(','))) for s in path[1:].split()]
X,Z=p[0]
reverse=sum(x*v-z*u for (x,z),(u,v) in zip(p,p[1:]))<0
for i,((x,z),(u,v)) in enumerate(zip(p,p[1:])):
    if reverse:x,z,u,v=u,v,x,z
    a,L=atan2(z-v,u-x),hypot(x-u,z-v)
    front=i==edge
    prior=set(bm.verts)
    bar(L/2,-.12,h/2-.75,L,.24,h+1.5,wall)
    bar(L/2,.016,.02,L+.03,.17,1.05,'807062')
    bar(L/2,.095,h-.12,L+.18,.36,.19,cap)
    if code in (420,436) and L>3:
        # Flat mortar strips to avoid six faces per joint.
        for r in range(1,int((h-.78)/.14)):
            level=.54+.14*r
            face([(0,.005,level),(0,.005,level+.012),(L,.005,level+.012),(L,.005,level)],'a37760')
        if code==436:
            for t in (.22,L-.22):
                for r in range(9):bar(t,.055,.65+r*.24,.44,.135,.221,'bb967f')
    if code==428:
        bar(L/2,.055,.68,L,.14,.08,'bda16e')
        bar(L/2,.09,h-.27,L,.18,.093,'7f4a31')
    if code==420:rod((0,.17,h-.59),(L,.17,h-.59),.031,'aa8e51')
    for t in (.16,L-.16):
        rod((t,.22,.21),(t,.22,h-.08),.058,'736e67')
        rod((t,.22,.21),(t,.43,.13),.06,'736e67')
    n=count if front else max(1,round(L/(5 if code<420 else 3.65)))
    for j in range(n):
        t=L*(j+.5)/n
        if front:
            origin=(a,x-X,Z-z)
            frontage=L
            if j==door:entrance=t
        if front and (j==door or code==411):
            if code<420:
                width=3.12 if code==411 else 3.54
                height=h-.66
                bar(t,.08,height/2,width+.17,.18,height+.12,'393b38')
                for side in (-1,1):
                    bar(t+side*width/4,.22,height/2,width/2-.035,.13,height-.08,trim if j%3 else '676662')
                    bar(t+side*.12,.34,1.22,.04,.06,.24,'302f2e')
                for k in range(12):bar(t+width*((k+.5)/12-.5),.3,height/2,.032,.04,height-.19,'484b48')
                for side in (-1,1):
                    for z in (.35,height-.42):
                        bar(t+side*(width/2-.16),.34,z,.31,.06,.076,'343633')
                bar(t,.36,1.04,.24,.055,.12,'393731')
                bar(t,.42,height+.14,width+.21,.96,.09,cap)
            else:
                bar(t,.08,1.22,1.43,.22,2.44,'644637')
                bar(t,.21,1.77,.91,.06,.87,'495663')
                bar(t+.42,.29,1.13,.052,.09,.26,'c9b392')
                bar(t,.45,2.55,1.91,.99,.1,cap)
                if code in (423,426,430,438):
                    for side in (-1,1):
                        rod((t+side*.78,.15,2.13),(t+side*.78,.83,2.5),.03,'514c47')
                    bar(t,.27,.078,1.48,.54,.15,'887f74')
                if code==428:
                    for side in (-1,1):
                        bar(t+side*1.49,.89,1.25,1.03,1.86,2.65,'ab643a')
                        for k in range(7):bar(t+side*(1.04+k*.15),1.843,1.31,.025,.05,2.58,'78442d')
                        bar(t+side*1.48,1.9,1.62,.65,.1,.79,'664430')
                        for k in (-1,1):bar(t+side*1.48+k*.146,1.97,1.62,.25,.04,.69,'52606a')
                        bar(t+side*1.08,1.02,2.95,2.36,2.49,.15,'78412a',side*.34)
            continue
        if code<420:
            bar(t,.11,h-.99,2.26,.19,.91,trim)
            for k in (-1,0,1):bar(t+k*.72,.24,h-.99,.65,.09,.74,'455462')
            bar(t-L/n*.46,.09,h/2,.24,.34,h,'918e80')
            continue
        w=1.09 if code in (428,436) else 1.41
        H=1.58 if code!=438 else 1.28
        y=.89+H/2
        bar(t,.048,y,w+.19,.12,H+.17,trim)
        bar(t,.13,y,w,.053,H,'475764')
        bar(t,.17,y,.063,.043,H,trim)
        if code in (423,426,430,438):
            for side in (-1,1):
                bar(t+side*(w/2+.033),.138,y,.073,.085,H+.12,trim)
            bar(t,.171,y+H/2+.044,w+.18,.135,.094,trim)
        if code==436:
            bar(t,.065,y+H/2+.155,w+.4,.17,.165,'ca9e7f')
            for side in (-1,1):bar(t+side*.45,.174,y,.043,.045,H,trim)
        if code!=423:bar(t,.171,y+.23*H,w,.05,.061,trim)
        bar(t,.15,.8,w+.32,.37,.11,trim)
    if front and code>=420:
        for t in ([5.2,11.3] if code==420 else [L*.33]):
            bar(t,-2,h+.9,.52,.62,1.96,'9e6143')
            bar(t,-2,h+1.91,.66,.74,.1,'604d43')
    rotate(prior,a,x-X,Z-z)
if code==412:
    # Split the concave industrial roof at the return.
    for ids in ((0,1,4,5),(1,2,3,4)):
        face([(p[j][0]-X,Z-p[j][1],h) for j in reversed(ids)],cap)
    for k in range(3):
        bar(2+2*k,-13-4*k,h+.39,1.58,1.44,.78,'878681')
        bar(2+2*k,-13-4*k,h+.85,1.85,1.7,.18,'514f49')
else:
    plan=json.JSONDecoder().raw_decode((root/'maps/roof-data.js').read_text().split('"'+osm+'":')[1])[0]
    verts=[(x-X,Z-z,h+d*pitch) for x,z,d in plan[0]]
    for ids in plan[1]:face([verts[j] for j in reversed(ids)],cap)
    rod(verts[4],verts[5],.065,cap)
finish(key+'House','building')
prior=set(bm.verts)
n=ceil(walk/.68)
width=frontage if code==411 else 4 if code==412 else 1.52
for j in range(n):
    for k in (-1,1):bar((frontage/2 if code==411 else entrance)+k*width/4,(j+.5)*walk/n,.018,width/2-.017,walk/n-.016,.055,'a9937e' if j%2 else 'b2a08c')
if code in (411,412):
    for k in range(10):
        bar((frontage/2 if code==411 else entrance)-1.35+.3*k,walk-.17,.054,.26,.18,.012,'494b48')
if depth:
    for lo,hi in [(0,entrance-1.42),(entrance+1.42,frontage)]:
        if hi-lo<.65:continue
        n=ceil((hi-lo)/2.3)
        w=(hi-lo)/n
        for j in range(n+1):
            t=lo+j*w
            bar(t,depth,.82,.13,.18,1.89,'675f54')
            if j==n:break
            t+=w/2
            c={420:'827766',426:'6c5744',428:'317365',436:'746759'}[code]
            if code==436:
                from math import pi,sin,cos
                stone='b9b5a7'
                bar(t,depth,.375,w,.12,.87,stone)
                for k in range(12):
                    x0=t-w/2+w*k/12
                    z0=1.28+.32*sin(k*pi/12)
                    z1=1.28+.32*sin((k+1)*pi/12)
                    rod((x0,depth,z0),(x0+w/12,depth,z1),.065,stone,n=5)
                    if k%2:bar(x0,depth,(z0+.8)/2,.046,.078,z0-.8,stone)
                    if k in (3,6,9):
                        for m in range(8):
                            def point(q):
                                return (x0+.118*cos(q*pi/4),depth+.045,1.054+.118*sin(q*pi/4))
                            rod(point(m),point(m+1),.025,stone,n=4)
                continue
            if code==428 and j==0:
                rod((t-w*.42,depth+.12,1.45),(t+w*.42,depth+.12,.14),.055,c,n=5)
            for k in range(12):bar(t+w*((k+.5)/12-.5),depth+.04,.8,w/16,.067,1.69,c)
            for y in (.49,1.59):bar(t,depth,y,w,.1,.064,c)
if code==420:
    import bmesh,random
    from math import cos,sin
    from mesh_kit import paint,Matrix
    rng=random.Random(code)
    for t,height in [(6.5,7.2),(10.1,8.5),(14.8,6.9)]:
        rod((t,4.2,-.18),(t+.29,4.2,height),.137,'dfdbce',.038)
        for k in range(13):
            z=.44+k*.31
            bar(t+.29*z/height,4.31,z,.14,.04,.05,'544c41')
        for k in range(14):
            angle=k*2.4
            z=height*(.35+.042*k)
            spread=1.27-k*.055
            x,y=t+.21+cos(angle)*spread,4.2+sin(angle)*spread
            rod((t+.2,4.2,z),(x,y,z+1.14),.042,'665d48',.014,5)
            mat=Matrix.Translation((x,y,z+1.22)) @ Matrix.Diagonal((.86,.89,1.31,1))
            paint(bmesh.ops.create_icosphere(bm,subdivisions=2,radius=rng.uniform(.78,1.16),matrix=mat),rng.choice(['708849','617843','86994f','789147']))
rotate(prior,*origin)
finish(key+'Site','site')
export(f'{key}-{osm}.blend',key+'Kit',layout=True)
# Source of truth for both placement and collision frames.
with (root/'maps/assets'/f'{key}Kit.js').open('a') as f:
    f.write('const '+key+'Plot='+json.dumps([edge,entrance,depth,walk,reverse])+'\n')
