"""Street furniture. The front is Blender +Y, road tangent is X."""
import json,sys
from pathlib import Path
from math import sin,cos,pi
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'tools'))
from mesh_kit import bpy,bm,slot_for,kit,bar,rod,save,stone,lime,brass,zinc,iron

def plank(x,y,z,w,d,h,color):
    bar(x,y,z,w,d,h,color)

def bench(back):
    for x in (-.713,.713):
        for s in (-1,1):
            rod((x,s*.233,-.11),(x,s*.142,.42),.037,iron,n=6)
        bar(x,0,.406,.091,.552,.067,iron)
        if back:
            rod((x,-.154,.377),(x,-.296,.937),.036,iron,n=6)
    for j in range(4):
        plank(0,-.196+j*.132,.462,1.98,.119,.052,'a6764e' if j%2 else 'b8895d')
    if back:
        for j in range(3):
            plank(0,-.175-j*.03,.619+j*.124,1.98,.044,.104,'966340' if j==1 else 'a7774d')
bench(True)
save('parkBench')
bench(False)
save('seat')
rod((0,0,-.05),(0,0,.12),.191,iron,n=10)
rod((0,0,.12),(0,0,.716),.207,'56655f',.24,10)
rod((0,0,.704),(0,0,.774),.253,iron,n=10)
rod((0,0,.765),(0,0,.785),.207,'22282a',n=10)
for j in range(10):
    a=j*pi/5
    rod((.204*cos(a),.204*sin(a),.18),(.242*cos(a),.242*sin(a),.69),.011,zinc,n=4)
save('litter')
for x in (-2.06,0,2.06):
    bar(x,-.733,1.325,.091,.093,2.87,iron)
    bar(x,-.733,.077,.21,.21,.27,zinc)
for x in (-2.06,2.06):
    bar(x,.69,1.318,.087,.089,2.87,iron)
    bar(x,.69,.077,.21,.21,.27,zinc)
    bar(x,0,2.67,.092,1.77,.122,zinc)
    bar(x,-.017,1.29,.033,1.33,2.13,'698796')
    bar(x,-.018,1.15,.048,1.36,.063,'d6e0d8')
for x in (-1.04,1.04):
    bar(x,-.736,1.294,1.984,.041,2.221,'698796')
    for z in (.19,1.15,2.37):
        bar(x,-.735,z,2.08,.067,.057,'ced8d6')
for x in (-1.34,.0,1.34):
    bar(x,-.474,.22,.102,.136,.66,iron)
    bar(x,-.297,.468,.092,.52,.082,iron)
for j in range(3):
    bar(0,-.477+j*.15,.542,3.54,.134,.061,'aa7955')
bar(0,-.628,.821,3.54,.084,.173,'a06e44')
bar(0,-.025,2.78,4.61,2.17,.094,'819598')
bar(0,.997,2.687,4.66,.141,.32,'255b86')
bar(0,.972,2.502,4.59,.07,.043,lime)
bar(0,-1.013,2.687,4.66,.127,.28,iron)
for x in (-2.238,2.238):
    bar(x,-.005,2.699,.117,2.061,.27,'255b86')
bar(1.34,-.676,1.677,.527,.082,.771,iron)
bar(1.34,-.621,1.677,.458,.046,.701,lime)
for j in range(10):
    bar(1.34,-.593,1.91-j*.052,.375,.017,.013,zinc)
save('shelter')
# Double-sided name plate above the stop pictogram, lettering via shared atlas.
bar(0,0,3.10,.074,.074,.28,zinc)
bar(0,0,3.36,2.52,.087,.43,'174977')
for side in (-1,1):
    bar(0,0,3.36+side*.192,2.48,.10,.018,lime)
    bar(side*1.235,0,3.36,.018,.10,.39,lime)
save('stopPlate')

def face(points,c):
    bm.faces.new([bm.verts.new(p) for p in points]).material_index=slot_for(c)

def pole(h):
    rod((0,0,-.17),(0,0,.21),.106,iron,n=8)
    rod((0,0,.21),(0,0,h),.049,zinc,n=7)

pole(2.94)
bar(0,0,2.56,.879,.093,.879,'cede58')
bar(0,.054,2.56,.779,.028,.779,'1b518c')
face([(-.35,.073,2.276),(.35,.073,2.276),(0,.073,2.871)],lime)
for j in range(4):
    bar(-.19+j*.126,.081,2.317,.091,.011,.036,iron)
# Flat road-sign pictogram.
for x,z,u,v in [(-.038,2.58,.025,2.47),(.025,2.47,-.102,2.36),(.025,2.47,.128,2.359),(-.029,2.543,-.121,2.46),(-.029,2.543,.087,2.477)]:
    rod((x,.097,z),(u,.097,v),.023,iron,n=4)
rod((-.053,.079,2.629),(-.053,.111,2.629),.046,iron,n=8)
save('crosswalk')
pole(3.55)
bar(0,.12,2.919,.46,.231,1.179,'242729')
for j,c in enumerate(('994033','aa7845','4cb986')):
    z=3.271-j*.351
    rod((0,.21,z),(0,.269,z),.165,'161c20',n=12)
    rod((0,.268,z),(0,.281,z),.124,c,n=12)
    bar(0,.329,z+.145,.296,.209,.029,iron)
bar(0,.103,1.14,.176,.198,.257,'ddaa43')
save('traffic')

for j,name in enumerate(kit):
    bpy.data.objects[name].location=(6*(j%3),6*(j//3),0)
bm.free()
bpy.ops.wm.save_as_mainfile(filepath=str(root/'models/streets.blend'),compress=True)
(root/'maps/assets/streetKit.js').write_text('Object.assign(districtKit,'+json.dumps(kit,separators=(',',':'))+')\n')
