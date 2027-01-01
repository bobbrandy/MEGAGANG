"""Render reusable UI surfaces and the title with Blender Cycles."""
import bpy, math, sys
from pathlib import Path
from mathutils import Vector
from math import sin,cos,pi
root=Path(__file__).resolve().parents[1]
out=root/'maps/assets/ui'
out.mkdir(parents=True,exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
sc.render.engine='CYCLES'
sc.cycles.samples=6
sc.cycles.use_denoising=True
sc.cycles.max_bounces=2
sc.render.film_transparent=True
sc.render.resolution_percentage=100
sc.view_settings.view_transform='Standard'
sc.world=bpy.data.worlds.new('Fill')
sc.world.color=(.5,.51,.55)
sc.render.image_settings.file_format='PNG'
sc.render.image_settings.color_mode='RGBA'
sc.render.image_settings.compression=75
def material(name,color,metal=0):
    m=bpy.data.materials.new(name)
    m.diffuse_color=[(v/255)**2.2 for v in bytes.fromhex(color)]+[1]
    m.metallic=metal;m.roughness=.47
    m.use_nodes=True
    shader=m.node_tree.nodes.get('Principled BSDF')
    shader.inputs['Base Color'].default_value=m.diffuse_color
    shader.inputs['Metallic'].default_value=metal
    shader.inputs['Roughness'].default_value=.47
    return m
dark=material('Aubergine','282436',.21)
edge=material('Gunmetal','51475f',.42)
black=material('Graphite','14111e')
violet=material('Iris','905adc',.14)
lime=material('Lime','bde92a')
cream=material('Porcelain','e7ddcf')
brass=material('Brass','e4ad55',.42)
honey=material('Marigold','edb35d')
chrome=material('Polished edge','ccbb95',.64)
bpy.ops.object.camera_add(location=(0,0,12))
camera=bpy.context.object;sc.camera=camera
camera.data.type='ORTHO'
lights=[]
for x,y,z,p,size in [(-2,3,6,440,4),(3,-3,3,110,3)]:
    bpy.ops.object.light_add(type='AREA',location=(x,y,z))
    light=bpy.context.object;light.data.energy=p;light.data.size=size
    light.rotation_euler=(-light.location).to_track_quat('-Z','Y').to_euler()
    lights.append((light,x))
def finish(o,name,m,b=.02):
    o.name=name;o.data.materials.append(m)
    if b:
        mod=o.modifiers.new('Fillet','BEVEL');mod.width=b;mod.segments=4
        o.modifiers.new('Weighted normals','WEIGHTED_NORMAL')
    return o
def slab(name,m,w,h,z,b=.035,x=0,y=0):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(origin+x,y,z))
    o=bpy.context.object;o.scale=(w,h,.1)
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    return finish(o,name,m,b)
def disk(m,r,z):
    bpy.ops.mesh.primitive_cylinder_add(vertices=96,radius=r,depth=.072,location=(origin,0,z))
    return finish(bpy.context.object,'Medallion',m,.015)
def render(name,w,h,width):
    camera.location.x=origin;camera.data.ortho_scale=width
    for light,x in lights:light.location.x=origin+x
    sc.render.resolution_x=w;sc.render.resolution_y=h
    sc.render.filepath=str(out/(name+'.png'))
    bpy.ops.render.render(write_still=True)
for j,(name,m,rim) in enumerate([('key',dark,edge),('go',lime,cream),('gold',honey,brass),('light',cream,chrome),('pressed',violet,edge)]):
    origin=j*10
    slab('Edge '+name,rim,4,1,0)
    slab('Face '+name,m,3.951,.925,.064,.043,y=.006)
    for s in (-1,1):
        for i in range(2):
            o=slab('Grip',rim,.018,.19,.12,.005,x=s*(1.836+i*.054))
            o.rotation_euler.z=-.31
    render(name,512,128,4)
origin=50
slab('Panel frame',edge,4,4,0)
slab('Panel',black,3.983,3.983,.06,.026)
for s in (-1,1):
    for i in range(7):
        o=slab('Corner grooves',dark,.029,.46,.115,.008,s*(1.83-i*.084),s*1.86)
        o.rotation_euler.z=-.63
render('panel',640,640,4)
for j,(name,base,rim) in enumerate([('socket',dark,brass),('selected',honey,cream),('pad',black,edge)]):
    origin=60+10*j
    disk(black,.999,0);disk(rim,.96,.04);disk(black,.894,.08);disk(base,.853,.128)
    render(name,160,160,2)
origin=90
font=bpy.data.fonts.load(sys.argv[sys.argv.index('--')+1] if '--' in sys.argv else '/System/Library/Fonts/Supplemental/Arial Black.ttf')
def title(word,x,y,w,h,m):
    for i,(mat,dy,depth) in enumerate([(black,-.145,0),(violet,-.088,.12),(m,0,.24)]):
        bpy.ops.object.text_add(location=(origin+x,y+dy,depth))
        obj=bpy.context.object
        obj.data.body=word;obj.data.font=font;obj.data.align_x='CENTER';obj.data.align_y='CENTER'
        obj.data.space_character=1.02;obj.data.shear=.14
        bpy.context.view_layer.update()
        obj.scale=(w/obj.dimensions.x,h/obj.dimensions.y,1)
        obj.data.extrude=.046;obj.data.bevel_depth=.005;obj.data.bevel_resolution=3
        obj.data.materials.append(mat)
        obj.rotation_euler.z=.091
        bpy.ops.object.convert(target='MESH')
title('МІСТО',-.32,.774,3.87,1.04,cream)
title('ДОБРА',.184,-.416,4.27,1.13,lime)
for j in range(2):
    o=slab('Spark',lime,.083,.46,.2,.018,2.053,.794)
    o.rotation_euler.z=.28+j*pi/2
render('title',1000,660,5)
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(root/'models/interface.blend'),compress=True)
