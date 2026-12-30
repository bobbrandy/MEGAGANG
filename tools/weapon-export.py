"""Run in Blender with models/arsenal.blend open, from the repository root."""
import bpy
import json
from pathlib import Path
from mathutils import Matrix

scene = bpy.context.scene
scene.frame_set(1)
axes = Matrix(((1,0,0,0),(0,0,1,0),(0,-1,0,0),(0,0,0,1)))
assets = {}
for root in sorted(bpy.data.objects, key=lambda o:o.name):
    if 'seconds' not in root:
        continue
    mesh = {}
    graph = bpy.context.evaluated_depsgraph_get()
    for part in root.children_recursive:
        if part.type != 'MESH' or part.get('preview'):
            continue
        obj = part.evaluated_get(graph)
        transform = axes @ root.matrix_world.inverted() @ obj.matrix_world
        data = obj.data
        data.calc_loop_triangles()
        mat = obj.active_material
        points, indices = mesh.setdefault(mat.name, [[], []])
        offset = len(points)//3
        for vertex in data.vertices:
            points.extend(round(v*100000) for v in transform @ vertex.co)
        for tri in data.loop_triangles:
            indices.extend(offset+i for i in tri.vertices)
    frames = []
    for i in range(round(root['seconds']*scene.render.fps)+1):
        scene.frame_set(i+1)
        pose = axes @ root.matrix_basis @ axes.transposed()
        pos, q, scale = pose.decompose()
        values = scale if root.get('effect') else (*pos,q.x,q.y,q.z,q.w)
        frames.append([round(x,5) for x in values])
    assets[root.name] = dict(mesh=mesh, frames=frames)
    scene.frame_set(1)
materials = {m.name:[int(m['rgb'],16),m.roughness,m.metallic]
             for m in bpy.data.materials if 'rgb' in m}
payload = dict(fps=scene.render.fps, materials=materials, items=assets)
Path('maps/assets/weaponModels.js').write_text(
    '// Generated from models/arsenal.blend by tools/weapon-export.py\nconst weaponModels='+
    json.dumps(payload,separators=(',',':'))+'\n')
