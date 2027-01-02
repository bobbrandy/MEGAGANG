"""Shevchenko park. Local origins match the walkable collision frames."""
import sys
from math import cos,sin,pi
from mesh_kit import bar,rod,bm,bmesh,paint,Matrix
from square_kit import face
from site_export import scene,finish,export

osm=sys.argv[1]
scene['osm']=osm
key={'1058019869':'parkArches','1058017111':'parkTent','490708061':'parkTrack'}[osm]
cream,bronze,steel,lamp='e5dcc9','857867','455a54','fff0c1'
def globe(x,y,z,r,c):
    paint(bmesh.ops.create_icosphere(bm,subdivisions=2 if r>.1 else 1,radius=r,
                                    matrix=Matrix.Translation((x,y,z))),c)
def arch(t,r,R,d,c):
    def point(j,radius,y):
        a=j*pi/32
        return (t+radius*cos(a),y,6.18+radius*sin(a))
    for j in range(32):
        for s in (-1,1):
            y=s*d/2
            face([point(j,r,y),point(j,R,y),point(j+1,R,y),point(j+1,r,y)][::-s],c)
        for radius,s in ((r,-1),(R,1)):
            face([point(j,radius,-d/2),point(j,radius,d/2),point(j+1,radius,d/2),point(j+1,radius,-d/2)][::s],c)

if key=='parkArches':
    brick,trim,base='c7bdab','b77e58','90826e'
    for t in (-7.93,-2.8,2.8,7.93):
        outer=abs(t)>5
        w=1.48 if outer else 1.04
        bar(t,0,3.52,w,1.58,5.44,brick)
        bar(t,0,.03,1.66,2.04,1.14,bronze)
        for z,extra,H,c in [(.65,.23,.18,base),(.99,.16,.51,'948774'),(1.29,.2,.11,base),
                            (4.72,.1,.09,trim),(5.0,.07,.45,bronze),(5.27,.14,.09,trim),
                            (5.99,.23,.14,base),(6.13,.53,.17,cream),(6.26,.66,.08,bronze)]:
            bar(t,0,z,w+extra,1.58+extra,H,c)
        for side in (-1,1):
            for k in range(7):
                bar(t+(k-3)*w/7,side*.85,5.03,.076,.082,.39,base)
            if not outer:
                bar(t,side*.823,3.51,.13,.087,2.32,'877661')
                bar(t,side*.823,5.64,.13,.087,.58,'877661')
            for j in range(23):
                bar(t,side*.795,1.42+.142*j,w,.021,.013,'aba18f')
        if outer:
            bar(t,0,6.47,1.65,1.85,.41,brick)
            bar(t,0,6.72,1.84,2,.105,bronze)
            for side in (-1,1):
                bar(t,side*.94,6.47,1.42,.045,.27,base)
                bar(t,side*.97,6.47,1.31,.04,.2,brick)
                for z in (4.72,5.27):bar(t+side*.82,0,z,.08,1.8,.095,trim)
        for side in (-1,1):
            for j in range(23):
                bar(t+side*(w/2+.006),0,1.42+.142*j,.016,1.58,.013,'aba18f')
        if outer:
            globe(t,0,7.09,.36,'908572')
    for t in (-5.365,0,5.365):
        r=1.91 if t else 2.2
        arch(t,r,r+.55,1.56,brick)
        arch(t,r+.48,r+.59,1.69,'685750')
        for side in (-1,1):
            for j in range(1,32):
                a=j*pi/32
                bar(t+(r+.24)*cos(a),side*.786,6.18+(r+.24)*sin(a),.48,.022,.018,base,-a)
    finish(key+'House','building')
    for j in range(18):
        for side in (-1,1):bar(j-8.5,side*1.22,.006,.985,2.425,.055,'b3ab9f' if j%3 else 'a8a195')
    for t in (-7.93,7.93):
        rod((t,-1.49,0),(t,-1.49,.77),.245,'625b54',r2=.32,n=12)
        rod((t,-1.49,.77),(t,-1.49,.82),.34,'353431',n=12)
elif key=='parkTent':
    def pt(i,r,z):
        a=i*pi/8
        return r*sin(a),-r*cos(a),z
    rod((0,0,-.46),(0,0,5.52),.36,steel,r2=.24,n=16)
    rod((0,0,5.32),(0,0,6.21),1.54,steel,r2=.69,n=24)
    for i in range(16):
        for j in range(4):
            k=i-.5+j*.25
            for z,c in [(0,'ddd1ae' if i%2 else '708692'),(-.045,'e4d8bc' if i%2 else 'a2b3b3')]:
                face([pt(k,1.42,5.48+z),pt(k,10.82,3.36+z),pt(k+.25,10.82,3.36+z),pt(k+.25,1.42,5.48+z)][::1 if not z else -1],c)
        rod(pt(i,1.35,5.35),pt(i,10.76,3.25),.082,steel,n=6)
        rod(pt(i-.5,10.75,3.31),pt(i+.5,10.75,3.31),.14,steel,n=6)
        # Close the exposed edges of the two canvas layers.
        for j in range(4):
            k=i-.5+j*.25
            face([pt(k,10.82,3.36),pt(k+.25,10.82,3.36),
                  pt(k+.25,10.82,3.315),pt(k,10.82,3.315)],steel)
        if i%2==0 and i!=6:
            for z in (.27,2.61):rod(pt(i,9.81,z),pt(i,9.81,z+.105),.155,bronze,n=8)
        if i%2:
            rod(pt(i,7,3.42),pt(i,7,4.14),.024,steel,n=5)
            globe(*pt(i,7,3.39),.16,lamp)
        elif i!=6:
            rod(pt(i,9.81,-.59),pt(i,9.81,3.48),.13,steel,r2=.1)
            for s in (-1,1):rod(pt(i,9.81,2.65),pt(i+s*.26,10.54,3.31),.05,steel,n=5)
    finish(key+'House','building')
    for i in range(32):
        a=i/2
        face([pt(a,.34,.031),pt(a,9.92,.031),pt(a+.5,9.92,.031),pt(a+.5,.34,.031)],'ab9d89' if i%2 else 'b1a58f')
        if i%4==0 and i!=12:rod(pt(a,9.81,-.18),pt(a,9.81,.26),.23,'84847d')
else:
    iron,red='604a41','934847'
    for side in (-1,1):
        for j in range(13):
            x=-13.19+j*26.38/13
            w=26.38/13
            for z,c in [(0,red if j%2 else 'a8554c'),(-.14,iron)]:
                face([(x,0,5.63+z),(x+w,0,5.63+z),(x+w,side*6.92,4.05+z),(x,side*6.92,4.05+z)][::side if not z else -side],c)
            rod((x,0,5.67),(x,side*6.92,4.09),.055,iron,n=5)
        for x in (-13.19,13.19):
            face([(x,0,5.63),(x,side*6.92,4.05),(x,side*6.92,3.91),(x,0,5.49)],iron)
            rod((x,0,5.63),(x,side*6.92,4.05),.063,iron,n=5)
        for x in (-12.15,-8.1,-4.05,4.05,8.1,12.15):
            rod((x,side*6.17,3.05),(x,side*5.31,3.84),.065,iron,n=5)
        bar(0,side*6.66,4.04,26.34,.32,.4,iron)
        for i in range(-12,13):
            bar(i,side*6.84,4.07,.965,.05,.29,'b74436' if i%2 else 'eec576')
            globe(i,side*6.89,4.07,.077,lamp)
        for t in (-12.15,-8.1,-4.05,-1.69,1.69,4.05,8.1,12.15):
            bar(t,side*6.17,1.83,.22,.22,4.32,iron)
            if abs(t)>2:bar(t,side*6.22,1.61,.31,.31,.98,'dfba6d')
        bar(side*12.18,0,1.43,.17,12.37,2.94,'a58975')
    for j in range(-3,4):
        bar(j*4.05,0,3.86,.18,12.53,.16,iron)
        bar(j*4.05,0,3.66,.25,4.61,.08,lamp)
        for s in (-1,1):rod((j*4.05,0,5.47),(j*4.05,s*6.22,3.89),.079,iron,n=5)
    for j in range(-11,12):bar(j,0,3.54,.018,11.8,.024,iron)
    for j in range(-5,6):bar(0,j,3.55,23.8,.018,.018,iron)
    finish(key+'House','building')
    for j in range(-6,6):
        bar(j*2+1,0,-.045,1.99,12.12,.15,'51575b')
    for s in (-1,1):
        for z,H,c in [(.19,.36,'303134'),(.39,.06,'e1ac53')]:
            bar(s*11.85,0,z,.36,11.86,H,c)
            for e in (-1,1):bar(e*6.66,s*5.82,z,10.06,.36,H,c)
        for j in range(3):bar(0,s*(6.57+j*.81),0,3.03,.79,.07,'aaa39a')
finish(key+'Site','site')
export(f'{key}-{osm}.blend',key+'Kit')
