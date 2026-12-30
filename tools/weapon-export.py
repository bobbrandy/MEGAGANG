"""Run in Blender with models/arsenal.blend open, from the repository root."""
import bpy
import json
import base64
from pathlib import Path
from mathutils import Matrix

def simplify(samples, tolerance):
    """Keep enough sampled keys to stay within the maximum per-channel error."""
    keep = {0, len(samples)-1}
    def split(lo, hi):
        if hi-lo < 2:
            return
        a, b = samples[lo], samples[hi]
        error, pivot = max((max(abs(v-x-(y-x)*(i-lo)/(hi-lo))
                                for v,x,y in zip(samples[i],a,b)), i)
                           for i in range(lo+1,hi))
        if error > tolerance:
            keep.add(pivot)
            split(lo,pivot)
            split(pivot,hi)
    split(0,len(samples)-1)
    return [[i,*samples[i]] for i in sorted(keep)]

scene = bpy.context.scene
scene.frame_set(1)
axes = Matrix(((1,0,0,0),(0,0,1,0),(0,-1,0,0),(0,0,0,1)))
assets = {}
photos = {}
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
        buffers = mesh.setdefault(mat.name, [[], []])
        points, indices = buffers[:2]
        if 'photo' in mat:
            image = bpy.data.images[mat['photo']]
            if mat.name not in photos:
                ext = image.file_format.lower()
                encoded = base64.b64encode(image.packed_file.data).decode('ascii')
                photos[mat.name] = f'data:image/{ext};base64,{encoded}'
            # Each label is a separate strip. Split vertices at UV seams in Blender.
            uv = [None]*len(data.vertices)
            for loop in data.loops:
                pair = tuple(round(v,5) for v in data.uv_layers.active.data[loop.index].uv)
                if uv[loop.vertex_index] not in (None,pair):
                    raise ValueError(f'Split UV seam on {part.name}')
                uv[loop.vertex_index] = pair
            if len(buffers)==2:
                buffers.append([])
            buffers[2].extend(v for pair in uv for v in pair)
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
    rig = bpy.data.objects['Gesture.'+root.name]
    body = []
    for i in range(round(rig['duration']*scene.render.fps)+1):
        scene.frame_set(i+1)
        # Local axes of vertical Blender bones match the game character.
        chest, head, support = (rig.pose.bones[n].rotation_euler
                                for n in ('Chest','Head','Support'))
        body.append([round(x,5) for x in (*chest,*head,support.x,support.z)])
    assets[root.name] = dict(mesh=mesh, frames=simplify(frames,.00035),
                             body=simplify(body,.002))
    scene.frame_set(1)
materials = {m.name:[int(m['rgb'],16),m.roughness,m.metallic]
             for m in bpy.data.materials if 'rgb' in m}
payload = dict(fps=scene.render.fps, materials=materials, photos=photos, items=assets)
Path('maps/assets/weaponModels.js').write_text(
    '// Generated from models/arsenal.blend by tools/weapon-export.py\nconst weaponModels='+
    json.dumps(payload,separators=(',',':'))+'\n')
