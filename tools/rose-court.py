"""Estimated service buildings behind Roseva. Local origin at the first OSM point."""
import json,sys,bpy
from math import hypot,atan2,cos,sin
from mesh_kit import bar,bm,rod
from square_kit import face,rotate
from site_export import root,scene,finish,export

osm=sys.argv[1]
scene['osm']=osm
key={'284496272':'roseGarage','284496271':'roseUtility'}[osm]
garage=key=='roseGarage'
rows=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
path=next(r[1] for r in rows if len(r)>4 and r[4]==int(osm))
p=[tuple(map(float,s.split(','))) for s in path[1:].split()]
X,Z=p[0]
h,wall,cap=(3.58,'d6c6b7','5c5b57') if garage else (3.17,'b4b1a3','747574')
iron='454b48'
doors=[]
for i,((u,v),(x,z)) in enumerate(zip(p,p[1:])):
    # Both footprints run counterclockwise in the source map's screen space.
    a=atan2(z-v,u-x)
    L=hypot(u-x,v-z)
    x,y=x-X,Z-z
    prior=set(bm.verts)
    bar(L/2,-.12,h/2-.75,L,.24,h+1.5,wall)
    bar(L/2,.016,-.05,L+.034,.18,1.08,'726d64')
    bar(L/2,.07,h-.12,L+.15,.31,.2,'bdb5a8')
    bar(L/2,.19,h-.03,L+.21,.13,.11,iron)
    for t in (.15,L-.15):
        rod((t,.21,.23),(t,.21,h-.04),.069,'676964')
        rod((t,.21,.23),(t,.49,.11),.073,'676964')
    count=round(L/4.15)
    if garage and i in (1,2):
        doors.extend((x,y,a,L*(j+.5)/count) for j in range(count))
    elif not garage and i==1:
        doors.append((x,y,a,L*.32))
        for j in range(7):bar(.74*L,.1,2.1+j*.085,1.57,.18,.064,iron)
    else:
        for j in range(count):
            if garage and i==4 and not j%2:continue
            t=L*(j+.5)/count
            bar(t,.08,2.25,2.04,.18,.86,'e3ded1')
            bar(t,.2,2.25,1.88,.085,.72,'576670')
            for k in (-1,1):bar(t+k*.315,.26,2.25,.046,.048,.73,'c3c0b9')
            bar(t,.18,1.79,2.12,.36,.076,'908f86')
    rotate(prior,a,x,y)
plan=json.JSONDecoder().raw_decode((root/'maps/roof-data.js').read_text().split('"'+osm+'":')[1])[0]
verts=[(x-X,Z-z,h+d*plan[2]) for x,z,d in plan[0]]
seams=set()
for ids in plan[1]:
    face([verts[j] for j in reversed(ids)],cap)
    for j,k in zip(ids,ids[1:]+ids[:1]):
        if max(j,k)>=len(p)-1:seams.add(tuple(sorted((j,k))))
for j,k in sorted(seams):rod(verts[j],verts[k],.057,'787670')
finish(key+'House','building')
w=3.02 if garage else 1.53
H=2.78 if garage else 2.37
bar(0,.092,H/2,w+.21,.24,H+.12,iron)
for s in (-1,1):
    t=s*w/4
    bar(t,.24,H/2,w/2-.037,.086,H-.09,'586c68' if garage else '665d4e')
    for j in range(6):
        bar(t+(j-2.5)*w/13,.3,H/2,.027,.039,H-.23,'495957' if garage else '544c41')
    for z in (.26,H-.24):bar(s*(w/2-.12),.34,z,.22,.07,.07,iron)
    bar(s*.118,.365,1.18,.047,.085,.34,'b9b29f')
    if garage:
        bar(t,.346,.41,w/2-.084,.056,.55,'485652')
        bar(t,.35,1.77,w/2-.083,.04,.065,iron)
    else:
        bar(t,.35,H-.48,.45,.05,.31,iron)
        for k in range(4):bar(t,.395,H-.58+.07*k,.39,.07,.027,'979383')
bar(0,.36,H+.19,w+.36,.94,.096,'5a5d58')
bar(0,.41,H+.11,.47,.16,.08,'ebdfbe')
finish(key+'Door','building')
for j in range(4):
    for k in (-1,1):
        bar(k*(w+.36)/4,.45+j*.77,.006,(w+.36)/2-.018,.75,.062,
            'afa79a' if (j+k)%3 else 'a69d91')
bar(0,.22,.05,w+.16,.39,.11,'88867d')
finish(key+'Site','site')
anchors=[]
for j,(x,y,a,t) in enumerate(doors):
    u,v=x+t*cos(a),y+t*sin(a)
    for part in ('Door','Site'):
        src=bpy.data.objects[key+part]
        ob=src if not j else src.copy()
        if j:src.users_collection[0].objects.link(ob)
        ob.location=(u,v,0)
        ob.rotation_euler.z=a
    anchors.append([round(X+u,4),round(Z-v,4),round(a,7)])
export(f'{key}-{osm}.blend',key+'Kit',layout=True)
with (root/'maps/assets'/f'{key}Kit.js').open('a') as f:
    f.write('const '+key+'Entries='+json.dumps(anchors)+'\n')
