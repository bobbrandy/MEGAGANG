"""Estimated courtyard elevations on surveyed OSM outlines."""
import json,sys
from math import hypot,atan2
from mesh_kit import bar,bm
from square_kit import face,rotate
from site_export import root,scene,finish,export

osm=sys.argv[1]
scene['osm']=osm
edge,h,wall,cap,leaf,bays={
 '1057999252':(3,4.7,'d5d4cb','514f4b','657073',1),
 '1057999253':(0,3.3,'bfb5a4','716e69','536465',2),
 '1057999254':(3,3.1,'a49a87','574845','613c40',2),
 '284255044':(2,3.9,'cebfa6','645b50','554c42',3),
 '284255045':(2,3.4,'c6b29a','72716b','57685e',1),
 '284135118':(0,3.65,'b5afa2','5f6361','536474',3),
 '284135119':(1,3.2,'c8b49f','756960','715048',2),
 '284135120':(0,3.5,'baa98d','635d51','555e52',1)
}[osm]
key='nwCourt'+osm[-3:]
rows=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
path=next(r[1] for r in rows if len(r)>4 and r[4]==int(osm))
p=[tuple(map(float,s.split(','))) for s in path[1:].split()]
X,Z=p[0]
reverse=sum(x*v-z*u for (x,z),(u,v) in zip(p,p[1:]))<0
walk=2.4
for i,((x,z),(u,v)) in enumerate(zip(p,p[1:])):
    if reverse:x,z,u,v=u,v,x,z
    prior=set(bm.verts)
    L=hypot(u-x,v-z)
    a=atan2(z-v,u-x)
    bar(L/2,-.12,h/2-.5,L,.25,h+1,wall)
    bar(L/2,.03,.18,L,.14,.48,'75746c')
    bar(L/2,0,h-.05,L+.36,.43,.19,cap)
    bar(.25,.13,h/2,.12,.14,h,'777873')
    if i==edge:
        origin=(a,x-X,Z-z)
        entrance=L/(2*bays)
        width=min(L/bays-.68,3.1)
        height=min(2.84,h-.56)
        for j in range(bays):
            t=L*(j+.5)/bays
            bar(t,.12,height/2,width+.2,.16,height+.22,'413e39')
            for s in (-1,1):
                bar(t+s*width/4,.22,height/2,width/2-.04,.08,height,leaf)
                bar(t+s*.13,.29,1.1,.05,.07,.29,'ada590')
                for y in (.37,height-.36):
                    bar(t+s*(width/2-.14),.28,y,.32,.04,.07,'353737')
            bar(t,.26,height+.19,width+.41,.8,.09,cap)
    else:
        n=max(1,int(L/4))
        for j in range(n):
            t=L*(j+.5)/n
            bar(t,.05,h-.82,1.12,.11,.5,'37464d')
            for k in range(4):
                bar(t,.13,h-1+k*.12,1.17,.085,.043,'858786')
    rotate(prior,a,x-X,Z-z)
face([(x-X,Z-z,h) for x,z in (p[-2::-1] if not reverse else p[:-1])],cap)
finish(key+'House','building')
prior=set(bm.verts)
for j in range(bays):
    t=entrance*(2*j+1)
    for k in range(3):
        bar(t,.4+k*.8,.026,width+.38,.79,.048,'96928a' if k!=1 else 'a09b91')
    bar(t,2.32,.06,width+.38,.11,.045,'565650')
rotate(prior,*origin)
finish(key+'Site','site')
export(f'{key}-{osm}.blend',key+'Kit',layout=True)
with (root/'maps/assets'/f'{key}Kit.js').open('a') as f:
    f.write('const '+key+'Plot='+json.dumps([edge,entrance,0,walk,reverse])+'\n')
