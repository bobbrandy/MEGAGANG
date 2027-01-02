"""БНАУ и соседние корпуса, координаты контура OSM в метрах."""
from math import hypot,atan2,sin,cos,pi
import json,sys
from mesh_kit import bm,bar,rod
from square_kit import face,rotate
from site_export import root,scene,finish,export
from flats_joinery import pane

osm=scene['osm']=sys.argv[1]
key,levels,front={
 '98649984':('uniArc',3,None),'131542628':('uniCourt',3,9),
 '131542630':('uniNorth',2,2),'131542631':('uniSouth',2,5),
 '141244579':('uniLane',1,2)
}[osm]
main=key=='uniArc'
white,stone,metal='f2efe3','958e82','434e57'
rows=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
p=[tuple(map(float,v.split(','))) for v in next(r[1] for r in rows if len(r)>4 and r[4]==int(osm))[1:].split()]
X,Z=p[0]
pitch=3.85 if key!='uniLane' else 4.12
h=levels*pitch+.24
for i,((u,v),(x,z)) in enumerate(zip(p,p[1:])):
    if key in ('uniArc','uniCourt','uniSouth'):x,z,u,v=u,v,x,z
    prev=set(bm.verts)
    axis=atan2(z-v,u-x),x-X,Z-z
    L=hypot(u-x,v-z)
    m=L/2
    if i==front:entrance=axis;door=m
    if main and 19<=i<=21:continue
    bar(m,-.16,h/2-1.6,L,.32,h+3.2,'f1eee1' if main else 'e6e3d8')
    bar(m,.12,.19,L,.27,.87,stone if main else '6b6259')
    for y,d,H in [(h-.5,.32,.16),(h-.19,.62,.28),(pitch+.24,.39,.22)]:
        bar(m,.09,y,L+.25,d,H,white)
    if L>11:
        for t in (.4,L-.4):
            bar(t,.16,h/2,.67,.41,h-.48,white)
            for y in (.65,h-.78):bar(t,.2,y,.94,.49,.29,white)
        if key!='uniArc':
            rod((.77,.38,.28),(.77,.38,h),.071,'746257')
    if L>=3.6:
        n=max(1,int(L/(3.58 if main else 3.85)))
        for j in range(n):
            t=L*(j+.5)/n
            for k in range(levels):
                if i==front and not k and abs(t-m)<2.78:continue
                y=pitch*(k+.54)+.18
                pane(t,y,1.67 if main else 1.45,'895939' if main else '69594d',pitch*.61,2)
                if k==1:bar(t,.21,y+pitch*.31+.21,2.14,.42,.13,white)
                if key=='uniLane' and i==4:
                    for part in range(-2,3):
                        bar(t+part*.235,.244,y,.016,.026,2.4,metal)
                    bar(t,.25,y+.65,1.42,.04,.038,metal)
                if key=='uniSouth':
                    for r in (-.49,.19,.81):bar(t,.223,y+r,1.42,.061,.042,white)
                    if k==0:
                        for q in range(6):bar(t-.59+.235*q,.265,y,.02,.025,2.31,metal)
    if i==front:
        bar(m,.16,1.56,3.98,.37,3.13,metal)
        for j in (-1,0,1):bar(m+j*1.26,.42,1.59,1.18,.07,2.81,'647880')
        trim={'uniCourt':'a7bacc','uniSouth':'947966','uniNorth':'71857b','uniLane':'65605a'}[key]
        for j in (-1,0,1):
            t=m+j*1.26
            bar(t,.48,2.48,1.2,.09,.08,trim)
            bar(t,.48,.32,1.2,.09,.21,trim)
            bar(t+.43,.56,1.38,.043,.075,.53,'caaf84')
        bar(m,2.92,3.28,5.51,.093,.23,trim)
        for t in (-1.7,0,1.7):
            bar(m+t,1.62,3.166,.81,.24,.065,'ebe3c8')
        bar(m,1.39,3.28,5.46,3.05,.17,'718992' if key=='uniCourt' else white)
        for a in (-1,1):
            bar(m+a*2.52,2.52,1.63,.092,.092,3.25,metal)
            bar(m+a*2.52,1.49,3.17,.102,3.12,.15,metal)
    if key=='uniLane' and i==4:
        # Street elevation, single storey behind a low stone retaining wall.
        for t in (L*2/n,L*4/n,L*7/n):
            rod((t,.35,.22),(t,.35,h),.066,'b4b1ac')
            for z0 in (.61,2.4,3.56):bar(t,.32,z0,.19,.22,.038,metal)
        bar(12,.46,3.09,.94,.46,.59,'c5c6bf')
        rod((11.82,.69,3.09),(11.82,.72,3.09),.22,metal,n=12)
        for j in range(6):bar(12.26,.702,2.92+.066*j,.28,.04,.02,metal)
        for t in (5,11,16,24,30):
            bar(t,-2.62,h+1.01,.71,.78,2.61,'a8a397')
            bar(t,-2.62,h+2.35,.86,.95,.14,'54585a')
    rotate(prev,*axis)
verts,faces,slope,cap=json.loads((root/'maps/roof-data.js').read_text().split('=',1)[1])[osm]
for tri in faces:face([(verts[q][0]-X,Z-verts[q][1],h+verts[q][2]*slope) for q in reversed(tri)],cap)

A=-1.689
def polar(a,r,z,t=0):
    return (466.52-X+r*sin(a)+t*cos(a),Z-698.03-r*cos(a)+t*sin(a),z)
def belt(lo,hi,bottom,top,c):
    for i in range(48):
        a,b=A-.82+1.64*i/48,A-.82+1.64*(i+1)/48
        p,q,r,s=polar(a,lo,top),polar(a,hi,top),polar(b,hi,top),polar(b,lo,top)
        f,g,k,l=polar(a,lo,bottom),polar(a,hi,bottom),polar(b,hi,bottom),polar(b,lo,bottom)
        face([p,q,r,s],c)
        face([g,k,r,q],c)
        face([p,s,l,f],c)
        face([l,k,g,f],c)
        if not i:face([f,g,q,p],c)
        if i==47:face([s,r,k,l],c)

if main:
    belt(16.6,18.62,-1.7,h,white)
    for r,y,H,c in [(21.42,3.69,.55,white),(21.64,4.24,.15,stone),(21.38,h-.73,1.24,white),(21.61,h+.51,.21,metal)]:
        belt(16.6,r,y,y+H,c)
    for j in range(-4,5):
        a=A+j*.177
        prev=set(bm.verts)
        for k in range(3):
            y=2.14+k*pitch
            if k==0 and abs(j)<=1:
                bar(0,.14,2.03,2.67,.26,3.14,'563b2d')
                for t in (-.61,.61):
                    bar(t,.29,2.14,1.08,.12,2.32,'364550')
                    bar(t*.26,.4,1.74,.048,.12,.52,'c4a265')
            else:
                pane(0,y,1.82,'815238',2.55,3)
                for z in (-.42,.32):bar(0,.23,y+z,1.82,.047,.049,white)
                if k:bar(0,.12,y-1.72,2.13,.19,.36,'ddd9cb')
        rotate(prev,a+pi,*polar(a,18.64,0)[:2])
    for j in range(10):
        a=A+(j-4.5)*.177
        prior=set(bm.verts)
        bar(0,0,2.05,1.01,1.04,3.57,white)
        bar(0,0,.68,1.17,1.21,1.02,'746b61')
        bar(0,0,3.54,1.21,1.22,.27,white)
        for z,w in [(3.27,1.08),(3.36,1.15),(3.66,1.31)]:
            bar(0,0,z,w,w,.075,white)
        # Faceted lanterns on the street face of the piers.
        bar(0,-.54,2.95,.13,.08,.28,metal)
        rod((0,-.54,2.92),(0,-.82,2.92),.031,metal)
        rod((0,-.82,2.90),(0,-.82,3.01),.041,metal,.096,6)
        rod((0,-.82,3.01),(0,-.82,3.26),.096,'e0d9bf',.151,6)
        for k in range(6):
            dx,dy=sin(k*pi/3),cos(k*pi/3)
            rod((.096*dx,-.82+.096*dy,3.01),(.151*dx,-.82+.151*dy,3.26),.012,metal,n=4)
        rod((0,-.82,3.26),(0,-.82,3.42),.19,metal,.024,6)
        rotate(prior,a,*polar(a,20.44,0)[:2])
        rod(polar(a,20.44,4.31),polar(a,20.44,h-.44),.52,white,.4,n=18)
        for z,r,b in [(4.35,.69,.21),(4.57,.58,.23),(h-.95,.54,.24),(h-.68,.71,.28)]:
            rod(polar(a,20.44,z),polar(a,20.44,z+b),r,white,n=18)
    rod(polar(A,20.72,h+.5),polar(A,20.72,h+5),.05,metal)
    prior=set(bm.verts)
    for z,col in ((4.68,'286ab0'),(4.03,'f1c547')):bar(1.05,0,h+z,2.1,.054,.65,col)
    rotate(prior,A,*polar(A,20.72,0)[:2])
finish(key+'House','building')
if main:
    belt(17.9,21.38,-1.16,.69,stone)
    # Pad 6.20 m and surveyed outer landing height 6.052 m.
    for j in range(4):belt(21.37+.39*j,21.77+.39*j,-1.16,.69-.16764*(j+1),'b9b3a8' if j%2 else 'aaa69d')
else:
    bar(door,1.47,0,5.69,3.13,.29,stone)
    for j in range(6):bar(door,3.24+j*.44,-.02,3.96,.43,.09,'aca699')
    bed=1.57 if key=="uniCourt" else 3.77
    for s in (-1,1):
        bar(door+s*2.7,bed,.17,.89,1.23,.47,'90867e')
        for k in range(3):bar(door+s*2.7,bed-.36+k*.38,.44,.74,.34,.22,'596b47')
        bar(door+s*2.7,bed,.416,.96,1.31,.074,'b9b3a5')
        for k in range(3):
            u=door+s*2.7+.12*(k-1)
            rod((u,bed-.35+.35*k,.5),(u,bed-.35+.35*k,.69+.13*((k+levels)%3)),.19,'687748',.09,7)
        bar(door+s*2.52,2.52,.26,.27,.27,.28,metal)
    rotate(set(),*entrance)
    if key=='uniLane':
        prev=set(bm.verts)
        for j in range(4,26):
            t=1.6+j*1.27
            for k in range(3):
                bar(t,2.15,k*.29-.32,1.258,.42,.28,('867c6d','736d64','948b7a')[(j*5+k)%3])
            bar(t,2.15,.455,1.27,.49,.094,'a79d8d')
        u,v=p[4];x,z=p[5]
        rotate(prev,atan2(z-v,u-x),x-X,Z-z)
finish(key+'Site','site')
export(key+'-'+osm+'.blend',key+'Kit')
