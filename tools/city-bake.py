"""Run in Blender after city-source.py. Bake short-range sky visibility in batch order."""
import base64
import json
from pathlib import Path
import bpy
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

root = Path(__file__).resolve().parents[1]
src = root / 'build/city'
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.context.preferences.filepaths.save_version = 0
scene = bpy.context.scene
materials = {}
light = {}
fingerprints = {}
zones = {}
data = json.loads((root / 'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
directions = [Vector(v).normalized() for v in [(1,0,.45),(-1,0,.45),(0,1,.45),(0,-1,.45),(.4,.4,1),(-.4,-.4,1)]]


def surface(key):
    if key not in materials:
        mat = bpy.data.materials.new(key)
        mat.diffuse_color = [((int(key[i:i+2],16)/255+.055)/1.055)**2.4 for i in (1,3,5)]+[1]
        materials[key] = mat
    return materials[key]


def bake(way):
    parts = {}
    with (src/f'{way}.bin').open('rb') as f:
        while header := f.readline():
            key, size = header.decode().split()
            parts[key] = np.frombuffer(f.read(int(size)), dtype='<f4').reshape(-1,3)
    raw = np.concatenate(list(parts.values()))
    xyz = raw[:,[0,2,1]].copy()
    xyz[:,1] *= -1
    verts, inverse = np.unique(xyz, axis=0, return_inverse=True)
    faces = inverse.reshape(-1,3)
    valid = (faces[:,0]!=faces[:,1]) & (faces[:,0]!=faces[:,2]) & (faces[:,1]!=faces[:,2])
    faces = faces[valid]
    center = (verts.max(0)+verts.min(0))*.5
    verts -= center
    mesh = bpy.data.meshes.new(str(way))
    mesh.from_pydata(verts.tolist(), [], faces.tolist())
    obj = bpy.data.objects.new(str(way), mesh)
    obj.location = center
    zone = f'{int(center[0]//200)}_{int(-center[1]//200)}'
    if zone not in zones:
        zones[zone] = bpy.data.collections.new(zone)
        scene.collection.children.link(zones[zone])
    zones[zone].objects.link(obj)
    for key in parts:
        mesh.materials.append(surface(key))
    ids = np.repeat(np.arange(len(parts),dtype=np.int32), [len(v)//3 for v in parts.values()])
    mesh.polygons.foreach_set('material_index', ids[valid])
    # Box projection in metres, as in the game's static material shader.
    normal = np.empty((len(faces),3),dtype='f')
    mesh.polygons.foreach_get('normal',normal.ravel())
    axes = np.abs(normal).argmax(1)
    uv = np.empty((len(faces),3,2),dtype='f')
    for axis in range(3):
        mask = axes==axis
        uv[mask] = (verts[faces[mask]]+center)[:,:,[j for j in range(3) if j!=axis]]
    mesh.uv_layers.new(name='Metres').data.foreach_set('uv',uv.ravel())
    # Validation can remove duplicate triangles. Assign the per-face material
    # and per-loop UV first so Blender removes their data together with the face.
    mesh.validate()
    tree = BVHTree.FromPolygons(verts.tolist(),faces.tolist(),all_triangles=True)
    # Offset along averaged normal to avoid self intersection at the sill.
    def shade(v):
        origin = v.co + v.normal*.026
        score = 0
        for direction in directions:
            if v.normal.dot(direction)<-.08:
                continue
            distance = tree.ray_cast(origin,direction,1.42)[3]
            if distance is not None:
                score += 1-distance/1.42
        return min(3,int(score*1.04+.23))
    values = np.fromiter((shade(v) for v in mesh.vertices),dtype='B')
    mesh.attributes.new('Occlusion','FLOAT','POINT').data.foreach_set('value',1-values.astype('f')*.105)
    shades = values[inverse.ravel()]
    offset = 0
    for key, positions in parts.items():
        light.setdefault(key,bytearray()).extend(shades[offset:offset+len(positions)].tobytes())
        # Reject stale batches after edits to the procedural city.
        sums = fingerprints.setdefault(key, [0,0,0])
        for i,v in enumerate(positions.sum(axis=0,dtype=np.float64)):
            sums[i] += float(v)
        offset += len(positions)


ways = [row[4] for row in data if row[0]>=6]
for i,way in enumerate(ways):
    bake(way)
    if i%50==0:
        print(i,way,flush=True)
packed = {}
for key,values in light.items():
    samples = np.frombuffer(values,dtype='B')
    samples = np.pad(samples,(0,-len(samples)%4)).reshape(-1,4)
    encoded = (samples * np.array([1,4,16,64],dtype='B')).sum(axis=1,dtype='B')
    packed[key] = [len(values),*[round(v,2) for v in fingerprints[key]],base64.b64encode(encoded).decode()]
(root/'maps/assets/cityShade.js').write_text('const eastFenceCounts='+(src/'east-fences.json').read_text()+'\nconst cityShade='+json.dumps(packed,separators=(',',':'))+'\n')
# Linked mesh instances in the very same local frames as the game.
extras = bpy.data.collections.new('Façade details')
scene.collection.children.link(extras)
instances = json.loads((src/'parts.json').read_text())
with bpy.data.libraries.load(str(root/'models/city-kit.blend')) as (source, target):
    target.meshes = sorted({row[0] for row in instances})
library = {mesh.name:mesh for mesh in target.meshes}
for name,x,y,z,angle,width,height in instances:
    part = bpy.data.objects.new(name,library[name])
    part.location = (x,-z,y)
    part.rotation_euler.z = angle
    part.scale = (width,1,height)
    extras.objects.link(part)
for screen in bpy.data.screens:
    for area in screen.areas:
        if area.type=='VIEW_3D':
            view=area.spaces.active
            view.clip_end=5000
            view.region_3d.view_distance=180
            view.region_3d.view_location=(511,-527,0)
            view.shading.color_type='MATERIAL'
bpy.ops.wm.save_as_mainfile(filepath=str(root/'models/centre.blend'),compress=True)
