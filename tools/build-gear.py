"""Build the wearable starter collection with Blender. Coordinates in metres."""
import bpy, math, json
from pathlib import Path
from math import sin,cos,pi
from mathutils import Vector
root=Path(__file__).resolve().parents[1]
bpy.ops.wm.read_factory_settings(use_empty=True)
mats={}
for name,hexcode in [('grey','c3c4cd'),('trim','a3a6b0'),('skin','edb192'),('lip','984d43'),('brown','442e2b'),('blue','77ace3'),('navy','142635'),('leather','70382a'),('gold','f6b34e'),('teal','13b2a1'),('red','bd3644'),('white','fff0c2'),('black','191725')]:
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
anchor='head'
slot='cap'
egg('navy',(0,0,1.757),(.119,.13,.077))
ring('teal',(0,0,1.718),.108,.008,stretch=1.09)
egg('navy',(0,.124,1.725),(.113,.091,.011),(-.093,0,0))
egg('gold',(0,0,1.833),(.013,.013,.008))
bar('gold',(0,.127,1.761),(.035,.008,.035),(0,.785,0))
anchor='spine'
slot='chain'
ring('gold',(0,0,1.445),.143,.007,(-.5,0,0),1.25)
egg('gold',(0,.169,1.337),(.033,.011,.033))
egg('teal',(0,.18,1.337),(.022,.007,.022))
slot='vest'
egg('navy',(0,.038,1.242),(.202,.142,.222))
for z in [1.124,1.192,1.26,1.328]:
    bar('teal',(0,.174,z),(.235,.024,.044))
slot='pack'
bar('leather',(0,-.214,1.184),(.338,.16,.415))
bar('navy',(0,-.297,1.275),(.354,.045,.144))
for s in (-1,1):
    bar('gold',(s*.091,-.32,1.207),(.039,.015,.057))
slot='belt'
ring('leather',(0,0,1.003),.216,.026,stretch=.956)
bar('gold',(0,.23,1.003),(.101,.031,.067))
bar('black',(0,.247,1.003),(.068,.015,.041))
for suffix,s in [('L',-1),('R',1)]:
    anchor='spine'
    slot='pads'
    egg('navy',(s*.225,0,1.409),(.112,.139,.091))
    ring('gold',(s*.225,0,1.398),.11,.009,(0,s*.14,0),1.23)
    slot='pin'+suffix
    egg('red' if s==1 else 'teal',(s*.153,.135,1.347),(.03,.018,.039))
    ring('gold',(s*.153,.144,1.347),.031,.006,(pi/2,0,0))
    anchor='hand'+suffix
    slot='gloves'
    egg('leather',(s*.205,0,.783),(.043,.057,.061))
    ring('gold',(s*.205,0,.82),.046,.005)
    slot='ring'+suffix
    ring('gold' if s==1 else 'teal',(s*.205,0,.776),.049,.006,stretch=1.19)
    anchor='leg'+suffix
    slot='pants'
    for z in [.569,.62]:ring('teal',(s*.09,0,z),.087,.013)
    anchor='foot'+suffix
    slot='shoes'
    egg('navy',(s*.09,.046,.069),(.079,.161,.075))
    egg('teal',(s*.09,.046,.032),(.081,.164,.03))
    for j in range(3):bar('white',(s*.09,.085+j*.025,.145-.009*j),(.08,.011,.012))
anchors.update(face=(0,0,1.57),armL=(-.36,0,1.46),armR=(.36,0,1.46))
slot='maksymka'
anchor='body'
# Light two-button suit, shirt, folded lapels and silk tie.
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
tailor('grey',0,[(.855,.31,.217,0),(.87,.341,.23,0),(.975,.351,.255,0),(1.095,.359,.271,0),(1.22,.348,.28,0),(1.34,.353,.257,0),(1.46,.386,.216,0),(1.517,.36,.19,0),(1.58,.155,.14,0)])
bar('trim',(0,.246,.962),(.008,.009,.18),(-.21,0,0))

for s in [-1,1]:
    bar('gold',(s*.021,.305,1.433+s*.022),(.006,.009,.039),(0,-.743,0))
    bar('trim',(s*.205,.212,1.016),(.123,.025,.041),(0,s*.09,0))

egg('blue',(0,.203,1.463),(.147,.055,.132))
for s in [-1,1]:
    bar('white',(s*.081,.248,1.546),(.126,.027,.059),(0,-s*.59,0))
    bar('trim',(s*.145,.235,1.39),(.112,.05,.334),(0,s*.44,0))
    bar('grey',(s*.188,.222,1.498),(.151,.049,.105),(0,-s*.45,0))
    bar('trim',(s*.216,.212,1.023),(.154,.022,.03),(0,s*.06,0))
bar('navy',(-.234,.199,1.361),(.118,.042,.026),(0,-.12,0))
bar('navy',(0,.274,1.348),(.088,.032,.346),(.052,0,0))
bar('navy',(0,.268,1.528),(.067,.041,.067),(0,pi/4,0))
for i in range(7):
    for s in [-1,1]:
        bar(['gold','red','teal','white'][(i+s)%4],(s*.021,.294,1.208+i*.044),(.023,.011,.024),(0,.75,0))
for z in [1.01,1.119]:egg('navy',(0,.264,z),(.019,.013,.019))
# Follow the lapels over the shoulder and down the back to the satchel.
path=[(.26,.26,1.00),(.17,.279,1.10),(.061,.31,1.228),(-.052,.31,1.348),(-.124,.277,1.424),(-.201,.199,1.51),(-.232,.119,1.55),(-.242,0,1.56),(-.23,-.111,1.527),(-.138,-.208,1.422),(0,-.268,1.26),(.155,-.252,1.099),(.296,-.154,.95),(.355,0,.934),(.345,.193,.932)]
verts=[];faces=[]
for i,(x,y,z) in enumerate(path):
    slope=min(1,abs(y)*5)
    for s in [-1,1]:
        verts.append((x+s*.031,y,z+s*.023*slope))
    if i:faces.append((2*i-2,2*i-1,2*i+1,2*i))
mesh=bpy.data.meshes.new('Woven strap')
mesh.from_pydata(verts,[],faces)
obj=bpy.data.objects.new('Strap',mesh)
bpy.context.collection.objects.link(obj)
bpy.context.view_layer.objects.active=obj
finish('black',(0,0,0))
sub=obj.modifiers.new('Curved webbing','SUBSURF');sub.levels=2
obj.modifiers.new('Thickness','SOLIDIFY').thickness=.012

bar('black',(.282,.241,.947),(.264,.164,.245),(0,.18,0))
bar('gold',(.279,.326,.967),(.209,.009,.012),(0,.18,0))
egg('skin',(0,0,1.57),(.144,.154,.142))
anchor='face'
# Packed Blender preview matching the in-game sections and portrait projection.
import base64
src=(root/'maps/assets/panini.js').read_text().split("base64,")[1].split("'")[0]
image=bpy.data.images.new('Portrait',width=204,height=272)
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
        uv.append(((107+min(1,w*10)*u*(81 if u<0 else 65))/204,1-(122-y*(1040 if y<0 else 706))/272))
        k=len(verts)-1
        if i and j:faces.append((k-74,k-73,k,k-1))
mesh=bpy.data.meshes.new('Portrait')
mesh.from_pydata(verts,[],faces);mesh.update()
layer=mesh.uv_layers.new()
for loop in mesh.loops:layer.data[loop.index].uv=uv[loop.vertex_index]
obj=bpy.data.objects.new('maksymka portrait',mesh)
bpy.context.collection.objects.link(obj)
mesh.materials.append(face)
for p in mesh.polygons:p.use_smooth=True
for s in [-1,1]:
    egg('skin',(s*.181,.013,1.738),(.031,.029,.056))
    egg('lip',(s*.186,.037,1.741),(.015,.009,.031))
    egg('skin',(s*.19,.045,1.735),(.009,.007,.02))
# Peaked service cap with piping, braid and enamel cockade.
slot='officer'
tailor('navy',0,[(1.861,.192,.197,0),(1.87,.202,.201,0),(1.93,.208,.211,0),(1.982,.251,.251,0)])
for side in [-1,1]:
    egg('gold',(.203*side,.051,1.902),(.009,.017,.017))
ring('gold',(0,0,1.913),.211,.003)

egg('navy',(0,.011,1.983),(.272,.272,.08),(.153,0,0))
ring('red',(0,.01,1.979),.269,.007,(.153,0,0))
ring('red',(0,0,1.87),.191,.006)
egg('black',(0,.182,1.875),(.181,.133,.019),(-.137,0,0))
ring('gold',(0,0,1.899),.209,.008)
egg('gold',(0,.222,1.962),(.037,.013,.046))
egg('blue',(0,.235,1.962),(.024,.007,.031))
bar('gold',(0,.242,1.962),(.021,.005,.024),(0,.785,0))
# Reuse the exact cap mesh on the player, fitted to the smaller head.
for item,bone,color,obj in list(parts):
    if item!='officer':continue
    copy=obj.copy()
    bpy.context.collection.objects.link(copy)
    copy.name='Wearable service cap'
    copy.scale*=.57
    copy.location=Vector((0,0,1.717))+(obj.location-Vector((0,0,1.861)))*.57
    parts.append(('peak','head',color,copy))
slot='maksymka'
for suffix,s in [('L',-1),('R',1)]:
    anchor='arm'+suffix
    tailor('grey',s*.399,[(.917,.086,.092,.069),(.938,.091,.097,.068),(1.085,.095,.105,.034),(1.14,.093,.106,.017),(1.165,.108,.107,.008),(1.195,.098,.11,0),(1.39,.112,.127,0),(1.493,.097,.107,0),(1.538,.042,.044,0)])
    for j in range(3):egg('navy',(s*.483,.043,.953+j*.024),(.009,.011,.011))
    egg('gold',(s*.49,.076,.909),(.009,.014,.014))

    bar('blue',(s*.416,.077,.921),(.149,.154,.053))
    egg('skin',(s*.416,.084,.832),(.069,.08,.08))
    egg('skin',(s*.375,.146,.847),(.046,.039,.058))
    for j in range(4):
        egg('skin',(s*(.411+.012*sin(pi*j/3)),.033+j*.034,.775),(.044,.018,.052+.01*sin(pi*j/3)),(0,-s*.25,0))
    anchor='stride'+suffix
    anchors[anchor]=(s*.16,0,.89)
    tailor('navy',s*.151,[(.11,.121,.133,0),(.135,.126,.141,0),(.154,.104,.121,.006),(.191,.126,.133,0),(.218,.11,.125,0),(.395,.106,.12,0),(.437,.109,.131,.018),(.466,.121,.131,0),(.493,.113,.137,0),(.721,.14,.156,0),(.96,.155,.178,0)])
    for j in range(4):bar('trim',(s*.16,.131+j*.021,.172-j*.007),(.106,.011,.009),(-.26,0,(-1)**j*.166))
    egg('black',(s*.16,.061,.084),(.132,.223,.087))
    tailor('black',s*.16,[(.003,.131,.219,.061),(.013,.136,.227,.061),(.046,.136,.227,.061),(.056,.128,.218,.061)])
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
(root/'maps/assets/gear.js').write_text('const gearModel='+json.dumps(data,separators=(',',':'))+';\n')
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(root/'models/gear.blend'),compress=True)
