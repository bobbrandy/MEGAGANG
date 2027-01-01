"""Editable metre-scale outer city. Run in Blender after district-source.py."""
import bpy
import json
from pathlib import Path
from mathutils import Vector

root=Path(__file__).resolve().parents[1]
src=root/'build/survey'
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.context.preferences.filepaths.save_version=0
kit={}
for filename in ('district-kit.blend','landmarks.blend','house64.blend','prospect.blend','lowrise.blend','corner-shop.blend','bandery207.blend','bandery-kit.blend','gardens.blend','haiok.blend','playgrounds.blend','pitches.blend','cottages.blend','parking.blend','streets.blend','streetscape.blend','canopies.blend','city-kit.blend'):
    with bpy.data.libraries.load(str(root/'models'/filename)) as (data,local):
        local.meshes=['bus'] if filename=='city-kit.blend' else list(data.meshes)
    kit.update({mesh.name:mesh for mesh in local.meshes})
collections={}
palette={}
batches={}
painted={}

def painted_mesh(name,tint):
    if not tint:
        return kit[name]
    if (name,tint) not in painted:
        # Match Three.js instanceColor, multiplying in linear colour space.
        color=[int(tint[j:j+2],16)/255 for j in (1,3,5)]
        rgb=[v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4 for v in color]
        mesh=kit[name].copy()
        mesh.name=name+tint
        for slot in {face.material_index for face in mesh.polygons}:
            mat=mesh.materials[slot].copy()
            mat.diffuse_color=[a*b for a,b in zip(mat.diffuse_color,rgb)]+[1]
            mesh.materials[slot]=mat
        painted[name,tint]=mesh
    return painted[name,tint]

def collection(name):
    if name not in collections:
        c=bpy.data.collections.new(name)
        collections[name]=c
    return collections[name]

def place(i,name,x,y,z,a,w=1,h=1,d=1,tint=None,slope=0,tilt=0):
    assert not slope, "Unsupported shear in district placement"
    mesh=painted_mesh(name,tint)
    key=(mesh.name,int(x//500),int(z//500))
    batches.setdefault(key,[]).append((i,(x,-z,y),(0,-tilt,a),(w,d,h)))

def instancer(mesh):
    # Source objects stay outside the scene. The node references keep them in the file.
    source=bpy.data.objects.new('Source '+mesh.name,mesh)
    group=bpy.data.node_groups.new('Repeat '+mesh.name,'GeometryNodeTree')
    group.interface.new_socket(name='Geometry',in_out='INPUT',socket_type='NodeSocketGeometry')
    group.interface.new_socket(name='Geometry',in_out='OUTPUT',socket_type='NodeSocketGeometry')
    def node(kind,x,y):
        n=group.nodes.new(kind)
        n.location=(x,y)
        return n
    info=node('GeometryNodeObjectInfo',-300,100)
    info.inputs['Object'].default_value=source
    instances=node('GeometryNodeInstanceOnPoints',0,300)
    link=group.links.new
    link(node('NodeGroupInput',-300,320).outputs[0],instances.inputs['Points'])
    link(info.outputs['Geometry'],instances.inputs['Instance'])
    for j,key in enumerate(('Rotation','Scale')):
        attr=node('GeometryNodeInputNamedAttribute',-300,-180-200*j)
        attr.data_type='FLOAT_VECTOR'
        attr.inputs['Name'].default_value='city'+key
        link(attr.outputs['Attribute'],instances.inputs[key])
    link(instances.outputs['Instances'],node('NodeGroupOutput',260,300).inputs[0])
    return group

def populate():
    groups={}
    for (name,x,z),rows in batches.items():
        if name not in groups:
            groups[name]=instancer(bpy.data.meshes[name])
        label=f'{name} {x} {z}'
        mesh=bpy.data.meshes.new(label)
        mesh.from_pydata([row[1] for row in rows],[],[])
        for key,index in [('cityRotation',2),('cityScale',3)]:
            attr=mesh.attributes.new(key,'FLOAT_VECTOR','POINT')
            attr.data.foreach_set('vector',[v for row in rows for v in row[index]])
        # Blender INT attributes are signed 32-bit. Keep large OSM node ids lossless.
        mesh.attributes.new('osm','INT','POINT').data.foreach_set('value',[row[0]%(1<<31) for row in rows])
        high=[row[0]>>31 for row in rows]
        if any(high):
            mesh.attributes.new('osmHigh','INT','POINT').data.foreach_set('value',high)
        obj=bpy.data.objects.new(label,mesh)
        obj['module']=name
        obj.modifiers.new('Instances','NODES').node_group=groups[name]
        collection('Modules '+str(x)+' '+str(z)).objects.link(obj)

def surface(i,faces,group):
    verts={}
    polygons=[]
    colors={}
    slots=[]
    for color,*coords in faces:
        face=[]
        for j in range(0,len(coords),3):
            x,y,z=coords[j:j+3]
            p=(x,-z,y)
            k=verts.setdefault(p,len(verts))
            if k not in face:
                face.append(k)
        if len(face)<3:
            continue
        polygons.append(face)
        slots.append(colors.setdefault(color,len(colors)))
    if not verts or not polygons:
        return
    mesh=bpy.data.meshes.new(str(i))
    origin=Vector(next(iter(verts)))
    mesh.from_pydata([Vector(p)-origin for p in verts],[],polygons)
    for color in colors:
        if color not in palette:
            material=bpy.data.materials.new(color)
            material.diffuse_color=[(int(color[j:j+2],16)/255)**2.2 for j in (1,3,5)]+[1]
            palette[color]=material
        mesh.materials.append(palette[color])
    mesh.polygons.foreach_set('material_index',slots)
    obj=bpy.data.objects.new(str(i),mesh)
    obj.location=origin
    obj['osm']=str(i)
    collection(f'{group} {int(origin.x//500)} {int(-origin.y//500)}').objects.link(obj)

count=0
with (src/'shells.jsonl').open() as stream:
    for row in stream:
        for i,faces,parts in json.loads(row):
            surface(i,faces,'Buildings')
            for args in parts:
                place(i,*args)
            count+=1
        if count%1750==0:print(count,flush=True)
layout=json.loads((src/'layout.json').read_text())
for item in layout['markers']:
    place(*item)
# Lightweight survey ribbons show the centreline and height of each fence.
for i,kind,h,parts in layout['fences']:
    faces=[]
    for part in parts:
        for (x,z,y),(u,v,b) in zip(part,part[1:]):
            faces.append(['#54773e' if kind=='hedge' else '#605750',x,y,-z,u,b,-v,u,b+h,-v,x,y+h,-z])
    surface(i,faces,'Fences')
populate()
parents={}
for label,c in collections.items():
    category=label.split()[0]
    if category not in parents:
        parents[category]=bpy.data.collections.new(category)
    parents[category].children.link(c)
for c in parents.values():
    bpy.context.scene.collection.children.link(c)
for area in bpy.context.screen.areas:
    if area.type=='VIEW_3D':
        view=area.spaces.active
        view.clip_end=40000
        view.region_3d.view_location=(325,1587,8)
        view.region_3d.view_distance=180
        view.shading.color_type='MATERIAL'
print(count,'sites',len(bpy.data.objects),'objects')
bpy.ops.wm.save_as_mainfile(filepath=str(root/'models/districts.blend'),compress=True)
