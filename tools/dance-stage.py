"""Linked curved stage sections and radial park railings, Heroiv 72-yi Bryhady 11."""
import bpy
from math import pi,tan
from mesh_kit import bar,rod
from square_kit import face
from site_export import scene,finish,export

scene['osm']='98858199'
step=(3.18-1.73)/24
stone,cream,iron='767872','d8d1bc','4f5250'

def place(name,angle):
    src=bpy.data.objects[name]
    if not src.get('placed'):
        ob=src
        src['placed']=True
    else:
        ob=src.copy()
        src.users_collection[0].objects.link(ob)
    ob.rotation_euler.z=pi/2-angle

def band(r,w,z,h,c,slope=0):
    # Shared wedge boundaries follow the same angles as the mural UVs.
    pts=[]
    for level in (-h/2,h/2):
        for d,s in [(w/2,-1),(w/2,1),(-w/2,1),(-w/2,-1)]:
            pts.append(((r+d)*s*tan(step/2),-r-d,z+level+d*slope))
    for ids in [(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]:
        face([pts[i] for i in ids],c)

band(23.4,13.2,-.33,2.92,'948c7e')
band(19.2,4.87,1.13,.14,'897566')
band(25.71,8.45,3.35,4.65,cream)
band(25.71,8.74,5.75,.25,stone)
band(18.99,5.96,6.13,.087,'767a78',-.132)
band(16.05,.1,6.51,.17,stone)
band(16.79,.09,1.06,.1,'c7c0ad')
for k in range(10):
    r=16.29+k*.56
    band(r,.052,6.064-(r-18.99)*.132,.064,'494c4b')
finish('danceStage','building')

rod((0,-16.08,6.37),(0,-21.91,5.61),.065,iron,n=6)
bar(0,-21.21,5.22,.084,.075,.94,iron)
rod((0,-20.3,5.65),(0,-21.21,4.78),.045,iron)
bar(0,-16.79,.54,.023,.047,1.03,'6e6861')
finish('danceRafter','building')
rod((0,-17.1,1.155),(0,-17.1,6.385),.067,'e0dfd6',.056)
bar(0,-17.1,1.4,.19,.19,.44,stone)
rod((0,-17.1,5.49),(0,-18.2,6.18),.045,iron)
finish('dancePillar','building')
band(16.79,.075,.51,1.01,'8e6554')
for j in range(7):
    for t in (-.24,.24):
        bar(t,-16.745,.11+j*.133,.45,.065,.113,'965f4a' if (j+t)%3<2 else 'b38770')
finish('danceBrick','building')
bar(0,-30,3.15,1.52,.13,1.78,'424f56')
for t in (-.75,0,.75):bar(t,-30.09,3.15,.078,.08,1.78,cream)
bar(0,-30.09,3.48,1.55,.085,.075,cream)
bar(0,-30.12,2.23,1.84,.31,.12,stone)
finish('dancePane','building')
bar(0,-30,1.29,1.62,.23,2.58,'595849')
for t in (-.36,.36):bar(t,-30.13,1.42,.65,.06,2.16,'494937')
bar(.08,-30.21,1.26,.05,.06,.36,cream)
bar(0,-30.29,2.69,1.82,.74,.08,iron)
finish('danceDoor','building')
for j in range(4):
    for k in (-1,1):
        bar(.545*k,-30.45-j*.61,.006,1.08,.596,.07,'aba397' if (j+k)%3 else '9e978b')
finish('danceApron','site')
for k in range(5):
    y=1.22+k*.155
    for t in (-.54,0,.54):bar(t,-19,y+.055,.1,1,.115,'75614b')
    for j in range(6):bar(0,-18.55-j*.18,y+.13,1.25,.13,.04,'ad9577')
finish('danceBoards','building')
for i in range(24):
    a=1.73+(i+.5)*step
    place('danceStage',a)
    if i%2==0:place('danceRafter',a)
    if i in (1,9,13,22):place('dancePillar',a)
    if i<4 or i>19:place('danceBrick',a)
    if i%3==1:place('dancePane',a)
    if i in (2,20):
        place('danceDoor',a)
        place('danceApron',a)
    if i==21:place('danceBoards',a)

bar(0,-17,.1,1.94,.27,.52,stone)
for z in (.42,1.98):bar(0,-17,z,1.94,.063,.062,iron)
for j in range(-5,6):bar(j*.17,-17,1.18,.039,.042,1.83,iron)
bar(-.95,-17,1.1,.115,.12,2.27,stone)
bar(-.95,-17,2.25,.15,.15,.058,iron)
finish('danceFence','site')
for i in range(56):
    a=i*pi/28
    if a<.24 or a>6.04 or 1.63<a<3.22 or abs(a-4.71)<.23:continue
    place('danceFence',a)
export('danceStage-98858199.blend','danceStageKit',layout=True)
