"""Rear courts. Footprints and roof ridges from the map, finishes estimated."""
import json,sys
from math import atan2,hypot
from mesh_kit import bar,bm,rod
from square_kit import face,rotate
from site_export import root,scene,finish,export

osm=sys.argv[1]
scene['osm']=osm
edge,wall,cap,trim,walk={
    '132151445':(0,'b4b1a3','595752','9b9991',3.6),
    '132151676':(2,'c4bcb0','645f58','e1dace',4.2),
    '284493410':(1,'d6c6b7','938e82','ede7d7',4.2),
    '284493418':(6,'c69879','865548','e6dfce',5.6)
}[osm]
west=edge==6
hall=edge==0
long=edge==2
key='nwCourt'+osm[-3:]
rows=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
path=next(r[1] for r in rows if len(r)>4 and r[4]==int(osm))
p=[tuple(map(float,s.split(','))) for s in path[1:].split()]
X,Z=p[0]
reverse=sum(x*v-z*u for (x,z),(u,v) in zip(p,p[1:]))<0
h=7.04 if hall else 6.91 if west else 7.16
iron='4e524e'
for i,((x,z),(u,v)) in enumerate(zip(p,p[1:])):
    if reverse:x,z,u,v=u,v,x,z
    a,L=atan2(z-v,u-x),hypot(x-u,z-v)
    prior=set(bm.verts)
    bar(L/2,-.12,h/2-.75,L,.24,h+1.5,wall)
    bar(L/2,.016,.02,L+.03,.17,1.24,'807062')
    bar(L/2,.08,h/2,L+.05,.19,.16,trim)
    bar(L/2,.1,h-.12,L+.21,.38,.21,cap)
    for t in (.23,L-.23):
        bar(t,.05,h/2,.45,.16,h,'a19384')
        rod((t,.24,.21),(t,.24,h-.08),.064,'736e67')
        rod((t,.24,.21),(t,.52,.13),.062,'736e67')
    if hall or long:bar(L/2,.12,h-.31,L+.32,.42,.49,trim)
    n=max(1,round(L/(5.8 if hall else 3.28 if long else 3.64)))
    for j in range(n):
        t=L*(j+.5)/n
        entry=i==edge and j==n//2
        if hall:
            bar(j*L/n+.14,.12,h/2,.28,.31,h,'938f85')
            w=L/n-.93
            bar(t,.08,4.94,w,.18,2.38,iron)
            for k in range(5):
                bar(t+w*((k+.5)/5-.5),.21,4.94,w/5-.085,.1,2.21,'576772')
            bar(t,.29,5.35,w,.08,.08,trim)
            if entry:
                origin=(a,x-X,Z-z)
                entrance=t
                bar(t,.09,1.71,3.54,.25,3.42,iron)
                for k in range(13):bar(t,.24,.14+k*.25,3.31,.1,.23,'777e7a')
                bar(t,.91,3.59,4.28,1.96,.14,cap)
                for side in (-1,1):
                    rod((t+side*1.98,.2,3.1),(t+side*1.98,1.71,3.52),.038,iron)
            else:
                for k in range(4):bar(t,.18,.98+.68*k,w+.42,.12,.068,'79787a')
            continue
        if entry:
            origin=(a,x-X,Z-z)
            entrance=t
            bar(t,.09,1.36,2.14,.28,2.72,iron)
            for s in (-1,1):
                bar(t+s*.48,.26,1.49,.86,.075,2.11,'526471')
                bar(t+s*.16,.37,1.22,.046,.09,.58,trim)
                rod((t+s*1.22,.14,3.32),(t+s*1.22,1.35,2.9),.037,iron)
            bar(t,.79,2.84,2.99,1.72,.15,iron)
            bar(t,1.59,2.86,3,.14,.21,cap)
        for floor in range(2):
            if entry and not floor:continue
            y=h*(floor+.55)/2
            w=min(2.14 if long else 1.76 if west else 1.53,L/n-.98)
            bar(t,.09,y,w+.19,.18,1.92,trim)
            bar(t,.205,y,w,.08,1.73,'50616a' if (j+i)%3 else '465862')
            for k in ([-.28,.28] if west or long else [0]):
                bar(t+k*w,.27,y,.063,.06,1.74,trim)
            bar(t,.27,y+.38,w,.06,.061,trim)
            bar(t,.18,y-.97,w+.28,.42,.09,'918980')
            if west:bar(t,.14,y+1.16,w+.42,.29,.26,trim)
            elif floor and j%2==0:
                bar(t,.1,y-1.29,w+.16,.17,.42,'b8a594')
    rotate(prior,a,x-X,Z-z)
if hall or long:
    roof=[(x-X,Z-z,h) for x,z in p[:-1]]
    if reverse:face(roof,cap)
    else:face(roof[::-1],cap)
    for k in range(3):
        x,y=((1+7*k,-13-7.7*k) if hall else (-3-7*k,-12-6.64*k))
        bar(x,y,h+.38,1.35,1.21,.82,'928f87')
        bar(x,y,h+.82,1.56,1.43,.12,iron)
        for j in range(4):bar(x,y+.62,h+.23+j*.113,1.14,.06,.065,iron)
else:
    plan=json.JSONDecoder().raw_decode((root/'maps/roof-data.js').read_text().split('"'+osm+'":')[1])[0]
    verts=[(x-X,Z-z,h+d*plan[2]) for x,z,d in plan[0]]
    seams=set()
    for ids in plan[1]:
        face([verts[j] for j in reversed(ids)],cap)
        for j,k in zip(ids,ids[1:]+ids[:1]):
            if min(j,k)>=len(p)-1:seams.add(tuple(sorted((j,k))))
    for j,k in sorted(seams):rod(verts[j],verts[k],.062,'704737' if west else '716e66')
finish(key+'House','building')
prior=set(bm.verts)
if hall:
    for j in range(5):
        for k in range(5):
            bar(entrance+(k-2)*.86,.36+.72*j,.016,.847,.706,.05,'9b988e' if (j+k)%3 else 'a09b91')
    for side in (-1,1):
        for j in range(2):
            bar(entrance+side*2.23,.9+j*1.8,.062,.15,1.78,.16,trim)
else:
    for j in range(round(walk/.7)):
        for k in (-1,0,1):
            bar(entrance+k*.84,.35+j*.7,.018,.829,.69,.059,'b2a08c' if (j+k)%3 else 'a79887')
    bar(entrance,.42,.087,2.69,.87,.17,'938b80')
    for s in (-1,1):
        for k in range(4):bar(entrance+s*1.36,.35+k*.7,.046,.13,.69,.17,'847967')
    if not west and not long:
        # Turn at the end of the landing towards the neighbouring workshop drive.
        for j in range(5):
            for k in range(2):
                bar(entrance+1.61+j*.7,3.15+.7*k,.018,.69,.69,.059,'ab9c89')
rotate(prior,*origin)
if hall:
    # Estimated driveway from the threshold to the mapped dead end, west of the tree.
    from math import cos,sin,ceil
    a,ox,oy=origin
    driveway=[[X+ox+entrance*cos(a)-walk*sin(a),Z-oy-entrance*sin(a)-walk*cos(a)],
              [113.2,351.7],[108.4,348.6],[106.5,345.4],[106.28,340.16]]
    last=None
    for j,((x,z),(u,v)) in enumerate(zip(driveway,driveway[1:])):
        length=hypot(u-x,v-z)
        n=ceil(length/.75)
        for k in range(n+1):
            if j and not k:continue
            f=k/n
            dx,dz=(u-x)/length,(v-z)/length
            if j==0 and k==0:dx,dz=-sin(a),-cos(a)
            if k==n and j+2<len(driveway):
                m,b=driveway[j+2]
                dx,dz=m-x,b-z
                norm=hypot(dx,dz)
                dx,dz=dx/norm,dz/norm
            row=[(x-X+f*(u-x)+s*dz,Z-z-f*(v-z)+s*dx,.038) for s in (-1.92,-1.78,1.78,1.92)]
            if last:
                for q in range(3):
                    face([last[q],row[q],row[q+1],last[q+1]],'817d73' if q==1 else 'a69d8c')
            last=row
finish(key+'Site','site')
export(f'{key}-{osm}.blend',key+'Kit',layout=True)
with (root/'maps/assets'/f'{key}Kit.js').open('a') as f:
    f.write('const '+key+'Plot='+json.dumps([edge,entrance,0,walk,reverse])+'\n')
    if hall:f.write('const nwHallDrive='+json.dumps(driveway)+'\n')
