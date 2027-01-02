"""blender -b -P tools/build-role-photos.py [-- shot1.png ... shot9.png]"""
from pathlib import Path
import bpy,sys,tempfile,base64,json
from math import sin,cos,pi,sqrt
root=Path(__file__).resolve().parents[1]
blend=root/'models/meme-portraits.blend'
# eye midpoint, in-plane tilt, brightness, then crown through chin sampling rows
profiles={
 'bogdan':(200,96,.026,1.15,[(0,-45,17,18),(.25,-29,26,32),(.5,0,31,37),(.68,19,29,36),(.79,30,26,33),(1,52,15,16)]),
 'yarik':(68,53,-.045,1.6,[(0,-12,28,30),(.33,-10,31,34),(.5,0,35,37),(.68,22,32,34),(.79,38,26,32),(1,63,14,16)]),
 'bogdanchik':(119,114,-.14,1.25,[(0,-91,30,25),(.25,-49,55,35),(.5,0,63,39),(.68,29,56,36),(.79,46,49,32),(1,84,21,15)]),
 'nikita':(130,133,-.02,1.2,[(0,-59,36,48),(.26,-51,49,62),(.5,0,56,64),(.68,42,53,60),(.79,65,46,51),(1,99,19,24)]),
 'nikitaHit':(207,176,.12,1.5,[(0,-106,42,70),(.28,-70,66,92),(.5,0,81,106),(.68,58,69,106),(.79,104,51,87),(1,135,13,41)]),
 'evgeniy':(121,87,-.065,1,[(0,-64,28,18),(.25,-42,38,25),(.5,0,41,28),(.68,24,39,24),(.79,43,33,22),(1,69,18,14)]),
 'evgeniyHit':(133,105,-.095,1,[(0,-83,21,37),(.25,-58,30,51),(.5,0,42,66),(.68,33,44,67),(.79,59,39,58),(1,97,20,37)]),
 'guitarist':(146,74,-.21,1.22,[(0,-59,32,28),(.26,-39,45,38),(.5,0,55,47),(.68,24,49,43),(.79,42,38,34),(1,70,19,15)]),
 'guitaristHit':(123,54,-.17,1.32,[(0,-43,38,49),(.26,-31,58,66),(.5,0,74,83),(.68,39,68,76),(.79,68,54,64),(1,91,24,30)])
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
            spread=.18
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
    if key=='yarik':
        bpy.ops.mesh.primitive_cylinder_add(vertices=40,radius=.122,depth=.104,location=(3*n,0,.098))
        obj=bpy.context.object
        obj.scale.y=1.05
        obj.rotation_euler.y=-.065
        bevel=obj.modifiers.new('Fur edge','BEVEL')
        bevel.width=.018;bevel.segments=3
        obj['color']='191722'
        bpy.context.scene.collection.objects.unlink(obj)
        group.objects.link(obj)
        return
    long=key in ('evgeniy','nikita')
    palette={'nikita':['d8ab64','bc884c','efd087'],'guitarist':['201716','35251e','191413'],'bogdanchik':['805438','946d49','60432d']}.get(key,['35231e','503429','412923'])
    for i in range(19):
        u=(i-9)/9
        r=sqrt(1-.8*u*u)
        strand=bpy.data.curves.new(key,'CURVE')
        strand.dimensions='3D';strand.resolution_u=4
        strand.bevel_depth=.014;strand.bevel_resolution=1
        path=strand.splines.new('BEZIER')
        path.bezier_points.add(4)
        x=u*.095
        lift=.006 if not long else .017
        coords=[(x,.097*r,.075*r),(x,.081*r,.115*r+lift),
                (x,.021,.135*r+lift+.004*cos(i*2)),(x,-.08*r,.095*r),(x,-.11*r,.018)]
        if long and abs(u)>.45:
            side=1 if u>0 else -1
            d=(abs(u)-.72)*.32
            coords=[(.01,d,.122),(.062*side,d,.126),(.108*side,d,.049),(.114*side,d*.84,-.049),((.115+.014*sin(i))*side,d*.8,-.143+.037*cos(i))]
        elif key=='nikita':
            coords[0]=(-.066+x*.4,.10,.045+.024*u)
            coords[1]=(x-.039,.102,.091+.015*u)
        if key=='guitarist':
            coords[0]=(x,.104*r,.052*r+.005*cos(i))
            coords[-1]=(x,-.118*r,-.134+.014*cos(i))
        for p,(x,y,z),width in zip(path.bezier_points,coords,[.05,1,1,1,.58 if long or key=='guitarist' else .1]):
            p.co=(x,y,z)
            p.handle_left_type=p.handle_right_type='AUTO'
            p.radius=width
        obj=bpy.data.objects.new('Lock',strand);obj.location.x=n*3
        obj['color']=palette[i%3]
        group.objects.link(obj)
if '--' in sys.argv:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene
    files=sys.argv[sys.argv.index('--')+1:]
    assert len(files)==len(profiles)
    for n,key in enumerate(profiles):
        portrait(key,Path(files[n]).resolve(),n)
        if not key.endswith('Hit'):hair(key,n)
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
        s.camera.location.x=3*n
        bpy.ops.render.render(write_still=True)
        data[key]={'face':'data:image/jpeg;base64,'+base64.b64encode(path.read_bytes()).decode()}
        if key.endswith('Hit'):continue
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
(root/'maps/assets/meme-portraits.js').write_text('const rolePhotos='+json.dumps(data,separators=(',',':'))+'\n')
