"""Linked tree trunks and crown envelopes at surveyed centre sites in game metres."""
from pathlib import Path
import bpy,csv,math
from mathutils import Vector
root=Path(__file__).resolve().parents[1]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.context.preferences.filepaths.save_version=0
with bpy.data.libraries.load(str(root/'models/city-kit.blend')) as (_,dst):
    dst.meshes=['tree0_1','tree1_1','tree2_1']
trunks={mesh.name:mesh for mesh in dst.meshes}
def foliage(name,color):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=1)
    obj=bpy.context.object
    mesh=obj.data
    mesh.name=name
    bpy.data.objects.remove(obj,do_unlink=True)
    mat=bpy.data.materials.new(name)
    mat.diffuse_color=(*color,1)
    mesh.materials.append(mat)
    return mesh
leaves=[foliage('Crown '+str(j),c) for j,c in enumerate([(.095,.208,.035),(.154,.263,.061),(.04,.112,.065)])]
hedge=foliage('Hedge',(.054,.151,.036))
groups={}
def instance(mesh,x,z,y,scale,angle):
    if ref not in groups:
        groups[ref]=bpy.data.collections.new(ref)
        bpy.context.scene.collection.children.link(groups[ref])
    obj=bpy.data.objects.new(mesh.name,mesh)
    if ref.startswith('way/') or ref.startswith('node/'):obj['osm']=ref
    obj['estimated']=True
    obj.location=(x,-z,y)
    obj.scale=scale
    obj.rotation_euler.z=angle
    groups[ref].objects.link(obj)
with (root/'survey/centre-plantings.csv').open() as f, (root/'survey/walk-trees.csv').open() as moved:
    for r in [*csv.DictReader(f),*csv.DictReader(moved)]:
        ref=r.get('osm') or 'Footway trees'
        x,z,y,h,t=[float(r[k]) for k in ('x','z','elevation','height','turn')]
        if r.get('kind') in ('hedge','existing'):
            instance(hedge,x,z,y+h*.45,(.59,.56,h*.55),t)
            continue
        v=int(r['type'])
        instance(trunks[f'tree{v}_1'],x,z,y,(h*.1,)*3,t)
        # Crown volumes are layout proxies. Chrome uses wind-animated leaf cards.
        for j in range(6):
            a=t+math.pi*2*j/5
            top=j==5
            spread=0 if top else h*.135
            size=h*(.20 if top else .185)
            instance(leaves[v],x+spread*math.cos(a),z-spread*math.sin(a),
                     y+h*(.794 if top else .56+.05*math.sin(a*2)),(size,size,h*.208),a)
for area in bpy.context.screen.areas:
    if area.type=='VIEW_3D':
        view=area.spaces.active
        view.region_3d.view_location=Vector((742,-101,5))
        view.region_3d.view_distance=80
        view.shading.color_type='MATERIAL'
print(len(groups),'groups',len(bpy.data.objects),'linked objects')
bpy.ops.wm.save_as_mainfile(filepath=str(root/'models/centre-green.blend'),compress=True)
