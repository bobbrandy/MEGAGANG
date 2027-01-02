"""Branicki palace. Local X follows the portico, -Y faces the park."""
from math import pi,cos,sin
from mesh_kit import bm,bar,rod,slot_for,Matrix
from site_export import scene,finish,export

scene['osm']='132151437'
white,cream,trim,stone='faf4e1','fff4dc','e5dcc9','ada698'
slate,ink,brass='355a59','303731','d29c50'

def box(t,h,d,w,b,r,c,angle=0):
    bar(t,-d,h,w,r,b,c,angle)

def panel(points,c):
    face=bm.faces.new([bm.verts.new(p) for p in points])
    face.material_index=slot_for(c)

def ring(t,h,d,r,b,c,n=24):
    bands=[]
    for i in range(n):
        a=2*pi*i/n
        bands.append([bm.verts.new((t+(r+b*cos(j*pi/3))*cos(a),-d+b*sin(j*pi/3),
                                   h+(r+b*cos(j*pi/3))*sin(a))) for j in range(6)])
    for i in range(n):
        for j in range(6):
            bm.faces.new([bands[i-1][j-1],bands[i-1][j],bands[i][j],bands[i][j-1]]).material_index=slot_for(c)

box(0,-2.5,0,36.67,5,17.14,'397978')
box(0,4.42,0,36.67,8.84,17.14,white)
box(0,9,0,37.84,.34,18.26,slate)
for side in range(4):
    prior=set(bm.verts)
    w,d,n=(17.14,18.34,2) if side%2 else (36.67,8.57,11)
    for h,b,r in [(.28,.44,.28),(4.58,.22,.29),(8.29,.21,.33),(8.63,.32,.61),(8.87,.16,.83)]:
        box(0,h,d,w+.38,b,r,cream)
    box(0,.035,d+.13,w+.28,.12,.23,'354847')
    for s in (-1,1):
        # Flashing, with the return over the basement passage.
        if side%2==0:
            box(s*9.15,.095,d+.185,18.3,.064,.33,'989e9b')
        elif side==1:
            box(s*4.25,.095,d+.185,8.5,.064,.33,'989e9b')
    if side==0:
        box(0,4.05,d+.085,w,.063,.17,'938d83')
        for t in (-7.16,7.16):
            rod((t,-d-.13,.46),(t,-d-.13,8.32),.025,'928c82',n=5)
    for j in range(n):
        t=(j-.5)*3.66 if n==2 else (j-5)*3.24
        for k,(h,b) in enumerate([(2.38,2.28),(6.53,1.69)]):
            if side==0 and j==5 and k==0:continue
            timber='f4f1e7'
            box(t,h,d+.046,1.45,b+.32,.105,'492e28' if side==0 else 'dddcd3')
            box(t,h,d+.106,1.13,b,.054,'526873')
            for s in (-1,1):
                box(t+s*.565,h,d+.15,.073,b+.09,.07,timber)
                box(t+s*.19,h+b*.345,d+.15,.034,b*.31,.06,timber)

            for v in (-.5,.19,.5):box(t,h+b*v,d+.15,1.14,.064,.071,timber)
            box(t,h-b*.155,d+.15,.056,b*.69,.077,timber)
            box(t,h-b*.5-.103,d+.155,1.47,.068,.25,'4b342e' if side==0 else trim)

        if side==2 and j not in (2,5,9):
            box(t,-1.26,d+.061,1.06,1.36,.137,ink)
            box(t,-1.26,d+.14,.91,1.24,.046,'607880')
            box(t,-1.26,d+.18,.051,1.29,.061,ink)
            box(t,-.98,d+.18,.97,.061,.061,ink)
            box(t,-1.98,d+.19,1.14,.093,.37,trim)
    for t in {1:[5.24],2:[-9.72,0,12.96]}.get(side,[]):
        box(t,-1.69,d+.051,1.26,2.38,.13,'232927')
        box(t,-1.71,d+.137,1.08,2.24,.058,'474540')
        box(t+.39,-1.82,d+.201,.068,.25,.085,ink)
        box(t,-2.81,d+.23,1.28,.116,.48,stone)
    if side==2:
        for t in (9.06,12.31):
            box(t,3.54,d+.33,.85,.58,.64,'aea99c')
            for j in range(-3,4):box(t,3.54+.062*j,d+.664,.68,.029,.03,'555951')
    rot=Matrix.Rotation(side*pi/2,4,'Z')
    for v in set(bm.verts)-prior:v.co=rot @ v.co
for s in (-1,1):
    p=(-18.94*s,-9.16*s,9.14)
    q=(18.94*s,-9.16*s,9.14)
    u=(10.14*s,0,12.4)
    panel([p,q,u,(-10.14*s,0,12.4)],slate)
    panel([q,(18.94*s,9.16*s,9.14),u],slate)
    box(0,9.14,s*9.1,37.94,.145,.16,'284d4a')
    for j in range(-19,20):
        x=j*.91
        t=min(1,(18.94-abs(x))/8.8)
        rod((x,-s*9.16,9.14),(x,-s*9.16*(1-t),9.14+3.26*t),.021,'416963',n=4)
box(0,12.41,0,20.44,.14,.21,'304b4b')
for t in (-13,-7,7,13):
    box(t,11,-1.7,.69,3.54,.87,trim)
    box(t,12.79,-1.7,.86,.19,1,slate)
box(0,2.36,8.92,1.88,3.53,.61,'533e30')
for s in (-1,1):
    for j in range(3):box(s*.421,1.34+.85*j,9.24,.75,.79,.09,'735340')
    box(s*.14,2.09,9.33,.052,.56,.11,brass)
    box(s*3.22,3.96,8.84,.17,.37,.31,ink)
    box(s*3.22,3.96,9.03,.12,.23,.09,'f1d191')
# Metal wall plaques flanking the music school entrance. No invented lettering.
for t,w,h,c in [(-4.84,1.02,.71,'393b36'),(-1.64,.34,.52,'2f4d70'),(1.7,.32,.38,ink),(4.87,.53,.73,'254657')]:
    box(t,2.38,8.66,w,h,.12,c)
    for sign in (-1,1):
        box(t,2.38+sign*h*.44,8.728,w*.92,.014,.017,brass)
        box(t+sign*w*.46,2.38,8.728,.014,h*.88,.017,brass)
    for j in range(3):box(t,2.48-.092*j,8.728,w*(.48+.11*j),.023,.018,'c4b997')
finish('winterWalls','building')
for t in (-5.2,-1.74,1.74,5.2):
    rod((t,-11.87,1.295),(t,-11.87,7.745),.55,white,.445,24)
    box(t,.98,11.87,1.25,.56,1.25,slate)
    for h,r,b in [(1.31,.68,.16),(1.45,.59,.16),(7.54,.53,.17),(7.75,.65,.27)]:
        rod((t,-11.87,h-b/2),(t,-11.87,h+b/2),r,slate if h<2 else cream,n=24)
    for s in (-1,1):
        u=t+s*.52
        ring(u,7.83,12.4,.164,.066,cream,16)
        rod((u,-12.34,7.83),(u,-11.4,7.83),.18,trim,n=14)
    box(t,8.04,11.87,1.5,.18,1.37,cream)
box(0,8.57,10.6,13.07,.95,4.82,white)
box(0,9.06,10.6,13.59,.23,5.18,cream)
panel([(-6.76,-12.99,9.15),(6.76,-12.99,9.15),(0,-12.99,11.91)],trim)
for s in (-1,1):
    box(s*3.43,10.62,9.21,7.51,.21,8.17,slate,s*.388)
    box(s*3.34,10.34,13.03,7.21,.17,.42,cream,s*.388)
    t=s*9.36
    arc=[(t+.79*cos(i*pi/16),-7.67,9.76+.79*sin(i*pi/16)) for i in range(17)]
    panel(arc,'273b3e')
    for p,q in zip(arc,arc[1:]):
        panel([q,(q[0],-5.27,q[2]),(p[0],-5.27,p[2]),p],slate)
        rod(p,q,.064,slate,n=5)
    for a in (-.7,0,.7):
        rod((t,-7.69,9.76),(t+.72*sin(a),-7.69,9.76+.72*cos(a)),.03,slate,n=5)
    box(t,9.72,7.52,1.63,.105,.52,slate)
rod((0,-13,10.22),(0,-13.1,10.22),.78,'87493a',n=40)
ring(0,10.22,13.13,.74,.033,brass,36)
for s in (-1,1):
    box(s*.34,10.32,13.15,.061,.62,.06,brass,s*.28)
    ring(s*.43,10.57,13.15,.087,.025,brass,14)
for i in range(-2,3):box(.094*i,10.26,13.15,.023,.55,.04,brass)
for h in (9.86,10.01,10.49):box(0,h,13.15,.73,.046,.054,brass)
finish('winterPortico','portico')
box(0,-.52,10.83,13.21,2.5,4.82,stone)
for s in (-1,1):
    t=s*4.44
    box(s*5.58,-.12,14,2.17,1.7,1.63,stone)
    box(s*5.58,.74,14,2.21,.13,1.71,'797772')
    for i in range(8):
        box(t,1.22-.09*i,13.19+.23*i,.041,.94,.041,ink)
    rod((t,-13.15,1.72),(t,-14.85,1.06),.052,ink,n=8)
    box(s*5.59,.824,14,2.05,.049,1.55,'989687')
for i in range(4):
    box(0,-.27-i*.15,13.43+i*.38,8.96,1.7,.38,stone)
    box(0,.558-i*.15,13.608+i*.38,8.96,.048,.045,'87857f')
finish('winterStairs','site')
# Low white kerbs, the sign at the approach and the metal lyre beside the hedge.
for s in (-1,1):
    for j in range(12):box(s*(7.24+j*.96),.037,13.55,.945,.19,.16,'e0dfd5')
    for j in range(4):box(s*18.76,.037,13.01-j*.99,.16,.19,.975,'e0dfd5')
for t in (2.56,2.84):box(t,.47,28.1,.044,.96,.044,ink)
prior=set(bm.verts)
box(0,0,0,1.01,.066,.64,ink)
box(0,.039,0,.94,.018,.57,'cdc4ac')
for j in range(5):box(0,.052,j*.074-.15,.72 if j<4 else .47,.008,.018,'635949')
rot=Matrix.Translation((2.7,-28.1,1.06)) @ Matrix.Rotation(.54,4,'X')
for v in set(bm.verts)-prior:v.co=rot @ v.co
for t in (9.34,9.86):
    rod((t,-11.91,0),(t,-11.91,1.79),.044,ink,n=6)
for s in (-1,1):
    rod((9.6+s*.29,-11.91,1.38),(9.6+s*.49,-11.91,2.42),.056,brass)
    ring(9.6+s*.48,2.42,11.91,.094,.035,brass,12)
for j in range(-4,5):box(9.6+j*.069,1.92,11.91,.021,.95,.021,'ab8556')
for h in (1.44,2.37):box(9.6,h,11.91,.94,.075,.08,brass)
# Carved timber instrument beside the garden path, approximate profile from May 2020.
wood='886043'
rod((10.7,-25.7,-.05),(10.7,-25.7,.32),.34,'674630',.29,11)
rod((10.7,-25.7,.29),(10.7,-25.7,1.76),.29,wood,.22,11)
for h,r,b in ((.73,.34,.19),(1.17,.23,.15)):
    rod((10.7,-25.85,h),(10.7,-26.02,h),r,'b5875d',r*.92,14)
    box(10.7,h,25.99,b,.39,.066,'b5875d')
box(10.7,1.51,26.01,.108,.83,.082,'593f30')
box(10.7,1.94,26.01,.18,.27,.11,wood)
rod((10.7,-26.025,1.07),(10.7,-26.045,1.07),.085,'392b21',n=10)
for k in range(4):box(10.66+.025*k,1.29,26.059,.009,1.27,.009,'d6b387')
finish('winterGarden','garden')
# March 2020, two three-light standards flank the paved approach. The short
# curved arms return below the lanterns. Tapered panes sit inside dark ribs.
def standard(t,d):
    metal='292c2c'
    gilding='a67b45'
    def point(u,y,v=0):
        return (t+u*cos(.168)-v*sin(.168),-d-u*sin(.168)-v*cos(.168),y)
    def shaft(lo,hi,r,top,c):
        rod(point(0,lo),point(0,hi),r,c,top,12)
    shaft(-.09,.39,.163,.117,metal)
    shaft(.39,2.77,.081,.047,metal)
    for h,r in ((.09,.16),(.38,.119),(.48,.094),(2.39,.075),(2.68,.083)):
        shaft(h,h+.037,r,r,gilding)
    for s in (-1,1):
        for j in range(10):
            def curl(i):
                a=pi*.83-i*pi*.144
                return point(s*(.29+.17*cos(a)),2.55+.124*sin(a))
            rod(curl(j),curl(j+1),.018,metal,n=5)
        rod(point(0,2.68),point(.57*s,2.68),.028,metal,n=6)
        rod(point(0,2.39),point(.45*s,2.66),.023,metal,n=6)
    for j in (-1,0,1):
        u=j*.56
        base=2.79 if j else 3.08
        rod(point(u,2.65),point(u,base),.039,metal,n=6)
        def square(h,r):
            return [point(u+a*r,base+h,b*r) for a,b in ((-1,-1),(-1,1),(1,1),(1,-1))]
        low,high=square(.025,.083),square(.34,.136)
        roof=square(.36,.178)
        peak=point(u,base+.49)
        for k in range(4):
            q=(k+1)%4
            panel([low[k],low[q],high[q],high[k]],'e5d9bb')
            panel([roof[k],roof[q],peak],metal)
            rod(low[k],high[k],.014,metal,n=4)
            rod(high[k],high[q],.019,metal,n=4)
        rod(point(u,base-.023),point(u,base+.029),.116,metal,n=8)
        rod(peak,point(u,base+.595),.036,gilding,.008,6)


for side in (-1,1):
    standard(6.62+side*2.35,31.2-side*.39)
finish('winterStandards','garden')
export('winter-palace-132151437.blend','winterPalaceSite')
