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
finish('brumSideArches','building')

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
# One wing instanced at each portal. Local -Y points out of the court.
def sheet(points,colour):
    face=bm.faces.new([bm.verts.new(p) for p in points])
    face.normal_update()
    if face.normal.z<0:face.normal_flip()
    face.material_index=slot_for(colour)
    if colour==tin:
        bottom=[bm.verts.new(v.co-Vector((0,0,.045))) for v in face.verts]
        bm.faces.new(bottom[::-1]).material_index=slot_for(colour)
        for i,v in enumerate(face.verts):
            bm.faces.new((face.verts[i-1],bottom[i-1],bottom[i],v)).material_index=slot_for(seam)

tin,seam='9ba6ac','748087'
for outer,eave in ((True,34.62),(False,15.73)):
    def slope(x,d):
        return (x,-d,6.86+3.57*(eave-d)/(eave-25))
    for sign in (-1,1):
        gap=3 if outer else 0
        sheet([slope(sign*gap,eave),slope(sign*eave,eave),
               slope(sign*25,25),slope(sign*gap,25)],tin)
    # Folded metal seams share the slope and stop at the diagonal hips.
    for i in range(-43,44):
        x=i*.8
        if outer and abs(x)<3:continue
        start,end=(eave,max(25,abs(x))) if outer else (max(eave,abs(x)),25)
        if abs(start-end)<.05 or (not outer and abs(x)>=25):continue
        for sign in (-1,1):
            def lip(d):
                return (x,-d,slope(x,d)[2]+.051)
            edge=x+sign*.026
            sheet([slope(edge,start),lip(start),lip(end),slope(edge,end)],seam)
rod((-34.62,-34.62,6.91),(-25,-25,10.47),.077,seam,n=6)
rod((-15.73,-15.73,6.89),(-25,-25,10.46),.052,seam,n=6)
for sign in (-1,1):
    rod((sign*3,-25,10.44),(sign*25,-25,10.44),.085,tin,n=6)
    rod((sign*4.55,-34.53,6.775),(sign*34.54,-34.53,6.775),.102,seam,n=6)
    rod((sign*4.55,-34.626,6.83),(sign*34.54,-34.626,6.83),.024,tin,n=6)
    for j in range(20):
        bar(sign*(4.97+j*1.52),-34.5,6.725,.047,.26,.128,'474e4c')
    # Courtyard fascia closes the reveal above the shop wall.
    bar(sign*10.64,-15.86,6.63,10.18,.19,.46,'f3efe4')
    bar(sign*10.66,-15.65,6.33,10.52,.29,.16,seam)
    bar(sign*10,-19.5,8.35,1.1,.81,1.24,seam)
    bar(sign*10,-19.07,8.54,.75,.11,.73,'292e31')
    for k in (-1,1):
        bar(sign*10+k*.36,-19.79,9.12,.94,1.97,.1,tin,k*.52)
    bar(sign*2.91,-18.57,9.5,6.91,10.42,.16,tin,sign*.537)
    bar(sign*2.39,-30.24,10.76,6.14,12.7,.18,tin,sign*.615)
    for t in (15.22,33.77):
        x=sign*t
        rod((x,-34.39,6.545),(x,-34.39,6.735),.085,seam,r2=.156,n=10)
        rod((x,-34.31,.27),(x,-34.31,6.66),.078,seam,n=6)
        rod((x,-34.31,6.66),(x,-34.6,6.83),.083,seam,n=6)
        rod((x,-34.31,.27),(x,-34.52,.12),.083,seam,n=6)
        for h in (.57,2.1,4.14,6.22):
            rod((x,-34.31,h-.0285),(x,-34.31,h+.0285),.092,'414840',n=12)
            bar(x,-34.21,h,.074,.19,.08,'414840')
        for h in (.48,2.26,4.32,6.21):
            bar(x,-34.29,h,.21,.24,.057,'464e4b')
finish('brumRoofWing','building')

# BRUM_inside_1 and BRUM_inside_3. One reusable cafe setting per colour.
for blue in (False,True):
    seat='284675' if blue else '95603a'
    frame='846d48' if blue else '393832'
    for sign in (-1,1):
        for row in (-.34,.34):
            x=sign*.86
            bar(x,row,.47,.45,.46,.07,seat)
            for k in (-1,1):
                bar(x-sign*.18,row+k*.19,.22,.031,.033,.44,frame)
                bar(x+sign*.2,row+k*.19,.52,.034,.034,1.04,frame)
            if blue:
                bar(x+sign*.2,row,.789,.049,.374,.447,seat)
                rod((x+sign*.17,row,1),(x+sign*.23,row,1),.187,seat,n=12)
            else:
                for h in (.69,.84,.99):
                    bar(x+sign*.2,row,h,.05,.43,.115,seat)
    bar(0,0,.766,1.16,1.44,.072,'69452e')
    bar(0,0,.716,1.09,1.39,.039,'433631')
    bar(0,0,.035,.61,.61,.07,'45413b')
    rod((0,0,0),(0,0,3.38),.052,'615041',n=8)
    finish('brumSeatsBlue' if blue else 'brumSeatsWood','site')

# A square canvas roof with a hanging hem, shallow folds and exposed ribs.
def canvas(points,c):
    verts=[bm.verts.new(p) for p in points]
    bm.faces.new(verts).material_index=slot_for(c)
    bm.faces.new([bm.verts.new(p) for p in points[::-1]]).material_index=slot_for('c9b99b')
for i in range(4):
    def corner(x,y,h):
        return tuple(Matrix.Rotation(i*pi/2,3,'Z') @ Vector((x,y,h)))
    for k in range(6):
        a,b=k*.65-1.95,(k+1)*.65-1.95
        p=corner(a,-1.95,2.52)
        q=corner(b,-1.95,2.52)
        canvas([p,q,(0,0,3.32)],'eee4d0' if k%2 else 'e9dfcb')
        canvas([p,corner(a,-1.95,2.33),corner(b,-1.95,2.33),q],'ded0b5')
    for x in (-1.94,0):
        rod((0,0,3.26),corner(x,-1.94,2.48),.019,'675643',n=5)
        rod((0,0,2.28),corner(x*.42,-.815,2.925),.016,'675643',n=5)
rod((0,0,3.32),(0,0,3.4),.088,'5e4d3e',n=8)
finish('brumParasol','site')

# Keep a continuous surface between tables, with a low edge at the paving.
for i in range(48):
    bar(0,(i-23.5)*.165,.038,8.48,.162,.076,('90694e','885f42','966b4b','92694b')[i%4])
finish('brumDeck','site')

export('brum-gallery-95850098.blend','brumGallerySite')
