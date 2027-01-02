"""Blender -b -P tools/build-bro.py -- --create. Omit --create to re-export."""
import bpy,sys,json,math
from pathlib import Path
root=Path(__file__).resolve().parents[1]
scene=root/'models/little-bro.blend'
if '--create' in sys.argv:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    group='body'
    def part(name,color,x,y,z,w,d,h,tilt=0,oval=False):
        if oval:
            bpy.ops.mesh.primitive_uv_sphere_add(segments=12,ring_count=7,location=(x,y,z))
        else:
            bpy.ops.mesh.primitive_cube_add(size=2,location=(x,y,z))
        obj=bpy.context.object
        obj.name=name
        obj.scale=(w,d,h)
        bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
        obj.rotation_euler.y=tilt
        obj['asset']=group
        if not oval:
            b=obj.modifiers.new('Edges','BEVEL')
            b.width=min(w,d,h)*(.42 if group=='bow' else .58)
            bpy.ops.object.modifier_apply(modifier=b.name)
        mat=bpy.data.materials.get(color) or bpy.data.materials.new(color)
        mat.diffuse_color=[(n/255)**2.2 for n in bytes.fromhex(color)]+[1]
        obj.data.materials.append(mat)
    ink,glass,skin,cream,gold='191426','111426','ed995e','fffadd','ffba16'
    red='e92238'
    part('Track top',red,0,0,.35,.167,.113,.15)
    part('Waistband',ink,0,0,.236,.163,.114,.036)
    part('Zip',cream,0,.114,.35,.009,.006,.118)
    part('Collar',ink,0,0,.478,.16,.12,.043)
    part('Back badge',cream,0,-.114,.35,.025,.006,.072,.44)
    part('Back badge',cream,.053,-.114,.35,.012,.006,.072,.44)
    part('Jaw',skin,0,0,.644,.196,.165,.167)
    part('Bridge',ink,0,.17,.67,.07,.017,.015)
    part('Nose','e5774c',0,.19,.624,.044,.036,.035,oval=True)
    part('Grin',ink,.009,.158,.542,.061,.013,.024,-.1)
    part('Teeth',cream,.009,.17,.548,.052,.006,.012,-.1)
    part('Cap',ink,0,-.009,.798,.227,.211,.14,oval=True)
    part('Peak',red,0,.129,.774,.226,.173,.027,oval=True)
    part('Cap button',gold,0,-.01,.935,.032,.03,.015,oval=True)
    part('Cap patch',cream,0,.188,.841,.037,.01,.037,.785)
    part('Cap stripe',red,0,.2,.841,.01,.006,.03,.32)
    part('Adjuster',red,0,-.213,.79,.087,.009,.016)
    for side in (-1,1):
        part('Ear',skin,side*.195,0,.62,.037,.03,.049,oval=True)
        part('Fade',ink,side*.18,-.021,.705,.022,.107,.051)
        part('Temple',glass,side*.185,.087,.686,.015,.098,.014)
        part('Lens',glass,side*.099,.166,.68,.092,.032,.058,-side*.14)
        part('Reflection','609cba',side*.096-.019,.199,.694,.029,.003,.006,-side*.14)
        part('Stache','442125',side*.046,.177,.592,.059,.022,.024,side*.27,True)
        part('Chain',gold,side*.065,.124,.403,.012,.011,.078,-side*.88)
    part('Medallion',gold,0,.135,.342,.033,.011,.034,oval=True)
    for side in (-1,1):
        group='leg'+str(side)
        x=side*.09
        part('Joggers',ink,x,0,.151,.078,.081,.111)
        part('Stripe',red,x+side*.078,0,.158,.006,.028,.072)
        part('Trainer',cream,x,.04,.055,.086,.128,.052)
        part('Outsole',ink,x,.04,.016,.088,.128,.016)
        part('Lace',red,x,.107,.103,.057,.015,.008)
        group='arm'+str(side)
        x=side*.204
        part('Sleeve',red,x,.023,.386,.073,.103,.082)
        for y in (-.014,.028):
            part('Tape',cream,x+side*.073,y,.386,.005,.011,.048)
        part('Cuff',ink,x,.122,.386,.069,.032,.063)
        part('Fist',skin,x,.195,.39,.077,.072,.075)
        part('Thumb',skin,x-side*.06,.186,.412,.035,.04,.037,oval=True)
    for name,height in [('arm',.4),('leg',.23)]:
        for side in (-1,1):
            key=name+str(side)
            pivot=bpy.data.objects.new(key,None)
            bpy.context.scene.collection.objects.link(pivot)
            pivot.location.z=height
            for obj in bpy.context.scene.objects:
                if obj.get('asset')==key:
                    obj.parent=pivot
                    obj.location.z-=height
            for frame in range(17):
                swing=math.sin(frame*math.pi/8)*side
                pivot.rotation_euler.x=swing*(.59 if name=='leg' else -.41)
                pivot.keyframe_insert('rotation_euler',frame=frame)
            if name=='arm':
                for frame,reach,angle in [(20,0,0),(22,-.074,.34),(24,.177,.19),(28,0,0)]:
                    pivot.location.y=reach
                    pivot.rotation_euler.x=angle
                    pivot.keyframe_insert('location',frame=frame)
                    pivot.keyframe_insert('rotation_euler',frame=frame)
    bpy.context.scene.frame_set(0)
    group='bow'
    pink='ff388a'
    for side in (-1,1):
        part('Ribbon',pink,.038+side*.044,.073,.135,.041,.016,.034)
        bpy.context.object.rotation_euler.y=side*.28
        bpy.context.object['asset']='bow'
    part('Knot','ffb1cf',.038,.09,.135,.021,.018,.021)
    bpy.context.object['asset']='bow'
    for obj in bpy.context.scene.objects:
        if obj.get('asset')=='bow':obj.location.x+=1
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(scene))
else:
    bpy.ops.wm.open_mainfile(filepath=str(scene))
assets={}
s=bpy.context.scene
s.frame_set(0)
# Index vertices per piece. The runtime computes flat normals in the shader.
for obj in s.objects:
    if obj.type!='MESH':continue
    key=obj['asset']
    v,c,indices=assets.setdefault(key,[[],[],[]])
    offset=len(v)//3
    for vert in obj.data.vertices:
        x,y,z=obj.matrix_local@vert.co
        if key=='bow':x-=1
        v.extend(round(t,4) for t in (x,z,-y))
        c.append(obj.active_material.name)
    for tri in obj.data.loop_triangles:
        indices.extend(offset+i for i in tri.vertices)
assets['motion']={}
for key in list(assets):
    if not key.startswith(('leg','arm')):continue
    pivot=s.objects[key]
    frames=[]
    for frame in range(29):
        s.frame_set(frame)
        frames.append([round(pivot.rotation_euler.x,4),round(-pivot.location.y,4)])
    assets['motion'][key]=[round(pivot.location.z,3),frames]
s.frame_set(0)
assets['kits']=['e92238','117cf4','12be78']
(root/'maps/assets/little-bro.js').write_text('const littleBroMesh='+json.dumps(assets,separators=(',',':'))+'\n')
