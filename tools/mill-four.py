"""Mlynova 4 (2011 street elevation) and 4A (estimated behind trees)."""
from functools import partial
from math import sin,cos,pi
from flats_joinery import pane,balcony as make_balcony
import json,sys
from math import hypot,atan2
from mesh_kit import bar,bm,rod
from square_kit import rotate,face
from site_export import root,scene,finish,export

osm=sys.argv[1]
scene['osm']=osm
street=osm=='96712812'
key,h,wall=('millFour',13.28,'b7815e') if street else ('millFourA',9.96,'ab7859')
assert osm in ('96712812','96712811')
cap='55565a'
balcony=partial(make_balcony,cap=cap,nine=True)
white,metal,glass='e4e0d6','463f38','52606b'
data=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
p=[tuple(map(float,s.split(','))) for s in next(r[1] for r in data if len(r)>4 and r[4]==int(osm))[1:].split()]
X,Z=p[0]
def arch(t,door=False,r=1.12):
    bottom=.28 if door else .61
    bar(t,.146,(2.43+bottom)/2,r*2,.104,2.43-bottom,glass)
    for side in (-1,1):
        bar(t+side*(r+.108),.18,1.31,.216,.28,2.24,white)
        bar(t+side*r*.55,.23,1.5,.053,.08,1.81,metal)
    for j in range(14):
        a,b=[pi*k/14 for k in (j,j+1)]
        def pt(angle,radius,d=.31):
            return t+cos(angle)*radius,d,2.43+sin(angle)*radius
        face([pt(a,r,.196),(t,.196,2.43),pt(b,r,.196)],glass)
        face([pt(a,r),pt(b,r),pt(b,r+.22),pt(a,r+.22)],white)
        face([pt(a,r),pt(a,r,.196),pt(b,r,.196),pt(b,r)],'c5beb0')
    bar(t,.23,2.43,r*2,.09,.08,white)
    bar(t,.23,1.94,.07,.09,3.12,metal)
    if door:
        for s in (-1,1):bar(t+s*.137,.34,1.32,.04,.08,.42,'b59266')
    else:bar(t,.21,.56,r*2,.32,.13,white)

for i,((u,v),(x,z)) in enumerate(zip(p,p[1:])):
    prev=set(bm.verts)
    L=hypot(u-x,v-z)
    axis=atan2(z-v,u-x),x-X,Z-z
    m=L/2
    bar(m,-.13,h/2-.85,L,.27,h+1.7,wall)
    bar(m,.025,.02,L,.15,.98,'655950')
    for j in range(3):bar(m,.053+j*.052,h-.39+j*.142,L+.21,.21+j*.088,.13,'c5b39a')
    rod((.19,.13,.28),(.19,.13,h),.077,'6c5447',n=6)
    if street:
        for j in range(round(L)):bar(j*L/round(L),.07,h+.31,.033,.03,.69,metal)
        bar(m,.07,h+.61,L,.04,.042,metal)
    if i==2:
        access=axis
        doors=[m]
        bar(m,.13,1.24,1.72,.28,2.52,metal)
        bar(m,.29,1.18,1.43,.1,2.35,'525d52')
        bar(m+.5,.4,1.13,.05,.1,.34,white)
        bar(m,.67,2.6,2.15,1.42,.14,cap)
    if street and i==4:
        front=axis
        span=L
        for j in range(5):arch(6.92+j*3.01,j in (0,3))
        for t in (2.38,22.72,26.24,29.52,32.15):pane(t,1.96,1.49,white)
        for t in (6.92,15.95):bar(t,.215,3.99,3.41,.2,.53,'674535')
        for k in range(3):
            for j in range(11):
                t=2.03+j*2.99
                if k and j in (1,4,7,9):
                    closed=j==4 or (k==2 and j==7)
                    balcony(t,4.14+3.03*k,2.44,'875841' if k==1 else white,
                            (white if k==2 else '644739') if closed else metal,closed)
                else:pane(t,5.63+3.03*k,1.53,'6e4733' if (j+k)%5==1 else white,n=2+j%2)
        for t,y in ((9,7.44),(18.3,10.64),(21.64,4.64)):
            bar(t,.27,y,.84,.42,.55,'cbc8b9')
            rod((t,.48,y),(t,.51,y),.21,'797b77',n=10)
    elif L>4:
        count=round(L/3.5)
        if street and i in (3,5):
            for t in ([m-2,m+2] if i==3 else [m]):arch(t)
        for k in range(4 if street else 3):
            if not k and street and i in (3,5):continue
            for j in range(count):
                t=(j+.5)*L/count
                if i==2 and abs(t-m)<1.76 and not k:continue
                level=(4.14+(k-1)*3.03 if street and k else .24+k*3.12)
                if (street and i in (3,5) and k>=2 and j in (1,count-2)) or (
                        not street and i in (0,2) and k and j in (1,count-2)):
                    balcony(t,level,2.45,'97664a',metal if j==1 else white,j!=1)
                else:pane(t,level+1.54,1.41,white)
    rotate(prev,*axis)
verts,faces,slope,_=json.loads((root/'maps/roof-data.js').read_text().split('=',1)[1])[osm]
pts=[(x-X,Z-z,h+d*slope) for x,z,d in verts]
for ids in faces:face([pts[j] for j in reversed(ids)],cap)
n=len(p)-1
for ids in faces:
    for a,b in zip(ids,ids[1:]+ids[:1]):
        if n<=a<b:rod(pts[a],pts[b],.082,cap)
for x,y,z in pts[-3 if street else -2:]:
    bar(x,y,z-.43,.61,.8,2.26,wall)
    bar(x,y,z+.74,.79,.96,.13,'675547')
finish(key+'House','building')
if street:
    for t in (6.92,15.95):
        for j in range(2):
            d=1.66-.32*j
            bar(t,d/2,(j+1)*.146-.39,2.68,d,.78,'90887f')
    rotate(set(),*front)
    finish(key+'Stairs','site')
    for j in range(34):bar(span*(j+.5)/34,1.81,.023,span/34-.014,3.41,.057,'a49a8d')
    rotate(set(),*front)
prev=set(bm.verts)
areas=[]
rails=[]
for t in doors:
    areas.append((t,2.78,2.16,5.56))
    for j in range(8):bar(t,.695*(j+.5),.03,2.16,.68,.064,'a39d92')
    for s in (-1,1):
        for j in range(5):
            rod((t+s*1.67,1+j*.68,0),(t+s*1.67,1+j*.68,.66+j*.066),.42,'647340',.26,6)
if not street:
    for start in (.32,12.3):
        rails.append((start+3.45,21.6,6.9,.26))
        for j in range(4):bar(start+j*2.3,21.6,.89,.26,.29,1.91,white)
        for j in range(33):bar(start+.21*j,21.6,.86,.068,.071,1.53,'436753')
        for y in (.31,1.47):bar(start+3.45,21.6,y,6.9,.1,.082,'355a46')
rotate(prev,*access)
finish(key+'Site','site')
export(f'{key}-{osm}.blend',key+'Kit',layout=True)
with (root/'maps/assets'/f'{key}Kit.js').open('a') as f:
    f.write('const '+key+'Plot='+json.dumps([doors,rails,areas])+'\n')
