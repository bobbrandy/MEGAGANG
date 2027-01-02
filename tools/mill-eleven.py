"""Млинова 11/2. Уличный фасад 2011, двор и высоты оценочные."""
import json
from math import hypot,atan2,pi,cos,sin
from mesh_kit import bar,bm,rod
from square_kit import rotate,face
from site_export import root,scene,finish,export
from flats_joinery import pane

osm=scene['osm']='288048004'
key='millEleven'
white,cap,metal='efece4','393737','473635'
h=15.6
data=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
p=[tuple(map(float,s.split(','))) for s in next(r[1] for r in data if len(r)>4 and r[4]==int(osm))[1:].split()]
X,Z=p[0]
def entry(t,base,w=1.48,c=white):
    bar(t,.146,base+1.22,w,.24,2.44,c)
    for side in (-1,1):
        bar(t+side*w*.239,.28,base+1.31,w*.413,.06,2.06,'35444b')
        bar(t+side*.12,.34,base+1.18,.042,.09,.38,'aba492')


def brow(t,y,r,rise,depth,c):
    def pt(i,b):
        a=i*pi/16
        return t+r*cos(a),b,y+rise*sin(a)
    for i in range(16):
        face([pt(i,-.08),pt(i+1,-.08),pt(i+1,depth),pt(i,depth)],c)
        rod(pt(i,depth),pt(i+1,depth),.058,c,n=6)

for i,((u,v),(x,z)) in enumerate(zip(p,p[1:])):
    prev=set(bm.verts)
    L=hypot(u-x,v-z)
    axis=atan2(z-v,u-x),x-X,Z-z
    m=L/2
    bar(m,-.13,h/2-.85,L,.27,h+1.7,'b15839' if i<7 else white)
    bar(m,.03,.11,L,.14,1.56,'675344')
    bar(m,.03,13.07,L,.1,5.08,cap)
    bar(m,.14,10.48,L+.08,.34,.19,metal)
    if i==10:
        front=axis
        entry(m,.96,1.69)
        brow(m,3.54,1.12,.28,1.7,cap)
        for side in (-1,1):
            rod((m+side*.96,1.49,.95),(m+side*.96,1.49,3.6),.072,white)
        for y in (5.67,8.91,12.41):pane(m,y,1.74,white,2.06,3)
    elif i==0:
        street=axis
        entry(1.49,.96,1.57,metal)
        brow(1.49,3.49,1.13,.21,1.47,'816e5d')
        pane(1.49,6.18,1.65,white,2.18)
        # Three bays with stone lunettes, gallery glazing and paired attic windows.
        for j in range(3):
            t=4.96+j*3.86
            pane(t,2.29,2.87,white,1.94,3)
            pane(t,5.99,3.46,white,2.21,3)
            pane(t,9.24,3.46,white,1.54,5)
            bar(t,.25,4,3.52,.19,1.18,('853d39','dadbd5','57504a')[j])
            for k in range(15):
                dy=.68*(1-((k-7)/7.5)**2)**.5
                bar(t+(k-7)*.23,.12,7.22+dy/2,.23,.17,dy,'907458')
            bar(t,.14,8.14,3.85,.21,.51,white)
            pane(t,12.04,2.01,white,1.21,2)
            pane(t,14.61,2.01,white,.84,3)
            brow(t,13.41,1.39,.46,.94,cap)
            for s in (-1,1):bar(t+s*1.35,.47,12,.14,.96,2.95,cap)
            if j<2:pane(t,.44,1.61,white,.49,4)
        for j in range(4):bar(3.03+3.86*j,.21,5.67,.37,.49,9.51,white)
        bar(L-1.42,.27,8.8,2.79,.58,16.3,white)
        for s in (-1,1):
            bar(L-1.42+s*.41,.59,9,.29,.12,12.2,'655244')
        brow(L-1.42,16.97,1.39,.76,.61,white)
        rod((L-1.42,.57,16.34),(L-1.42,.69,16.34),.48,'ae9973',n=20)
    else:
        n=max(1,int(L/3.2))
        for j in range(n):
            t=(j+.5)*L/n
            for y in (2.31,5.77,9.04,12.23):
                pane(t,y,min(1.67,L/n-.45),white,1.7 if y<11 else 1.16)
    rotate(prev,*axis)
verts,faces,slope,_=json.loads((root/'maps/roof-data.js').read_text().split('=',1)[1])[osm]
pts=[(x-X,Z-z,h+d*slope) for x,z,d in verts]
for ids in faces:face([pts[j] for j in reversed(ids)],cap)
finish(key+'House','building')
for axis,t,w in [(street,1.49,2.52),(front,1.1,2.22)]:
    prev=set(bm.verts)
    for j in range(6):
        d=2.64-.32*j
        bar(t,d/2,(j+1)*.16-.58,w,d,1.16,'966349')
        for s in (-1,1):
            a=t+s*(w/2-.06)
            bar(a,d-.16,(j+1)*.16+.42,.05,.05,.86,metal)
            if j==0:
                rod((a,2.48,1.02),(a,.88,1.82),.045,metal)
                bar(a,.44,1.82,.08,.88,.08,metal)
    rotate(prev,*axis)
finish(key+'Stairs','site')
bar(8.9,1.87,-.042,17.8,3.74,.092,'a49a90')
for t in (3.15,7,10.86,14.69):
    bar(t,.57,.29,.39,.39,.64,'5e5853')
    bar(t,.57,.63,.48,.48,.08,'877f72')
rotate(set(),*street)
bar(1.1,1.93,-.04,3.41,3.86,.09,'a49a90')
rotate(set(),*front)
finish(key+'Site','site')
export(f'{key}-{osm}.blend',key+'Kit',layout=True)
with (root/'maps/assets'/f'{key}Kit.js').open('a') as f:
    f.write('const millElevenPlot=[[1.49],[],[[8.9,1.87,17.8,3.74]]]\n')
