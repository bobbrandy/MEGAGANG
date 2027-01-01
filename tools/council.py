"""Bila Tserkva council. References Frank Treak CC BY-SA 3.0, OSM 96712957."""
from mesh_kit import bar,rod,bm,slot_for,paint
from site_export import scene,finish,export
import math,bmesh
from mathutils import Matrix
scene['osm']='96712957'
scene['reference']='Frank Treak, Wikimedia Commons, CC BY-SA 3.0'
stone='bc9e85'
blue='244975'
navy='1f3249'
cream='e6dfce'
brown='654b42'
def b(x,d,z,w,h,depth,c):
    bar(x,-d,z,w,depth,h,c)
def line(x,d,z,X,D,Z,r,c):
    rod((x,-d,z),(X,-D,Z),r,c,n=8)
def face(points,c):
    f=bm.faces.new([bm.verts.new((x,-d,z)) for x,d,z in points])
    f.material_index=slot_for(c)
def globe(x,d,z):
    result=bmesh.ops.create_icosphere(bm,subdivisions=2,radius=.206,matrix=Matrix.Translation((x,-d,z)))
    paint(result,'fff3cc')
b(0,-6.87,6.42,30,12.88,13.74,stone)
b(0,-6.87,.36,30.23,.8,13.98,brown)
b(0,-6.87,12.97,30.45,.32,14.18,'47515c')
for s in (-1,1):
    b(s*9.71,0,12.57,11.02,1.08,.61,'235994')
    b(s*15.05,-6.84,12.57,.58,1.08,14.26,'235994')
    for j in range(34):
        b(s*(4.4+.32*j),.32,12.57,.027,1.02,.049,'3470a7')
    # Side stairwell, roof vent and service door.
    for y in (2.18,5.87,9.52,11.45):
        h=1.89 if y<11 else .72
        b(s*15.05,-7.85,y,.17,h+.21,1.66,cream)
        b(s*15.17,-7.85,y,.11,h,1.48,'485867')
        b(s*15.24,-7.85,y,.07,h,.07,cream)
    b(s*15.11,-11.65,1.26,.24,2.52,1.6,brown)
    b(s*15.21,-11.65,2.67,.88,.15,2.2,'686364')
# Reverse elevation, three distinct storeys with brown spandrels.
b(0,-13.79,6.38,23.96,11.58,.22,'674d47')
for i in range(9):
    x=2.62*(i-4)
    for y,h in ((2.65,1.91),(5.87,1.99),(9.71,3.54)):
        b(x,-13.99,y,2.45,h,.19,'c6bdb0')
        b(x,-14.11,y,2.26,h-.18,.1,'47566a')
        b(x,-14.19,y,.065,h,.06,cream)
        b(x,-14.19,y+h*.19,2.31,.064,.06,cream)
        if h>3:b(x,-14.19,y-.66,2.32,.074,.06,cream)
for i in range(10):
    x=(i-4.5)*2.62
    b(x,-14.14,6.45,.31,11.86,.75,'d5c6b0')
    for j in range(19):b(x,-14.53,1.14+j*.58,.32,.022,.03,'ae9a83')
for x,y in ((-8.2,4.24),(-2.87,7.46),(2.28,7.46),(2.55,4.27),(7.54,4.33)):
    b(x,-14.37,y,.91,.62,.48,'d7d2c8')
    for j in range(7):b(x+.088*j-.26,-14.62,y,.053,.41,.035,'777876')
finish('councilBody','building')
for i in range(-3,4):
    x=i*2.56
    b(x,.08,5.81,2.25,10.66,.25,navy)
    for j in range(7):
        b(x,.227,1.27+1.505*j,2.04,1.395,.067,('515866','5e6069','464d56')[j%3])
    for y in (3.08,6.07,9.1):b(x,.283,y,2.08,.093,.069,blue)
for i in range(8):
    b((i-3.5)*2.56,.33,5.82,.47,10.86,.78,'b6967e')
for j in range(15):
    x=j*.52-3.64
    top=13.1+.92*(1-(x/3.95)**2)
    b(x,.2,(top+11.17)/2,.53,top-11.17,.54,stone)
    b(x,.25,top,.54,.11,.73,'908072')
b(0,.39,13.16,2.44,2.19,.56,stone)
b(0,.44,14.32,2.74,.19,.82,'857263')
gold='d6af57'
for j in range(16):
    x=(j-7.5)*.136
    bottom=11.94+.49*(x/1.04)**2
    b(x,.72,(bottom+13.97)/2,.14,13.97-bottom,.13,'893637')
    b(x,.805,bottom,.15,.082,.054,gold)
for s in (-1,1):
    b(s*1.07,.81,13.19,.058,1.58,.067,gold)
    line(0,.84,12.49,s*.73,.84,13.34,.056,gold)
    line(s*.73,.84,13.34,s*.75,.84,13.09,.043,gold)
b(0,.86,13.08,.092,1.21,.084,gold)
b(0,.81,13.96,2.18,.068,.07,gold)
line(0,.02,14.42,0,.02,16.62,.038,'817865')
for j in range(6):
    for k,color in enumerate(('f4ce41','2475bc')):
        def tip(i,h):return (.29*i,.17*math.sin(i*1.27),15.43+h*.52+.06*math.sin(i))
        p=[tip(j,k),tip(j+1,k),tip(j+1,k+1),tip(j,k+1)]
        face(p,color)
        face(p[::-1],color)
# Faceted glazed entrance and white canopy.
for x,w in ((-2.95,2.24),(0,3.25),(2.95,2.24)):
    b(x,2.39,2.05,w,2.96,.21,navy)
    b(x,2.52,2.06,w-.17,2.73,.11,'3d5462')
    b(x,2.62,2.04,.073,2.78,.061,navy)
    b(x,2.62,3.02,w-.13,.12,.064,navy)
for s in (-1,1):
    b(s*1.75,1.41,2.07,.34,3.12,2.62,brown)
    b(s*4.04,1.43,2.05,.17,3.05,2.11,'344857')
    b(s*.16,2.72,1.67,.052,.57,.084,gold)
b(0,1.71,4.05,8.48,1.14,3.51,cream)
for s in (-1,1):
    for j in range(9):
        b(s*(4.15-.071*j),2.88+j*.11,4.05,.24,1.13,.14,cream)
b(0,3.62,4.05,7.12,1.15,.42,cream)
finish('councilEntrance','building')
for i in range(5):
    depth=6.28-i*.37
    b(0,depth/2,.065+i*.13,9.62,.13,depth,'886756')
    b(0,depth,.115+i*.13,9.6,.03,.046,'b09274')
for s in (-1,1):
    if s<0:b(-4.81,2.36,.41,.38,.84,4.72,'795c50')
    else:b(4.81,1.14,.41,.38,.84,2.28,'795c50')
    b(s*9.86,1.16,.22,9.37,.46,1.55,'ad927a')
    b(s*9.86,1.16,.46,9.14,.083,1.31,'4b5737')
# Accessible approach along right-hand wing.
# Sloped deck with level underside.
for d in (2.51,4.11):
    side=[(4.765,d,0),(14.045,d,0),(14.045,d,.042),(4.765,d,.65)]
    face(side if d>3 else side[::-1],'967d6a')
face([(4.765,4.11,.65),(14.045,4.11,.042),(14.045,2.51,.042),(4.765,2.51,.65)],'aa917f')
for d in (2.57,4.05):
    for i in range(7):
        line(4.93+1.52*i,d,.64-.099*i,4.93+1.52*i,d,1.56-.099*i,.032,'878584')
    for h in (1.21,1.56):line(4.93,d,h,14.05,d,h-.594,.041,'aea9a3')
for x,d in ((-6.3,6.8),(6.3,6.8),(-10,10.4),(10,10.4)):
    line(x,d,-.12,x,d,1,.142,blue)
    line(x,d,.96,x,d,3.73,.065,blue)
    for j in (-1,0,1):
        line(x,d,3.14,x+.44*j,d,3.78-.15*abs(j),.039,navy)
        globe(x+.44*j,d,3.92-.15*abs(j))
# Irregular branch tiers in the lawn on the north-east return.
for x,d,h in ((19.65,-4.2,9.3),(20.1,-9.6,7.7),(-12.2,-17.1,8.5)):
    rod((x,-d,-.34),(x,-d,h),.17,'655343',r2=.03,n=7)
    for j in range(12):
        r=h*(.225-.014*j)
        z=h*(.146+.067*j)
        vertices=[]
        for k in range(16):
            angle=k*math.pi/8+j*.67
            length=r*(.71 if k%2 else 1+.08*math.sin(4*j+k))
            vertices.append((x+length*math.cos(angle),d+length*math.sin(angle),z+.14*math.cos(k*3+j)))
        for k,v in enumerate(vertices):
            face([vertices[(k+1)%16],v,(x,d,min(h,z+h*.22))],('324f45','49634e','3a5549')[(k+j)%3])
finish('councilGround','site')
export('council-96712957.blend','councilSite')
