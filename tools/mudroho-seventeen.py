"""Street wing facing Yaroslava Mudroho. Local X from the market corner."""
import math
from mesh_kit import bar,rod
from site_export import scene,finish,export
scene['osm']='108642984'
L=math.hypot(39.6,37.11)
sand='e3ddd0'
white='f2eee5'
stone='5a5655'
iron='514544'
def b(x,d,z,w,h,depth,c):
    bar(x,-d,z,w,depth,h,c)
def rail(x,d,z,X,D,Z,r=.027,c=iron):
    rod((x,-d,z),(X,-D,Z),r,c,n=6)
def pane(x,d,z,w,h,glass):
    b(x,d,z,w+.22,h+.22,.15,'b2aba0')
    b(x,d+.08,z,w+.1,h+.08,.14,white)
    b(x,d+.17,z,w-.08,h-.09,.06,glass)
    for t in ([-w/6,w/6] if w>2 else [0]):
        b(x+t,d+.22,z,.056,h-.12,.06,white)
    b(x,d+.22,z+.28*h,w,.06,.062,white)
    b(x,d+.19,z-h/2-.07,w+.36,.095,.34,'aba39a')
b(L/2,.095,4.21,L,8.48,.34,sand)
b(L/2,.31,.83,L,1.73,.19,stone)
for i in range(54):b(i+.7,.413,.83,.016,1.67,.019,'746c65')
for z,h,d in [(8.32,.29,.71),(8.05,.08,.56),(1.72,.085,.58)]:
    b(L/2,d/2,z,L+.28,h,d,white if z>2 else '726965')
# Raised central group around the arched door.
b(28,.38,5.08,13.2,7.17,.37,white)
b(28,.43,8.75,5.42,1.03,.64,white)
b(28,.48,9.28,5.7,.11,.84,'83796d')
for x in (21.5,25.45,30.55,34.5):
    b(x,.59,6.53,.27,4.15,.22,'d8d1c4')
    b(x,.65,8.57,.52,.21,.38,white)
for i,x in enumerate((2.8,6.1,9.4,12.7,16.3,19.5,23.3,28,32.7,36.6,40,43.4,46.8,50.9)):
    d=.64 if 21<x<35 else .33
    glass=('435261','343941','505763')[i%3]
    pane(x,d,6.36,1.61,2.1,glass)
    if x in (12.7,28,46.8):continue
    pane(x,d,2.84,2.67 if x==23.3 else 1.65,1.84,glass)
for x in (19.9,35,41.8,49.8):
    b(x,.68,4.87,.91,.61,.58,'c5c1b6')
    for j in range(7):b(x-.28+.088*j,.984,4.87,.042,.46,.03,'757578')
for x in (1,20.8,35.42,53.35):
    rail(x,.52,.16,x,.52,8.37,.068,'938a7a')
    for h in (.51,3.8,7.41):b(x,.52,h,.19,.08,.2,iron)
b(28,.62,1.22,2.22,2.56,.38,'483936')
b(28,.85,1.23,1.96,2.45,.14,'82482e')
for t in (-.48,.48):
    for h in (.64,1.83):
        b(28+t,.94,h,.78,.97,.046,'a16a45')
        b(28+t,.97,h,.61,.81,.04,'874f32')
    b(28+t*.29,1.04,1.2,.045,.36,.1,'caa55c')
for j in range(20):
    a=math.pi*j/20
    u=math.pi*(j+1)/20
    rail(28+1.1*math.cos(a),.92,2.46+1.1*math.sin(a),28+1.1*math.cos(u),.92,2.46+1.1*math.sin(u),.084,'75624c')
    b(28+1.08*math.cos(a+.0785),.72,2.45+.53*math.sin(a+.0785),.18,1.08*math.sin(a+.0785),.21,'584c42')
for x in (12.7,46.8):
    pane(x,.54,2.59,2.27,2.69,'45505a')
    for t in (-.16,.16):b(x+t,.87,2.36,.06,.45,.17,'ddd3b7')
    for j in range(9):
        b(x,.57+j*.32,4.46-.007*j*j,3.89,.114,.34,'735541')
    for s in (-1,1):
        rail(x+s*1.84,.49,3.32,x+s*1.84,3.13,4.04,.061)
        rail(x+s*1.84,3.13,4.04,x+s*1.84,3.13,.01,.054)
for x,w,h,c in [(6.37,9.71,4.47,'e7dfd1'),(28,6.35,4.43,'e6ded2'),(39.74,8.82,4.38,'256660')]:
    b(x,.87,h,w,.93,.27,c)
finish('mudroho17South','building')
for x in (12.7,46.8):
    for i in range(8):
        d=4.78-i*.31
        b(x,d/2,.08+.16*i,3.51,.16,d,'746964')
        b(x,d,.14+.16*i,3.51,.04,.05,'b9aba1')
    for t in (x-1.68,x+1.68):
        for j in range(8):
            rail(t,4.63-.31*j,.16+j*.16,t,4.63-.31*j,1.09+j*.16)
        rail(t,4.63,1.09,t,2.46,2.21,.044)
        rail(t,2.46,2.21,t,.77,2.21,.044)
for start in (2,17,32,48):
    for j in range(4):
        x=start+j*1.66
        rail(x,5.48,0,x,5.48,.79,.041,'893d33')
        if j==3:break
        for z in (.17,.73):rail(x,5.48,z,x+1.66,5.48,z,.028,'933e32')
        for s in (-1,1):
            rail(x,5.48,.45+s*.27,x+.83,5.48,.45-s*.27,.019,white)
            rail(x+.83,5.48,.45-s*.27,x+1.66,5.48,.45+s*.27,.019,white)
# Recessed soil beds along the paved pavement.
for t in (5,17.4,34.9,42):
    b(t,4.32,.024,1.12,.08,1.16,'655444')
    for s in (-1,1):
        b(t+s*.6,4.32,.055,.09,.13,1.28,'a59b8c')
        b(t,4.32+s*.6,.055,1.12,.13,.09,'a59b8c')
finish('mudroho17Steps','site')
# West wing. Build in its own street frame before rotating into the south scene.
from mesh_kit import bm
from mathutils import Matrix
def west_frame():
    angle=math.atan2(37.11,39.6)-math.atan2(-35.41,33.5)
    bm.transform(Matrix.Rotation(-angle,4,'Z') @ Matrix.Translation((-math.hypot(33.5,35.41),0,0)))
W=math.hypot(33.5,35.41)
for lo,hi in [(0,22),(26,W)]:
    t=(lo+hi)/2
    b(t,.105,2.08,hi-lo,4.23,.25,'dacfc0')
    b(t,.22,.71,hi-lo,1.49,.18,stone)
    b(t,.24,1.49,hi-lo,.084,.26,'a69282')
    for j in range(int(hi-lo)):
        b(lo+.46+j,.316,.72,.021,1.42,.02,'736a63')
b(W/2,.095,6.31,W,4.23,.28,'dacfc0')
b(W/2,.16,8.29,W,.31,.48,white)
for i,t in enumerate((5,9,13,17,20.2,24,28,31.9,35.8,39.7,43.6,47)):
    pane(t,.33,6.32,1.52,2.15,('43505d','364346','5a5350')[i%3])
    if t not in (5,9,17,20.2,24):
        pane(t,.33,2.94,1.47,1.89,'454e53')
for t in (35.8,39.7,43.6):
    b(t,.35,.72,1.58,.85,.11,'27272b')
    for j in range(7):
        rail(t-.66+j*.22,.43,.32,t-.66+j*.22,.43,1.12,.025,'93867b')
    for z in (.38,1.09):b(t,.44,z,1.61,.045,.045,iron)
for t in (13,32,44):
    b(t+1.24,.58,4.01,.92,.61,.47,'c4beb1')
    for j in range(7):b(t+.96+j*.09,.83,4.01,.039,.41,.035,'766d66')
pane(17,.42,2.74,2.26,2.55,'3d4a53')
b(17,1.05,4.24,4.38,.19,2.18,'494e66')
b(17,2.12,4.49,4.62,.76,.16,'34588d')
b(24,.43,4.75,4.55,.97,.45,'ded1ac')
# Gate leaves lie folded against the reveals, keeping the route clear.
b(24,-3.74,4.17,4.02,.12,7.66,'776d62')
for sign in (-1,1):
    t=24+sign*1.95
    b(t,-3.74,2.04,.15,4.13,7.66,'958679')
    b(t,-3.74,.63,.21,1.28,7.66,'574f4d')
    for d in (.16,-7.49):b(t,d,2.04,.28,4.12,.29,'c0b49a')
    b(t-sign*.15,-.94,.53,.14,.94,1.91,'827d73')
    for z in (1,2.49,3.54):b(t-sign*.15,-.94,z,.086,.084,1.94,iron)
    for j in range(10):
        b(t-sign*.15,-.05-j*.2,2.24,.042,2.56,.04,iron)
for d in (-2.4,-5.5):
    b(24,d,4.02,3.83,.16,.34,'635951')
    b(24,d,3.91,.73,.081,.19,'dbd2ae')
west_frame()
finish('mudroho17West','building')
b(17,1.51,.675,3.31,1.35,2.96,'796c60')
for s in (-1,1):
    for j in range(9):
        t=17+s*(1.79+.31*j)
        b(t,1.5,.075*(9-j),.32,.15*(9-j),2.72,'ab9987')
        rail(t,2.79,1.35-j*.15,t,2.79,2.25-j*.15)
    rail(17+s*1.79,2.79,2.25,17+s*4.27,2.79,1.05,.047)
b(17,2.94,.73,3.56,1.51,.22,'62594f')
for j in range(6):
    for k in range(9):
        b(15.43+.389*k+.095*(j%2),3.08,.14+j*.235,.363,.21,.084,('72695e','86796c','504943')[(j+2*k)%3])
west_frame()
finish('mudroho17WestSteps','site')
export('mudroho-108642984.blend','mudrohoSouth')
