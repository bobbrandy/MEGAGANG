"""Street furniture. The front is Blender +Y, road tangent is X."""
import json,sys
from pathlib import Path
from math import sin,cos,pi
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'tools'))
from mesh_kit import bpy,bm,slot_for,kit,bar,rod,save,stone,lime,brass,zinc,iron

# Paired collection point. Recesses, hinges, moulded ribs and caster wheels.
bar(0,0,-.045,2.91,1.51,.19,'94938b')
for x,body,lid in [(-.71,'dca518','ffca24'),(.71,'323a40','327bbb')]:
    bar(x,0,.69,1.14,.91,.94,body)
    bar(x,0,1.115,1.3,1.03,.095,body)
    bar(x,0,1.194,1.26,.99,.068,lid)
    bar(x,0,1.251,1.16,.9,.064,lid)
    bar(x,0,1.29,.5,.88,.056,lid)
    bar(x,.46,.74,.54,.016,.42,'efebde')
    bar(x,.472,.76,.49,.014,.21,lid)
    for dx in (-.43,.43):
        bar(x+dx,.46,.66,.062,.047,.85,body)
        bar(x+dx,-.46,1.263,.2,.08,.105,lid)
        if x<0:rod((x+dx,.09,1.28),(x+dx,.09,1.29),.115,'242631',n=12)
        for y in (-.33,.33):
            bar(x+dx,y,.206,.076,.09,.143,zinc)
            rod((x+dx-.047,y,.13),(x+dx+.047,y,.13),.089,iron,n=10)
    for dx in (-.15,0,.15):
        bar(x+dx,.484,.74,.064,.012,.09,iron)
        bar(x+dx,.484,.8,.029,.012,.04,iron)
save('collectionPair')

blue='327884'
bar(0,.18,-.045,.92,1.05,.17,stone)
bar(0,.43,.045,.53,.42,.02,iron)
for j in range(7):bar(.069*(j-3),.43,.059,.025,.4,.014,zinc)
rod((0,0,0),(0,0,1.17),.123,blue,.088,12)
for h,r in ((.09,.18),(.23,.135),(.91,.116),(1.15,.12)):
    rod((0,0,h-.039),(0,0,h+.039),r,iron,n=12)
rod((0,0,1.19),(0,0,1.28),.115,blue,.046,12)
rod((0,0,.97),(0,.414,.93),.049,blue)
rod((0,.4,.93),(0,.4,.824),.046,zinc)
rod((0,-.13,1.14),(0,.33,1.36),.025,iron)
rod((0,.31,1.35),(0,.51,1.36),.035,'393233')
save('standpipe')

for x in (-.65,.65):
    bar(x,0,.375,.104,1.75,.086,'624333')
    for s in (-1,1):
        rod((x,s*.59,-.09),(x,s*.21,.764),.079,'78543a',n=4)
        for j in range(2):
            bar(x*.999,s*(.63+j*.165),.439,.11,.15,.043,iron)
for j in range(5):bar(0,(j-2)*.154,.79,2,.146,.069,'ab7347' if j%2 else 'b98654')
for s in (-1,1):
    for j in range(2):bar(0,s*(.63+j*.165),.49,2,.156,.064,'ad7949')
save('picnicSet')

for x in (-.8,0,.8):
    for s in (-1,1):
        rod((x,s*.373,-.102),(x,s*.373,.73),.033,zinc)
        rod((x,s*.373,.73),(x,s*.27,.83),.033,zinc)
        bar(x,s*.373,.031,.17,.17,.062,iron)
    rod((x,-.27,.83),(x,.27,.83),.033,zinc)
save('cycleStand')

for x in (-.236,.236):
    bar(x,0,.355,.043,.053,.886,iron)
    bar(x,0,.013,.126,.22,.07,zinc)
rod((0,0,.153),(0,0,.716),.154,'3c6b65',.21,12)
rod((0,0,.709),(0,0,.746),.216,zinc,n=12)
rod((0,0,.745),(0,0,.748),.191,'1a2222',n=12)
for j in range(12):
    a=j*pi/6
    rod((.154*cos(a),.154*sin(a),.167),(.209*cos(a),.209*sin(a),.71),.012,iron,n=4)
save('stopBasket')
for j,name in enumerate(kit):
    bpy.data.objects[name].location=(6*(j%3),6*(j//3),0)
bm.free()
bpy.ops.wm.save_as_mainfile(filepath=str(root/'models/streetscape.blend'),compress=True)
(root/'maps/assets/streetscapeKit.js').write_text('Object.assign(districtKit,'+json.dumps(kit,separators=(',',':'))+')\n')
