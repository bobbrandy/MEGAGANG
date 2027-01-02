"""BRUM market hall, galleries, entrances and courtyard. Axis origin at the courtyard centre."""
import ast,bpy,json,re
from math import cos,sin,pi,atan2,hypot,sqrt,floor
from mesh_kit import Matrix,Vector,bar,rod,bm,slot_for
from site_export import root,scene,finish,export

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
            if side==3 and sign<0 and j<18:
                for offset in (-.77,0,.77):
                    tile(x,-32.32+offset,2.235,1.145,.014,'74695d')
                for edge in (-1,1):
                    tile(x,-32.32+edge*1.03,2.247,.142,.023,'6b6053')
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
                        # Hangers and staggered leaves on the gallery side of the rail.
                        for u in (t-.19,t+.19):
                            bar(u,-33.92,3.197,.038,.29,.03,'343f38')
                            bar(u,-33.815,3.064,.037,.036,.28,'343f38')
                        for k in range(5):
                            u=t+.103*(k-2)
                            rod((u,-34,3.2),(u+.06,-34.06,3.34+.05*(k%2)),.11,'526338',.074,5)
                            rod((u,-34,3.24),(u-.045,-33.805,3.31-.04*(k%2)),.061,'647943',.025,5)
                            if k%2:
                                for dx,dy in ((-.037,0),(.03,.012),(0,-.041)):
                                    rod((u+dx,-34.07+dy,3.37),(u+dx,-34.07+dy,3.432),.039,'d66052' if k==1 else 'eee1c6',.022,5)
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

# The masonry is repeated around the court. Local depth points along -Y.
plaster,trim='f3efe4','fffaf1'
def wall(x,h,d,w,height,depth,col=plaster):
    bar(x,-d,h,w,depth,height,col)

def panel(points,col):
    verts=[bm.verts.new((x,-d,h)) for x,h,d in points]
    bm.faces.new(verts).material_index=slot_for(col)

def prism(profile,a,b,col):
    # Counterclockwise in elevation. Front faces the court (+Y).
    for depth,outline in ((a,profile[::-1]),(b,profile)):
        panel([(x,h,depth) for x,h in outline],col)
    for i,(x,h) in enumerate(profile):
        u,v=profile[i-1]
        panel([(u,v,a),(x,h,a),(x,h,b),(u,v,b)],col)

for s in (-1,1):
    for radius,y,h,depth,z,c in (
        (34.1,.01,4.24,18,25.1,plaster),(30.88,4.36,4.6,14.7,23.49,'938776'),
        (34.22,2.14,.16,18.55,25,'acaa99'),(34.1,6.53,.24,18,25,'87796a'),
        (34.1,6.37,.19,.78,33.75,trim),(34.1,6.58,.19,1,33.75,trim),
        (34.1,6.78,.19,1.3,33.75,trim)):
        wall(s*(radius+2.45)/2,y,z,radius-2.45,h,depth,c)
    wall(s*17.69,4.23,30.863,26.38,4.07,.041)
    for j in range(14):
        def vault(k,t):
            return (s*t,5.27+.98*sin(k*pi/14),32.18+1.34*cos(k*pi/14))
        arc=[vault(j,4.5),vault(j+1,4.5),vault(j+1,30.88),vault(j,30.88)]
        panel(arc if s>0 else arc[::-1],trim)
    wall(s*2.52,3.24,22.75,.17,6.48,13.8,'b3a995')
    wall(s*2.5,.25,26,.28,.5,20.3,'736c61')
    wall(s*10.66,3.15,16,10.52,6.3,.24)
    wall(s*10.66,5.98,15.78,10.52,.23,.49,trim)
    # Round attached columns on square plinths, BRUM_inside_2.
    x=s*2.73
    wall(x,.33,13.68,.74,.66,.72)
    rod((x,-13.74,.65),(x,-13.74,7.19),.294,trim,r2=.247,n=20)
    for h,r,height in ((.69,.326,.065),(7.05,.29,.08),(7.13,.345,.09)):
        rod((x,-13.74,h-height/2),(x,-13.74,h+height/2),r,trim,n=20)
    wall(x,7.21,13.74,.74,.1,.76,trim)
    for h in (4.67,6.19):wall(s*4.12,h,13.81,1.98,.14,.19,trim)
    for t in (3.19,5.06):wall(s*t,5.43,13.81,.12,1.5,.19,trim)
    wall(s*4.1,4.25,13.77,2.56,.21,.26,'d7cdb5')
    wall(s*4.06,1.14,13.8,1.32,2.32,.2,'352f29')
    for j in range(7):wall(s*4.06+(j-3)*.17,1.1,13.68,.161,2.19,.07,'4b4037')
    wall(s*4.06+.39,1.1,13.6,.062,.27,.11,'aa8552')
    bar(s*2.78,-13.71,9.26,6.62,.39,.24,trim,s*.537)

def arch(k):
    return (2.45*cos(k*pi/24),4.1+2.22*sin(k*pi/24))
prism([(-5.4,0),(-2.45,0)]+[arch(k) for k in range(24,-1,-1)]+
      [(2.45,0),(5.4,0),(5.4,7.52),(-5.4,7.52)],13.89,16.11,plaster)
for k in range(24):
    for a,b in ((16.11,22),(22,29.65)):
        def along(i,d):
            x,h=arch(i)
            return (x,h+1.72*max(0,d-22)/7.65,d)
        panel([along(k,a),along(k+1,a),along(k+1,b),along(k,b)][::-1],'d6cbb7')
wall(0,7.38,14.74,11.31,.41,2.85,trim)
wall(0,7.68,14.74,11.57,.14,2.99,'cabfae')
prism([(-5.68,7.74),(5.68,7.74),(0,11.12)],13.76,23.51,plaster)
finish('brumMasonry','building')

# The arcade is limewashed, with a continuous projecting band (BRUM.jpg).
# Keep the short end openings distinct from the five full spans on each half.
for name,width,rise in (('brumBay',5.36,1.88),('brumEndBay',2.8,1.32)):
    r=width/2-.44
    def curve(offset):
        return [((r+offset)*cos(i*pi/24),4.13+(rise+offset)*sin(i*pi/24)) for i in range(25)]
    prism([(-width/2,2.21),(-r,2.21)]+curve(0)[::-1]+
          [(r,2.21),(width/2,2.21),(width/2,6.45),(-width/2,6.45)],33.4,34.07,plaster)
    for inner,outer,depth,c in ((.008,.175,34.119,'e6dfce'),(.135,.183,34.146,trim)):
        prism(curve(outer)+curve(inner)[::-1],34.068 if inner<.01 else 34.118,depth,c)
    for s in (-1,1):
        u=s*(r+.18)
        wall(u,4.13,33.74,.47,.16,.85,trim)
        wall(u,2.37,33.74,.44,.28,.8,'dcd3bd')
        wall(u,4.015,34.093,.439,.061,.16,'b3a995')
        wall(u,2.553,34.094,.436,.079,.157,'dfd5bc')
        wall(u,3.291,34.077,.29,1.359,.044,'d7cdb5')
        wall(u,3.291,34.102,.239,1.299,.022,trim)
    finish(name,'building')

# Timber double leaves with diagonal straps, square rivets and paired handles.
pine='305b43'
for glazed in (False,True):
    wall(0,3.49,30.99,1.4,2.53,.08,pine)
    if glazed:
        wall(0,3.54,30.9,1.58,2.7,.14,'32332b')
        wall(0,3.54,31.05,.036,2.53,.05,'414840')
        wall(0,2.26,31.05,1.66,.08,.28,'857e73')
        wall(0,4.75,31.05,1.63,.085,.16,'44483e')
        for s in (-1,1):
            t=s*.355
            wall(t,3.9184,31.05,.57,1.2852,.04,'465e61')
            wall(t,3.9184,31.08,.032,1.2852,.04,pine)
            wall(t,4.0696,31.08,.58,.046,.04,pine)
            wall(t,2.734,31.05,.54,.6804,.04,'243b33')
            wall(t,2.734,31.074,.47,.5796,.024,'365441')
            wall(s*.069,3.43,31.108,.035,.23,.054,'af9464')
            wall(s*.76,3.49,31.05,.076,2.52,.12,'44483e')
    else:
        prism([(-.77,2.22),(.77,2.22)]+[(.77*cos(i*pi/16),4.58+.34*sin(i*pi/16))
              for i in range(17)],30.96,31.092,pine)
        wall(0,3.54,31.103,.026,2.64,.036,'23392c')
        for s in (-1,1):
            for h in (2.84,4):
                wall(s*.38,h-.57,31.117,.73,.041,.045,'284533')
                for slope in (-1,1):
                    rod((s*.052,-31.12,h-slope*.54),(s*.71,-31.12,h+slope*.54),.017,'264232',n=6)
                for u in (.09,.68):
                    for v in (-.49,.49):wall(s*u,h+v,31.143,.044,.044,.036,'736c54')
            wall(s*.081,3.37,31.18,.042,.26,.092,'aa8c59')
    finish('brumGlazed' if glazed else 'brumShutters','building')

wall(0,.98,34.14,1.52,2.08,.04,'273b32')
for k in range(10):
    wall((k-4.5)*.143,.98,34.17,.138,2.01,.035,('355e47','3a614a','365943','3e634b')[k%4])
for s in (-1,1):
    wall(s*.77,1,34.2,.09,2.1,.14,'53604c')
    for h in (.29,1.69):wall(s*.59,h,34.21,.26,.05,.035,'414840')
wall(0,.96,34.21,.27,.078,.045,'4e4c40')
wall(0,.88,34.25,.075,.11,.06,'968460')
finish('brumCellar','building')

# Main portico and the upper vault crossing the gallery.
iron='414840'
def light(x,h,d):
    wall(x,h+.12,d,.114,.35,.08,iron)
    rod((x,-d,h+.28),(x,-d-.335,h+.28),.024,iron,n=6)
    rod((x,-d,h+.049),(x,-d-.262,h+.28),.016,iron,n=6)
    for y,a,b,height,c in ((0,.107,.163,.323,'dfd5bc'),(.212,.209,.052,.113,iron),(-.199,.061,.122,.084,iron)):
        rod((x,-d-.335,h+y-height/2),(x,-d-.335,h+y+height/2),a,c,r2=b,n=6)
    for i in range(6):
        u,v=sin(i*pi/3),cos(i*pi/3)
        rod((x+.164*u,-d-.335-.164*v,h+.16),(x+.11*u,-d-.335-.11*v,h-.16),.012,iron,n=5)

prism([(-4.5,5.84)]+[(2.39*cos(i*pi/28),5.84+2.2*sin(i*pi/28)) for i in range(28,-1,-1)]
      +[(4.5,5.84),(4.5,9.16),(-4.5,9.16)],29.65,36.05,plaster)
for s in (-1,1):
    wall(s*4,5.14,36.19,.81,6.61,.39,trim)
    wall(s*4,8.39,36.23,1.05,.26,.63,trim)
    wall(s*4,3.04,36.33,.96,.2,.65,trim)
    wall(s*4,7.99,36.21,.9,.09,.47,'d7cdb5')
    wall(s*3.54,1.19,36.4,2.4,3.54,1.1)
    rod((s*2.58,-36.48,2.715),(s*2.58,-36.48,8.225),.28,trim,n=20)
    wall(s*2.58,8.29,36.48,.78,.2,.77,trim)
    wall(s*2.58,2.52,36.48,.78,.65,.77,'cfc4aa')
    for j in (7,10.5,14):
        x=s*j
        wall(x,1.65,15.8,2.8,3.3,.18,pine)
        wall(x,1.92,15.65,2.51,2.34,.09,'465e61')
        wall(x,1.7,15.57,.08,3.16,.08,trim)
        wall(x,2.6,15.57,2.54,.08,.08,trim)
wall(0,8.85,36.17,9.58,.48,.8,trim)
wall(0,9.14,36.24,9.73,.11,.86,'dfd5bc')
prism([(-4.65,9.09),(4.65,9.09),(0,12.36)],24.26,36.26,plaster)
finish('brumPortico','building')

for s in (-1,1):
    x=s*3.54
    wall(x,3.37,36.97,1.29,2.34,.1,'39362e')
    for j in range(-3,4):wall(x+j*.16,3.34,37.04,.15,2.26,.06,pine)
    wall(x,4.61,37.05,1.54,.12,.25,trim)
    wall(x,3.3,37.1,.24,.08,.08,'a38756')
    light(s*3.47,5.15,36.18)
    bar(s*2.28,-36.313,10.64,5.52,.19,.146,trim,s*.615)
finish('brumLevelEntry','building')

# Exposed basement bays. The plain side has only a drip course.
for kind in ('Plain','Grille','Jambs'):
    wall(0,2.053,34.156,5.348,.067,.135,'b3a995')
    if kind!='Plain':
        for row in range(2):
            n=6+row
            for k in range(n):
                left=5.36*(k/n-.5)
                right=left+5.36/n
                if kind=='Jambs':
                    if left<0:right=min(right,-.818)
                    else:left=max(left,.818)
                if right-left>.05:
                    wall((left+right)/2,.107+row*.185,34.132,right-left-.018,.175,.057,
                         ('857e73','928879','acaa99')[(k+row)%3])
    if kind=='Grille':
        wall(0,.98,34.141,1.38,.83,.078,'b3a995')
        wall(0,.98,34.187,1.22,.66,.056,'273b32')
        for k in range(-4,5):wall(k*.132,.98,34.23,.023,.69,.031,iron)
        wall(0,.98,34.248,1.25,.04,.027,iron)
        wall(0,.564,34.222,1.49,.09,.26,'857e73')
    if kind=='Jambs':
        for s in (-1,1):wall(s*.881,1.01,34.148,.132,2.02,.108,'dcd3bd')
    finish('brumBase'+kind,'building')
light(0,1.69,34.156)
finish('brumSconce','building')

# Use the game's outline for the two skewed walls flanking the stair.
rows=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
outline=next(r[1] for r in rows if len(r)>4 and r[4]==95850098)
points=[tuple(map(float,p.split(','))) for p in outline.split(' M')[0][1:].split()]
wing=[((x-776+z-56)/sqrt(2),(776-x+z-56)/sqrt(2)) for x,z in points if x<755 and 75<z<89]
assert len(wing)==6
(u,v),(U,V)=wing[2:4]
angle=atan2(V-v,U-u)
span=hypot(U-u,V-v)
for s in (-1,1):
    t=s*2.15
    inside=[(t,v+(t-u)*(V-v)/(U-u)),(t,34.2)]
    poly=wing[:3]+inside if s<0 else inside[::-1]+wing[3:]
    if sum(poly[i-1][0]*d-poly[i-1][1]*x for i,(x,d) in enumerate(poly))>0:poly.reverse()
    for lo,hi,c in ((-1,2.83,plaster),(2.83,2.96,'b3a995'),(2.96,3.10,seam)):
        for y,path in ((lo,poly[::-1]),(hi,poly)):
            panel([(x,y,d) for x,d in path],c)
        for i,(x,d) in enumerate(poly):
            a,b=poly[i-1]
            panel([(a,lo,b),(x,lo,d),(x,hi,d),(a,hi,b)],c)

def tilted(x,y,d,w,h,b,col,yaw=0,pitch=0):
    before=set(bm.verts)
    bar(0,0,0,w,b,h,col)
    rotation=Matrix.Rotation(yaw,3,'Z') @ Matrix.Rotation(pitch,3,'X')
    for vertex in set(bm.verts)-before:
        vertex.co=rotation @ vertex.co+Vector((x,-d,y))

tx,tz=wing[0]
turn=atan2(u-tx,v-tz)
def recess(t,y,d,w,h,b,c):
    tilted(tx+t*sin(turn)-d*cos(turn),y,tz+t*cos(turn)+d*sin(turn),b,h,w,c,turn)
recess(4.44,1.05,.034,2.96,2.14,.083,'b3a995')
recess(4.44,1.01,.094,2.73,1.94,.054,'232a24')
recess(4.44,2.16,.11,3.2,.11,.31,trim)
recess(4.44,.09,.19,2.87,.14,.42,'827c71')
for j in range(9):recess(4.48+.155*j,1.04,.148,.148,1.81,.062,'325842' if j%2 else '395c46')
for y in (.34,1.73):recess(5.1,y,.193,1.35,.065,.037,'274835')
recess(4.59,1.04,.21,.076,.25,.056,iron)
def front(t,y,d,w,h,b,c):
    tilted(u+t*cos(angle)-d*sin(angle),y,v+t*sin(angle)+d*cos(angle),w,h,b,c,-angle)
for t,w in ((span-.92,1.12),(1.38,1.38),(3.56,1.35)):
    front(t,1.04,.074,w+.32,2.26,.15,trim)
    front(t,1.01,.16,w+.12,2.11,.07,'26322c')
    for k in range(7):front(t+w*((k+.5)/7-.5),1,.21,w/7-.012,2,.047,pine if k%3 else '386349')
    for h in (.29,1.72):front(t,h,.24,w,.056,.04,'274835')
    front(t,1,.28,.19,.09,.055,iron)
    front(t,2.2,.13,w+.45,.12,.33,'b3a995')
tilted(U-.92,2.57,V+.68-.92*sin(angle),1.96,.11,1.36,'376354',-angle,.29)
for t in (.15,1.7):rod((U-t,-V-.12,2.04),(U-t,-V-1.06,2.42),.035,iron,n=6)
for j in range(13):
    d,h=42.1-(j+.5)*.34,(j+1)*.17
    wall(0,h/2-.15,d,4.32,h+.3,.34,'9b8a76')
    wall(0,h-.027,d+.012,4.31,.054,.36,'bbad98')
wall(0,1.005,36.84,4.83,2.41,1.68,'b0a390')
tilted(0,1.015,23.56,4.9,.18,hypot(15.12,2.21),'b2a898',pitch=-atan2(2.21,15.12))
wall(0,2.12,33.56,4.9,.18,4.88,'b2a898')
finish('brumStair','building')

# The directory in district.js also supplies the dynamic lettering in Chrome.
# Give each backing board a stable mesh name matching its shop colour.
directory=(root/'maps/district.js').read_text()
boards=[]
for item in re.findall(r'\[95850098,[^\]]+\]',directory):
    _,label,x,z,color=ast.literal_eval(item)
    if label=='Б Р У М':continue
    wing=floor(atan2(x-776,z-56)*2/pi+4)%4
    slot=sum(1 for side,_,_ in boards if side==wing)
    dx=(-1 if slot%2==0 else 1)*(9.97+slot//2*4.2)
    name='brumBoard'+color[1:]
    wall(0,0,0,6.2,.83,.15,color[1:])
    finish(name,'building')
    boards.append((wing,dx,name))
assert len(boards)==5

# OSM 1071092612 encloses the lawn on the north-west approach. The foliage
# is generated once per shape, then linked along the actual four surveyed edges.
from random import Random
rng=Random(95850098)
def foliage(rings,n,colors,jitter):
    previous=None
    for level,(h,w,d) in enumerate(rings):
        current=[]
        for j in range(n):
            angle=2*pi*j/n
            scale=rng.uniform(1-jitter,1+jitter)
            current.append(bm.verts.new((cos(angle)*w*scale,sin(angle)*d*scale,h+rng.uniform(-.041,.041))))
        if previous:
            for j in range(n):
                f=bm.faces.new((previous[j-1],previous[j],current[j],current[j-1]))
                f.material_index=slot_for(rng.choice(colors[level-1]))
        previous=current
    bm.faces.new(current).material_index=slot_for(colors[-1][0])

def spray(x,y,h,a,size,c):
    # Small folded leaf clusters break up the outline of each clipped section.
    p=Vector((x,y,h))
    u=Vector((cos(a),sin(a),rng.uniform(-.25,.25)))*size
    v=Vector((-sin(a),cos(a),0))*size
    tip=p+u+Vector((0,0,size*.68))
    vertices=[bm.verts.new(q) for q in (p-u*.5,p-v*.53,tip,p+v*.53)]
    bm.faces.new(vertices).material_index=slot_for(c)

for variant in range(2):
    foliage([(-.14,.47,.36),(.21,.57,.48),(.68,.58,.49),(.87,.51,.42),(.94,.38,.28)],12,
            [('263a20','2b4320'),('354e21','334920'),('426129','3a5427'),('516c2d','496327')],.075)
    for i in range(64):
        a=rng.random()*2*pi
        h=rng.uniform(.09,.95)
        t=1 if h<.7 else 1-(h-.7)*.98
        spray(.55*t*cos(a),.455*t*sin(a),h,a,rng.uniform(.038,.081),
              rng.choice(('324b1d','3d5924','4d682b') if h<.65 else ('4f702e','628035','536d2a')))
    for i in range(36):
        a=rng.random()*2*pi
        spray(rng.uniform(-.34,.34),rng.uniform(-.22,.22),rng.uniform(.91,.97),a,.088,
              rng.choice(('638535','52772e','4f6926')))
    finish('brumHedge'+str(variant),'site')

# Three slender evergreens visible beside the approach in the 2025 view.
rod((0,0,-.17),(0,0,2.1),.115,'52412e',r2=.07,n=8)
foliage([(.3,.34,.34),(.65,.65,.61),(2.3,.68,.67),(4.1,.55,.57),(5.15,.33,.32),(5.6,.07,.07)],13,
        [('233321','243a22'),('294325','243c23'),('314922','2b4222'),('34502a','3e5523'),('495f2b','425b2d')],.14)
for i in range(310):
    a=rng.random()*2*pi
    h=rng.uniform(.46,5.55)
    radius=min(.62,.095+.42*(5.6-h))*(1-.025*h)*rng.uniform(.86,1.14)
    spray(radius*cos(a),radius*sin(a),h,a,rng.uniform(.075,.146),rng.choice(('334e27','253b20','44632d','385122')))
finish('brumThuja','site')

# Bring existing Blender details into the editable scene, but reference their
# original cityKit buffers in the game to avoid shipping duplicate geometry.
shared=('arch','pediment','brCafe','brOpen','brLamp','shutter')
library=json.loads((root/'maps/assets/cityKit.js').read_text().split('=',1)[1])
with bpy.data.libraries.load(str(root/'models/city-kit.blend')) as (_,dst):
    dst.objects=list(shared)
for ob in dst.objects:
    assert ob.name==ob.data.name and ob.name in shared
    coords,groups=library[ob.name]
    assert coords==[round(c,5) for v in ob.data.vertices for c in (v.co.x,v.co.z,-v.co.y)]
    actual={}
    for tri in ob.data.loop_triangles:
        color=ob.data.materials[tri.material_index].name.split('.')[0]
        actual.setdefault('#'+color,[]).extend(tri.vertices)
    assert groups==actual
    ob['osm']=scene['osm']
    section='site' if ob.name=='brCafe' else 'building'
    scene.collection.children[scene['osm']+' '+section].objects.link(ob)

# Linked meshes keep the layout editable without duplicating vertex buffers.
placed=set()
expected=[]
def place(name,angle,x=0,d=0,h=0):
    ob=bpy.data.objects[name]
    if name in placed:
        collection=ob.users_collection[0]
        ob=ob.copy()
        collection.objects.link(ob)
    placed.add(name)
    ob.location=Matrix.Rotation(angle,3,'Z') @ Vector((x,-d,h))
    ob.rotation_euler.z=angle
    expected.append((ob.name,name,tuple(ob.location),ob.rotation_euler.z))

for side in range(4):
    angle=pi/4+side*pi/2
    place('brumRoofWing',angle)
    place('brumMasonry',angle)
    place('brumPortico',angle)
    place('brumStair' if side==3 else 'brumLevelEntry',angle)
    place('arch',angle,0,36.09,5.84)
    place('pediment',angle,0,36.5,9.16)
    if side!=3:
        for s in (-1,1):place('shutter',angle,s*3.54,37.105,2.2)
    for wing,dx,name in boards:
        if wing==side:place(name,angle,dx,15.76,4.28)
    for sign in (-1,1):
        for j in range(6):
            x=sign*(4.5+5.36*j+(2.68 if j<5 else 1.4))
            place('brumBay' if j<5 else 'brumEndBay',angle,x)
            if j==5:continue
            place('brLamp',angle,x,32.18,6.26)
            if side==3 or (j==4 and (side,sign) in ((0,-1),(2,1))):
                kind='Plain' if side==3 and sign<0 else ('Grille' if j%2 else 'Jambs')
                place('brumBase'+kind,angle,x)
                if kind=='Jambs':place('brumSconce',angle,x+sign*1.17)
            if side==0 and sign>0 and j<4:
                place('brOpen',angle,x,30.99,2.22)
                # Keep the street-level arches accessible from the pavement.
                continue
            if (side==3 and j%2==0) or (j==4 and (side,sign) in ((0,-1),(2,1))):
                place('brumCellar',angle,x)
            if side==3 and sign<0 and j<4:
                place('brCafe',angle,x,33.44,2.222)
                place('brOpen',angle,x,30.99,2.22)
                continue
            glazed=(side==3 and sign>0) or (j>=1 and (side,sign) in ((0,-1),(2,1)))
            place('brumGlazed' if glazed else 'brumShutters',angle,x)
    deck=side==3
    if deck:place('brumDeck',angle,10.115,9.64)
    for d in ((7.64,11.64) if deck else (11.64,)):
        for x in (7.95,12.28):
            for name in ('brumSeatsBlue' if side in (2,3) else 'brumSeatsWood','brumParasol'):
                place(name,angle,x,d,.076 if deck else 0)
survey=json.loads((root/'maps/assets/districtSurvey.js').read_text().split('const districtSurvey=')[1])
line=next(parts[0] for key,kind,_,parts in survey['lines'] if key==1071092612 and kind=='hedge')
for i in range(2,len(line),2):
    x,z,u,v=line[i-2:i+2]
    dx,dz=u-x,v-z
    count=round(hypot(dx,dz))
    for j in range(count):
        a=-atan2(dz,dx)
        t=(j+.5)/count
        X,Z=x+t*dx-776,z+t*dz-56
        place('brumHedge'+str(j%2),a,X*cos(a)-Z*sin(a),X*sin(a)+Z*cos(a))
for x,d in ((-4.55,49.5),(-3.31,50.09),(-2.31,49.18)):
    place('brumThuja',5*pi/4,x,d)

export('brum-gallery-95850098.blend','brumGallerySite',layout=True,shared=shared)

# Verify linked objects after reopening, including the orientation of every wing.
assert len(expected)==286 and len(bpy.context.scene.objects)==289
for key,mesh,position,yaw in expected:
    ob=bpy.context.scene.objects[key]
    assert ob.data==bpy.data.meshes[mesh]
    assert tuple(ob.location)==position and ob.rotation_euler.z==yaw

# Cross-check the browser's Y-up layout against Blender world coordinates.
from math import dist
parts,layout=[json.loads(line.split('=',1)[1]) for line in
              (root/'maps/assets/brumGallerySite.js').read_text().splitlines()]
library.update(parts)
objects=bpy.context.scene.objects
assert len(objects)==len(layout)
for ob,(key,x,h,z,yaw) in zip(objects,layout):
    assert ob.data.name==key and ob['osm']=='95850098'
    coords=library[key][0]
    assert len(ob.data.vertices)*3==len(coords)
    c,s=cos(yaw),sin(yaw)
    for i,vertex in enumerate(ob.data.vertices):
        u,y,d=coords[i*3:i*3+3]
        position=(x+c*u+s*d,-z+s*u-c*d,h+y)
        assert dist(ob.matrix_world @ vertex.co,position)<.00003
