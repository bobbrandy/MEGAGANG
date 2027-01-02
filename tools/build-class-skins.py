"""blender -b -P tools/build-class-skins.py [-- --create]"""
import bpy, sys, tempfile, base64, json
from pathlib import Path
root=Path(__file__).resolve().parents[1]
blend=root/'models/class-skins.blend'
palettes={
    'yarik':'161927 353d59 f33539 fff6dd f9ba32',
    'guitarist':'100e20 302542 934bde d9affe 666684',
    'bogdan':'25352d 536550 f79528 cdd198 111a1a',
    'nikita':'153eb0 14245d 2ce2dc fff9e7 ffb526',
    'bogdanchik':'233353 47517b f33c43 f0f5ff f8be31',
    'evgeniy':'94204f f55889 ffb2cb fff3e1 60ebbf',
}
if '--create' in sys.argv:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene
    s.render.engine='CYCLES'
    s.cycles.samples=3
    s.render.dither_intensity=0
    bpy.context.preferences.filepaths.save_version=0
    s.cycles.use_denoising=False
    s.render.resolution_x=s.render.resolution_y=512
    s.render.resolution_percentage=100
    s.view_settings.view_transform='Standard'
    s.render.image_settings.file_format='PNG'
    s.render.image_settings.color_mode='RGB'
    bpy.ops.object.camera_add(location=(0,0,10))
    s.camera=bpy.context.object
    s.camera.data.type='ORTHO'
    s.camera.data.ortho_scale=2
    import math
    def poly(name,c,*points):
        geo=bpy.data.meshes.new(name)
        geo.from_pydata([(offset+x,row+y,len(group.objects)*.002) for x,y in points],[],[list(range(len(points)))])
        obj=bpy.data.objects.new(name,geo)
        group.objects.link(obj)
        geo.materials.append(mats[c])
    def box(name,c,x,y,w,h):
        poly(name,c,*[(x+i*w/2,y+j*h/2) for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]])
    def disc(name,c,x,y,r):
        poly(name,c,*[(x+r*math.cos(i*.31416),y+r*.65*math.sin(i*.31416)) for i in range(20)])
    def vee(c,y,d,h):
        poly('Yoke',c,(-1,y),(0,y-d),(1,y),(1,y+h),(0,y-d+h),(-1,y+h))
    def band(c,x,z,w):
        poly('Webbing',c,(x-w,1),(x+w,1),(z+w,-1),(z-w,-1))
    def cross(c,x,y,r):
        box('Cross',c,x,y,r*2,r*.46)
        box('Cross',c,x,y,r*.7,r*1.35)
    def heart(c,x,y,r):
        poly('Heart',c,*[(x+i*r,y+j*r*.65) for i,j in [(-1,.35),(-.65,.85),(-.26,.85),(0,.55),(.26,.85),(.65,.85),(1,.35),(.92,-.1),(0,-1),(-.92,-.1)]])
    for n,(hero,palette) in enumerate(palettes.items()):
        group=bpy.data.collections.new(hero)
        s.collection.children.link(group)
        row=n*3
        mats=[]
        for color in palette.split():
            m=bpy.data.materials.new(color)
            m.use_nodes=True
            nodes=m.node_tree.nodes
            e=nodes.new('ShaderNodeEmission')
            e.inputs[0].default_value=[(n/255)**2.2 for n in bytes.fromhex(color)]+[1]
            m.node_tree.links.new(e.outputs[0],nodes.get('Material Output').inputs[0])
            mats.append(m)
        for offset in (0,3,6,9):
            front=offset==0
            box('Base',1 if hero=='evgeniy' and offset!=9 else 0,0,0,2.1,2.1)
            if offset>=6:
                arm=offset==6
                if hero=='bogdanchik' and arm:box('Cotton',3,0,0,2,2)
                if hero in ('yarik','nikita'):
                    for x in (-.11,0,.11):box('Tape',2 if x==0 else 3,x,0,.066,2)
                if hero=='bogdan' or hero=='guitarist':
                    for y in (.63,.53,-.42,-.57):box('Straps',1,0,y,2,.08)
                    box('Patch',2,0,.58,.23,.17)
                if hero=='evgeniy' and arm:
                    for y in (.54,.09,-.36):heart(3,0,y,.145)
                box('Cuff',0,0,-.92,2,.16)
                box('Piping',2,0,-.84,2,.027)
                continue
            if hero=='yarik':
                for y,h,c in [(.92,.44,1),(.8,.09,3),(.64,.13,2),(.56,.028,3)]:vee(c,y,.27,h)
                if front:
                    box('Zip',3,0,0,.026,2)
                    box('Pull',4,0,.54,.07,.11)
                    x=.46
                    box('Badge',2,x,.24,.28,.2)
                    for y in (.30,.24,.18):box('Monogram',3,x,y,.16,.022)
                    box('Stem',3,x-.079,.24,.035,.15)
                    box('Bowl',3,x+.074,.21,.035,.073)
                else:
                    for x in (-.27,.27):
                        for y in (.19,-.29):box('Number',3,x,y,.39,.069)
                    for x in (-.425,-.115):box('Zero',3,x,-.05,.08,.51)
                    box('Five',3,.27,-.05,.39,.068)
                    for x,y in ((.115,.07),(.425,-.17)):box('Five',3,x,y,.08,.25)
            elif hero=='guitarist':
                vee(1,.96,.46,.38)
                vee(2,.92,.46,.033)
                for side in (-1,1):band(1,side*.95,side*.62,.12)
                band(4,-.79,.93,.133)
                band(0,-.79,.93,.11)
                for j in range(5):box('Rivet',3,-.56+j*.088,.74-j*.1,.034,.027)
                poly('Bolt',2,(.55,.46),(.23,.18),(.4,.18),(.28,-.04),(.66,.26),(.49,.26))
            elif hero=='bogdan':
                for side in (-1,1):
                    band(4,side*.55,side*.71,.18)
                    for y in (.66,.35):
                        box('Buckle',2,side*.59,y,.31,.14)
                        box('Loop',4,side*.59,y,.22,.07)
                for y in (.18,-.14,-.46):
                    box('Armor',4,0,y,1.56,.32)
                    box('Plate',1,0,y+.016,1.49,.253)
                    for i in range(-3,4):box('Webbing',0,i*.197,y,.16,.08)
                for y in (.68,.55):vee(3,y,.19,.055)
            elif hero=='nikita':
                vee(2,.92,.39,.32)
                vee(3,.83,.39,.056)
                for side in (-1,1):band(1,side*1.13,side*.7,.16)
                for c,d in ((1,.04),(3,0)):
                    for y in (.275,-.285):box('Zero',c,-.23,y,.35+d,.105+d)
                    for x in (-.36,-.10):box('Zero',c,x,0,.093+d,.56+d)
                    box('Seven',c,.24,.275,.42+d,.105+d)
                    poly('Slash',c,(.32-d,.25),(.45+d,.25),(.21+d,-.33),(.08-d,-.33))
                disc('Team',4,.55,.49,.105)
            elif hero=='bogdanchik':
                box('Shirt',3,0,.47,2,1.22)
                if front:
                    poly('Tie',2,(-.14,.91),(.14,.91),(.062,.66),(.14,-.18),(0,-.32),(-.14,-.18),(-.062,.66))
                    for side in (-1,1):
                        poly('Collar',1,(0,.91),(side*.46,1),(side*.32,.57))
                        poly('Collar',3,(0,.93),(side*.42,1),(side*.31,.62))
                else:box('Pack',1,0,-.17,1.33,1.58)
                for side in (-1,1):
                    band(0,side*.61,side*.87,.13)
                    band(4,side*.61,side*.87,.068)
                    box('Lock',1,side*.69,.28,.235,.12)
                if not front:box('Pocket',4,0,-.34,.97,.56)
            else:
                if front:
                    vee(3,1,.98,1.4)
                    vee(2,.94,.98,.085)
                    box('Trim',2,0,-.51,.13,1.02)
                    for y in (-.14,-.42,-.70):disc('Pearl',3,0,y,.05)
                    heart(0,.54,.35,.21)
                    cross(3,.54,.36,.115)
                else:
                    heart(3,0,.21,.56)
                    cross(1,0,.24,.27)
                for side in (-1,1):heart(2,side*.61,-.41,.2)
            box('Hem',0,0,-.94,2,.12)
            box('Seam',2,0,-.87,2,.02)
    bpy.ops.wm.save_as_mainfile(filepath=str(blend),compress=True)
else:
    bpy.ops.wm.open_mainfile(filepath=str(blend))
s=bpy.context.scene
textures={}
with tempfile.TemporaryDirectory() as d:
    for n,hero in enumerate(palettes):
        textures[hero]={}
        for i,name in enumerate(('front','back','arm','leg')):
            s.camera.location.xy=(i*3,n*3)
            s.render.filepath=str(Path(d)/(name+'.png'))
            bpy.ops.render.render(write_still=True)
            textures[hero][name]='data:image/png;base64,'+base64.b64encode(Path(s.render.filepath).read_bytes()).decode()
(root/'maps/assets/class-skins.js').write_text('const classSkins='+json.dumps(textures,separators=(',',':'))+'\n')
