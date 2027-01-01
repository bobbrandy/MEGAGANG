"""Covered walks and fountain of BRUM. Axis origin at the courtyard centre."""
from math import cos,sin,pi
from mesh_kit import Matrix,Vector,bar,rod,bm,slot_for
from site_export import scene,finish,export

scene['osm']='95850098'
def tile(x,y,z,w,d,c):
    verts=[bm.verts.new((x+u*w/2,y+v*d/2,z)) for u,v in ((-1,-1),(1,-1),(1,1),(-1,1))]
    bm.faces.new(verts).material_index=slot_for(c)

# Pale stone borders with small square inlays along the covered walkway.
for side in range(4):
    prior=set(bm.verts)
    for sign in (-1,1):
        for j in range(24):
            x=sign*(4.5+(j+.5)*1.17)
            # Do not lay two borders across each other at the corners.
            if j<22:
                tile(x,-32.32,2.228,1.165,2.78,'92887c' if j%2 else '968c80')
                for edge in (-1,1):
                    y=-32.32+edge*1.03
                    tile(x,y,2.234,1.17,.23,'74695d')
                    tile(x,y,2.24,1.17,.154,'b9aa94')
                    tile(x,y,2.246,.088,.088,'6b6053')
            if j<22:tile(x-sign*.58,-32.32,2.231,.016,2.67,'766b60')
        # Low iron panels across the drop, leaving the gallery itself open.
        if side==3 or (side==0 and sign<0) or (side==2 and sign>0):
            for j in range(0 if side==3 else 1,6):
                width=5.36 if j<5 else 2.8
                x=sign*(4.5+j*5.36+width/2)
                span=width-.88
                for h in (2.34,3.13):
                    bar(x,-33.92,h,span,.052,.045,'384a40')
                n=round(span/.2)
                for k in range(n):
                    t=x+span*((k+.5)/n-.5)
                    bar(t,-33.92,2.735,.025,.025,.79,'394b42')
                if side==3 and sign<0 and j<4:
                    for offset in (-1.35,1.35):
                        t=x+offset
                        bar(t,-34.01,3.08,.56,.27,.22,'72513d')
                        bar(t,-34.01,3.17,.6,.31,.06,'94654b')
                        for k in range(5):
                            u=t+.103*(k-2)
                            rod((u,-34,3.2),(u+.06,-34.06,3.34+.05*(k%2)),.11,'526338',.074,5)
                            if k%2:bar(u,-34.07,3.405,.074,.073,.06,'d66052')
    # One square turning landing per wing. The next wing owns the other end.
    tile(32.0,-32.0,2.228,3.52,3.52,'968c80')
    for offset in (-1.36,-.68,0,.68,1.36):
        tile(32.01+offset,-31.99,2.232,.013,3.4,'756957')
        tile(31.99,-32.01-offset,2.232,3.4,.013,'756957')
    for d in (-1,1):
        tile(32.31+d*1.03,-31.79,2.236,.23,3.09,'74695d')
        tile(31.79,-32.31-d*1.03,2.236,3.09,.23,'74695d')
        tile(32.31+d*1.03,-31.79,2.242,.154,3.09,'b9aa94')
        tile(31.79,-32.31-d*1.03,2.242,3.09,.154,'b9aa94')
    rot=Matrix.Rotation(pi/4+side*pi/2,4,'Z')
    for v in set(bm.verts)-prior:v.co=rot @ v.co
finish('brumWalks','building')

# Side openings from the galleries into the four gate passages. The portal
# volume from 29.65 to 36.05 m meets the original arch at 5.84 m.
def surface(points,c):
    bm.faces.new([bm.verts.new(p) for p in points]).material_index=slot_for(c)

for side in range(4):
    prior=set(bm.verts)
    for sign in (-1,1):
        for start,end in ((29.65,31.12),(33.5,36.05)):
            mid=-(start+end)/2
            bar(sign*3.445,mid,2.92,2.11,end-start,5.84,'f3efe4')
            bar(sign*3.445,mid,4.35,2.16,end-start+.06,.12,'fffaf1')
            bar(sign*3.445,-(31.08 if start<30 else 33.54),2.36,2.12,.11,.29,'9b9285')
        arc=[(-32.31+1.19*cos(pi*i/16),4.4+.98*sin(pi*i/16)) for i in range(17)]
        a,b=sorted((sign*2.39,sign*4.5))
        for (y,h),(v,k) in zip(arc,arc[1:]):
            surface([(a,y,h),(b,y,h),(b,v,k),(a,v,k)],'e5ded2')
            for x in (a,b):
                face=[(x,y,h),(x,v,k),(x,v,5.84),(x,y,5.84)]
                surface(face if x==a else face[::-1],'f3efe4')
        for j in range(5):
            x=sign*(2.45+.41*(j+.5))
            tile(x,-32.31,2.226,.403,2.38,'b1a99b')
        # Conduit above the shutter and a small wall light, as in BRUM inside 4.
        bar(sign*3.44,-31.156,4.02,2.1,.035,.038,'605953')
        bar(sign*3.91,-31.18,3.83,.21,.115,.25,'4c4a43')
        bar(sign*3.91,-31.25,3.83,.152,.036,.16,'e9dfc6')
    rot=Matrix.Rotation(pi/4+side*pi/2,4,'Z')
    for v in set(bm.verts)-prior:v.co=rot @ v.co
finish('brumSideArches','portals')

def turn(profile,c,n=36):
    rings=[]
    for r,h in profile:
        rings.append([bm.verts.new((r*cos(2*pi*i/n),r*sin(2*pi*i/n),h)) for i in range(n)])
    for a,b in zip(rings,rings[1:]):
        for i in range(n):
            bm.faces.new([a[i-1],a[i],b[i],b[i-1]]).material_index=slot_for(c)

turn([(2.12,-.15),(2.12,.51),(1.94,.51),(1.94,.22)],'514941',48)
turn([(2.19,.47),(2.19,.55),(2.16,.58),(1.94,.58),(1.91,.54),(1.91,.47)],'403c38',48)
rod((0,0,.24),(0,0,.38),1.95,'576d6b',n=48)
for j in range(3):
    for k in range(36):
        a=(k+.5*(j%2))*pi/18
        prior=set(bm.verts)
        bar(0,0,.079+j*.16,.071,.351,.145,
            ['786d64','72655a','5a554e','938478'][(k*7+j+k//4)%4])
        rot=Matrix.Rotation(a,4,'Z')
        centre=Vector((2.124*cos(a),2.124*sin(a),0))
        for v in set(bm.verts)-prior:v.co=centre+rot @ v.co
turn([(.46,.36),(.48,.46),(.34,.51),(.3,.57),(.21,.61),(.16,.83),(.27,.91),
      (.29,1.01),(.17,1.12),(.2,1.19),(.41,1.24),(.62,1.38),(.64,1.46),
      (.55,1.47),(.34,1.33),(.02,1.32)],'996448',28)
turn([(.33,.55),(.33,.6),(.26,.61)],'bb8d63',28)
rod((0,0,1.38),(0,0,1.41),.51,'566b6b',n=32)
finish('brumBasin','site')
export('brum-gallery-95850098.blend','brumGallerySite')
