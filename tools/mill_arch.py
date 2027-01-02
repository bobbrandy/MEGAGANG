"""White masonry shop surrounds on Mlynova."""
from math import sin,cos,pi
from mesh_kit import bar
from square_kit import face
from flats_joinery import white,metal,glass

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
