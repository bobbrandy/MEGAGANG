"""Read-only Blender check of the streets' exported geometry and its placement."""
from pathlib import Path
import csv
import json
import math
import re
import bpy

root = Path(__file__).resolve().parents[1]
def rows(name):
    with (root/'survey'/name).open() as stream:
        return list(csv.DictReader(stream))

html = (root/'maps/center.html').read_text()
data = json.loads(html.split('const data=\n')[1].splitlines()[0])
paths = {str(r[4]): r[1] for r in data if len(r)>4}
edges = dict(re.findall(r'^\s*(\d+):\[(\d+),', (root/'maps/east-houses.js').read_text(), re.M))
edges['284464250'] = '3'
review = {r['osm']:r for r in rows('building-review.csv')}
street = [r for r in rows('buildings.csv') if (r['osm']=='284275902' or r['street'] in ('вулиця Академіків Гродзинських','вулиця Віктора Міняйла','вулиця Андрія Гальчуса'))
          and r['sector']=='0/0' and r['status']=='game' and r['model']!='base']
assert sum(r['street']=='вулиця Академіків Гродзинських' for r in street)>=16
assert {r['number'] for r in street if r['street']=='вулиця Віктора Міняйла'} >= {'2-А','3','4','5','6','7','8','9'}
assert {'284275902','284275903','284275904','284275905','284291880','284291881','284291882','284291879','284291877','284291878','284291875'} <= {r['osm'] for r in street}
triangles = 0
for row in street:
    osm, name = row['osm'], row['model']
    record = review[osm]
    bpy.ops.wm.open_mainfile(filepath=str(root/record['blend']), load_ui=False, use_scripts=False)
    assert bpy.context.scene['osm']==osm
    asset = 'assets/'+name+'Kit.js'
    assert html.count('src="'+asset+'"')==1, asset
    script = (root/'maps'/asset).read_text()
    assert script.startswith('const '+name+'Kit=')
    kit = json.loads(script.split('=',1)[1])
    assert set(kit)=={name+'House',name+'Site'}
    for part, field in [('House','building_collection'),('Site','site_collection')]:
        obj = bpy.data.collections[record[field]].objects[name+part]
        assert obj['osm']==osm and obj.matrix_world.is_identity
        coords, indices = kit[obj.name]
        mesh = obj.data
        assert coords==[round(c,5) for v in mesh.vertices for c in (v.co.x,v.co.z,-v.co.y)], osm
        faces = {}
        for tri in mesh.loop_triangles:
            faces.setdefault('#'+mesh.materials[tri.material_index].name,[]).extend(tri.vertices)
        assert faces==indices and faces, osm
        triangles += len(mesh.loop_triangles)
    # Reconstruct the game's street frame independently of the model generator.
    points = [tuple(map(float,p.split(','))) for p in paths[osm][1:].split()]
    i = int(edges[osm])
    a,b = points[i:i+2]
    if sum(x*v-z*u for (x,z),(u,v) in zip(points,points[1:]))<0:
        a,b = b,a
    c,s = [(v-u)/math.dist(a,b) for u,v in zip(a,b)]
    xyz = kit[name+'House'][0]
    foundation = [(a[0]+x*c-z*s,a[1]+x*s+z*c) for x,y,z in zip(xyz[::3],xyz[1::3],xyz[2::3]) if y<=-.99]
    for point in points:
        assert any(math.dist(point,q)<.02 for q in foundation), (osm,point)
print(f'{len(street)} buildings, {triangles} triangles')
