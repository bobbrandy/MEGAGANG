"""Blender -b -P tools/build-mamka.py [-- portrait.png]"""
from pathlib import Path
import bpy,sys,tempfile,base64,json
root=Path(__file__).resolve().parents[1]
blend=root/'models/mamka.blend'
if '--' in sys.argv:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene
    image=bpy.data.images.load(str(Path(sys.argv[-1]).resolve()))
    assert tuple(image.size)==(261,314)
    # Pack only the head crop. Rows follow brows, eyes, nose, lips and chin.
    pixels=image.pixels[:]
    crop=bpy.data.images.new('Head',width=136,height=166)
    crop.pixels=[v for j in range(314-201,314-35) for v in pixels[(261*j+60)*4:(261*j+196)*4]]
    crop.pack()
    bpy.data.images.remove(image)
    rows=[
      (0,46,[93,104,121,139,148,151,154]),
      (.16,70,[76,96,121,148,164,168,170]),
      (.30,91,[79,101,128,154,172,178,180]),
      (.40,104,[86,109,134,155,175,181,183]),
      (.50,117,[91,111,135,156,175,182,185]),
      (.56,127,[96,113,138,161,176,182,185]),
      (.63,138,[99,119,145,166,178,183,185]),
      (.68,145,[104,124,145,166,176,181,182]),
      (.76,159,[117,131,147,163,173,177,178]),
      (.82,167,[122,134,149,162,171,174,175]),
      (.90,178,[130,140,151,161,168,171,172]),
      (1,191,[149,151,155,159,162,164,165])]
    points=[];uv=[];faces=[]
    for j,(t,y,xs) in enumerate(rows):
        for i,x in enumerate(xs):
            x=xs[min(i,6-i)]
            k=len(points)
            points.append((i/3-1,1-2*t,0))
            uv.append(((x-60)/136,1-(y-35-(min(i,6-i)-3)*.65)/166))
            if i and j:faces.append((k-8,k-1,k,k-7))
    m=bpy.data.meshes.new('Portrait UV')
    m.from_pydata(points,[],faces)
    layer=m.uv_layers.new()
    for loop in m.loops:layer.data[loop.index].uv=uv[loop.vertex_index]
    obj=bpy.data.objects.new('Mamka',m);s.collection.objects.link(obj)
    mat=bpy.data.materials.new('Blonde')
    mat.use_nodes=True
    nodes=mat.node_tree.nodes
    texture=nodes.new('ShaderNodeTexImage');texture.image=crop
    emit=nodes.new('ShaderNodeEmission')
    mat.node_tree.links.new(texture.outputs[0],emit.inputs[0])
    mat.node_tree.links.new(emit.outputs[0],nodes.get('Material Output').inputs[0])
    m.materials.append(mat)
    bpy.ops.object.camera_add(location=(0,0,3))
    s.camera=bpy.context.object;s.camera.data.type='ORTHO';s.camera.data.ortho_scale=2
    s.render.engine='CYCLES';s.cycles.samples=4;s.cycles.use_denoising=False
    s.render.resolution_x=s.render.resolution_y=384;s.render.resolution_percentage=100
    s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=95
    s.view_settings.view_transform='Standard'
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(blend))
else:
    bpy.ops.wm.open_mainfile(filepath=str(blend))
with tempfile.TemporaryDirectory() as tmp:
    path=Path(tmp)/'face.jpg'
    bpy.context.scene.render.filepath=str(path)
    bpy.ops.render.render(write_still=True)
    url='data:image/jpeg;base64,'+base64.b64encode(path.read_bytes()).decode()
    (root/'maps/assets/mamka.js').write_text('const mamkaFace='+json.dumps(url)+'\n')
