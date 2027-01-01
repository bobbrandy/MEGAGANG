"""Roseva street houses. Local origin at the first OSM point."""
import json,sys,bpy
from math import hypot,atan2,cos,sin
from mesh_kit import bar,bm,rod
from square_kit import face,rotate
from site_export import root,scene,finish,export

osm=sys.argv[1]
scene['osm']=osm
shop=osm=='284496634'
key={'284496634':'roseFive','284496632':'roseThree'}[osm]
rows=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
path=next(r[1] for r in rows if len(r)>4 and r[4]==int(osm))
p=[tuple(map(float,s.split(','))) for s in path[1:].split()]
X,Z=p[0]
h,wall,cap=(3.47,'ad664e','703830') if shop else (3.85,'d9c9ae','656861')
from square_kit import window
for i,((x,z),(u,v)) in enumerate(zip(p,p[1:])):
    if shop:x,z,u,v=u,v,x,z
    a=atan2(z-v,u-x)
    L=hypot(u-x,v-z)
    prior=set(bm.verts)
    front=i==(0 if not shop else 3)
    bar(L/2,-.12,h/2-.75,L,.24,h+1.5,wall)
    bar(L/2,.02,.02,L+.04,.17,1.05,'75635a')
    bar(L/2,.055,h-.12,L+.19,.36,.25,'ede5d8')
    bar(L/2,.23,h-.14,L+.25,.13,.11,'69605b')
    for t in (.18,L-.18):
        rod((t,.23,.26),(t,.23,h-.11),.063,'807c74')
        rod((t,.23,.26),(t,.44,.17),.062,'807c74')
    count=5 if front else round(L/3.6)
    for j in range(count):
        t=L*(j+.5)/count
        if front and j==(1 if shop else 2):
            entrance=t
            bar(t,.08,1.24,1.52,.23,2.52,'f3eee1')
            bar(t,.21,1.59,1.23,.06,1.54,'384954')
            bar(t,.26,1.56,.075,.05,1.59,'eee9e1')
            bar(t-.19,.31,1.12,.044,.08,.36,'656568')
            bar(t,.51,2.66,2.07,1.17,.12,cap)
            for k in (-1,1):
                rod((t+k*.91,.15,2.19),(t+k*.91,.94,2.62),.038,'49484a')
                if shop:
                    bar(t+k*1.17,.066,1.61,.53,.105,1.81,'723237')
                    for m in range(5):bar(t+k*1.17,.13,2.13-m*.21,.33,.02,.026,'dfbf96')
        else:
            window(t,1.76,1.68 if shop else 1.42,1.38 if shop else 1.8)
            if shop and front:
                bar(t,.21,2.66,1.96,.28,.29,'4e4744')
                for k in (-1,1):bar(t+k*.92,.17,1.79,.065,.09,1.45,'645957')
    if front:
        for t in ([4,12] if shop else [12.6]):
            bar(t,-3.3,h+1.36,.71,.83,2.73,'975a44')
            bar(t,-3.3,h+2.75,.85,.96,.16,'504b48')
        origin=(a,x-X,Z-z)
    rotate(prior,a,x-X,Z-z)
plan=json.JSONDecoder().raw_decode((root/'maps/roof-data.js').read_text().split('"'+osm+'":')[1])[0]
verts=[(x-X,Z-z,h+d*(.32 if shop else .39)) for x,z,d in plan[0]]
seams=set()
for ids in plan[1]:
    face([verts[j] for j in reversed(ids)],cap)
    for j,k in zip(ids,ids[1:]+ids[:1]):
        if max(j,k)>=len(p)-1:seams.add(tuple(sorted((j,k))))
for j,k in sorted(seams):rod(verts[j],verts[k],.057,cap)
finish(key+'House','building')
prior=set(bm.verts)
for j in range(11 if shop else 6):
    for k in (-1,1):
        bar(entrance+k*.46,.34+j*.63,.022,.907,.618,.061,'b6aa98' if (j+k)%3 else 'a69889')
if shop:bar(entrance,7.13,.022,1.825,.37,.061,"a69889")
bar(entrance,.41,.094,1.98,.8,.18,'8a8275')
rotate(prior,*origin)
finish(key+'Site','site')
export(f'{key}-{osm}.blend',key+'Kit',layout=True)
