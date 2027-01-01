"""blender -b -t 2 -P tools/build-hair.py. Five poses per grooming zone."""
import bpy, math, random, json, base64, array
from pathlib import Path
from math import cos,sin,pi,sqrt
from mathutils import Vector
root=Path(__file__).resolve().parents[1]
bpy.ops.wm.read_factory_settings(use_empty=True)
tones=['251818','341f19','432922','513126','623c2b','704834']
mats=[]
for hexcode in tones:
    m=bpy.data.materials.new(hexcode)
    m.diffuse_color=[(v/255)**2.2 for v in bytes.fromhex(hexcode)]+[1]
    mats.append(m)
def braid(points,radius,shade):
    if profile:
        # Keep roots anchored. Sweep, lift and curl increase toward the tip.
        sweep,lift,curl,fall,width,beard=profile
        phase=points[0][0]*83+points[0][1]*57
        radius*=1.24

    start=len(verts)
    a,b,c,d=map(Vector,points)
    prev=None
    for j in range(8):
        t=j/7;u=1-t
        p=u**3*a+3*u*u*t*b+3*u*t*t*c+t**3*d
        if profile:
            x,y,z=a
            f=level/5
            if zone==0:
                p.x+=x*(width-1)*t
                p.z+=(p.z-z)*(beard-1)
                p.y+=curl*.38*sin(phase+8*t)*t
            elif zone==1:
                p.x+=(sweep*f-.026*f*(1-(x/.082)**2))*t*t
                p.z+=lift*t+curl*sin(phase+t*8)*t
                p.y+=curl*(1+cos(phase+t*8))*t
            else:
                p.x+=(sweep*.45-.019)*f*t+curl*sin(phase+9*t)*t
                p.y+=curl*cos(phase+9*t)*t
                p.z+=lift*t+(fall-1)*min(0,p.z-z)+curl*sin(phase+8*t)*t
        tangent=(u*u*(b-a)+2*u*t*(c-b)+t*t*(d-c)).normalized()
        if prev is None:prev=Vector((1,0,0)) if abs(tangent.x)<.85 else Vector((0,1,0))
        v=tangent.cross(prev).normalized()
        prev=v.cross(tangent).normalized()
        r=radius*(1-.985*t**2.5)
        for k in range(5):
            angle=2*pi*k/5
            verts.append(p+r*(prev*cos(angle)+v*.84*sin(angle)))
            if j:
                i=start+j*5+k;h=start+j*5+(k+1)%5
                faces.append((i-5,h-5,h,i));colors.append(shade)
def groom(zone,level):
    rng=random.Random(44+zone)
    noise=rng.uniform
    f=level/5
    if zone==0:
        for j in range(0,4,2 if profile else 1):
            for i in range(-19,20):
                k=i/19;x=.054*k
                z=-.086-.008*j+.015*k*k+noise(-.003,.003)
                y=.091-.028*k*k-.003*j
                length=(.016+.083*f)*(.95-.32*k*k)*noise(.86,1.08)
                braid([(x,y-.008,z),(x*1.03,y+.019,z-.017),
                       (x*(1-.18*f),y+.016,z-.69*length),
                       (x*(1-.5*f)+noise(-.003,.003),y+.01+.024*f,z-length)],
                      noise(.0034,.0055),rng.randrange(5))
    elif zone==1:
        for j in range(0,4,2 if profile else 1):
            for i in range(-18,19):
                k=i/18;x=.082*k
                y=.09-.041*k*k-.011*j
                z=.08+.008*j-.021*k*k
                length=(.014+.071*f)*noise(.73,1.08)
                braid([(x,y-.012,z),(x-.013,y+.04,z+.039+.017*f),
                       (x+.023*f,.123-.031*k*k,z+.008-length*.28),
                       (x+.026*f*(1-k*k),.116-.04*k*k,.089-length-.015*k*k+.005*j)],
                      noise(.005,.008),rng.randrange(6))
    else:
        for j in range(8):
            for i in range(0,48,2 if profile else 1):
                a=(i+noise(-.15,.15))*pi/24
                u,v=sin(a),cos(a)
                if v>.54 and j>3:continue
                theta=.025+j*.186
                x=.101*u*sin(theta);y=.11*v*sin(theta);z=.135*cos(theta)
                down=(.041+.169*f)*noise(.88,1.1)*max(0,(j-2)/5)
                if v>.48:down*=.18
                spread=.022+.013*f
                braid([(x*.92,y*.92,z*.93),
                       (x+u*spread+.014*f,y+v*spread-.008,z+.025+.028*f),
                       (x+u*spread+.018*f,y+v*spread-.036*f,z+.036+.018*f-down*.39),
                       (x+u*.012+.019*f,y+v*.013-.073*f,z+.004-down)],
                      noise(.008,.013),rng.randrange(1,5))
def pack(data,code):
    return base64.b64encode(array.array(code,data).tobytes()).decode()
def export():
    global zone,level,verts,faces,colors
    zones=[]
    for zone,name in enumerate(['Beard','Fringe','Sides and crown']):
        poses=[]
        for level in range(1,6):
            verts=[];faces=[];colors=[]
            groom(zone,level)
            poses.append(pack([round(v*50000) for x,y,z in verts for v in (x,z,-y)],'h'))
            if level==1:
                mesh=bpy.data.meshes.new(name);mesh.from_pydata(verts,[],faces);mesh.update()
                obj=bpy.data.objects.new(name,mesh);bpy.context.scene.collection.objects.link(obj)
                for m in mats:mesh.materials.append(m)
                for p,c in zip(mesh.polygons,colors):p.material_index=c;p.use_smooth=True
                obj.shape_key_add(name='Basis')
            else:
                key=obj.shape_key_add(name='Length '+str(level))
                for p,v in zip(key.data,verts):p.co=v
        mesh.calc_loop_triangles()
        zones.append(dict(poses=poses,colors=colors[::35],indices=pack([i for tri in mesh.loop_triangles for i in tri.vertices],'H')))
    return dict(tones=tones,zones=zones)

bpy.context.preferences.filepaths.save_version=0
profile=None
yarik=export()
bpy.ops.wm.save_as_mainfile(filepath=str(root/'models/yarik-hair.blend'),compress=True)
(root/'maps/assets/yarikHair.js').write_text('const yarikHair='+json.dumps(yarik,separators=(',',':'))+';\n')
bpy.ops.wm.read_factory_settings(use_empty=True)
# Base colour, fringe sweep, lift, curl radius, side length, beard width and length.
profiles={
    'evgeniy':('553828',-.058,.012,.002,.68,1.42,.65),
    'nikita':('372520',.067,-.007,.004,1.31,.78,1.18),
    'bogdan':('282124',-.017,.036,0,.36,1.65,.83),
    'bogdanchik':('d9af68',.046,.009,.006,1.12,1.08,.54),
    'yoda':('999894',-.077,-.012,.003,1.57,.61,1.62),
    'maksim':('613822',-.028,.017,.022,1.24,1.32,1.11),
    'guitarist':('271d20',.018,.024,.016,.65,1.18,.78)
}
hair={}
for index,(hero,(hexcode,*profile)) in enumerate(profiles.items()):
    tones=[bytes(round(c*k) for c in bytes.fromhex(hexcode)).hex() for k in (.54,.66,.79,.91,1,1.14)]
    mats=[]
    for tone in tones:
        m=bpy.data.materials.new(tone)
        m.diffuse_color=[(v/255)**2.2 for v in bytes.fromhex(tone)]+[1]
        mats.append(m)
    hair[hero]=export()
    for obj in bpy.context.scene.objects:
        if not obj.get('hero'):
            obj['hero']=hero
            obj.name=hero+' '+obj.name
            obj.location.x=index*.42
bpy.ops.wm.save_as_mainfile(filepath=str(root/'models/hero-hair.blend'),compress=True)
(root/'maps/assets/heroHair.js').write_text('const heroHair='+json.dumps(hair,separators=(',',':'))+';\n')
