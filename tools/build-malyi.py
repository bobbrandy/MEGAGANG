"""Blender -b -P tools/build-malyi.py [-- portrait.png]"""
from pathlib import Path
import bpy,sys,tempfile,base64,json
root=Path(__file__).resolve().parents[1]
blend=root/'models/malyi.blend'
if '--' in sys.argv:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene
    image=bpy.data.images.load(str(Path(sys.argv[-1]).resolve()))
    assert tuple(image.size)==(342,269)
    # Pack only the head crop. Rows follow brows, eyes, nose, lips and chin.
    pixels=image.pixels[:]
    crop=bpy.data.images.new('Head',width=146,height=176)
    crop.pixels=[v for j in range(269-190,269-14) for v in pixels[(342*j+90)*4:(342*j+236)*4]]
    crop.pack()
    bpy.data.images.remove(image)
    # Undo the tilt around the midpoint of the eyes. Narrow the sampling
    # towards the chin to keep the sweater out of the texture.
    points=[];uv=[];faces=[]
    rows=[(0,-78,33),(.16,-58,54),(.32,-32,57),(.5,0,56),
          (.63,19,55),(.77,38,53),(.90,58,38),(1,74,14)]
    for j,(t,y,radius) in enumerate(rows):
        for i in range(7):
            x=(i/3-1)*radius
            k=len(points)
            points.append((i/3-1,1-2*t,0))
            u=168+.917*x+.399*y
            v=109-.399*x+.917*y
            uv.append(((u-90)/146,1-(v-14)/176))
            if i and j:faces.append((k-8,k-1,k,k-7))
    m=bpy.data.meshes.new('Portrait UV')
    m.from_pydata(points,[],faces)
    layer=m.uv_layers.new()
    for loop in m.loops:layer.data[loop.index].uv=uv[loop.vertex_index]
    obj=bpy.data.objects.new('Malyi',m);s.collection.objects.link(obj)
    mat=bpy.data.materials.new('Portrait')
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
    # Curved locks in metres, Blender Z up, positive Y towards the face.
    from math import sin,cos,pi
    locks=bpy.data.collections.new('Curtains')
    s.collection.children.link(locks)
    locks.hide_render=True
    for side in (-1,1):
        for i in range(16):
            t=i/15
            strand=bpy.data.curves.new('Part','CURVE')
            strand.dimensions='3D'
            strand.resolution_u=4
            strand.bevel_depth=.012+.005*sin(pi*t)
            strand.bevel_resolution=1
            path=strand.splines.new('BEZIER')
            path.bezier_points.add(4)
            depth=.096-.185*t
            lift=.023*sin(t*pi)
            coords=[(.01,depth,.113+lift),(.042,depth+.005,.128+lift),
                    (.084,depth*.94,.092+lift),(.108,depth*.73,.04+.015*sin(5*t)),
                    (.094,depth*.52-.017,.004-.04*t+.01*cos(i*3))]
            for p,(x,y,z),width in zip(path.bezier_points,coords,[.6,1,1,.86,.06]):
                p.co=(x*side,y,z)
                p.handle_left_type=p.handle_right_type='AUTO'
                p.radius=width
            obj=bpy.data.objects.new('Lock',strand)
            obj['color']=['543128','744331','452823','663926'][i%4]
            locks.objects.link(obj)
    bpy.ops.wm.save_as_mainfile(filepath=str(blend))
else:
    bpy.ops.wm.open_mainfile(filepath=str(blend))
with tempfile.TemporaryDirectory() as tmp:
    path=Path(tmp)/'face.jpg'
    bpy.context.scene.render.filepath=str(path)
    bpy.ops.render.render(write_still=True)
    url='data:image/jpeg;base64,'+base64.b64encode(path.read_bytes()).decode()
batches={}
deps=bpy.context.evaluated_depsgraph_get()
for obj in bpy.data.collections['Curtains'].objects:
    evaluated=obj.evaluated_get(deps)
    mesh=evaluated.to_mesh()
    pos,idx=batches.setdefault(obj['color'],[[],[]])
    base=len(pos)//3
    for v in mesh.vertices:
        x,y,z=obj.matrix_world@v.co
        pos.extend(round(n,5) for n in (x,z,-y))
    for tri in mesh.loop_triangles:idx.extend(base+i for i in tri.vertices)
    evaluated.to_mesh_clear()
data={'face':url,'hair':batches}
(root/'maps/assets/malyi.js').write_text('const malyiModel='+json.dumps(data,separators=(',',':'))+'\n')
