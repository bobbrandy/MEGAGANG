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
    start=len(verts)
    a,b,c,d=map(Vector,points)
    prev=None
    for j in range(8):
        t=j/7;u=1-t
        p=u**3*a+3*u*u*t*b+3*u*t*t*c+t**3*d
        if profile and zone==0:
            width,beard=profile
            f=level/5
            p.x+=a.x*(width-1)*t
            p.z+=(p.z-a.z)*(beard-1)
            spread=abs(a.x)/.054
            if hero=='bogdan':
                p.x+=a.x*.37*t
                p.z-=spread*.035*f*t
            elif hero=='maksim':
                p.x+=math.copysign(.019,a.x)*t*t
            elif hero=='yoda':
                p.x*=1-.86*t
                p.z+=spread*.044*f*t
            elif hero=='guitarist':
                p.x*=1-.75*t
            elif hero=='nikita':
                p.x*=.68
                p.z+=spread*.024*f*t
            elif hero=='bogdanchik':
                p.z+=.029*f*t
            elif hero=='evgeniy':
                p.z+=spread*.018*f*t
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
def cut(hero,zone,f,rng):
    # Each guide keeps its roots and vertex count over all five shape keys.
    noise=rng.uniform
    def lock(a,b,c,d,r):
        braid((a,b,c,d),r*noise(.92,1.1),rng.randrange(6))
    if zone==1:
        for i in range(-18,19):
            k=i/18
            side=1 if k>=0 else -1
            x=.083*k
            for j in range(2):
                z=.082+.018*j-.022*k*k
                a=(x,.081-.043*k*k-.009*j,z)
                length=f*noise(.94,1.06)
                if hero=='guitarist': # Narrow raised forelock
                    x*=.32
                    lock((x,.081,z),(x,.127,.135),(x,.14,.16+.081*length),(x*.18,.105,.15+.104*length-.05*k*k),.009)
                elif hero=='maksim': # Rolled fringe
                    lock(a,(x-.03,.138,z+.082),(x+.056,.153,z-.067*length),(x-.016,.111,z-.042*length),.018)
                elif hero=='nikita': # Parted curtains
                    end=.033+.086*abs(k)
                    lock(a,(x,.135,z+.07),(side*end,.131,z+.02),(side*end,.103-.047*k*k,z-.14*length*abs(k)-.022),.011)
                elif hero=='evgeniy': # High side part
                    lock(a,(x,.133,z+.064),(.063+x*.72,.126,z+.04+.065*length),(.038+x*.86,.053,z+.021+.065*length),.011)
                elif hero=='bogdan': # Blunt cropped line
                    lock((x,.056,z+.015),(x,.106,.161),(x,.114-.04*k*k,.113),(x,.109-.04*k*k,.08-.046*length),.008)
                elif hero=='bogdanchik': # Uneven points
                    lock(a,(x,.102,z+.035),(x*1.3,.114,z+.048),(x*1.5,.117,z+length*noise(.04,.132)),.011)
                else: # Yoda's swept temples
                    x=side*(.064+.025*abs(k))
                    lock((x,.046,z),(x,.083,z+.045),(x*1.48,.065,z+.042),(x*1.48+side*.06*length,-.022,z+.062*length),.009)
        return
    if hero=='guitarist':
        for i in range(27):
            a=-1.38+i*.085
            for j in range(-2,3):
                x=j*.012
                y,z=.106*sin(a),.133*cos(a)
                h=(.038+.123*f)*noise(.92,1.08)
                lock((x,y,z),(x,y*1.1,z+.039),(x*.68,y*1.42,z+h*.72),
                     (x*.22,y*(1.16+f),z+h*(1-.12*abs(j))),.015)
        return
    for j in range(8):
        for i in range(24):
            a=(i+noise(-.12,.12))*pi/12
            u,v=sin(a),cos(a)
            if j>3 and v>.5:continue
            t=.055+j*.186
            x,y,z=.103*u*sin(t),.11*v*sin(t),.135*cos(t)
            root=(x*.94,y*.94,z*.93)
            length=f*noise(.9,1.1)
            if hero=='maksim': # Full round canopy of loops
                r=.024+.061*length
                h=.028+.069*length
                lock(root,(x+u*r-v*.051,y+v*r+u*.051,z+h),
                     (x+u*r+v*.056,y+v*r-u*.056,z+h*.55),
                     (x+u*r*.59,y+v*r*.59,z-.018),.024)
            elif hero=='nikita': # Long straight bob, centre part
                s=1 if x>0 else -1
                drop=(.032+.21*length)*min(1,j/3)
                if v>.5:drop*=.13
                lock(root,(s*.095,y,z+.03),(s*.135,y-.024,z-.027),(s*(.109+noise(-.007,.007)),y-.045,z-drop),.014)
            elif hero=='evgeniy': # Slicked back
                lock(root,(x*1.18,y,z+.025+.038*length),(x*1.16+.017,y-.064,z+.037*length),
                     (x*1.07,y-.066-.044*length,z-.026),.014)
            elif hero=='bogdan': # Flat top with short sides
                h=.136+.048*length
                end=h if j<5 else z+.014
                lock(root,(x*1.09,y*1.07,z+.017),(x*1.18,y*1.14,end),(x*1.18,y*1.14,end+.003),.013)
            elif hero=='bogdanchik': # Radial spiky tips
                r=noise(.051,.126)*length
                lock(root,(x*1.23,y*1.23,z*1.16),(x*1.31,y*1.31,z*1.29),
                     (x+u*r,y+v*r,z+.021+r*(1-.08*j)),.017)
            elif j>=4 and v<.4: # Receding crown, flared side tufts
                r=.024+.078*length
                lock(root,(x+u*.048,y,z-.045),(x+u*r,y-.034,z-.022),
                     (x+u*r,y-.045,z+.062*length-.009*j),.015)

def groom(zone,level):
    rng=random.Random(44+zone)
    noise=rng.uniform
    f=level/5
    if profile and zone:
        return cut(hero,zone,f,rng)
    if zone==0:
        for j in range(4):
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
        for j in range(4):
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
            for i in range(48):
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
                assert len(key.data)==len(verts)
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
# Base colour, beard width and length.
profiles={
    'evgeniy':('553828',1.42,.65),
    'nikita':('372520',.78,1.18),
    'bogdan':('282124',1.65,.83),
    'bogdanchik':('d9af68',1.08,.54),
    'yoda':('999894',.61,1.62),
    'maksim':('613822',1.32,1.11),
    'guitarist':('271d20',1.18,.78)
}
bpy.context.preferences.filepaths.save_version=0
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
