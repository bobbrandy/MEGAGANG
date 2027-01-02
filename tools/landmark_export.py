"""Re-export a saved landmark. Run with Blender Python and the .blend path."""
import json
import re
import sys
from pathlib import Path

import bpy


def export(path):
    root = Path(__file__).resolve().parents[1]
    key, osm = path.stem.split('-')
    if not re.fullmatch('hill[A-Za-z]+', key) or not osm.isdigit():
        raise ValueError(path)
    bpy.ops.wm.open_mainfile(filepath=str(path.resolve()))
    scene = bpy.context.scene
    assert scene['osm'] == osm
    kit = {}
    for suffix, section in [('House', 'building'), ('Site', 'site')]:
        group = scene.collection.children[osm + ' ' + section]
        assert len(group.objects) == 1
        ob = group.objects[key + suffix]
        assert ob['osm'] == osm and ob.type == 'MESH'
        assert ob.matrix_world.is_identity and not ob.modifiers, 'Apply transforms and modifiers first'
        mesh = ob.data
        coords = [round(c, 5) for v in mesh.vertices for c in (v.co.x, v.co.z, -v.co.y)]
        faces = {}
        for tri in mesh.loop_triangles:
            color = mesh.materials[tri.material_index].name
            assert re.fullmatch('[a-fA-F0-9]{6}', color), color
            faces.setdefault('#' + color, []).extend(tri.vertices)
        kit[ob.name] = [coords, faces]
    assert len(scene.objects) == len(kit)
    asset = key + 'Kit'
    script = 'const ' + asset + '=' + json.dumps(kit, separators=(',', ':')) + '\n'
    (root / 'maps/assets' / (asset + '.js')).write_text(script)


if __name__ == '__main__':
    export(Path(sys.argv[-1]))
