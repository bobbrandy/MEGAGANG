"""blender -b -t 4 -P tools/atb.py"""
import bpy, json, math
from pathlib import Path
from collections import defaultdict

root = Path(__file__).resolve().parents[1]
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene['OSM entrance XZ'] = [647.26,373.07]
scene['heading'] = math.atan2(12.8,14.1)
parts = {}
def group(name):
    global collection
    collection = bpy.data.collections.new(name)
    scene.collection.children.link(collection)

def part(x,z,y,w,d,h,color,n=0):
    key = (color,n)
    if key not in parts:
        if n:
            bpy.ops.mesh.primitive_cylinder_add(vertices=n,radius=.5,depth=1)
        else:
            bpy.ops.mesh.primitive_cube_add(size=1)
        ob = bpy.context.object
        mat = bpy.data.materials.new(color)
        mat.diffuse_color = [((int(color[i:i+2],16)/255)**2.2) for i in (0,2,4)]+[1]
        ob.data.materials.append(mat)
        parts[key] = ob.data
        bpy.data.objects.remove(ob,do_unlink=True)
    obj = bpy.data.objects.new(collection.name,parts[key])
    collection.objects.link(obj)
    obj.location = x,-z,y
    obj.scale = w,d,h

group('Crystal • interior')
part(0,0,-.12,80,120,.2,'adb7ba')
for x in range(-39,40,2):
    for z in range(-59,60,2):
        part(x,z,-.04,1.98,1.98,.08,'e6e5df' if (x+z)%4==0 else 'dcdfdc')
for s in (-1,1):
    part(40*s,0,2,.2,120,4,'344557')
    part(0,60*s,2 if s<0 else .2,80,.2,4 if s<0 else .4,'344557')
    for z in range(-58,59,4):
        part(39.5*s,z,1.4,.8,3.94,2.8,'24334a')
        part(39*s,z,1.5,.23,3.7,2.2,'8cbccb')
        part(38.9*s,z,2.7,.3,3.7,.13,'faffff')
group('Entrance • checkout')
for x in [*range(-34,-3,6),*range(4,35,6)]:
    part(x,54,.5,2,4,1,'c32939')
    part(x,54,1,2.1,4.1,.12,'242e38')
    part(x,53,1.3,1,.6,.54,'546171')
    part(x,53.32,1.35,.8,.05,.35,'90dfed')
part(0,57,.016,5,3,.03,'bc2538')
def sign(text):
    curve=bpy.data.curves.new(text,'FONT')
    curve.body=text
    curve.font=font
    curve.align_x=curve.align_y='CENTER'
    curve.size=.53
    curve.resolution_u=3
    o=bpy.data.objects.new(text,curve)
    collection.objects.link(o)
    mesh=bpy.data.meshes.new_from_object(o)
    mesh.materials.append(white)
    bpy.data.objects.remove(o,do_unlink=True)
    return mesh

font=bpy.data.fonts.load('/System/Library/Fonts/Supplemental/Arial Black.ttf')
font.pack()
white=bpy.data.materials.new('ffffff')
white.diffuse_color=(1,1,1,1)
racks=[]
for i,color in enumerate(['752b34','fb9324','32755b','449cdd','c73944','744699']):
    group(['Bars','Juice','Beer','Water','Coffee','Milk'][i])
    label=sign(["БАТОНЧИКИ","СІК","ПИВО","ВОДА","КАВА","МОЛОКО"][i])
    for x in [(i-5.5)*6,(i+.5)*6]:
        for z in range(-48,49,12):
            racks.append([round(x,2),z,i])
            part(x,z,.1,1.9,6.6,.2,'182536')
            part(x,z,.96,.16,6.4,1.8,'425164')
            part(x,z,2,1.6,6.4,.28,color)
            for d in (-2.4,2.4):
                obj=bpy.data.objects.new('Shelf name',label)
                collection.objects.link(obj)
                obj.location=x,-z+d,2.15
                obj.scale=(.45 if i==0 else .63,1,1)
            for k in range(4):
                y=.24+k*.44
                part(x,z,y,1.8,6.5,.07,'394755')
                for s in (-1,1):
                    for j in range(14):
                        a,b=x+s*.64,z+(j-6.5)*.45
                        bottle=i in (2,3,4)
                        pack=color if j%7<4 else ['bf6237','80ab3e','906728','3877b3','863f34','535bac'][i]
                        part(a,b,y+.2,.32,.32,.32,pack,8 if bottle else 0)
                        part(a+s*.16,b,y+.2,.02,.22,.11,'ffedc2')
                        if bottle and i!=4:
                            part(a,b,y+.39,.15,.15,.1,'e6bf60',8)
bpy.ops.wm.save_as_mainfile(filepath=str(root/'models/atb.blend'),compress=True)
data=defaultdict(list)
for o in scene.objects:
    x,y,z=o.location
    w,d,h=o.scale
    data[o.data.name].extend(round(v,3) for v in (x,z,-y,w,h,d))
out=[]
for name,poses in data.items():
    mesh=bpy.data.meshes[name]
    mesh.calc_loop_triangles()
    vertices=[round(v,5) for t in mesh.loop_triangles for j in t.vertices
              for v in (mesh.vertices[j].co.x,mesh.vertices[j].co.z,-mesh.vertices[j].co.y)]
    out.append([mesh.materials[0].name[:6],vertices,poses])
(root/'maps/assets/atb.js').write_text('const atbModel='+json.dumps(dict(racks=racks,parts=out),separators=(',',':'))+'\n')
