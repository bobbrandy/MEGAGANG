"""blender -b --python-exit-code 1 --python tools/centre-geometry-check.py -- previous.blend 95929665 98616297"""
import hashlib
from pathlib import Path
import sys

import bpy
import numpy as np


def fingerprints(path):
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
        for data, key, size, dtype in (
            (mesh.vertices, 'co', 3, np.float32),
            (mesh.loops, 'vertex_index', 1, np.int32),
            (mesh.polygons, 'loop_total', 1, np.int32),
            (uv.data, 'uv', 2, np.float32),
        ):
            values = np.empty(len(data)*size, dtype=dtype)
            data.foreach_get(key, values)
            digest.update(values)
        result[obj.name] = (len(mesh.polygons), digest.digest())
    assert result, path
    return result


previous, *expected = sys.argv[sys.argv.index('--')+1:]
current = Path(__file__).resolve().parents[1] / 'models/centre.blend'
before = fingerprints(Path(previous))
after = fingerprints(current)
changed = {key for key in before.keys() | after.keys() if before.get(key) != after.get(key)}
print(len(before), '->', len(after), 'buildings, changed', sorted(changed))
assert changed == set(expected), sorted(changed ^ set(expected))
