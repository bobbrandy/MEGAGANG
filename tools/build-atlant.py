"""Build Atlant Shepel and export joint-local geometry for the Vega raid."""
import bpy, math, json
from pathlib import Path
from math import sin,cos,pi
from mathutils import Vector
root=Path(__file__).resolve().parents[1]
bpy.ops.wm.read_factory_settings(use_empty=True)
mats={}
for name,hexcode in [('apple','7db52f'),('leaf','235a2e'),('silver','d5dbe0'),('ink','24212e'),('wine','731433'),('pink','f02c82'),('rose','d88460'),('hair','393232'),('lens','514369'),('grey','c3c4cd'),('trim','a3a6b0'),('skin','c98d68'),('lip','984d43'),('brown','442e2b'),('blue','77ace3'),('navy','1c3156'),('leather','70382a'),('gold','f6b34e'),('teal','13b2a1'),('red','bd3644'),('white','fff0c2'),('black','191725')]:
    mat=bpy.data.materials.new(name)
    mat.diffuse_color=[(v/255)**2.2 for v in bytes.fromhex(hexcode)]+[1]
    mat.use_nodes=True
    shader=mat.node_tree.nodes.get('Principled BSDF')
    shader.inputs['Base Color'].default_value=mat.diffuse_color
    shader.inputs['Metallic'].default_value=.55 if name=='gold' else 0
    mats[name]=mat
parts=[]
anchors={'head':(0,0,1.65),'spine':(0,0,.889),'body':(0,0,0)}
for side,s in [('L',-1),('R',1)]:
    anchors['hand'+side]=(s*.205,0,.789)
    anchors['leg'+side]=(s*.09,0,.889)
    anchors['foot'+side]=(s*.09,0,.074)
def finish(color,rotation):
    o=bpy.context.object
    o.name=slot+' '+anchor
    o.rotation_euler=rotation
    o.data.materials.append(mats[color])
    parts.append((slot,anchor,color,o))
    return o
def egg(color,xyz,scale,rotation=(0,0,0)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=12,location=xyz)
    o=finish(color,rotation)
    o.scale=scale
def bar(color,xyz,scale,rotation=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(size=1,location=xyz)
    o=finish(color,rotation)
    o.scale=scale
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    b=o.modifiers.new('Stitched edge','BEVEL');b.width=min(scale)*.24;b.segments=2
def ring(color,xyz,r,t,rotation=(0,0,0),stretch=1):
    bpy.ops.mesh.primitive_torus_add(major_segments=32,minor_segments=6,major_radius=r,minor_radius=t,location=xyz)
    finish(color,rotation).scale.y=stretch
def tailor(color,x,rows):
    verts,faces=[],[]
    n=32
    for i,(z,w,d,y) in enumerate(rows):
        for j in range(n):
            a=2*pi*j/n
            verts.append((x+w*cos(a),y+d*sin(a),z))
            if i:
                k=i*n+j;l=i*n+(j+1)%n
                faces.append((k-n,l-n,l,k))
    faces.extend([tuple(reversed(range(n))),tuple(range(len(verts)-n,len(verts)))])
    mesh=bpy.data.meshes.new(color)
    mesh.from_pydata(verts,[],faces)
    o=bpy.data.objects.new(color,mesh)
    bpy.context.collection.objects.link(o)
    bpy.context.view_layer.objects.active=o
    finish(color,(0,0,0))
    sub=o.modifiers.new('Tailoring','SUBSURF');sub.levels=1;sub.render_levels=1
    for p in mesh.polygons:p.use_smooth=True
anchors.update(face=(0,0,1.57),armL=(-.36,0,1.46),armR=(.36,0,1.46),strideL=(-.16,0,.89),strideR=(.16,0,.89))
slot='atlant'
anchor='body'
tailor('skin',0,[(.88,.23,.16,0),(1.04,.245,.178,0),(1.14,.239,.167,0),(1.31,.316,.203,0),(1.477,.385,.177,0),(1.52,.322,.155,0),(1.60,.14,.12,0),(1.71,.12,.112,0)])
tailor('navy',0,[(.762,.25,.155,0),(.86,.299,.193,0),(.997,.251,.18,0)])
tailor('black',0,[(.943,.266,.19,0),(.958,.268,.192,0),(1,.254,.184,0)])
bar('silver',(0,.19,.971),(.093,.016,.051))
bar('black',(0,.201,.971),(.066,.01,.03))
for s,suffix in [(-1,'L'),(1,'R')]:
    egg('skin',(s*.158,.138,1.389),(.169,.092,.121),(0,-s*.09,0))
    egg('lip',(s*.213,.219,1.356),(.015,.006,.011))
    for j in range(3):
        egg('skin',(s*.085,.132,1.255-.084*j),(.092,.061,.061))
    for i in range(16):
        t=i/15
        egg('silver',(s*(.154-.15*t),.085+.16*t**.58,1.593-.218*t),(.011,.011,.012))
    bar('navy',(s*.15,.161,.971),(.026,.029,.081))
    anchor='stride'+suffix
    x=s*.16
    tailor('navy',x,[(.101,.102,.107,0),(.155,.12,.115,0),(.196,.097,.097,0),(.32,.115,.118,-.02),(.453,.106,.112,0),(.491,.134,.122,.01),(.519,.112,.116,.01),(.719,.153,.157,0),(.905,.146,.159,0)])
    egg('grey',(x,.065,.09),(.117,.216,.087))
    bar('white',(x,.063,.029),(.231,.437,.056))
    for i in range(4):bar('white',(x,.081+i*.028,.176-i*.005),(.128,.012,.012))
    anchor='arm'+suffix
    x=s*.36
    egg('skin',(x,0,1.45),(.139,.15,.154))
    egg('skin',(x*1.11,-.024,1.291),(.113,.124,.197),(0,-s*.15,0))
    egg('skin',(x*1.1,.059,1.303),(.097,.095,.16),(.12,-s*.14,0))
    egg('skin',(x*1.16,.045,1.01),(.087,.098,.199),(.38,s*.08,0))
    ring('red' if s<0 else 'silver',(x*1.14,.104,.89),.071,.014,(.38,0,0))
    egg('skin',(x*1.12,.135,.805),(.076,.082,.099))
    for i in range(4):egg('skin',(x*1.12,.079+.035*i,.752),(.069,.024,.044))
    egg('skin',(x*.99,.178,.821),(.039,.042,.071),(.5,0,0))
    anchor='body'
bar('silver',(0,.248,1.354),(.018,.014,.081))
bar('silver',(0,.249,1.367),(.056,.013,.014))
anchor='face'
egg('hair',(0,-.038,1.947),(.154,.153,.081))
egg('hair',(0,-.085,1.844),(.149,.111,.158))
# Wearable version sized to the player's spine.
slot='atlantChain'
anchor='spine'
ring('silver',(0,0,1.445),.143,.007,(-.5,0,0),1.25)
bar('silver',(0,.17,1.326),(.013,.012,.082))
bar('silver',(0,.171,1.341),(.048,.013,.013))
# Packed Blender preview matching the in-game sections and portrait projection.
import base64
src=(root/'maps/assets/atlant.js').read_text().split("base64,")[1].split("'")[0]
image=bpy.data.images.new('Portrait',width=250,height=335)
raw=base64.b64decode(src)
image.pack(data=raw,data_len=len(raw));image.source='FILE'
face=bpy.data.materials.new('Portrait')
face.use_nodes=True
nodes=face.node_tree.nodes
tex=nodes.new('ShaderNodeTexImage');tex.image=image
face.node_tree.links.new(tex.outputs[0],nodes.get('Principled BSDF').inputs['Base Color'])
rows=json.JSONDecoder().raw_decode((root/'maps/assets/musician.js').read_text().split('=',1)[1])[0]['rings']
verts=[];uv=[];faces=[]
for j,row in enumerate(rows):
    y,w,d,offset=row[:4]
    for i in range(73):
        a=(i/72-.5)*2*pi
        u,v=sin(a),cos(a)
        relief=0
        if v>0:
            relief=.021*u*u*v+.023*math.exp(-((u/.146)**2+((y+.03)/.023)**2))
        verts.append((-w*u*1.86,(v*d-offset+relief)*1.69,1.779+y*1.69))
        uv.append(((131+min(1,w*10)*u*84)/250,1-(171-y*(993 if y<0 else 830))/335))
        k=len(verts)-1
        if i and j:faces.append((k-74,k-73,k,k-1))
mesh=bpy.data.meshes.new('Portrait')
mesh.from_pydata(verts,[],faces);mesh.update()
layer=mesh.uv_layers.new()
for loop in mesh.loops:layer.data[loop.index].uv=uv[loop.vertex_index]
obj=bpy.data.objects.new('atlant portrait',mesh)
bpy.context.collection.objects.link(obj)
mesh.materials.append(face)
for p in mesh.polygons:p.use_smooth=True
bpy.context.view_layer.update()
deps=bpy.context.evaluated_depsgraph_get()
batches={}
for item,bone,color,obj in parts:
    mesh=obj.evaluated_get(deps).data
    mesh.calc_loop_triangles()
    a=batches.setdefault((item,bone,color),dict(item=item,bone=bone,color=color,xyz=[],tri=[]))
    start=len(a['xyz'])//3
    for v in mesh.vertices:
        x,y,z=obj.matrix_world@v.co-Vector(anchors[bone])
        a['xyz'].extend(round(n,5) for n in (x,z,-y))
    a['tri'].extend(start+i for tri in mesh.loop_triangles for i in tri.vertices)
data={'colors':{k:[round(c,4) for c in m.diffuse_color[:3]] for k,m in mats.items()},'meshes':list(batches.values())}
(root/'maps/assets/atlantModel.js').write_text('const atlantModel='+json.dumps(data,separators=(',',':'))+';\n')
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(root/'models/atlant.blend'),compress=True)
