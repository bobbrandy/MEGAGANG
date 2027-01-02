"""Roseva 8 and 16. Street details from the 2011 view, rear elevations estimated."""
import json,sys
from math import hypot,atan2,pi,sin,cos
from mesh_kit import bar,bm,rod
from square_kit import face,rotate,window
from site_export import root,scene,finish,export

osm=sys.argv[1]
scene['osm']=osm
key={'284493409':'roseEight','284493413':'roseSixteen'}[osm]
two=key=='roseSixteen'
rows=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
path=next(r[1] for r in rows if len(r)>4 and r[4]==int(osm))
p=[tuple(map(float,s.split(','))) for s in path[1:].split()]
X,Z=p[0]
h=6.52 if two else 3.43
wall='d7cdb5' if two else 'af6c50'
roof='55473f' if two else '73746b'
white='efece1'
for i,((u,v),(x,z)) in enumerate(zip(p,p[1:])):
    L,a=hypot(u-x,z-v),atan2(z-v,u-x)
    prior=set(bm.verts)
    front=i==int(two)
    bar(L/2,-.12,h/2-.75,L,.24,h+1.5,wall)
    bar(L/2,.016,.02,L+.03,.17,1.05,'75635a')
    bar(L/2,.03,h-.18,L+.08,.22,.35,'945d43')
    bar(L/2,.13,h-.02,L+.38,.45,.12,roof)
    for t in (.15,L-.15):
        rod((t,.25,.23),(t,.25,h-.08),.06,'796e61')
    n=(7 if two else 6) if front else round(L/3.48)
    for j in range(n):
        t=L*(j+.5)/n
        if front and j==(3 if two else 5):
            entrance=t
            origin=(a,x-X,Z-z)
            frontage=L
            bar(t,.08,1.24,1.38,.22,2.52,'714839')
            bar(t,.21,1.8,.89,.06,.82,'475056')
            bar(t+.42,.29,1.13,.052,.09,.26,'c9b392')
            bar(t,.45,2.66,1.91,.99,.1,roof)
        else:
            window(t,1.8,1.32 if two else 1.48,1.54)
        if two and not(front and j in (1,5,6)):
            window(t,4.92,1.17 if front else .94,1.59)
    if front and not two:
        for j in range(1,19):
            bar(L/2,.014,.56+j*.135,L,.018,.012,'986249')
        bar(L/2,.116,h-.26,L,.23,.095,'845a43')
    if two and front:
        for t,w,c,n in [(L*.22,3.54,'805735',5),(L*.825,4.83,white,6)]:
            bar(t,.62,3.55,w+.21,1.33,.18,'aba397')
            bar(t,.61,4.21,w,1.19,1.28,c)
            if c!=white:
                for q in range(13):
                    bar(t+(q-6)*w/13,1.245,4.18,.051,.103,1.16,'5b3e2d')
                for level in (3.77,4.63):bar(t,1.29,level,w,.072,.077,'583c2e')
            bar(t,.65,5.49,w,1.18,1.32,'52616a')
            for j in range(n+1):bar(t+w*(j/n-.5),1.27,5.46,.092,.13,1.51,c)
            for s in (-1,1):
                bar(t+s*w/2,.63,5.49,.12,1.29,1.43,c)
            for y in (4.8,6.17):bar(t,1.24,y,w+.12,.18,.12,c)
            bar(t,.66,6.26,w+.32,1.57,.14,roof)
        for t in [8.17,8.52]:rod((t,.2,.26),(t,.2,5.48),.043,'67422d')
    if two and i in (0,1):
        t=L*.22 if i==0 else L*.13
        bar(t,.35,5.63 if not i else 3.12,.86,.54,.61,white)
        for k in range(6):bar(t,.64,(5.44 if not i else 2.93)+k*.07,.59,.025,.036,'736e67')
    if front:
        for t in ([7.4,11.8] if two else [6.8]):
            bar(t,-3.3,h+1.13,.78,.7,2.46,'975c43')
            bar(t,-3.3,h+2.42,.89,.82,.16,'704734')
    rotate(prior,a,x-X,Z-z)
plan=json.JSONDecoder().raw_decode((root/'maps/roof-data.js').read_text().split('"'+osm+'":')[1])[0]
verts=[(x-X,Z-z,h+d*(.34 if two else .32)) for x,z,d in plan[0]]
for ids in plan[1]:face([verts[j] for j in reversed(ids)],roof)
rod(verts[4],verts[5],.082,roof)
finish(key+'House','building')
prior=set(bm.verts)
for j in range(3 if two else 6):
    for k in (-1,1):bar(entrance+k*.37,.31+.61*j,.02,.72,.6,.055,'a9937e' if j%2 else 'b2a08c')
if two:
    for side in (-1,1):
        w=(frontage/2-1.42)/4
        for j in range(4):
            t=entrance+side*(1.42+w*(j+.5))
            bar(t,1.84,.5,w-.02,.13,1.39,'d1cec0')
            bar(t-w*.5,1.84,.74,.13,.21,1.76,white)
            for y in (.22,.61,1.14):bar(t,1.91,y,w,.07,.07,white)
            for k in range(9):
                q=k/8
                top=1.36+.32*sin(q*pi)
                bar(t+w*(q-.5),1.84,(1.15+top)/2,.086,.14,top-1.15,white)
                if k:rod(prev,(t+w*(q-.5),1.84,top),.069,white)
                prev=(t+w*(q-.5),1.84,top)
else:
    for j in range(8):
        t=j*1.98+.99
        bar(t,3.1,.79,1.96,.11,1.73,'78614b')
        bar(t-.95,3.1,.85,.11,.21,1.98,'4b4239')
        bar(t,3.1,1.65,2,.19,.09,'554738')
rotate(prior,*origin)
finish(key+'Site','site')
export(f'{key}-{osm}.blend',key+'Kit',layout=True)
