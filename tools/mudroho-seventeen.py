"""Street wing facing Yaroslava Mudroho. Local X from the market corner."""
import math
from mesh_kit import bar,rod,bm,slot_for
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
# Paired radii share vertices so the stone arch and street rails stay light.
def band(x,d,z,rx,rz,width,count,color,span=math.tau):
    pairs=[]
    for i in range(count+(abs(span)!=math.tau)):
        a=span*i/count
        pairs.append([bm.verts.new((x+(rx+r)*math.cos(a),-d,z+(rz+r)*math.sin(a))) for r in (0,width)])
    for i in range(count):
        u,v=pairs[i]
        w,t=pairs[(i+1)%len(pairs)]
        bm.faces.new([u,v,t,w]).material_index=slot_for(color)
band(28,.84,2.46,1.08,1.08,.44,24,'c1b6a4',math.pi)
for sign in (-1,1):
    b(28+sign*1.31,.69,2.08,.42,.78,.31,'c1b6a4')
    b(28+sign*1.31,.72,2.47,.5,.095,.34,'dacfbf')
    b(28+sign*2.52,.79,2.65,.53,.49,.11,'50575a')
b(28,.89,3.8,.29,.43,.115,'d1c2a8')
for j in range(20):
    a=math.pi*j/20
    u=math.pi*(j+1)/20
    rail(28+1.1*math.cos(a),.92,2.46+1.1*math.sin(a),28+1.1*math.cos(u),.92,2.46+1.1*math.sin(u),.084,'75624c')
    b(28+1.08*math.cos(a+.0785),.72,2.45+.53*math.sin(a+.0785),.18,1.08*math.sin(a+.0785),.21,'584c42')
# Low street display with a grille beside the central doorway.
pane(23.3,.51,.91,3.26,1.23,'384658')
for i in range(13):
    b(21.86+i*.24,.78,.91,.022,1.19,.04,white)
for z in (.52,1.26):b(23.3,.78,z,3.14,.026,.043,white)
for x in (23.3,28,32.7):
    b(x,.78,7.58,2.03,.095,.42,'ddd7cc')
    b(x,.8,7.68,2.14,.11,.47,white)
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
        for offset in (.415,1.245):
            for d,span in ((5.48,math.tau),(5.47,-math.tau)):
                band(x+offset,d,.45,.393,.255,.027,16,white,span)
# Recessed soil beds along the paved pavement.
for t in (5,17.4,34.9,42):
    b(t,4.32,.024,1.12,.08,1.16,'655444')
    for s in (-1,1):
        b(t+s*.6,4.32,.055,.09,.13,1.28,'a59b8c')
        b(t,4.32+s*.6,.055,1.12,.13,.09,'a59b8c')
finish('mudroho17Steps','site')
# West wing. Build in its own street frame before rotating into the south scene.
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
# North-west wing. t measures distance from the market corner to the cinema.
def north_frame():
    a=math.atan2(37.11,39.6)
    c,s=math.cos(a),math.sin(a)
    origin=(-33.5*c+35.41*s,33.5*s+35.41*c,0)
    bm.transform(Matrix.Translation(origin) @ Matrix.Rotation(math.pi+math.atan2(37.21,39.5)-a,4,'Z'))
N=math.hypot(39.5,37.21)
b(-N/2,.055,4.14,N,8.36,.18,'d6cbbd')
b(-N/2,.16,.51,N,1.08,.25,'4a4442')
b(-N/2,.14,8.19,N,.31,.52,white)
b(-N/2,.14,7.66,N,.12,.36,'ada39a')
for j in range(125):b(-(j+.5)*N/125,.22,7.89,.25,.32,.28,white)
# Plain wing facing the market, ornamental surrounds towards the cinema.
for i in range(14):
    t=(i+.5)*N/14
    if i in (7,8):continue
    decorated=i>8
    for z in (2.43,6.17):
        store=i in (2,13) and z<3
        frame='65554c' if decorated else 'ddd6ca'
        if store:
            pane(-t,.23,1.58,2.38,3.04,'404d53')
            b(-t+.2,.55,1.32,.055,.52,.085,'c9ab7d')
            continue
        w=1.64 if decorated else 1.94
        h=2.21 if z>3 else 1.94
        b(-t,.19,z,w+.14,h+.14,.12,'8f8174')
        b(-t,.27,z,w,h,.12,frame)
        b(-t,.35,z,w-.15,h-.15,.065,('3e454d','4e5357','565552')[i%3])
        b(-t,.4,z,.062,h-.11,.058,frame)
        b(-t,.4,z+.27*h,w,.065,.058,frame)
        b(-t,.39,z-h/2,w+.21,.087,.24,'bcb5a8')
        if decorated and z<3:
            for j in range(8):
                rail(-t-.7+j*.2,.46,1.49,-t-.7+j*.2,.46,3.35,.018)
            for y in (1.7,2.95):b(-t,.46,y,1.59,.04,.034,iron)
        if decorated and z>3:
            for j in range(9):
                b(-t+(j-4)*.26,.24,7.49-.012*(j-4)**2,.27,.15,.29,'e9decd')
            for k in (-1,1):b(-t+k*.99,.2,6.26,.15,2.28,.19,'e9decd')
    if i not in (2,13):
        b(-t,.32,.5,1.57,.51,.09,'a69c90')
        b(-t,.38,.5,1.38,.36,.065,'34393b')
        b(-t,.43,.5,.055,.36,.043,stone)
for x in (0.32,26.9,30.84,34.65,38.77,42.56,46.47,50.34,53.97):
    b(-x,.22,6.22,.42,3.77,.27,'e8dfd3')
    b(-x,.27,4.39,.53,.27,.33,'c9beaf')
    b(-x,.27,7.79,.57,.23,.35,white)
for i in range(8):
    b(-44.39,.15,1.32+.41*i,19.41,.039,.037,'ac9e90')
for x in (14.03,26.37,36.64,41.18,49.49):
    b(-x,.45,3.64,.87,.61,.55,'b8b2a7')
    for j in range(7):b(-x+.27-j*.09,.741,3.64,.051,.43,.034,'646362')
for t in (27.5,34.38,49.94):
    rail(-t,.51,.04,-t,.51,8.31,.064,'746d66')
    for z in (.42,3.42,6.42):b(-t,.38,z,.19,.072,.29,iron)
b(-31,.17,4.47,6.56,6.98,.24,'ebe5d7')
for t,y in ((29.14,.96),(32,4.498)):
    b(-t,.34,y+1.31,1.94,2.62,.21,stone)
    b(-t,.47,y+1.34,1.65,2.32,.08,'526776')
    b(-t,.55,y+1.2,.063,2.43,.08,iron)
    b(-t,.55,y+2.12,1.83,.08,.08,iron)
    b(-t+.16,.64,y+1.08,.046,.49,.076,'c7b18b')
north_frame()
finish('mudroho17North','building')
# Match the existing workshopSteps height function, including the 4.498 m landing.
for j in range(6):
    d=3.35-j*.31
    b(-29.14,d/2,j*.16+.08,2.8,.16,d,'80766b')
for k in (-1,1):
    x=-29.14+k*1.31
    rail(x,.39,3.12,x,1.99,3.74,.043)
    rail(x,.23,1.86,x,1.59,1.86,.036)
    rail(x,1.59,1.86,x,3.23,1.04,.036)
    for d in (1.32,2.14,3.16):
        h=1.86-max(0,d-1.6)*.52
        rail(x,d,h-.94,x,d,h)
b(-29.14,1.08,3.83,3.26,.15,2.05,'3f5154')
metal='646562'
b(-32.04,1.43,4.404,2.38,.188,2.06,metal)
for j in range(26):
    x=-40.57+(j+.5)*.29
    z=(j+1)*.173
    b(x,1.43,z-.036,.305,.072,2.06,metal)
    b(x-.133,1.43,z-.092,.042,.17,2.06,stone)
for d in (.45,2.41):
    for h in (-.16,.54,1.03):
        b(-32.04,d,4.498+h,2.39,.075,.075,metal)
        rail(-40.57,d,h,-33.03,d,4.498+h,.049,metal)
    for j in range(6):
        b(-33.03-j*1.48,d,4.98-j*.88,.074,1.14,.074,metal)
b(-30.87,1.43,5.02,.08,1.09,2,metal)
for t in (31.03,33.02,36.8):
    h=2.16 if t>34 else 4.4
    b(-t,2.37,h/2,.14,h,.14,metal)
north_frame()
finish('mudroho17Stairs','site')
# OSM 108642984 courtyard, profiles inferred where the passage has no sightline.
from mathutils import Vector
outer=[(876.92,106.01),(916.42,68.80),(950.02,104.31),(910.42,141.42)]
inner=[(894.02,113.11),(916.92,91.61),(928.82,104.11),(905.82,125.62)]
a=math.atan2(37.11,39.6)
def local(point,z=0):
    x=point[0]-910.42
    d=point[1]-141.42
    return Vector((x*math.cos(a)-d*math.sin(a),-x*math.sin(a)-d*math.cos(a),z))
def wing(start,end,index):
    delta=local(end)-local(start)
    length=delta.length
    matrix=Matrix.Translation(local(start)) @ Matrix.Rotation(math.atan2(delta.y,delta.x),4,'Z')
    # West reveal must stay clear of both the base course and the windows.
    spans=[(0,8.09),(12.13,length)] if index==3 else [(0,length)]
    for lo,hi in spans:
        x=(lo+hi)/2
        b(x,.035,2.1,hi-lo,4.2,.15,'d9cdb9')
        b(x,.11,.52,hi-lo,1.08,.22,stone)
    b(length/2,.035,6.26,length,4.13,.15,'d9cdb9')
    b(length/2,.16,8.14,length+.18,.37,.45,white)
    count=int(length/3.92)
    for k in range(count):
        x=length*(k+.5)/count
        pane(x,.18,6.17,1.68,2.11,'515764')
        if index==3 and 7.1<x<13.15:continue
        if index in (0,2) and k==1:
            pane(x,.18,1.57,1.48,2.8,'464748')
            b(x,.78,3.21,2.04,.12,1.68,'616564')
            b(x,.85,.085,1.87,.17,1.55,'a19787')
            b(x+.51,.48,1.39,.052,.31,.09,'c1aaa0')
        else:
            pane(x,.18,2.4,1.6,1.91,'4a5159')
    for x in (.46,length-.46):
        rail(x,.32,.17,x,.32,8.19,.069,'787575')
        for z in (.64,3.54,6.67):b(x,.31,z,.21,.067,.24,iron)
    bm.transform(matrix)
    finish('mudroho17East' if index==4 else 'mudroho17Court'+str(index),'building')
wing(outer[2],outer[1],4)
for i in range(4):wing(inner[i],inner[(i+1)%4],i)
ridge=[(local(x,10.738)+local(y,10.738))/2 for x,y in zip(outer,inner)]
for row in (outer,inner):
    for i in range(4):
        j=(i+1)%4
        points=[local(row[i],8.678),local(row[j],8.678),ridge[j],ridge[i]]
        verts=[bm.verts.new(p) for p in points]
        for tri in ((0,1,2),(0,2,3)):
            face=bm.faces.new([verts[k] for k in tri])
            face.normal_update()
            if face.normal.z<0:face.normal_flip()
            face.material_index=slot_for('757676')
        rod(ridge[i],ridge[j],.086,'676869',n=6)
        rod(points[0],points[1],.065,'858583',n=6)
finish('mudroho17Roof','building')
export('mudroho-108642984.blend','mudrohoSouth')
