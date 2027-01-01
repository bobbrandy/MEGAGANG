"""Save and reopen a building and site in Blender before exporting to the city."""
import bpy,json
from pathlib import Path
from mesh_kit import save,bm,kit
root=Path(__file__).resolve().parents[1]
scene=bpy.context.scene
def finish(name,section):
    save(name)
    ob=bpy.data.objects[name]
    ob.location=(0,0,0)
    label=scene['osm']+' '+section
    col=scene.collection.children.get(label)
    if col is None:
        col=bpy.data.collections.new(label)
        scene.collection.children.link(col)
    scene.collection.objects.unlink(ob)
    col.objects.link(ob)
    ob['osm']=scene['osm']

def export(filename,asset,*,layout=False,shared=()):
    osm=scene["osm"]
    bm.free()
    path=root/'models'/filename
    bpy.ops.wm.save_as_mainfile(filepath=str(path),compress=True)
    bpy.ops.wm.open_mainfile(filepath=str(path))
    for name,(coords,faces) in kit.items():
        ob=bpy.data.objects[name]
        assert ob['osm']==osm and (layout or ob.location.length==0)
        mesh=ob.data
        assert coords==[round(k,5) for v in mesh.vertices for k in (v.co.x,v.co.z,-v.co.y)]
        actual={}
        for tri in mesh.loop_triangles:
            actual.setdefault('#'+mesh.materials[tri.material_index].name,[]).extend(tri.vertices)
        assert actual==faces
    script='const '+asset+'='+json.dumps(kit,separators=(',',':'))+'\n'
    if layout:
        parts=[]
        for ob in bpy.context.scene.objects:
            assert ob['osm']==osm and (ob.data.name in kit or ob.data.name in shared) and ob.parent is None
            assert tuple(ob.scale)==(1,1,1) and not any(ob.rotation_euler[:2])
            x,y,z=ob.location
            parts.append([ob.data.name,x,z,-y,ob.rotation_euler.z])
        script+='const '+asset+'Layout='+json.dumps(parts,separators=(',',':'))+'\n'
    (root/'maps/assets'/(asset+'.js')).write_text(script)

def check_eaves(plan, verts, local, tolerance=.05):
    """Match both sets of wall and roof corners before exporting a pitched roof."""
    from math import dist
    eaves=[local(x,z) for x,z,h in verts if abs(h)<1e-5]
    for src,dst in ((plan,eaves),(eaves,plan)):
        for pt in src:
            if not any(dist(pt,q)<=tolerance for q in dst):
                raise ValueError(f"{scene['osm']} roof and wall mismatch at {pt}")
