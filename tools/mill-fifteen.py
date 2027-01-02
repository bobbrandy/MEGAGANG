"""Млинова 15. Уличный фасад 2011, двор и высоты оценочные."""
import json
from math import hypot,atan2,pi,cos,sin
from mesh_kit import bar,bm,rod
from square_kit import rotate,face
from site_export import root,scene,finish,export
from flats_joinery import pane,balcony

osm=scene['osm']='154283268'
key='millFifteen'
white,cap,metal='efece4','575553','473635'
h=6.78
data=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
p=[tuple(map(float,s.split(','))) for s in next(r[1] for r in data if len(r)>4 and r[4]==int(osm))[1:].split()]
X,Z=p[0]
def entry(t,base,w=1.48,c=white):
    bar(t,.146,base+1.22,w,.24,2.44,c)
    for side in (-1,1):
        bar(t+side*w*.239,.28,base+1.31,w*.413,.06,2.06,'35444b')
        bar(t+side*.12,.34,base+1.18,.042,.09,.38,'aba492')

pink='d99b93'
for i,((u,v),(x,z)) in enumerate(zip(p,p[1:])):
    prev=set(bm.verts)
    L=hypot(u-x,v-z)
    axis=atan2(z-v,u-x),x-X,Z-z
    m=L/2
    bar(m,-.13,h/2-.65,L,.27,h+1.3,pink)
    bar(m,.03,-.12,L,.14,.95,'886c62')
    for j in range(3):bar(m,.04+j*.04,h-.27+.11*j,L+.12,.14+j*.08,.1,'dfa59a')
    rod((.26,.17,.22),(.26,.17,h),.062,'80665c',n=6)
    if i==0:
        front=axis
        span=L
        for t in (2,5.84,9.78,13.68,17.64):pane(t,1.81,1.27,white,1.64)
        for t in (2,17.64):pane(t,5.05,1.27,white,1.64)
        balcony(11.98,3.54,6.42,'dedbd4',white,cap='64857b',nine=True)
        balcony(6.7,3.54,2.95,'715b46',metal,closed=False,cap=cap,nine=False)
        # Cross gable and attic vent over the two balconies.
        a,b,c=(4.68,.22,h),(10.1,.22,h+3.06),(15.52,.22,h)
        face([a,b,c],pink)
        for j,q in enumerate((a,c)):
            r=(q[0],-8.55,h)
            s=(b[0],-8.55,b[2])
            face([q,b,s,r] if j==1 else [r,s,b,q],cap)
            rod(q,b,.115,cap,n=6)
        bar(10.1,.26,h+1.2,.51,.1,.79,metal)
        for j in range(5):bar(10.1,.33,h+.94+j*.13,.5,.06,.044,'a59181')
    else:
        if i in (1,3):
            face([(0,0,h),(m,0,h+3.14),(L,0,h)],pink)
            bar(m,.12,h+1.18,.58,.13,.8,'644c44')
            if i==1:depth=L
        if i==2:yard=axis
        for j in range(4 if i!=2 else 5):
            t=L*(j+.5)/(4 if i!=2 else 5)
            if i==2 and j==2:
                entry(m,.3,1.56,'724d41')
                bar(m,.79,2.91,2.46,1.74,.15,cap)
                door=m
            else:pane(t,1.83,1.28,white)
            pane(t,5.07,1.28,white)
    rotate(prev,*axis)
prev=set(bm.verts)
for j,d in enumerate((.39,-depth-.39)):
    a,b=(-.26,d,h),(span+.26,d,h)
    c,e=(span+.26,-depth/2,h+3.14),(-.26,-depth/2,h+3.14)
    face([e,c,b,a] if j==0 else [a,b,c,e],cap)
    rod(a,b,.092,'76655e')
    for k in range(44):
        t=k*span/43
        rod((t,d,h),(t,-depth/2,h+3.14),.027,'686662',n=4)
for t in (3.4,16.9):
    bar(t,-7.12,h+2.92,.75,.68,2.01,'a75d49')
    bar(t,-7.12,h+3.93,.89,.82,.16,cap)
rotate(prev,*front)
finish(key+'House','building')
for j,d in enumerate((1.8,1.48)):bar(door,d/2,.15*(j+1)-.4,2.44,d,.8,'95857a')
rotate(set(),*yard)
finish(key+'Stairs','site')
bar(door,2.42,-.036,2.52,4.84,.09,'a69c90')
rotate(set(),*yard)
prev=set(bm.verts)
bar(span/2,1.04,-.04,span,2.08,.1,'b0a599')
for t in (2.9,10.8,16.8):
    bar(t,2.71,-.02,3.8,1.13,.1,'65513c')
    for s in (-1,1):bar(t,2.71+s*.56,.07,3.92,.1,.17,'aea094')
    for k in range(9):bar(t-1.6+k*.4,2.71,.19,.41,.76,.32+.1*cos(k),'657046')
rotate(prev,*front)
finish(key+'Site','site')
export(f'{key}-{osm}.blend',key+'Kit',layout=True)
with (root/'maps/assets'/f'{key}Kit.js').open('a') as f:
    f.write('const millFifteenPlot='+json.dumps([[door],[],[[door,2.42,2.52,4.84]]])+'\n')
