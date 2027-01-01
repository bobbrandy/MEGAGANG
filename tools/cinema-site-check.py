"""Reopen the Blender file and compare the exported geometry and placements."""
from pathlib import Path
from collections import Counter
import bpy,json
root=Path(__file__).resolve().parents[1]
bpy.ops.wm.open_mainfile(filepath=str(root/'models/cinema-108643516.blend'))
scene=bpy.context.scene
def asset(name):
    return json.loads((root/'maps/assets'/name).read_text().split('=',1)[1])
data=asset('cinemaSite.js')
meshes=asset('cityKit.js')
meshes.update(data['meshes'])
seen=[]
assert scene['osm']=='108643516'
assert list(scene['anchor_xz'])==data['anchor'] and scene['yaw']==data['yaw']
for group in ('108643516 building','108643516 site'):
    objects=bpy.data.collections[group].objects
    assert len(objects)>0
    for ob in objects:
        assert ob['osm']==scene['osm']
        mesh=ob.data
        coords,faces=meshes[mesh.name]
        assert len(mesh.vertices)*3==len(coords)
        for j,v in enumerate(mesh.vertices):
            assert max(abs(u-y) for u,y in zip((v.co.x,v.co.z,-v.co.y),coords[3*j:3*j+3]))<.00002
        actual={}
        for tri in mesh.loop_triangles:
            color='#'+mesh.materials[tri.material_index].name.split('.')[0]
            actual.setdefault(color,[]).extend(tri.vertices)
        assert actual==faces,mesh.name
        x,y,z=ob.location
        seen.append((mesh.name,round(x,4),round(-y,4),round(z,4),bool(ob['follow_terrain'])))
assert Counter(seen)==Counter(map(tuple,data['placements']))
print('Verified',len(seen),'placements')
plants=bpy.data.collections['108643516 planting'].objects
assert Counter(tuple(ob['tree']) for ob in plants)==Counter(map(tuple,data['trees']*2))
