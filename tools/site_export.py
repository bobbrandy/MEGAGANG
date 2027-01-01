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

def export(filename,asset):
    osm=scene["osm"]
    bm.free()
    path=root/'models'/filename
    bpy.ops.wm.save_as_mainfile(filepath=str(path),compress=True)
    bpy.ops.wm.open_mainfile(filepath=str(path))
    for name,(coords,faces) in kit.items():
        ob=bpy.data.objects[name]
        assert ob['osm']==osm and ob.location.length==0
        mesh=ob.data
        assert coords==[round(k,5) for v in mesh.vertices for k in (v.co.x,v.co.z,-v.co.y)]
        actual={}
        for tri in mesh.loop_triangles:
            actual.setdefault('#'+mesh.materials[tri.material_index].name,[]).extend(tri.vertices)
        assert actual==faces
    (root/'maps/assets'/(asset+'.js')).write_text('const '+asset+'='+json.dumps(kit,separators=(',',':'))+'\n')
