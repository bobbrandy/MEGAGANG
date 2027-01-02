"""Soborna 4. Local X runs up the facade, negative Y faces the street."""
import re
from math import hypot,atan2,cos,sin
from mesh_kit import Matrix,bar,rod,bm,slot_for
from site_export import root,scene,finish,export

scene['osm']='98649867'
path=re.search(r'"M([\d., -]+)", 0, false, 98649867,', (root/'maps/center.html').read_text())[1]
length=hypot(25.9,28.5)
def local(x,z):
    x-=336.29
    z-=646.43
    return ((28.5*x-25.9*z)/length,(-25.9*x-28.5*z)/length)
points=[local(*map(float,p.split(','))) for p in path.split()]
white,render,metal,glass,iron='f6f5ee','ece9dd','5c676c','334856','42494a'
def box(t,d,y,w,r,h,c):
    bar(t,-d,y,w,r,h,c)
def drum(t,d,r,y,H,c,n=48):
    rod((t,-d,y),(t,-d,y+H),r,c,n=n)
def face(verts,c):
    bm.faces.new([bm.verts.new(q) for q in verts]).material_index=slot_for(c)

assert len(points)==11
for i,((x,y),(u,v)) in enumerate(zip(points,points[1:])):
    l=hypot(u-x,v-y)
    old=set(bm.verts)
    bar(l/2,-.12,6.24,l,.24,10.96,render)
    bar(l/2,-.09,.31,l,.26,.92,'a58c77')
    bar(l/2,0,11.82,l+.02,.34,.22,metal)
    if i in (0,2,5):
        j=2
        while j<l-1.6:
            bar(j,.08,9.4,2.16,.16,1.31,glass)
            bar(j,.18,9.4,.058,.08,1.34,white)
            bar(j,.21,8.7,2.42,.49,.12,white)
            j+=3.21
    mat=Matrix.Translation((x,y,0)) @ Matrix.Rotation(atan2(v-y,u-x),4,'Z')
    for vertex in set(bm.verts)-old:vertex.co=mat @ vertex.co
face([(x,y,11.92) for x,y in reversed(points[:-1])],metal)
box(19.8,-16.94,13.55,28.52,24.94,3.55,white)
box(19.8,-16.94,15.42,28.87,25.22,.23,metal)
for across,run,extent,n in [(True,4.47,23.44,13),(False,5.55,25.1,14)]:
    for j in range(n):
        def pt(k,a):
            t=k*extent/n
            return (t if across else a*run,a*run if across else t+4.4,11.94+a*3.48)
        strip=[pt(j,0),pt(j+1,0),pt(j+1,1),pt(j,1)]
        face(strip if across else strip[::-1],'adbabe' if j%3 else 'c1cacb')
        rod(pt(j,0),pt(j,1),.049,metal,n=6)
    rod(pt(n,0),pt(n,1),.077,metal)
    for k in (0,n):
        end=[pt(k,0),(*pt(k,1)[:2],11.94),pt(k,1)]
        face(end if (k==n)==across else end[::-1],render)
box(28.2,-4.32,13.17,9.5,.3,2.84,glass)
for i in range(8):box(23.62+i*1.32,-4.13,13.17,.066,.083,2.91,metal)
box(28.36,-4.29,14.97,9.92,.54,.93,white)
box(36.06,-14.08,13.71,4.91,22.87,3.64,white)
box(38.56,-14.2,14.26,.09,20.72,1.58,glass)
for j in range(14):box(38.62,-3.87-j*1.59,14.26,.07,.064,1.63,metal)
drum(35.19,-1.69,3.61,-.94,16.58,white)
drum(35.19,-1.69,3.67,15.64,.11,metal)
x,y=local(342.47,593.35)
drum(x,-y,2.69,-.61,12.58,render,32)
# Masonry band between the blank exhibition wall and the roof lights.
box(11.7,.04,5.65,23.4,.11,9.96,'e1ddcb')
box(12,.14,11.14,24,.25,1.24,'a16c53')
for j in range(11):box(12,.272,10.59+.109*j,24,.024,.016,'c29c7b')
for j in range(12):box(.54+j*1.98,.11,5.65,.025,.02,9.83,'cbc7ba')
for z in (10.49,11.79):box(12,.24,z,24.13,.45,.16,metal)
for t,y,h in [(19.98,9.95,4.12),(22.91,9.24,5.67),(25.02,10.11,4.52)]:
    box(t,.68,y,.4,1.61,h,'d1d0c3')
for t in (21.46,24):
    box(t,.51,9.4,2.28,.97,2.97,'dcd9cf')
    box(t,.49,11.59,2.28,1.04,1.36,'976550')
door=28.74
drum(door,-.86,3.96,3.22,9.26,white)
for i in range(4):
    z=5.19+i*1.52
    drum(door,-.86,4.009,z,.78,glass)
    for j in range(-4,5):
        a=j*.276
        box(door+4.02*sin(a),-.86+4.02*cos(a),z+.39,.048,.05,.79,metal)
    drum(door,-.86,4.054,z,.057,metal)
box(door,.39,1.61,6.7,.91,3.24,white)
box(door,.87,1.54,4.74,.16,2.91,glass)
for j in range(-3,4):box(door+j*.77,.99,1.58,.063,.13,2.94,white)
for y in (.23,2.49,2.94):box(door,1,y,4.73,.13,.078,white)
for s in (-1,1):
    box(door+s*.11,1.09,1.28,.041,.08,.5,'c9b380')
    for z,col in [(.66,'c7c7bb'),(1.25,'879896')]:box(door+1.97*s,1.02,z,.58,.09,.55,col)
    box(door+s*.77,1.056,1.32,.087,.075,2.39,white)
box(door,1.57,3.21,8.26,3.53,.19,metal)
for i in range(8):box(door+(i-3.5)*.98,1.82,3.078,.05,2.98,.083,white)
finish('hillMuseumHall','building')
box(door,1.64,.042,6.47,1.75,.16,'b3aea2')
# Section heights measured from the game terrain relative to the entrance pad.
for i,y in enumerate([1.0666,.9662,.918,.8702,.7887,.6679,.5137,.3918]):
    t=-1.24+3.38*i
    d=9.95+t*.045
    box(t,d,y-.21,3.37,.44,.83,'897b6c')
    box(t,d,y+.26,3.37,.46,.15,white)
    box(t,d,y+1.09,3.38,.41,.14,white)
    box(t-1.6,d,y+.69,.31,.42,1.22,white)
    box(t-1.6,d,y+1.34,.44,.52,.11,white)
    for j in range(10):
        u=t-1.3+j*.294
        rod((u,-d,y+.3),(u,-d,y+1.06),.097,white,.076)
        rod((u,-d,y+.79),(u,-d,y+.99),.078,white,.119)
box(24.1,11,.9405,.47,.47,1.58,white)
for i,y in enumerate([-.1161,-.283,-.469,-.6911,-.9185]):
    t=33.65+i*2.9
    d=11.86+(t-33)*.08
    box(t,d,y+.21,2.91,.54,1.68,'696156')
    for r in range(5):
        n=5+(i+r)%2
        w=2.9/n
        for j in range(n):
            box(t-1.45+(j+.5)*w,d+.29,y+.91-r*.27,w-.021,.12,.25,
                ['837666','938779','71685f','84796d','756754'][(j*3+i+r*2)%5])
    box(t,d,y+1.09,2.94,.69,.13,white)
    box(t,d,y+1.53,2.92,.06,.048,white)
    # White pickets over the stepped stone wall on the downhill side.
    box(t,d,y+1.24,2.92,.05,.04,white)
    for j in range(19):
        u=t+(j-9)*.153
        box(u,d,y+1.43,.026,.03,.64,white)
        rod((u,-d,y+1.75),(u,-d,y+1.83),.032,white,.002,4)
    for side in (-1,1):
        box(t+1.406*side,d,y+1.45,.078,.078,.74,white)
    if i==0:
        box(t-1.42,d,y+.39,.34,.68,1.94,'bcb8ad')
        box(t-1.42,d,y+1.394,.42,.76,.10,white)
for t,y in [(24.5,.1067),(32.4,.0256)]:
    rod((t,-5.1,y),(t,-5.1,y+4.14),.079,iron,.045,10)
    rod((t,-5.1,y+4.07),(t,-5.1,y+4.7),.16,'d9cdb6',.29,6)
    rod((t,-5.1,y+4.69),(t,-5.1,y+5.03),.38,iron,.01,6)
finish('hillMuseumEntry','site')
# Opposite side of the road. One repeatable 3 m section.
box(0,0,-.17,3,.43,.85,'897b6c')
for z in (.19,1.02):box(0,0,z,3,.41,.13,white)
box(-1.37,0,.62,.27,.46,1.28,white)
box(-1.37,0,1.28,.39,.5,.12,white)
for i in range(9):drum(-1.04+i*.293,0,.082,.24,.75,white,8)
finish('hillMuseumRail','street')
export('hill-museum-98649867.blend','hillMuseumSite')
