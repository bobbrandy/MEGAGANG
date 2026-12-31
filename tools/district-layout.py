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
for filename in ('district-kit.blend','landmarks.blend','house64.blend','prospect.blend','lowrise.blend','corner-shop.blend'):
    with bpy.data.libraries.load(str(root/'models'/filename)) as (data,local):
        local.meshes=list(data.meshes)
    kit.update({mesh.name:mesh for mesh in local.meshes})
collections={}
palette={}

def collection(name):
    if name not in collections:
        c=bpy.data.collections.new(name)
        collections[name]=c
    return collections[name]

def place(i,name,x,y,z,a,w=1,h=1,d=1,tint=None):
    obj=bpy.data.objects.new(f'{name} {i} {len(bpy.data.objects)}',kit[name])
    obj.location=(x,-z,y)
    obj.rotation_euler.z=a
    obj.scale=(w,d,h)
    obj['osm']=str(i)
    collection(f'{name} {int(x//500)} {int(z//500)}').objects.link(obj)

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
