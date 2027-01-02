"""Yaroslava Mudroho 20. Metres from the mural corner towards the dark tower."""
import math
from mesh_kit import bar,rod,bm,slot_for
from site_export import scene,finish,export
from mathutils import Matrix
scene['osm']='98645515'
L=math.hypot(33.4,30.81)
m=L/2
D=29.25
brick='ad6248'
trim='884633'
white='e3ded2'
glass='405363'
iron='393c42'
def b(x,d,z,w,h,depth,c):
    bar(x,d,z,w,depth,h,c)
def window(x,d,z,w,h,frame=white):
    b(x,d,z,w+.14,h+.14,.12,frame)
    b(x,d-.088,z,w,h,.08,glass)
    b(x,d-.144,z,.072,h,.058,frame)
    rows=4 if h==4.52 else math.ceil(h/1.53)
    for k in range(1,rows):
        b(x,d-.14,z-h/2+k*h/rows,w,.072,.054,frame)
    b(x,d-.15,z-h/2-.12,w+.35,.1,.29,'a5927c')
def arch(x,z,w):
    window(x,-.18,z,1.96,4.52)
    y=z+2.67
    for i in range(16):
        a=math.pi*i/16
        u=math.pi*(i+1)/16
        pts=[(x,-.27,y),(x+w*math.cos(u),-.27,y+w*math.sin(u)),(x+w*math.cos(a),-.27,y+w*math.sin(a))]
        f=bm.faces.new([bm.verts.new(p) for p in reversed(pts)])
        f.material_index=slot_for(glass)
        rod(pts[1],pts[2],.062,white,n=6)
    b(x,-.31,y,w*2,.09,.08,white)
    b(x,-.31,y+w/2,.055,w,.08,white)
def place(name,t,d,a):
    bm.transform(Matrix.Translation((t,d,0)) @ Matrix.Rotation(a,4,'Z'))
    finish(name,'building')
# Main mass and stepped roof over the auditorium.
b(m,-D/2,7.77,L,15.54,D,'dfd6c7')
b(m,-D/2,.45,L+.18,.97,D+.2,'6b6460')
b(m,-D/2,15.66,L+.52,.26,D+.48,'53565d')
b(m,-12,16.51,16,1.52,13,'67676a')
for t in (4,L-4):
    b(t,-17,16.23,3.37,.91,2.1,'847b73')
    b(t,-17,16.74,3.61,.14,2.34,'474448')
b(L-4.1,.44,8.35,8.18,16.7,1.12,'504b50')
b(L-4.1,1.04,7.32,6.41,4.02,.16,'292831')
for t in (L-6,L-2):
    b(t,-.6,17.1,1.23,.84,1.05,iron)
b(22.8,.12,13.16,28.7,1.76,.25,'433e40')
for i in range(23):
    x=9.14+i*1.24
    b(x,.27,13.16,1.14,1.53,.1,('43505a','665755','494347')[i%3])
    b(x+.58,.32,13.16,.048,1.61,.07,'afaba8')
for i in range(18):
    b(8.64+i*1.61,.083,14.87,.023,1.41,.03,'b7b3af')
for i in range(9):
    t=8.55+(i+.5)*(L-16.61)/9
    for j in range(3):
        b(t,.39,2.52+j*3.48,3.16,3.44,.68,('526573','3f5362','485e68')[(i+2*j)%3])
        b(t,.81,3.3+j*3.48,3.19,.068,.094,'bbbebe')
    b(t-1.6,.81,6.14,.11,10.64,.18,'c0c6c7')
for y in (.84,4.24,7.74,11.38):b(22.93,.84,y,29,.135,.26,'a2aaa9')
for x in (8.58,L-8.28):b(x,.93,6.12,.32,10.89,.32,'327455')
b(22.93,.91,11.59,29.03,.39,.39,'317e59')
b(27,.94,4.04,19.74,.81,.21,'614451')
door=15.15
b(door,1.12,2.44,8.49,3.23,.66,'53392b')
for i in range(-2,3):
    x=door+i*1.48
    b(x,1.51,2.26,1.36,2.74,.18,'78513b')
    b(x,1.63,2.58,1.12,1.71,.085,'344957')
    b(x+.48,1.74,2.06,.049,.46,.085,'cec3ab')
b(door,1.91,4.28,10.15,.29,3.36,'312e2d')
b(door,3.56,4.45,10.24,.57,.16,'24533c')
for j in range(9):b(10.24,2.18,1.03+j*.34,.13,.16,2.71,'584439')
finish('cultureFront','building')
# Plastered side wings. The west elevation retains the visible HVAC units.
for side in (-1,1):
    for j in range(8):
        x=2.22+3.54*j
        for floor in range(3):
            if side==1 and j<4:continue
            if floor==0 and j==6:
                b(x,-.18,1.48,1.83,2.98,.31,'54473d')
                b(x,-.7,3.07,2.54,.18,1.58,iron)
            else:window(x,-.16,2.52+floor*3.86,1.53,2.03)
        if j in (0,1,6,7):window(x,-.16,13.42,1.07,1.19)
        if j in (0,2,4,5,7):
            y=4.26 if j%2 else 8.09
            b(x+.81,-.43,y,.9,.61,.58,'c3bfb1')
            for k in range(7):b(x+.55+k*.084,-.74,y,.042,.41,.035,'777471')
    for x in (.47,14.5,28.66):
        rod((x,-.39,.18),(x,-.39,15.58),.081,'736861')
    place('cultureWest' if side<0 else 'cultureEast',0 if side<0 else L,0 if side<0 else -D,-math.pi/2 if side<0 else math.pi/2)
# Brick rear with a projecting semicircle. Arc dimensions estimated from the street.
b(m,-D-.12,6.85,L,13.7,.34,brick)
b(m,-D-.13,14.61,26.65,1.96,.28,'93533e')
b(m,-D-.3,15.48,26.65,.21,.38,trim)
b(m,-D-.37,13.57,L,.28,.42,trim)
for s in (-1,1):
    x=m+s*(m-4.73)
    b(x,-D-.39,7.85,9.43,15.71,.58,brick)
    b(x,-D-.72,15.64,9.67,.31,.52,trim)
    for u in (-1.68,1.68):
        for z in (2.53,6.38,10.31):window(x+u,-D-.78,z,1.29,2.21)
    window(x,-D-.78,13.94,1.08,1.14)
    for t in (x-4.48,x+4.48):b(t,-D-.74,8.05,.44,16.1,.42,'99553c')
    for z in (2.41,6.28,10.1):window(m+s*11.52,-D-.45,z,1.21,2.01)
    b(m+s*8.01,-D-.55,1.49,1.78,2.99,.23,'493933')
    b(m+s*8.01,-D-1.07,3.17,2.58,.17,1.47,iron)
for j in range(40):
    y=.48+j*.32
    b(m,-D-.301,y,26.59,.022,.035,'ba775d')
finish('cultureRear','building')
for x in (m-8.01,m+8.01):
    arch(x,8.09,.98)
    for t in (x-1.54,x+1.54):b(t,-.21,6.87,.33,13.54,.34,trim)
place('cultureRearArches',0,-D-.38,0)
for i in range(7):
    a=math.pi*(i-3)/7
    r=5.37
    w=2*r*math.tan(math.pi/14)
    b(0,.01,7.18,w+.08,14.36,.26,brick)
    b(0,-.17,.43,w+.1,.87,.24,'60453d')
    b(0,-.17,14.31,w+.22,.31,.42,'52403c')
    b(-w/2,-.13,7.27,.2,13.89,.18,'954c36')
    # Three stepped brick courses follow the curved parapet.
    for z,projection in ((12.68,.22),(12.85,.29),(13.04,.24)):
        b(0,-projection/2,z,w+.095,.098,projection,'a8563b')
    if 0<i<6:arch(0,8.09,.98)
    if i in (2,3,4):
        for t in (-.79,.79):b(t,-.19,2.37,.14,3.27,.18,trim)
        b(0,-.19,4.04,1.72,.14,.18,trim)
        b(0,-.13,2.4,1.44,3.11,.04,'a25b42')
        b(0,-.18,.88,1.73,.11,.21,'907264')
    place('cultureArc'+str(i),m+r*math.sin(a),-D-r*math.cos(a),a)
for j in range(7):
    a,u=[math.pi*(j+k)/7 for k in (0,1)]
    points=[(m,-D,14.43),(m-5.62*math.cos(a),-D-5.62*math.sin(a),14.43),(m-5.62*math.cos(u),-D-5.62*math.sin(u),14.43)]
    f=bm.faces.new([bm.verts.new(p) for p in points])
    f.material_index=slot_for(iron)
finish('cultureArcCap','building')
for j in range(5):
    depth=4.14-j*.32
    b(door,depth/2,.0875+j*.175,12,.175,depth,'847b71')
    b(door,depth-.044,.156+j*.175,12,.034,.09,'b8ad99')
for s in (-1,1):
    x=door+s*5.87
    rod((x,4.03,1.09),(x,2.72,1.81),.043,iron)
    for j in range(5):rod((x,4.03-j*.32,.16+j*.175),(x,4.03-j*.32,1.09+j*.175),.033,iron)
    for j in range(3):b(m+s*8.01,-D-1.44+j*.18,.069+j*.138,2.36,.138,1.84-j*.36,'8d766c')
    for j in range(3):
        b(m+s*8.01,-D-2.36+j*.36,.124+j*.138,2.36,.035,.038,'ae977e')
finish('cultureSteps','site')
export('culture-98645515.blend','cultureSite')
