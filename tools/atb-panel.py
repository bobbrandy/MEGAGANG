"""Generate the shared ATB text backing in Blender."""
import bpy
from pathlib import Path
import base64

root=Path(__file__).resolve().parents[1]
bpy.ops.wm.read_factory_settings(use_empty=True)
scene=bpy.context.scene
scene.render.engine='CYCLES'
scene.cycles.samples=4
scene.render.film_transparent=True
scene.view_settings.view_transform='Standard'
scene.render.resolution_x=512
scene.render.resolution_y=96
scene.render.resolution_percentage=100
bpy.ops.object.camera_add(location=(0,0,10))
scene.camera=bpy.context.object
scene.camera.data.type='ORTHO'
scene.camera.data.ortho_scale=5.12
bpy.ops.mesh.primitive_cube_add(size=1)
panel=bpy.context.object
panel.dimensions=(5.12,.96,.32)
bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
bevel=panel.modifiers.new('Corners','BEVEL')
bevel.width=.13
bevel.segments=12
mat=bpy.data.materials.new('Slate')
mat.use_nodes=True
nodes=mat.node_tree.nodes
light=nodes.new('ShaderNodeEmission')
light.inputs[0].default_value=(.01,.018,.036,1)
mat.node_tree.links.new(light.outputs[0],nodes.get('Material Output').inputs[0])
panel.data.materials.append(mat)
bpy.ops.wm.save_as_mainfile(filepath=str(root/'models/atb-panel.blend'),compress=True)
scene.render.filepath=bpy.app.tempdir+'panel.png'
bpy.ops.render.render(write_still=True)
image=base64.b64encode(Path(scene.render.filepath).read_bytes()).decode()
(root/'maps/assets/atb-panel.js').write_text("const atbPanel='data:image/png;base64,"+image+"'\n")
