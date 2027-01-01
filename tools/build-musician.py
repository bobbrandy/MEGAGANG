"""blender -b -t 2 -P tools/build-musician.py. Shared avatar profiles and musician props."""
import bpy, json, math, random
from pathlib import Path
from math import sin, cos, pi

root = Path(__file__).resolve().parents[1]
bpy.ops.wm.read_factory_settings(use_empty=True)
profile=[[-.125,.009,.025,-.054,20],[-.116,.038,.049,-.037,107],[-.099,.059,.069,-.021,169],[-.078,.074,.084,-.01,211],[-.055,.084,.093,-.005,250],[-.03,.095,.102,0,283],[0,.099,.107,0,309],[.04,.102,.111,.002,312],[.078,.093,.1,.002,276],[.106,.074,.081,.003,201],[.123,.047,.051,0,120],[.135,.001,.002,0,2]]
torsoRows=[[.805,.197,.151],[.82,.197,.15],[.92,.17,.128],[1.02,.16,.118],[1.08,.157,.114],[1.14,.161,.12],[1.26,.178,.13],[1.35,.195,.133],[1.414,.217,.117],[1.45,.218,.108],[1.498,.075,.069]]
data = {'torsoRows':torsoRows}
materials = {}
def mesh(name, verts, faces, color):
    geo = bpy.data.meshes.new(name)
    geo.from_pydata(verts, [], faces)
    geo.update()
    obj = bpy.data.objects.new(name, geo)
    bpy.context.collection.objects.link(obj)
    if color not in materials:
        mat = bpy.data.materials.new(color)
        mat.diffuse_color = [pow(v/255,2.2) for v in bytes.fromhex(color)]+[1]
        materials[color] = mat
    geo.materials.append(materials[color])
    return obj

# Export the circular sections compactly. The game applies individual portrait UVs,
# relief, cloth folds and skin weights when it expands them around the skeleton.
def avatar(name, rows, height, color):
    verts, faces, attrs = [], [], []
    for a,b in zip(rows, rows[1:]):
        steps = 8 if height else math.ceil((b[0]-a[0])/.012)
        for k in range(steps):
            attrs.append([x+(y-x)*k/steps for x,y in zip(a,b)])
    attrs.append(rows[-1])
    for j,(z,w,d,*extra) in enumerate(attrs):
        for i in range(72):
            t = i*pi/36
            verts.append((w*sin(t),d*cos(t)-(extra[0] if extra else 0),z))
            if j:
                p = j*72+i
                q = j*72+(i+1)%72
                faces.append((p-72,p,q,q-72))
    obj = mesh(name,verts,faces,color)
    obj.location.z = height
    v = obj.data.vertices
    data[name] = []
    for j,row in enumerate(attrs):
        a,b = v[72*j].co,v[72*j+36].co
        section = [a.z,v[72*j+18].co.x,(a.y-b.y)/2]
        if height:
            section.extend([-(a.y+b.y)/2,row[4]])
        data[name].append([round(x,8) for x in section])

avatar('rings',profile,1.63,'be916e')
avatar('garmentRows',torsoRows,0,'dfcfb7')
def part(name, color, verts, faces, kind='instrument'):
    obj = mesh(name,[(x,-z,y) for x,y,z in verts],faces,color)
    if kind=='instrument':
        obj.rotation_euler.y=.29
        obj.location=(.115,.225,1.109)
    else:
        obj.location.z=1.63
    geo=obj.data
    geo.calc_loop_triangles()
    xyz,indices=data.setdefault(kind,{}).setdefault(color, [[],[]])
    offset=len(xyz)//3
    for v in geo.vertices:
        xyz.extend(round(t,5) for t in (v.co.x,v.co.z,-v.co.y))
    for tri in geo.loop_triangles:
        indices.extend(offset+i for i in tri.vertices)

def slab(name, color, outline, z, depth):
    n=len(outline)
    faces=[list(reversed(range(n))),list(range(n,2*n))]
    for i in range(n):
        j=(i+1)%n
        faces.append((i,j,n+j,n+i))
    part(name,color,[(x,y,h) for h in (z-depth/2,z+depth/2) for x,y in outline],faces)

def bar(name,color,x,y,z,w,h,d):
    slab(name,color,[(x+w*i/2,y+h*j/2) for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]],z,d)

navy,chrome,black,ivory='14488a','d9e7ef','191622','ffebc4'

def curved(name,color,outline,z,depth):
    curve=[]
    for i in range(len(outline)):
        for k in range(5):
            t=k/5
            curve.append([.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*(b-c)+d-a)*t**3)
                          for a,b,c,d in zip(*(outline[j%len(outline)] for j in range(i-1,i+3)))])
    slab(name,color,curve,z,depth)

def disc(name,color,x,y,z,r,depth):
    slab(name,color,[(x+r*cos(i*pi/8),y+r*sin(i*pi/8)) for i in range(16)],z,depth)

# Jaguar in playing position. Bass horn extends farther up the neck.
outline=[(-.103,-.030),(-.082,-.055),(-.101,-.081),(-.148,-.091),
         (-.159,-.107),(-.137,-.127),(-.097,-.134),(-.04,-.117),
         (.008,-.121),(.104,-.172),(.155,-.175),(.207,-.151),
         (.235,-.097),(.241,-.028),(.227,.062),(.185,.131),
         (.123,.159),(.061,.144),(-.008,.111),(-.068,.122),
         (-.157,.159),(-.206,.157),(-.228,.141),(-.223,.124),
         (-.175,.110),(-.139,.083),(-.131,.053),(-.151,.027)]
curved('Jaguar | offset alder body',navy,outline,0,.044)
curved('Lake blue edge','225ca7',[(x*.979,y*.969) for x,y in outline],-.022,.003)
curved('Lake blue top',navy,[(x*.956,y*.95) for x,y in outline],-.024,.003)
curved('Pickguard',ivory,[(-.125,.029),(-.068,.099),(.003,.099),(.071,.107),
       (.11,.075),(.098,.039),(.051,.035),(.05,-.042),(.102,-.057),
       (.118,-.098),(.082,-.123),(.008,-.098),(-.055,-.099),(-.065,-.066),
       (-.095,-.031)],-.027,.003)
curved('Rhythm plate',chrome,[(-.192,.134),(-.122,.094),(-.095,.047),
       (-.016,.054),(-.026,.098),(-.101,.125)],-.03,.004)
for x in [-.088,-.061,-.034]:
    bar('Rhythm',black,x,.082,-.034,.015,.008,.006)
slab('Lead plate',chrome,[(-.119,-.108),(-.046,-.108),(-.03,-.065),(-.076,-.059)],-.03,.004)
for i in range(3):
    bar('Lead switch',black,-.089+i*.019,-.088+i*.003,-.036,.01,.021,.009)
curved('Jack plate',chrome,[(.046,-.061),(.084,-.057),(.173,-.096),
        (.157,-.147),(.109,-.15),(.067,-.12)],-.03,.004)
for x,y in [(.085,-.081),(.111,-.109),(.146,-.125)]:
    disc('Control',black,x,y,-.039,.012 if x<.14 else .007,.015)
    bar('Indicator',ivory,x,y+.005,-.047,.002,.006,.001)

# 24 inches from nut to bridge, equal-tempered fret positions.
bridge=.056
scale=.6096
nut=bridge-scale
slab('Maple neck','c28d54',[(nut,-.021),(-.096,-.029),(-.096,.029),(nut,.021)],0,.044)
slab('Rosewood','361e21',[(nut,-.021),(-.096,-.029),(-.096,.029),(nut,.021)],-.028,.011)
curved('Jaguar headstock','dca464',[(nut,-.021),(-.589,-.028),(-.61,-.024),
       (-.647,-.011),(-.677,-.013),(-.697,-.032),(-.725,-.029),(-.743,-.008),
       (-.742,.021),(-.721,.041),(-.681,.041),(-.584,.033),(nut,.021)],0,.036)
prev=nut
for i in range(1,23):
    x=bridge-scale*2**(-i/12)
    bar('Fret',chrome,x,0,-.034,.0016,.042+.015*i/22,.0016)
    if i in (3,5,7,9,12,15,17,19,21):
        for y in ([-.012,.012] if i==12 else [0]):
            disc('Pearl',ivory,(prev+x)/2,y,-.034,.004,.001)
    prev=x
bar('Nut',ivory,nut,0,-.036,.005,.044,.006)
for x in [-.068,.023]:
    bar('Claw',chrome,x,0,-.033,.025,.077,.009)
    bar('Single coil',ivory,x,0,-.04,.018,.069,.005)
    for i in range(6):
        disc('Pole',black,x,(i-2.5)*.010,-.043,.002,.001)
bar('Floating bridge',chrome,bridge,0,-.037,.016,.072,.014)
slab('Vibrato',chrome,[(.115,-.024),(.195,-.046),(.205,.046),(.115,.024)],-.03,.006)
bar('Anchor',black,.148,0,-.035,.007,.057,.006)
slab('Tremolo arm',chrome,[(.161,-.026),(.163,-.03),(.052,-.066),(.05,-.062)],-.052,.004)
bar('Tip',ivory,.043,-.064,-.052,.031,.007,.006)
for i in range(6):
    y=(i-2.5)*.007
    slab('String',chrome,[(nut,y),(.148,1.43*y),(.148,1.43*y+.0012),(nut,y+.0012)],-.045,.001)
    x=-.58-.025*i
    disc('Post',chrome,x,.016+.001*i,-.023,.007,.013)
    bar('Stem',chrome,x,.038+.002*i,0,.006,.032,.006)
    bar('Tuner',chrome,x,.053+.002*i,0,.016,.009,.009)
# Strap runs from the bass horn to the left shoulder.
strap = [(-.189,.137,.016),(-.28,.201,.066),(-.386,.275,.127),
         (-.399,.287,.18),(-.397,.286,.245),(-.38,.264,.307),
         (-.22,.21,.376),(.014,.019,.38),(.113,-.035,.358),
         (.153,-.046,.28),(.209,-.036,.151),(.239,-.027,.023)]
part('Woven strap',black,[(x+.013*i,y+.018*i,z) for x,y,z in strap for i in [-1,1]],
     [(i,i+1,i+3,i+2) for i in range(0,2*len(strap)-2,2)])
disc('Strap lock',chrome,-.191,.139,-.031,.006,.005)

rng=random.Random(27)
for i in range(54):
    a=2*pi*i/18
    r=[.098,.072,.036][i//18]
    x,y,z=r*sin(a),[.055,.091,.11][i//18]+.021*cos(a)/(1+i//18)+rng.uniform(-.015,.01),-r*cos(a)
    verts=[]; faces=[]
    for j in range(7):
        t=j/6
        w=.035*(.08+sin(pi*t)**.7)
        for k in range(7):
            u=k*2*pi/7
            verts.append((x+w*cos(u)+.018*sin(t*5+a)+.02*t*t,y+.103*(t-.5),z+w*sin(u)+.01*sin(t*6)))
            p=7*j+k; q=j*7+(k+1)%7
            if j: faces.append((p-7,p,q,q-7))
    part('Curl',rng.choice(['452d21','36251f','634332']),verts,faces,'curls')

bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(root/'models/musician.blend'),compress=True)
(root/'maps/assets/musician.js').write_text('const musicianModel='+json.dumps(data,separators=(',',':'))+'\n')
