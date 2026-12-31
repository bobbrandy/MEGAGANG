"""blender -b --python-exit-code 1 --python tools/centre-geometry-check.py -- previous.blend 95929665 98616297"""
import hashlib
from pathlib import Path
import sys

import bpy
import numpy as np


def fingerprints(path, check_projection=False):
    bpy.ops.wm.open_mainfile(filepath=str(path.resolve()))
    result = {}
    for obj in bpy.data.objects:
        if not obj.name.isdigit():
            continue
        mesh = obj.data
        uv = mesh.uv_layers.get('Metres')
        assert uv is not None and len(uv.data) == len(mesh.loops), obj.name
        digest = hashlib.sha256()
        digest.update(np.asarray(obj.matrix_world, dtype=np.float32).tobytes())
        # The exporter groups triangles by material. First use of a colour in a
        # previous building can reorder entire groups without changing any face.
        def values(data, key, size=1, dtype=np.int32):
            out = np.empty(len(data)*size, dtype=dtype)
            data.foreach_get(key, out)
            return out

        vertices = values(mesh.vertices, 'co', 3, np.float32).reshape(-1, 3)
        digest.update(vertices)
        assert np.all(values(mesh.polygons, 'loop_total') == 3), obj.name
        palette = np.asarray([m.name for m in mesh.materials])
        colours = palette[values(mesh.polygons, 'material_index')]
        faces = values(mesh.loops, 'vertex_index').reshape(-1, 3)
        coords = values(uv.data, 'uv', 2, np.float32).reshape(-1, 6)
        if check_projection:
            world = vertices + np.asarray(obj.location, dtype=np.float32)
            normals = values(mesh.polygons, 'normal', 3, np.float32).reshape(-1, 3)
            axes = np.abs(normals).argmax(axis=1)
            for axis in range(3):
                mask = axes == axis
                columns = [i for i in range(3) if i != axis]
                projected = world[faces[mask]][:, :, columns].reshape(-1, 6)
                assert np.allclose(coords[mask], projected, rtol=0, atol=.0002), obj.name
        order = np.lexsort((*coords.T, *faces.T, colours))
        digest.update(colours[order])
        digest.update(faces[order])
        digest.update(coords[order])
        result[obj.name] = (len(mesh.polygons), digest.digest())
    assert result, path
    return result


previous, *expected = sys.argv[sys.argv.index('--')+1:]
current = Path(__file__).resolve().parents[1] / 'models/centre.blend'
before = fingerprints(Path(previous))
after = fingerprints(current, check_projection=True)
changed = {key for key in before.keys() | after.keys() if before.get(key) != after.get(key)}
print(len(before), '->', len(after), 'buildings, changed', sorted(changed))
assert changed == set(expected), sorted(changed ^ set(expected))
