"""Roseva street houses. Local origin at the first OSM point."""
import json,sys,bpy
from math import hypot,atan2,cos,sin
from mesh_kit import bar,bm,rod
from square_kit import face,rotate
from site_export import root,scene,finish,export

osm=sys.argv[1]
scene['osm']=osm
four=osm=='284493404'
shop=osm=='284496634'
key={'284493404':'roseFour','284496634':'roseFive','284496632':'roseThree'}[osm]
rows=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
path=next(r[1] for r in rows if len(r)>4 and r[4]==int(osm))
p=[tuple(map(float,s.split(','))) for s in path[1:].split()]
X,Z=p[0]
h,wall,cap=(3.47,'ad664e','703830') if shop else (3.85,'d9c9ae','656861')
if four:h,wall,cap=3.14,'b47a5b','88867b'
from square_kit import window
for i,((x,z),(u,v)) in enumerate(zip(p,p[1:])):
    if shop or four:x,z,u,v=u,v,x,z
    a=atan2(z-v,u-x)
    L=hypot(u-x,v-z)
    prior=set(bm.verts)
    front=i==(1 if four else 3 if shop else 0)
    bar(L/2,-.12,h/2-.75,L,.24,h+1.5,wall)
    bar(L/2,.02,.02,L+.04,.17,1.05,'75635a')
    bar(L/2,.055,h-.12,L+.19,.36,.25,'ede5d8')
    bar(L/2,.23,h-.14,L+.25,.13,.11,'69605b')
    for t in (.18,L-.18):
        rod((t,.23,.26),(t,.23,h-.11),.063,'807c74')
        rod((t,.23,.26),(t,.44,.17),.062,'807c74')
    count=(4 if four else 5) if front else round(L/3.6)
    for j in range(count):
        t=L*(j+.5)/count
        if four and i==2 and 10<t<21:continue
        if front and j==(1 if shop else 2):
            entrance=t
            frontage=L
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
            if four and front:
                for k in (-1,1):
                    bar(t+k*.8,.15,1.76,.11,.14,1.92,'7e4938')
                bar(t,.2,2.77,1.88,.21,.14,'824933')
                for k in range(-3,4):bar(t+k*.18,.24,1.73,.024,.035,1.67,'513e33')
            if shop and front:
                bar(t,.21,2.66,1.96,.28,.29,'4e4744')
                for k in (-1,1):bar(t+k*.92,.17,1.79,.065,.09,1.45,'645957')
    if front and not four:
        if shop:
            bar(L/2,.095,h-.31,L,.22,.16,'e5ded2')
            for k in range(1,18):
                bar(L/2,.012,.59+.14*k,L,.018,.012,'935442')
        else:
            for k in range(19):
                bar(L/2,.013,.61+.15*k,L,.02,.017,'aa9789')
            bar(L/2,.59,2.93,L-.15,1.32,.08,'bfc4c1')
            for k in range(6):
                t=.23+(L-.46)*k/5
                rod((t,.11,2.38),(t,1.16,2.9),.026,'383b39')
    if four and front:
        rod((.08,.27,h-.23),(L-.08,.27,h-.23),.064,'744734')
        bar(L/2,.09,h-.38,L,.19,.09,'dbccae')
    if front:
        for t in ([4,12] if shop else [3.7] if four else [12.6]):
            bar(t,-3.3,h+1.36,.71,.83,2.73,'975a44')
            bar(t,-3.3,h+2.75,.85,.96,.16,'504b48')
        origin=(a,x-X,Z-z)
    rotate(prior,a,x-X,Z-z)
plan=json.JSONDecoder().raw_decode((root/'maps/roof-data.js').read_text().split('"'+osm+'":')[1])[0]
verts=[(x-X,Z-z,h+d*(.32 if shop else .47 if four else .39)) for x,z,d in plan[0]]
seams=set()
for ids in plan[1]:
    face([verts[j] for j in reversed(ids)],cap)
    for j,k in zip(ids,ids[1:]+ids[:1]):
        if max(j,k)>=len(p)-1:seams.add(tuple(sorted((j,k))))
for j,k in sorted(seams):rod(verts[j],verts[k],.07,'884a35' if four else cap)
finish(key+'House','building')
prior=set(bm.verts)
for j in range(11 if shop else 12 if four else 6):
    for k in (-1,1):
        bar(entrance+k*.46,.34+j*.63,.022,.907,.618,.061,'b6aa98' if (j+k)%3 else 'a69889')
if shop:bar(entrance,7.13,.022,1.825,.37,.061,"a69889")
bar(entrance,.41,.094,1.98,.8,.18,'8a8275')
if four:
    # Preserve the 2.84 m walk-through aligned with the existing collision gaps.
    from math import ceil
    for lo,hi in [(0,entrance-1.42),(entrance+1.42,frontage)]:
        n=ceil((hi-lo)/2.12)
        w=(hi-lo)/n
        for j in range(n):
            t=lo+w*(j+.5)
            bar(t,4.5,.12,w,.21,.46,'7b7166')
            for k in (-1,1):
                bar(t+k*(w/2-.05),4.5,.74,.1,.15,1.66,'504339')
            bar(t,4.5,.91,w-.11,.085,1.29,'944f3c' if hi<frontage else '816754')
            for k in range(1,9):
                bar(t+w*(k/9-.5),4.56,.91,.032,.06,1.29,'743f30')
            for level in (.33,1.53):
                bar(t,4.56,level,w,.1,.066,'554032')
    for k in (-1,1):
        for level in (.46,1.35):
            bar(entrance+k*1.63,4.63,level,.35,.04,.075,'483d35')
    bar(entrance-1.58,4.62,1.23,.51,.21,.36,'685a4b')
    bar(entrance-1.58,4.74,1.31,.37,.025,.037,'292728')
rotate(prior,*origin)
finish(key+'Site','site')
export(f'{key}-{osm}.blend',key+'Kit',layout=True)
