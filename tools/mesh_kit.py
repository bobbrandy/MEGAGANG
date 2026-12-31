"""Blender 5.3, local axes X along facade, Y out, Z up. Export indexed triangles."""
import bpy, bmesh
from mathutils import Vector, Matrix

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.context.preferences.filepaths.save_version = 0
kit = {}
palette = {}
bm = bmesh.new()
stone, lime, brass, zinc, iron = 'c8b99e','fff4dc','bf944f','586568','354249'


def slot_for(color):
    if color not in palette:
        mat = bpy.data.materials.new(color)
        mat.diffuse_color = [((int(color[i:i+2],16)/255+.055)/1.055)**2.4 for i in (0,2,4)]+[1]
        palette[color] = mat
    return list(palette).index(color)


def paint(result, color):
    slot = slot_for(color)
    for v in result['verts']:
        for f in v.link_faces:
            f.material_index = slot


def bar(x,y,z,w,d,h,color,angle=0):
    matrix = Matrix.Translation((x,y,z)) @ Matrix.Rotation(angle,4,'Y') @ Matrix.Diagonal((w,d,h,1))
    paint(bmesh.ops.create_cube(bm,size=1,matrix=matrix),color)


def rod(a,b,r,color,r2=None,n=8):
    axis=Vector(b)-Vector(a)
    matrix=Matrix.Translation(Vector(a)+axis/2) @ axis.to_track_quat('Z','Y').to_matrix().to_4x4()
    paint(bmesh.ops.create_cone(bm,cap_ends=True,segments=n,radius1=r,radius2=r if r2 is None else r2,
                                depth=axis.length,matrix=matrix),color)


def save(name,bevel=0):
    if bevel:
        bmesh.ops.bevel(bm,geom=list(bm.edges),offset=bevel,segments=1,affect='EDGES',clamp_overlap=True)
    mesh=bpy.data.meshes.new(name)
    bm.to_mesh(mesh)
    bm.clear()
    obj=bpy.data.objects.new(name,mesh)
    bpy.context.collection.objects.link(obj)
    obj.location=(len(kit)%4*12,len(kit)//4*8,0)
    for mat in palette.values():
        mesh.materials.append(mat)
    mesh.update()
    uv=mesh.uv_layers.new(name='Metres')
    for f in mesh.polygons:
        axes=sorted(range(3),key=lambda j:abs(f.normal[j]))[:2]
        for i in f.loop_indices:
            p=mesh.vertices[mesh.loops[i].vertex_index].co
            uv.data[i].uv=(p[axes[0]],p[axes[1]])
    groups={}
    for t in mesh.loop_triangles:
        color=mesh.materials[t.material_index].name
        groups.setdefault('#'+color,[]).extend(t.vertices)
    kit[name]=[[round(k,5) for v in mesh.vertices for k in (v.co.x,v.co.z,-v.co.y)],groups]
