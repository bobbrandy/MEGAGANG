"""Blender background audit. Open models/city-massing.blend before running."""
import bpy,json,math
from pathlib import Path
from collections import Counter

root=Path(__file__).resolve().parents[1]
src=root/'maps'
rows=json.loads((src/'center.html').read_text().split('const data=\n')[1].splitlines()[0])
district=json.loads((src/'avenue-data.js').read_text().split('const avenueData=')[1].strip().rstrip(';'))
central={str(row[4]) for row in rows if row[0]>=6}
outer={str(row[0]) for row in district['homes']}
storeys={str(row[0]):row[2] for row in district['homes']}
expected=central|outer
profiles=json.loads((src/'assets/cityMassing.js').read_text().split('const cityMassing=')[1])
assert not central&outer
assert expected==profiles.keys()==set(bpy.data.objects.keys())
shapes=Counter()
issues=[]
for obj in bpy.data.objects:
    key=obj.name
    wall,cap,h,shape,*_=profiles[key]
    if key in storeys and obj['storeys']!=storeys[key]:
        issues.append((key,'storeys'))
    if abs(obj['wall_height']-h)>.001:
        issues.append((key,'profile height'))
    mesh=obj.data
    heights=[v[2] for v in obj.bound_box]
    if not all(math.isfinite(x) for v in obj.bound_box for x in v):
        issues.append((key,'coordinate'))
    if max(heights)<h-.01 or min(heights)>.01 or h<=0 or h>200:
        issues.append((key,'height'))
    materials={m.name for m in mesh.materials}
    if not {wall,cap}<=materials:
        issues.append((key,'palette'))
    if not any(poly.normal.z>.1 and poly.area>.01 for poly in mesh.polygons):
        issues.append((key,'roof'))
    if not any(abs(poly.normal.z)<.01 and poly.area>.01 for poly in mesh.polygons):
        issues.append((key,'walls'))
    shapes[shape]+=1
print(len(central),len(outer),shapes,len(issues),'issues',issues[:12],flush=True)
assert not issues
