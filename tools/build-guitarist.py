"""Blender -b -P tools/build-guitarist.py [-- portrait.png].
Re-export without arguments after editing the packed portrait or locks in Blender.
"""
import bpy, sys, json, base64, tempfile
import numpy as np
from pathlib import Path
from math import sin, cos, pi
root=Path(__file__).resolve().parents[1]
blend=root/'models/guitarist.blend'
if '--' in sys.argv:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    ref=bpy.data.images.load(sys.argv[sys.argv.index('--')+1])
    w,h=ref.size
    pixels=np.empty(w*h*4,dtype=np.float32)
    ref.pixels.foreach_get(pixels)
    pixels=pixels.reshape(h,w,4)[::-1]
    # Align the eye line. Retain only the UV patch, not the original screenshot.
    y,x=np.mgrid[0:384,0:384]
    u,v=(x-192)/192,(191-y)/192
    dx=u*104
    dy=v*113
    col=((264+.957*dx+.29*dy)*w/545).astype(int)
    row=((222-.29*dx+.957*dy)*h/694).astype(int)
    patch=pixels[row,col].copy()
    patch[u*u+v*v>1,:3]=[.32,.19,.135]
    bpy.data.images.remove(ref)
    face=bpy.data.images.new('Portrait',width=384,height=384)
    face.pixels.foreach_set(patch.ravel())
    face.pack()
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.1)
    head=bpy.context.object
    head.name='Portrait UV preview'
    head.scale=(1,1.08,1.28)
    mat=bpy.data.materials.new('Face')
    mat.use_nodes=True
    tex=mat.node_tree.nodes.new('ShaderNodeTexImage')
    tex.image=face
    mat.node_tree.links.new(tex.outputs['Color'],mat.node_tree.nodes.get('Principled BSDF').inputs['Base Color'])
    head.data.materials.append(mat)
    for loop in head.data.loops:
        p=head.data.vertices[loop.vertex_index].co
        head.data.uv_layers.active.data[loop.index].uv=(.5+3.45*p.x,.5+4.4*p.z)
    rng=np.random.default_rng(42)
    for j in range(3):
        m=bpy.data.materials.new(['211817','34201b','422b22'][j])
        m.diffuse_color=[(v/255)**2.2 for v in bytes.fromhex(m.name)]+[1]
    for j in range(88):
        a=j*2.4
        r=(j/88)**.5
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=.023,
            location=(.103*r*cos(a),.106*r*sin(a),.131-.083*r**3-.014*r*sin(a)+rng.uniform(-.01,.01)))
        curl=bpy.context.object
        curl.scale=(1,.98,1.3)
        curl.rotation_euler=(a,.5,a)
        curl.data.materials.append(bpy.data.materials[['211817','34201b','422b22'][j%3]])
    bpy.ops.mesh.primitive_torus_add(major_radius=.013,minor_radius=.0024,major_segments=24,minor_segments=6,
        location=(-.104,.022,-.046),rotation=(pi/2,0,0))
    bpy.context.object.data.materials.append(bpy.data.materials.new('dddddf'))
    bpy.ops.wm.save_as_mainfile(filepath=str(blend),compress=True)
else:
    bpy.ops.wm.open_mainfile(filepath=str(blend))
bpy.context.view_layer.update()
batches={}
for obj in bpy.context.scene.objects:
    if obj.type!='MESH' or obj.name.startswith('Portrait'): continue
    xyz,idx=batches.setdefault(obj.active_material.name,[[],[]])
    start=len(xyz)//3
    for v in obj.data.vertices:
        x,y,z=obj.matrix_world@v.co
        xyz.extend(round(n,5) for n in (x,z,-y))
    for tri in obj.data.loop_triangles:
        idx.extend(start+i for i in tri.vertices)
with tempfile.TemporaryDirectory() as d:
    p=Path(d)/'portrait.png'
    bpy.data.images['Portrait'].save(filepath=str(p))
    data=dict(face='data:image/png;base64,'+base64.b64encode(p.read_bytes()).decode(),locks=batches)
(root/'maps/assets/guitarist.js').write_text('const guitaristModel='+json.dumps(data,separators=(',',':'))+'\n')
