"""blender -b -P tools/build-role-photos.py [-- shot1.png ... shot5.png]"""
from pathlib import Path
import bpy,sys,tempfile,base64,json
from math import sin,cos,pi,sqrt
root=Path(__file__).resolve().parents[1]
blend=root/'models/role-photos.blend'
# eye midpoint, in-plane tilt, brightness, then crown through chin sampling rows
profiles={
 'yarik':(86,69,-.02,3.0,[(0,-47,16,19),(.27,-26,29,30),(.5,0,31,34),(.68,18,29,33),(.79,30,27,30),(1,52,16,16)]),
 'nikita':(110,82,.01,1,[(0,-60,18,18),(.28,-30,37,33),(.5,0,37,32),(.68,21,34,30),(.79,34,32,28),(1,58,14,13)]),
 'bogdan':(160,84,-.07,1,[(0,-76,24,21),(.28,-46,58,43),(.5,0,74,47),(.67,31,79,44),(.78,58,70,43),(1,113,31,21)]),
 'reserve':(157,143,0,1,[(0,-126,42,42),(.28,-69,65,68),(.5,0,63,70),(.67,47,59,68),(.79,68,53,60),(1,120,21,24)]),
 'guitarist':(154,183,-.18,1,[(0,-158,65,56),(.27,-84,84,86),(.5,0,73,96),(.67,47,73,90),(.79,79,66,79),(1,133,30,35)])
}
def portrait(key,source,n):
    cx,cy,a,gain,rows=profiles[key]
    im=bpy.data.images.load(str(source))
    w,h=im.size
    points=[];uv=[];faces=[]
    for j,(t,y,l,r) in enumerate(rows):
        for i in range(9):
            u=i/4-1
            # Compensate for foreshortening near the curved edges of the face.
            spread=.29 if key in ('bogdan','nikita') else .14
            x=u*(1+spread*(1-u*u))*(l if u<0 else r)
            k=len(points)
            points.append((3*n+u,1-2*t,0))
            uv.append((cx+x*cos(a)-y*sin(a),cy+y*cos(a)+x*sin(a)))
            if i and j:faces.append((k-10,k-1,k,k-9))
    xs,ys=zip(*uv)
    left,right=max(0,int(min(xs))-2),min(w,int(max(xs))+3)
    top,bottom=max(0,int(min(ys))-2),min(h,int(max(ys))+3)
    crop=bpy.data.images.new(key,width=right-left,height=bottom-top)
    pixels=im.pixels[:]
    crop.pixels=[v for j in range(h-bottom,h-top) for v in pixels[(w*j+left)*4:(w*j+right)*4]]
    crop.pack()
    bpy.data.images.remove(im)
    mesh=bpy.data.meshes.new(key)
    mesh.from_pydata(points,[],faces)
    layer=mesh.uv_layers.new()
    for loop in mesh.loops:
        x,y=uv[loop.vertex_index]
        layer.data[loop.index].uv=((x-left)/(right-left),1-(y-top)/(bottom-top))
    obj=bpy.data.objects.new(key,mesh)
    bpy.context.scene.collection.objects.link(obj)
    mat=bpy.data.materials.new(key)
    mat.use_nodes=True
    nodes=mat.node_tree.nodes
    texture=nodes.new('ShaderNodeTexImage');texture.image=crop
    emit=nodes.new('ShaderNodeEmission');emit.inputs[1].default_value=gain
    mat.node_tree.links.new(texture.outputs[0],emit.inputs[0])
    mat.node_tree.links.new(emit.outputs[0],nodes.get('Material Output').inputs[0])
    mesh.materials.append(mat)
def hair(key,n):
    group=bpy.data.collections.new(key+' hair')
    bpy.context.scene.collection.children.link(group)
    group.hide_render=True
    for i in range(19):
        u=(i-9)/9
        r=sqrt(1-.8*u*u)
        strand=bpy.data.curves.new(key,'CURVE')
        strand.dimensions='3D';strand.resolution_u=4
        strand.bevel_depth=.014;strand.bevel_resolution=1
        path=strand.splines.new('BEZIER')
        path.bezier_points.add(4)
        sweep={'yarik':.026,'nikita':-.022,'guitarist':.041}[key]
        lift={'yarik':.021,'nikita':.01,'guitarist':.027}[key]
        x=u*.097
        fringe=.092+.009*cos(i*1.6) if key!='nikita' else .063+.023*sin(i*1.52)
        coords=[(x-sweep*.36,.092*r,fringe*r),(x+sweep*.45,.09*r,.117*r+lift),
                (x+sweep*r,.021,.135*r+lift+.008*cos(i*2)),
                (x,-.08*r,.095*r),(x,-.11*r,.018)]
        for p,(x,y,z),width in zip(path.bezier_points,coords,[.05,1,1,1,.1]):
            p.co=(x,y,z)
            p.handle_left_type=p.handle_right_type='AUTO'
            p.radius=width
        obj=bpy.data.objects.new('Lock',strand);obj.location.x=n*3
        obj['color']=(['201922','312335','352829'] if key=='nikita' else ['35231e','503429','412923'])[i%3]
        group.objects.link(obj)
if '--' in sys.argv:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene
    files=sys.argv[sys.argv.index('--')+1:]
    assert len(files)==len(profiles)
    for n,key in enumerate(profiles):
        portrait(key,Path(files[n]).resolve(),n)
        if key not in ('bogdan','reserve'):hair(key,n)
    bpy.ops.object.camera_add(location=(0,0,3))
    s.camera=bpy.context.object;s.camera.data.type='ORTHO';s.camera.data.ortho_scale=2
    s.render.engine='CYCLES';s.cycles.samples=4;s.cycles.use_denoising=False
    s.render.resolution_x=s.render.resolution_y=384;s.render.resolution_percentage=100
    s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=95
    s.view_settings.view_transform='Standard'
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(blend),compress=True)
else:bpy.ops.wm.open_mainfile(filepath=str(blend))
s=bpy.context.scene
data={}
with tempfile.TemporaryDirectory() as tmp:
    path=Path(tmp)/'face.jpg'
    s.render.filepath=str(path)
    for n,key in enumerate(profiles):
        if key=='reserve':continue
        s.camera.location.x=3*n
        bpy.ops.render.render(write_still=True)
        data[key]={'face':'data:image/jpeg;base64,'+base64.b64encode(path.read_bytes()).decode()}
        if key=='bogdan':continue
        deps=bpy.context.evaluated_depsgraph_get()
        batches=data[key]['hair']={}
        for obj in bpy.data.collections[key+' hair'].objects:
            evaluated=obj.evaluated_get(deps)
            mesh=evaluated.to_mesh()
            pos,idx=batches.setdefault(obj['color'],[[],[]])
            base=len(pos)//3
            for v in mesh.vertices:
                x,y,z=obj.matrix_world@v.co
                pos.extend(round(k,5) for k in (x-3*n,z,-y))
            for tri in mesh.loop_triangles:idx.extend(base+i for i in tri.vertices)
            evaluated.to_mesh_clear()
(root/'maps/assets/role-photos.js').write_text('const rolePhotos='+json.dumps(data,separators=(',',':'))+'\n')
