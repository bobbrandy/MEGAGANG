"""blender -b -t 2 -P tools/build-salon.py. Metres, Z up, client faces +Y."""
import bpy, json, base64, tempfile, math
from math import sin, cos, pi
from mathutils import Vector
from pathlib import Path

root=Path(__file__).resolve().parents[1]
assets=root/'maps/assets'
bpy.ops.wm.read_factory_settings(use_empty=True)
scene=bpy.context.scene
scene.render.fps=24
scene.frame_start=1
scene.frame_end=1296
scene.render.resolution_x=720
scene.render.resolution_y=960
scene.world=bpy.data.worlds.new('Studio')
scene.world.color=(.32,.29,.26)
palette={}
def mat(name,color,metal=0):
    m=bpy.data.materials.new(name)
    m.diffuse_color=[(v/255)**2.2 for v in bytes.fromhex(color)]+[1]
    m.metallic=metal
    m.roughness=.36 if metal else .64
    palette[name]=[color,metal]
    return m

skin=mat('Skin','bc8162')
coat=mat('Indigo cotton','154360')
blue=mat('Seams','245b77')
black=mat('Rubber','14171d')
brass=mat('Brass','d1a063',.56)
steel=mat('Chrome','a4b1bf',.7)
leather=mat('Oxblood','472124')
paper=mat('Pelerine','e4e0d9')
hair=mat('Crop','37271e')
trousers=mat('Denim','242432')
room=mat('Panorama','ffffff')
barber=mat('Barber','ffffff')
client=mat('Yarik','ffffff')
def texture(m,path):
    m.use_nodes=True
    tex=m.node_tree.nodes.new('ShaderNodeTexImage')
    tex.image=bpy.data.images.load(str(path))
    tex.image.pack()
    bs=m.node_tree.nodes.get('Principled BSDF')
    m.node_tree.links.new(tex.outputs['Color'],bs.inputs['Base Color'])
    if m==room:
        m.node_tree.links.new(tex.outputs['Color'],bs.inputs['Emission Color'])
        bs.inputs['Emission Strength'].default_value=.85
texture(room,root/'models/salon-wall.jpg')
with tempfile.TemporaryDirectory() as tmp:
    for m,file in [(barber,'faces'),(client,'yarikFace')]:
        p=Path(tmp)/(file+'.jpg')
        p.write_bytes(base64.b64decode((assets/(file+'.js')).read_text().split('base64,')[1].split("'")[0]))
        texture(m,p)

def empty(name,parent=None,pos=(0,0,0)):
    o=bpy.data.objects.new(name,None)
    scene.collection.objects.link(o)
    o.empty_display_size=.04
    o.parent=parent
    o.location=pos
    return o

def surface(name,parent,m,rows,pos=(0,0,0),n=32,fold=0):
    # Horizontal profiles, independent UV seam, adjustable fabric gathering.
    verts=[];faces=[];uv=[]
    for j,row in enumerate(rows):
        z,w,d,*off=row
        for i in range(n+1):
            a=2*pi*(i/n-.5)
            f=1+fold*(.75*sin(23*a+3*z)+.32*sin(37*a-2*z))
            x=w*sin(a)*f;y=d*cos(a)*f+(off[0] if off else 0)
            if m in (barber,client):
                y+=max(0,cos(a))**4*.027*math.exp(-(x/.019)**2-((z+.021)/.034)**2)
            verts.append((x,y,z))
            if m==barber:uv.append((.255-x*1.93,.245+z*1.92))
            elif m==client:uv.append((.509-x*3.25,.536+z*3.6))
            else:uv.append((i/n,j/(len(rows)-1)))
            k=len(verts)-1
            if j and i:faces.append((k-n-2,k-1,k,k-n-1))
    mesh=bpy.data.meshes.new(name)
    mesh.from_pydata(verts,[],faces);mesh.update()
    layer=mesh.uv_layers.new()
    for loop in mesh.loops:layer.data[loop.index].uv=uv[loop.vertex_index]
    for poly in mesh.polygons:poly.use_smooth=True
    o=bpy.data.objects.new(name,mesh)
    scene.collection.objects.link(o)
    mesh.materials.append(m);o.location=pos;o.parent=parent
    return o

def oval(name,parent,m,p,r,n=20):
    x,y,z=r
    return surface(name,parent,m,[(z*sin(a),x*cos(a),y*cos(a)) for a in [pi*(i/12-.5) for i in range(13)]],p,n)

def rod(name,parent,m,pos,r,h):
    return surface(name,parent,m,[(-h/2,0,0),(-h/2,r*.92,r*.92),(-h*.46,r,r),(h*.46,r,r),(h/2,r*.92,r*.92),(h/2,0,0)],pos,20)

salon=empty('Salon')
surface('Interior',salon,room,[(-4.6,4,4),(4.6,4,4)],n=128).rotation_euler.z=pi*.50
seat=empty('Chair',salon)
for z,r,h,m in [(-1.28,.376,.05,steel),(-1.22,.19,.085,black),(-.98,.082,.48,steel),(-.78,.23,.09,black)]:
    rod('Hydraulics',seat,m,(0,0,z),r,h)
oval('Seat',seat,leather,(0,.04,-.73),(.342,.345,.098))
oval('Backrest',seat,leather,(0,-.183,-.396),(.29,.084,.331))
oval('Headrest',seat,leather,(0,-.159,-.103),(.139,.052,.091))
for s in (-1,1):
    for y in (-.11,.184):rod('Support',seat,steel,(s*.306,y,-.566),.017,.252)
    oval('Piping',seat,brass,(s*.306,.054,-.444),(.052,.227,.026))
    oval('Armrest',seat,leather,(s*.306,.054,-.419),(.052,.224,.045))
    oval('Shin',seat,trousers,(s*.12,.447,-.91),(.096,.117,.23))
    oval('Boot',seat,black,(s*.12,.51,-1.11),(.094,.16,.079))
    rod('Foot rail',seat,steel,(s*.12,.454,-.94),.018,.49).rotation_euler.x=.52
oval('Footrest',seat,steel,(0,.546,-1.186),(.247,.149,.023))
cape=surface('Cape',seat,paper,[(-1,.338,.44,.215),(-.92,.337,.44,.215),(-.78,.353,.429,.2),(-.68,.339,.426,.19),(-.57,.32,.351,.138),(-.425,.289,.247,.067),(-.31,.258,.174,.017),(-.233,.239,.142),(-.211,.219,.126),(-.191,.185,.114),(-.153,.086,.084)],n=192,fold=.036)
rod('Neck',seat,skin,(0,0,-.119),.069,.13)
surface('Collar',seat,black,[(-.179,.152,.126),(-.163,.118,.111),(-.145,.093,.089),(-.138,.076,.076)])
faceRows=[(-.125,.009,.024,.054),(-.114,.042,.053,.035),(-.096,.062,.07,.02),(-.07,.077,.085,.011),(-.03,.087,.099),(.01,.093,.103),(.048,.092,.102),(.08,.084,.095),(.11,.061,.077),(.13,.027,.035),(.135,0,0)]
def head(name,parent,m,pos):
    h=empty(name,parent,pos)
    surface(name+' portrait',h,m,faceRows,n=64)
    for s in (-1,1):
        oval('Ear',h,skin,(s*.093,0,-.016),(.013,.014,.029))
        oval('Concha',h,matEar,(s*.104,.002,-.016),(.004,.009,.017))
    return h
matEar=mat('Ear shade','98523c')
yarik=head('Client',seat,client,(0,0,0))
pivot=empty('Walk',salon)
body=empty('Barber torso',pivot,(0,-.52,0))
surface('Shirt',body,coat,[(-.56,.183,.143),(-.49,.18,.129),(-.464,.182,.137),(-.44,.17,.13),(-.37,.166,.127),(-.28,.172,.129),(-.19,.194,.134),(-.096,.213,.136),(-.042,.225,.124),(-.017,.211,.106),(.009,.117,.087),(.03,.074,.073)],fold=.014)
rod('Throat',body,skin,(0,0,.064),.066,.15)
stylist=head('Stylist',body,barber,(0,.052,.216))
surface('Fade',stylist,hair,[(.069,.09,.102),(.078,.088,.103),(.09,.082,.098),(.112,.066,.081),(.132,.043,.051),(.14,.011,.014),(.14,0,0)],fold=.023,n=64)
surface('Collar stand',body,blue,[(.004,.091,.092),(.043,.079,.077)])
for s in (-1,1):
    oval('Collar point',body,coat,(s*.058,.093,-.012),(.036,.015,.065)).rotation_euler.y=s*.48
    oval('Shoulder',body,coat,(s*.19,0,-.069),(.076,.097,.083))
for i in range(5):oval('Button',body,black,(0,.134,-.094-i*.078),(.007,.005,.007),12)
arms=[]
for s in (-1,1):
    upper=surface('Sleeve',body,coat,[(0,.063,.065),(.14,.075,.076),(.45,.071,.074),(.69,.065,.067),(.74,.069,.072),(.77,.062,.067),(.85,.067,.067),(1,.06,.062)],fold=.025)
    lower=surface('Forearm',body,coat,[(0,.061,.061),(.13,.065,.065),(.22,.058,.056),(.3,.062,.063),(.6,.055,.056),(.74,.052,.052),(.81,.057,.058),(.85,.046,.048),(.88,.046,.047),(.89,.049,.05),(1,.046,.047)],fold=.022)
    elbow=oval('Elbow',body,coat,(0,0,0),(.066,.065,.064))
    hand=empty('Blower grip' if s>0 else 'Left hand',body)
    oval('Palm',hand,skin,(0,0,0),(.041,.032,.048))
    for j in range(4):
        finger=oval('Knuckle',hand,skin,(-s*.01,.028,.027-.016*j),(.037-.002*j,.013,.01),14)
        finger.rotation_euler.y=s*.13
        oval('Fingertip',hand,skin,(-s*.035,.02,.031-.016*j),(.009,.017,.009),12)
    oval('Thumb',hand,skin,(-s*.029,-.001,.023),(.015,.021,.029)).rotation_euler.y=s*.39
    if s>0:
        dryer=empty('Hair dryer',hand,(-.017,.014,0))
        rod('Handle',dryer,black,(0,0,.014),.021,.17)
        rod('Handle trim',dryer,brass,(0,0,-.059),.022,.006)
        motor=empty('Motor',dryer,(0,0,.091))
        motor.rotation_euler.x=-pi/2
        surface('Graphite barrel',motor,black,[(-.08,0,0),(-.079,.042,.042),(-.068,.056,.056),(-.042,.058,.058),(.01,.053,.053),(.07,.033,.033),(.13,.02,.034),(.131,0,0)])
        for z,r in [(-.066,.057),(.062,.037)]:rod('Motor trim',motor,steel,(0,0,z),r,.005)
        for j in range(6):rod('Vent',motor,black,(0,0,-.081-j*.0002),.038-.005*j,.001)
        oval('Switch',dryer,brass,(.021,0,.045),(.004,.006,.011))
    else:
        comb=rod('Comb',hand,black,(.026,.028,.026),.006,.17)
        comb.rotation_euler.y=1.12
        for j in range(14):rod('Tooth',comb,black,(.012,0,.004*j),.0014,.029).rotation_euler.y=pi/2
    leg=rod('Leg',body,trousers,(0,0,0),.085,.76)
    foot=oval('Shoe',body,black,(0,0,0),(.084,.145,.065))
    arms.append((s,upper,lower,elbow,hand,leg,foot))
camData=bpy.data.cameras.new('Portrait lens')
cam=bpy.data.objects.new('Camera',camData);scene.collection.objects.link(cam);scene.camera=cam
camData.lens=64
for pos,energy,size in [((-2,2,2.4),165,2),((1,-2,2),120,1.3)]:
    light=bpy.data.lights.new('Softbox','AREA');light.energy=energy;light.shape='DISK';light.size=size
    o=bpy.data.objects.new('Softbox',light);scene.collection.objects.link(o);o.location=pos
    o.rotation_euler=(-Vector(pos)).to_track_quat('-Z','Y').to_euler()
# Store local transforms in Blender coordinates. The player interpolates the baked keys.
tracks={}
def key(o,frame):
    q=o.rotation_quaternion if o.rotation_mode=='QUATERNION' else o.rotation_euler.to_quaternion()
    tracks.setdefault(o.name,[]).append(list(o.location)+list(q)[1:]+[q.w]+list(o.scale))
    for prop in ['location','rotation_quaternion' if o.rotation_mode=='QUATERNION' else 'rotation_euler','scale']:
        o.keyframe_insert(data_path=prop,frame=frame)

def link(o,a,b):
    o.location=a
    o.rotation_mode='QUATERNION'
    o.rotation_quaternion=(b-a).to_track_quat('Z','Y')
    o.scale.z=(b-a).length+.009

for f in range(1,1298,4):
    a=2*pi*(f-1)/1296
    step=26*a
    pivot.rotation_euler.z=a-.39+.205*sin(6*a)
    r=.52+.26*max(0,-cos(pivot.rotation_euler.z))**4
    body.location=(.011*sin(step),-r,.008*cos(2*step))
    stylist.rotation_euler=(-.24+.061*sin(14*a),.046*sin(8*a),.16*sin(9*a))
    yarik.rotation_euler=(.027*sin(15*a),0,.049*sin(11*a))
    cam.location=(-2.12*sin(a),2.12*cos(a),.105+.071*sin(2*a))
    cam.rotation_euler=(Vector((0,0,-.093))-cam.location).to_track_quat('-Z','Y').to_euler()
    for o in [cam,pivot,body,stylist,yarik]:key(o,f)
    for s,upper,lower,elbow,hand,leg,foot in arms:
        wave=sin(17*a+s)
        if s>0:
            hand.location=(.224+.05*wave,r-.124+.049*cos(17*a),.168+.026*sin(26*a))
            hand.rotation_euler=(-.55+.12*sin(23*a),-.12,1.04+.24*wave)
        else:
            hand.location=(-.154+.013*wave,r-.071,.062+.052*wave)
            hand.rotation_euler=(.2,.27*sin(23*a),.4)
        shoulder=Vector((s*.19,0,-.067))
        joint=shoulder.lerp(hand.location,.46)+Vector((s*.136,-.035,-.113))
        elbow.location=joint
        link(upper,shoulder,joint);link(lower,joint,hand.location)
        x=s*.112+.064*cos(step)*s
        lift=.048*max(0,s*sin(step))
        leg.location=(x,0,-.84+lift);foot.location=(x,.034,-1.245+lift)
        for o in [upper,lower,elbow,hand,leg,foot]:key(o,f)
scene.frame_set(1)
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(root/'models/salon.blend'),compress=True)
data={'palette':palette,'tracks':tracks,'objects':[]}
def export(o):
    if o.type=='LIGHT':return
    q=o.rotation_euler.to_quaternion()
    rec={'name':o.name,'parent':o.parent.name if o.parent else None,
         'pose':list(o.location)+list(q)[1:]+[q.w]+list(o.scale)}
    if o.type=='MESH':
        mesh=o.data
        mesh.calc_loop_triangles()
        rec.update(material=mesh.materials[0].name,xyz=[v for p in mesh.vertices for v in p.co],
                   index=[v for tri in mesh.loop_triangles for v in tri.vertices])
        uv=[None]*len(mesh.vertices)
        for loop in mesh.loops:uv[loop.vertex_index]=list(mesh.uv_layers.active.data[loop.index].uv)
        rec['uv']=[v for pair in uv for v in pair]
    data['objects'].append(rec)
    for child in o.children:export(child)
export(salon);export(cam)
def compact(a):
    if isinstance(a,float):return round(a,5)
    if isinstance(a,list):return [compact(x) for x in a]
    if isinstance(a,dict):return {k:compact(v) for k,v in a.items()}
    return a
data['wall']='data:image/jpeg;base64,'+base64.b64encode((root/'models/salon-wall.jpg').read_bytes()).decode()
(assets/'salon.js').write_text('const salonModel='+json.dumps(compact(data),separators=(',',':'))+';\n')
