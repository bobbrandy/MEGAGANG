"""Blender -b -P tools/build-bro.py -- --create. Omit --create to re-export."""
import bpy,sys,json
from pathlib import Path
root=Path(__file__).resolve().parents[1]
scene=root/'models/little-bro.blend'
if '--create' in sys.argv:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    def part(name,color,x,y,z,w,d,h):
        bpy.ops.mesh.primitive_cube_add(size=2,location=(x,y,z))
        obj=bpy.context.object
        obj.name=name
        obj.scale=(w,d,h)
        bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
        b=obj.modifiers.new('Edges','BEVEL')
        b.width=min(w,d,h)*.42
        bpy.ops.object.modifier_apply(modifier=b.name)
        mat=bpy.data.materials.get(color) or bpy.data.materials.new(color)
        mat.diffuse_color=[(n/255)**2.2 for n in bytes.fromhex(color)]+[1]
        obj.data.materials.append(mat)
    dark='222139'
    red='ed393d'
    skin='f3ae79'
    part('Jacket',red,0,0,.32,.151,.093,.145)
    part('Zip','fff5cc',0,.094,.32,.009,.006,.136)
    part('Head',skin,0,0,.59,.15,.13,.14)
    part('Shades',dark,0,.133,.603,.16,.019,.042)
    part('Moustache','572828',0,.132,.52,.064,.012,.014)
    part('Cap',dark,0,0,.725,.167,.147,.06)
    part('Visor',red,0,.116,.687,.166,.089,.015)
    for side in (-1,1):
        part('Leg',dark,side*.075,0,.136,.06,.062,.105)
        part('Sneaker','fff5cc',side*.075,.023,.04,.066,.094,.04)
        part('Sleeve',red,side*.18,.047,.365,.05,.106,.065)
        part('Fist',skin,side*.18,.168,.365,.054,.052,.056)
    for obj in bpy.context.scene.objects:obj['asset']='bro'
    pink='ff388a'
    for side in (-1,1):
        part('Ribbon',pink,.038+side*.044,.073,.135,.041,.016,.034)
        bpy.context.object.rotation_euler.y=side*.28
        bpy.context.object['asset']='bow'
    part('Knot','ffb1cf',.038,.09,.135,.021,.018,.021)
    bpy.context.object['asset']='bow'
    for obj in bpy.context.scene.objects:
        if obj['asset']=='bow':obj.location.x+=1
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(scene))
else:
    bpy.ops.wm.open_mainfile(filepath=str(scene))
assets={'bow':[[],[]],'bro':[[],[]]}
for obj in bpy.context.scene.objects:
    if obj.type!='MESH':continue
    key=obj['asset']
    v,c=assets[key]
    for tri in obj.data.loop_triangles:
        for i in tri.vertices:
            x,y,z=obj.matrix_world@obj.data.vertices[i].co
            if key=="bow":x-=1
            v.extend(round(t,4) for t in (x,z,-y))
            c.extend(round(t,4) for t in obj.active_material.diffuse_color[:3])
assert all(v for v,c in assets.values())
(root/'maps/assets/little-bro.js').write_text('const littleBroMesh='+json.dumps(assets,separators=(',',':'))+'\n')
