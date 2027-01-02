"""L-shaped wing between Shevchenko 5 and 7."""
import json
from math import atan2,hypot
from mesh_kit import bm,bar
from site_export import root,scene,finish,export
from square_kit import face,rotate
scene['osm']='1058024646'
rows=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
path=next(r[1] for r in rows if len(r)>4 and r[4]==1058024646)
plan=[(x-895.42,320.66-z) for x,z in (map(float,s.split(',')) for s in path[1:].split()[:-1])]
face([(*p,8.5) for p in reversed(plan)],'60616a')
for i,(x,y) in enumerate(plan):
    u,v=plan[(i+1)%len(plan)]
    # Walk from the corner by number 7 towards the main doors.
    l,a=hypot(u-x,v-y),atan2(v-y,u-x)
    before=set(bm.verts)
    face([(0,0,-2),(0,0,8.5),(l,0,8.5),(l,0,-2)],'eae8df' if i in (5,6) else 'dba693')
    bar(l/2,0,-.38,l,.15,2.4,'958d80')
    bar(l/2,0,8.38,l+.19,.44,.28,'f3eee1')
    if i==6:
        for t in (l*.28,l*.72):
            bar(t,.08,6.14,1.81,.16,2.46,'faf6eb')
            bar(t,.18,6.14,1.64,.08,2.31,'354c55')
            for s in (-1,1):bar(t+s*.28,.24,6.14,.067,.08,2.31,'faf6eb')
            bar(t,.24,6.63,1.68,.08,.08,'faf6eb')
        bar(l*.5,.1,1.98,1.91,.24,3.12,'f1ebdb')
        bar(l*.5,.24,1.98,1.68,.12,2.88,'80593e')
    if i==5:
        for j in range(5):
            t=(j+.5)*l/5
            bar(t,.08,4.27,1.36,.16,5.64,'efe6db')
            bar(t,.19,4.27,1.14,.085,5.47,'354c55')
            for z in [2.8,5.84]:bar(t,.24,z,1.17,.09,.11,'e6d9cd')
        bar(l-.2,.14,4.18,.13,.15,8.34,'8d7667')
    rotate(before,a,x,y)
finish('radonWingHouse','building')
x,y=plan[5]
u,v=plan[6]
before=set(bm.verts)
l=hypot(u-x,v-y)
for j in range(10):
    bar(l*(j+.5)/10,.37,-.068,l/10-.013,.68,.18,'aba396')
rotate(before,atan2(v-y,u-x),x,y)
x,y=plan[6]
u,v=plan[7]
before=set(bm.verts)
for j in range(4):bar(hypot(u-x,v-y)/2,.26+j*.32,.24-j*.15,2.8,.34,.47,'ada69a')
rotate(before,atan2(v-y,u-x),x,y)
finish('radonWingSite','site')
export('radonWing-1058024646.blend','radonWingKit')
