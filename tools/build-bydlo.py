"""blender -b -P tools/build-bydlo.py [-- --create]"""
import bpy, sys, tempfile, base64, json
from pathlib import Path
root=Path(__file__).resolve().parents[1]
blend=root/'models/bydlo.blend'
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
    mats=[]
    for color in ('171922','343747','e83733','fffae5','efb54b'):
        m=bpy.data.materials.new(color)
        m.use_nodes=True
        nodes=m.node_tree.nodes
        e=nodes.new('ShaderNodeEmission')
        e.inputs[0].default_value=[(n/255)**2.2 for n in bytes.fromhex(color)]+[1]
        m.node_tree.links.new(e.outputs[0],nodes.get('Material Output').inputs[0])
        mats.append(m)
    def panel(name,c,points):
        geo=bpy.data.meshes.new(name)
        geo.from_pydata([(offset+x,y,len(s.objects)*.003) for x,y in points],[],[list(range(len(points)))])
        obj=bpy.data.objects.new(name,geo)
        s.collection.objects.link(obj)
        geo.materials.append(mats[c])
    def box(name,c,x,y,w,h):
        panel(name,c,[(x+i*w/2,y+j*h/2) for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]])
    for offset in (0,3,6):
        box('Nylon',0,0,0,2.1,2.1)
        if offset==6:
            for x in [-.09,0,.09]:
                box('Side tape',2 if x==0 else 3,x,0,.057,2.1)
            box('Cuff',1,0,-.94,2,.12)
            box('Piping',2,0,-.897,2,.017)
            continue
        for y,h,c in [(.93,.43,1),(.72,.055,3),(.64,.066,2)]:
            panel('Chevron',c,[(-1,y), (0,y-.26),(1,y),(1,y+h),(0,y+h-.26),(-1,y+h)])
        box('Ribbing',1,0,-.936,2,.13)
        box('Red hem',2,0,-.88,2,.018)
        if offset==0:
            box('Zip',2,0,0,.04,2)
            box('Slider',4,0,.54,.064,.115)
            x=.48
            box('Badge',2,x,.245,.31,.20)
            for y in [.31,.252,.18]:box('Monogram',3,x,y,.169,.022)
            box('Stem',3,x-.079,.245,.035,.15)
            box('Bowl',3,x+.074,.216,.035,.073)
            for i in [-1,1]:
                panel('Pocket',1,[(i*.51,-.66),(i*.57,-.67),(i*.84,-.31),(i*.78,-.30)])
        else:
            for x in [-.27,.27]:
                for y in [.19,-.29]:box('Number',3,x,y,.39,.069)
            for x in [-.425,-.115]:box('Zero',3,x,-.05,.08,.51)
            box('Five',3,.27,-.05,.39,.068)
            for x,y in [(.115,.07),(.425,-.17)]:box('Five',3,x,y,.08,.25)
    bpy.ops.wm.save_as_mainfile(filepath=str(blend),compress=True)
else:
    bpy.ops.wm.open_mainfile(filepath=str(blend))
s=bpy.context.scene
textures={}
with tempfile.TemporaryDirectory() as d:
    for i,name in enumerate(('front','back','stripe')):
        s.camera.location.x=i*3
        s.render.filepath=str(Path(d)/(name+'.png'))
        bpy.ops.render.render(write_still=True)
        textures[name]='data:image/png;base64,'+base64.b64encode(Path(s.render.filepath).read_bytes()).decode()
(root/'maps/assets/bydlo.js').write_text('const tracksuit='+json.dumps(textures)+'\n')
