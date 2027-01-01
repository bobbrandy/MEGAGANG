"""Build the market boss and wearable sunglasses with Blender. Coordinates in metres."""
import bpy, math, json
from pathlib import Path
from math import sin,cos,pi
from mathutils import Vector
root=Path(__file__).resolve().parents[1]
bpy.ops.wm.read_factory_settings(use_empty=True)
mats={}
for name,hexcode in [('apple','7db52f'),('leaf','235a2e'),('silver','d5dbe0'),('ink','24212e'),('wine','731433'),('pink','f02c82'),('rose','d88460'),('hair','521c32'),('lens','514369'),('grey','c3c4cd'),('trim','a3a6b0'),('skin','edb192'),('lip','984d43'),('brown','442e2b'),('blue','77ace3'),('navy','142635'),('leather','70382a'),('gold','f6b34e'),('teal','13b2a1'),('red','bd3644'),('white','fff0c2'),('black','191725')]:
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
anchors.update(face=(0,0,1.57),armL=(-.278,0,1.46),armR=(.278,0,1.46),strideL=(-.126,0,.89),strideR=(.126,0,.89))
slot='clinic'
anchor='body'
# Stage outfit with angled lapels, raspberry piping and layered leather skirt.
tailor('ink',0,[(.79,.253,.163,0),(.815,.262,.174,0),(.933,.24,.168,0),(1.05,.211,.162,.013),(1.16,.192,.157,.008),(1.31,.226,.183,.017),(1.438,.267,.16,0),(1.487,.27,.15,0),(1.548,.113,.121,0)])
tailor('wine',0,[(.687,.307,.201,0),(.712,.307,.202,0),(.86,.274,.193,0),(.97,.238,.179,0)])
for z,r in [(.703,.301),(.74,.291),(.963,.241)]:
    ring('pink',(0,0,z),r,.007,stretch=.68 if z<.8 else .754)
ring('ink',(0,0,1),.232,.026,stretch=.78)
bar('rose',(0,.19,1),(.083,.021,.054))
bar('wine',(0,.202,1),(.051,.008,.031))
egg('skin',(0,0,1.575),(.095,.092,.153))
tailor('wine',0,[(1.459,.161,.132,0),(1.5,.126,.112,0),(1.56,.115,.111,0),(1.58,.116,.111,0)])
for s in [-1,1]:
    bar('wine',(s*.085,.17,1.385),(.056,.026,.29),(0,s*.49,0))
    bar('pink',(s*.064,.187,1.385),(.011,.013,.284),(0,s*.49,0))
    bar('ink',(s*.184,.113,1.442),(.083,.045,.147),(0,s*.58,0))
for i in range(5):egg('rose',(0,.191-i*.005,1.243-i*.043),(.011,.009,.011))
for s,suffix in [(-1,'L'),(1,'R')]:
    anchor='stride'+suffix
    x=s*.126
    tailor('black',x,[(.084,.089,.092,0),(.159,.066,.079,0),(.305,.085,.098,-.018),(.429,.081,.084,.013),(.506,.084,.1,.016),(.686,.112,.129,0),(.926,.124,.135,0)])
    tailor('ink',x,[(.06,.104,.143,.024),(.121,.101,.121,0),(.186,.079,.095,0),(.32,.096,.117,-.01),(.407,.098,.106,0)])
    ring('pink',(x,0,.392),.096,.008,stretch=1.1)
    egg('ink',(x,.077,.089),(.108,.193,.079))
    tailor('black',x,[(.003,.104,.192,.077),(.01,.111,.202,.077),(.052,.113,.21,.077),(.059,.104,.195,.077)])
    for i in range(4):bar('rose',(x,.139+i*.018,.162-i*.006),(.091,.009,.007),(-.32,0,(-1)**i*.19))
    anchor='arm'+suffix
    def rod(color,a,b,r):
        delta=Vector(b)-Vector(a)
        egg(color,(Vector(b)+Vector(a))/2,(r,r,delta.length*.5+r*.5),delta.to_track_quat('Z','Y').to_euler())
    elbow=(s*.337,.06,1.134)
    wrist=(s*.32,.113,.884) if s==1 else (-.26,.298,1.402)
    rod('ink',(s*.26,0,1.465),elbow,.092)
    rod('ink',elbow,wrist,.079)
    rod('wine',(s*.337,.061,1.16),(s*.325,.046,1.213),.091)
    hand=(.315,.138,.82) if s==1 else (-.231,.315,1.436)
    egg('skin',hand,(.062,.062,.083))
    if s<0:
        # Green cider can, raised aluminium rims, pull tab and apple emblem.
        x,y=-.262,.326
        tailor('apple',x,[(1.31,.068,.068,y),(1.32,.082,.082,y),(1.345,.088,.088,y),(1.584,.088,.088,y),(1.6,.074,.074,y),(1.61,.07,.07,y)])
        for z in [1.315,1.606]:
            ring('silver',(x,y,z),.072,.005)
            egg('silver',(x,y,z),(.072,.072,.004))
        ring('ink',(x,y+.032,1.611),.016,.005,stretch=1.42)
        ring('silver',(x,y-.006,1.614),.011,.004,stretch=1.72)
        tailor('white',x,[(1.372,.089,.089,y),(1.38,.09,.09,y),(1.542,.09,.09,y),(1.552,.089,.089,y)])
        for z in [1.363,1.565]:ring('leaf',(x,y,z),.089,.004)
        for side in [-1,1]:
            egg('leaf',(x+side*.014,y+.089,1.492),(.029,.006,.034),(0,side*.17,0))
        egg('apple',(x+.01,y+.09,1.534),(.019,.004,.007),(0,-.55,0))
        for i in range(5):bar('leaf',(x-.046+i*.023,y+.091,1.438),(.016,.004,.018))
        for i in range(4):
            egg('skin',(-.206-i*.004,.398,1.47-.025*i),(.047,.021,.015))
            egg('pink',(-.24-i*.004,.413,1.47-.025*i),(.013,.005,.009))
    else:
        for i in range(4):egg('skin',(.316,.097+.029*i,.773),(.035,.015,.049))
        ring('rose',(.32,.108,.881),.067,.008)
anchor='face'
egg('wine',(0,-.077,1.774),(.192,.161,.239))
for side in [-1,1]:
    for j in range(8):
        egg('hair' if j%3 else 'wine',(side*(.161+.008*sin(j)),.088-j*.028,1.733+.008*sin(j*4)),(.035,.05,.201+.012*cos(j*2)),(.061*j,-side*.19,0))
    egg('skin',(side*.155,0,1.737),(.025,.027,.049))
    ring('gold',(side*.177,.049,1.673),.035,.005,(pi/2,0,0))
for j in range(-10,11):
    u=j/10
    egg('hair' if j%4 else 'wine',(u*.144,.144-.051*u*u,1.922+.004*sin(j)),(.023,.037,.089+.005*cos(j*3)),(-.36,-u*.35,0))
egg('wine',(0,0,1.936),(.163,.151,.093))
for s in [-1,1]:
    bar('ink',(s*.088,.13,1.982),(.163,.039,.096),(-.44,0,s*.13))
    bar('lens',(s*.088,.149,1.972),(.145,.022,.079),(-.44,0,s*.13))
    bar('gold',(s*.16,.137,1.99),(.013,.017,.024))
    bar('ink',(s*.166,.013,1.927),(.013,.262,.019),(.46,0,0))
bar('ink',(0,.156,1.985),(.06,.018,.02))
slot='shades'
anchor='head'
for s in [-1,1]:
    bar('ink',(s*.049,.125,1.647),(.091,.021,.058),(0,0,s*.12))
    bar('lens',(s*.049,.136,1.648),(.079,.012,.046),(0,0,s*.12))
    bar('gold',(s*.091,.125,1.659),(.009,.011,.014))
    bar('ink',(s*.097,.052,1.663),(.011,.151,.009))
bar('ink',(0,.135,1.653),(.036,.012,.013))
# Packed Blender preview matching the in-game sections and portrait projection.
import base64
src=(root/'maps/assets/clinic.js').read_text().split("base64,")[1].split("'")[0]
image=bpy.data.images.new('Portrait',width=250,height=334)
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
        verts.append((-w*u*1.55,(v*d-offset+relief)*1.49,1.764+y*1.49))
        uv.append(((126+min(1,w*10)*u*99)/250,1-(179-y*(1180 if y<0 else 1030))/334))
        k=len(verts)-1
        if i and j:faces.append((k-74,k-73,k,k-1))
mesh=bpy.data.meshes.new('Portrait')
mesh.from_pydata(verts,[],faces);mesh.update()
layer=mesh.uv_layers.new()
for loop in mesh.loops:layer.data[loop.index].uv=uv[loop.vertex_index]
obj=bpy.data.objects.new('clinic portrait',mesh)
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
(root/'maps/assets/clinicModel.js').write_text('const clinicModel='+json.dumps(data,separators=(',',':'))+';\n')
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(root/'models/clinic.blend'),compress=True)
