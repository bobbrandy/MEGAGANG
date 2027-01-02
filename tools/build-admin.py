"""Blender -b -t 4 -P tools/build-admin.py"""
import bpy, json, math
from pathlib import Path
root=Path(__file__).resolve().parents[1]
data=json.loads((root/'maps/avenue-data.js').read_text().split('const avenueData=')[1])
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene
s.render.engine='CYCLES'
s.cycles.samples=2
s.cycles.use_denoising=False
s.view_settings.view_transform='Standard'
s.render.resolution_percentage=100
s.render.image_settings.file_format='PNG'
bpy.ops.object.camera_add(location=(0,0,50))
s.camera=bpy.context.object
s.camera.data.type='ORTHO'
def layer(name,color,quads):
    mesh=bpy.data.meshes.new(name)
    mesh.from_pydata(quads,[],[range(i,i+4) for i in range(0,len(quads),4)])
    obj=bpy.data.objects.new(name,mesh)
    s.collection.objects.link(obj)
    mat=bpy.data.materials.new(name)
    mat.use_nodes=True
    nodes=mat.node_tree
    e=nodes.nodes.new('ShaderNodeEmission')
    e.inputs[0].default_value=(*color,1)
    nodes.links.new(e.outputs[0],nodes.nodes.get('Material Output').inputs[0])
    mesh.materials.append(mat)
def rect(x,y,w,h,z):
    return [(x-w,y-h,z),(x+w,y-h,z),(x+w,y+h,z),(x-w,y+h,z)]
def render(name,x,y,width,w,h):
    s.camera.location=(x,y,50)
    s.camera.data.ortho_scale=width
    s.render.resolution_x=w
    s.render.resolution_y=h
    s.render.filepath=str(root/'maps/assets'/('admin-'+name+'.png'))
    bpy.ops.render.render(write_still=True)
for i,(name,col) in enumerate([('panel',(.009,.025,.032)),('button',(.023,.081,.087)),('active',(.13,.25,.21))]):
    layer(name,col,rect(100+i*4,0,1,1,0))
    layer(name+' rim',(.38,.29,.15),rect(100+i*4,.99,1,.01,1))
    render(name,100+i*4,0,2,128,128)
a,b,c,d=data['bounds']
layer('City',(.012,.036,.048),rect(0,0,30,30,0))
for main in [False,True]:
    v=[]
    for w,foot,bridge,q in data['roads']:
        if foot or (w>=7)!=main: continue
        for x,y,u,t in zip(q[::2],q[1::2],q[2::2],q[3::2]):
            k=max(w,7)/max(1,math.hypot(u-x,t-y))
            dx,dy=(t-y)*k,(x-u)*k
            v.extend([(X/1000,-Y/1000,1+int(main)) for X,Y in [(x+dx,y+dy),(u+dx,t+dy),(u-dx,t-dy),(x-dx,y-dy)]])
    layer('Avenues' if main else 'Streets',(.29,.42,.37) if main else (.06,.15,.17),v)
render('city',(a+c)/2000,-(b+d)/2000,(c-a)/1000,1520,1140)
bpy.ops.wm.save_as_mainfile(filepath=str(root/'models/admin.blend'),compress=True)
