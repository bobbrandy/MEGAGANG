"""Blender 5.3, local axes X along facade, Y out, Z up. Export indexed triangles."""
import bpy, bmesh, json
from pathlib import Path
from math import sin, cos, pi
from mathutils import Vector, Matrix

root = Path(__file__).resolve().parents[1]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.context.preferences.filepaths.save_version = 0
kit = {}
palette = {}
bm = bmesh.new()
stone, lime, brass, zinc, iron = 'c8b99e','fff4dc','bf944f','586568','354249'


def slot_for(color):
    if color not in palette:
        mat = bpy.data.materials.new(color)
        mat.diffuse_color = [((int(color[i:i+2],16)/255+.055)/1.055)**2.4 for i in (0,2,4)]+[1]
        palette[color] = mat
    return list(palette).index(color)


def paint(result, color):
    slot = slot_for(color)
    for v in result['verts']:
        for f in v.link_faces:
            f.material_index = slot


def bar(x,y,z,w,d,h,color,angle=0):
    matrix = Matrix.Translation((x,y,z)) @ Matrix.Rotation(angle,4,'Y') @ Matrix.Diagonal((w,d,h,1))
    paint(bmesh.ops.create_cube(bm,size=1,matrix=matrix),color)


def rod(a,b,r,color,r2=None,n=8):
    axis=Vector(b)-Vector(a)
    matrix=Matrix.Translation(Vector(a)+axis/2) @ axis.to_track_quat('Z','Y').to_matrix().to_4x4()
    paint(bmesh.ops.create_cone(bm,cap_ends=True,segments=n,radius1=r,radius2=r if r2 is None else r2,
                                depth=axis.length,matrix=matrix),color)


def save(name,bevel=0):
    if bevel:
        bmesh.ops.bevel(bm,geom=list(bm.edges),offset=bevel,segments=1,affect='EDGES',clamp_overlap=True)
    mesh=bpy.data.meshes.new(name)
    bm.to_mesh(mesh)
    bm.clear()
    obj=bpy.data.objects.new(name,mesh)
    bpy.context.collection.objects.link(obj)
    obj.location=(len(kit)%4*12,len(kit)//4*8,0)
    for mat in palette.values():
        mesh.materials.append(mat)
    mesh.update()
    uv=mesh.uv_layers.new(name='Metres')
    for f in mesh.polygons:
        axes=sorted(range(3),key=lambda j:abs(f.normal[j]))[:2]
        for i in f.loop_indices:
            p=mesh.vertices[mesh.loops[i].vertex_index].co
            uv.data[i].uv=(p[axes[0]],p[axes[1]])
    groups={}
    for t in mesh.loop_triangles:
        color=mesh.materials[t.material_index].name
        groups.setdefault('#'+color,[]).extend(t.vertices)
    kit[name]=[[round(k,5) for v in mesh.vertices for k in (v.co.x,v.co.z,-v.co.y)],groups]


# Main market portico. Raking cornice, fascia, tapered capital and archivolt.
for s in (-1,1):
    for y,z,h,d,c in [(0,1.58,.115,.22,lime),(-.012,1.42,.09,.19,stone),(.018,1.34,.045,.18,lime)]:
        bar(s*2.31,y,z,5.67,d,h,c,s*.615)
    for z,r,R,h,c in [(-.98,.31,.36,.15,lime),(-1.06,.32,.32,.07,stone),(-1.16,.286,.32,.05,lime)]:
        rod((s*2.58,.06,z),(s*2.58,.06,z+h),r,c,R,20)
for z,w,h,d,c in [(-.07,9.52,.11,.44,lime),(-.21,9.34,.08,.32,stone),(-.29,9.25,.04,.32,lime)]:
    bar(0,0,z,w,d,h,c)
save('pediment',.009)
for i in range(29):
    a=pi*(i+.5)/29
    bar(2.493*cos(a),0,2.303*sin(a),.208,.14 if i!=14 else .23,.25 if i==14 else .2,
        [lime,'eddfc7','f5ead6'][i%3],-a)
save('arch',.007)
for s in (-1,1):
    bar(s*.42,0,1.14,.065,.09,2.27,'254534')
for y in (.16,1.18,2.05):
    bar(0,.034,y,.8,.036,.087,iron)
    for x in (-.34,.34):
        rod((x,.045,y),(x,.069,y),.024,brass)
rod((.27,.1,.97),(.27,.1,1.27),.02,brass)
for y in (.97,1.27):
    rod((.27,0,y),(.27,.1,y),.023,brass)
save('shutter')
# Theatre canopy underside with recessed brass downlights.
bar(0,0,0,6.18,1.79,.084,'58413a')
for i in range(-7,8):
    bar(.4*i,0,-.055,.046,1.78,.036,'a57655')
for i in range(-3,4):
    x=.8*i
    rod((x,0,-.09),(x,0,-.043),.115,brass,n=12)
    rod((x,0,-.093),(x,0,-.09),.085,'ffe1a1',n=12)
bar(0,.901,.03,6.24,.078,.16,'fff4dc')
bar(0,.95,.012,6.24,.021,.036,brass)
save('marquee')
# Saxahansky theatre. Pilasters against the wall keep the ramp and stair clear.
for x in (-2.85,-.95,.95,2.85):
    bar(x,0,2.51,.324,.22,4.32,lime)
    for dx in (-.105,-.035,.035,.105):
        rod((x+dx,.111,.96),(x+dx,.111,4.41),.027,'e1d7bc',n=6)
    for z,w,h,d,c in [(.74,.49,.21,.38,stone),(.91,.42,.13,.32,lime),
                       (4.38,.38,.09,.26,stone),(4.5,.44,.17,.33,lime),(4.63,.52,.11,.38,stone)]:
        bar(x,0,z,w,d,h,c)
for x in (-1.9,0,1.9):
    for i in range(17):
        a=(i+.5)*pi/17
        bar(x+.698*cos(a),0,3.795+.615*sin(a),.128,.175,.136,lime,-a)
    for i in range(1,8):
        a=i*pi/8
        rod((x,0,3.795),(x+.645*cos(a),0,3.795+.547*sin(a)),.015,brass,n=5)
for z,w,h,d,c in [(4.73,6.31,.13,.43,lime),(4.89,6.2,.19,.3,'d9b685'),
                  (5.045,6.48,.105,.56,lime),(5.16,6.56,.127,.61,stone)]:
    bar(0,0,z,w,d,h,c)
for i in range(-16,17):
    bar(i*.185,.19,4.955,.099,.108,.103,lime)
save('portico')
# Council tower spandrels, bronze mullions and recessed caps.
for i in range(6):
    bar((i-2.5)*1.09,0,0,.068,.126,10.64,'392d29')
    bar((i-2.5)*1.09,.064,0,.032,.018,10.62,'826553')
for i in (-1,0,1):
    bar(0,0,2.66*i,5.51,.115,.15,'352e2d')
    bar(0,.064,2.66*i+.05,5.53,.036,.036,'9e8266')
save('tower')
# Half-round downpipe with socket collars.
rod((0,0,.18),(0,0,.968),.059,zinc,n=10)
rod((0,0,.968),(0,.105,1),.061,zinc)
rod((0,0,.18),(0,.13,.12),.061,zinc)
for z in (.23,.54,.91):
    rod((0,0,z),(0,0,z+.009),.077,iron)
save('pipe')
# Projecting drip moulding above sash windows.
for y,z,d,h,c in [(.02,.012,.17,.083,'b8ab94'),(.048,.084,.23,.062,lime),(.09,.13,.26,.034,'dfd6c3')]:
    bar(0,y,z,1,d,h,c)
save('hood')
# Cast iron street drain with rim and two rows of slots.
bar(0,0,.004,.71,.43,.018,'242729')
for s in (-1,1):
    bar(s*.346,0,.016,.03,.44,.024,zinc)
for y in (-.202,0,.202):
    bar(0,y,.017,.687,.025,.02,'585957')
for i in range(-6,7):
    bar(.051*i,0,.015,.022,.39,.02,'4b4b46')
save('grate')
# Galvanised kerb reflectors for the existing signposts.
for z,h,r,c in [(0,.124,.127,iron),(.122,.07,.111,zinc),(.19,.035,.086,brass),(.225,.21,.066,iron)]:
    rod((0,0,z),(0,0,z+h),r,c,n=10)
save('base')
# Flared tree roots, trunk and secondary scaffold limbs for three species.
for species in range(3):
    pine=species==2
    for lod in range(2):
        bark_uv=[]
        def limb(path,n):
            rings=[]
            for j,(x,y,z,r) in enumerate(path):
                start=Vector(path[max(0,j-1)][:3])
                end=Vector(path[min(len(path)-1,j+1)][:3])
                direction=(end-start).normalized()
                side=direction.cross(Vector((1,0,0))).normalized()
                across=direction.cross(side)
                ring=[]
                for i in range(n+1):
                    bark_uv.extend([round(i/n,4),round(z*.72+species*.26,4)])
                    a=i*2*pi/n
                    radius=r*(1+.082*cos(3*a+species+.42*j))
                    ring.append(bm.verts.new(Vector((x,y,z))+radius*(side*cos(a)+across*sin(a))))
                if rings:
                    for i in range(1,n+1):
                        f=bm.faces.new((rings[-1][i-1],rings[-1][i],ring[i],ring[i-1]))
                        f.material_index=slot_for(zinc)
                rings.append(ring)
        r=.185 if pine else .255
        limb([(0,0,-.2,1.8*r),(0,0,.24,r*1.12),(.04,0,1.9,r*.82),(0,.04,3.8,r*.59),
              (.13,0,5.4,r*.39),(0,.05,8.35,.03)],12 if lod else 5)
        for i in range(13 if lod else 3):
            a=2.4*i+species
            x,y=cos(a),sin(a)
            h=(1.87 if pine else 2.26)+i*(.35 if lod else .78)
            w=(1.52 if pine else 2.35)*(1-.038*i)
            b=.65 if pine else 1.86
            limb([(0,0,h,.11),(.37*w*x,.37*w*y,h+.33*b,.081),
                  (.69*w*x,.69*w*y,h+.76*b,.045),(w*x,w*y,h+b,.009)],6 if lod else 3)
            if lod:
                limb([(.37*w*x,.37*w*y,h+.33*b,.067),(.63*w*x-.44*y,.63*w*y+.44*x,h+.74*b,.039),
                      (.88*w*x-.85*y,.88*w*y+.85*x,h+b+.27,.008)],5)
        if lod:
            for i in range(8):
                a=i*.7854
                x,y=cos(a),sin(a)
                limb([(.1*x,.1*y,.54,.12),(.26*x,.26*y,.13,.138),(.55*x,.55*y,.025,.069),
                      ((.85+.11*sin(i))*x,.89*y,-.08,.025)],6)
        save(f'tree{species}_{lod}')
        kit[f'tree{species}_{lod}'].append(bark_uv)
# Daffodil tuft with folded leaves and nodding trumpets.
for i in range(15):
    a=i*2.4
    x,y=cos(a),sin(a)
    h=.24+.084*cos(7*i)
    rod((.07*x,.07*y,0),(.22*x,.22*y,h),.024,'668331',.002,3)
    if i%3==0:
        tip=(x*.126,y*.126,h+.16)
        rod((.04*x,.04*y,0),tip,.006,'567332',n=4)
        rod(tip,(tip[0]+x*.03,tip[1]+y*.03,h+.17),.014,'fff4bf',.065,6)
        rod((tip[0]+x*.03,tip[1]+y*.03,h+.17),(tip[0]+x*.065,tip[1]+y*.065,h+.18),.018,'ffae22',.026,6)
save('flowers')
# Road edge and chamfered granite coping, with the bottom hidden by the road.
profile=[(-.113,-.03),(-.113,.065),(-.099,.088),(-.078,.097),(.071,.097),(.103,.061),(.103,-.03)]
ends=[[bm.verts.new((x,-d,h)) for d,h in profile] for x in (-.5,.5)]
for i in range(1,len(profile)):
    bm.faces.new([ends[0][i-1],ends[0][i],ends[1][i],ends[1][i-1]])
bm.faces.new(ends[0][::-1])
bm.faces.new(ends[1])
save('kerb')
# Bedding plants. Five overlapping lobes, one funnel and a yellow throat per flower.
for j in range(6):
    a=j*2.4
    x,y=cos(a)*.143,sin(a)*.143
    h=.176+.071*sin(14*j)
    rod((0,0,0),(x,y,h),.019,'486527',.012,3)
    for k in range(5):
        t=a+k*2*pi/5
        points=[(x,y,h),(x+.078*cos(t-.69),y+.078*sin(t-.69),h+.057),
                (x+.112*cos(t-.2),y+.112*sin(t-.2),h+.065),
                (x+.102*cos(t+.43),y+.102*sin(t+.43),h+.051)]
        f=bm.faces.new([bm.verts.new(p) for p in points])
        f.material_index=slot_for('822936' if j%2 else 'fff4dc')
    rod((x,y,h),(x,y,h+.044),.012,'ffae22',.019,4)
save('petunia')
# Tapered lighting standard and bus stop plates for streamed road sections.
rod((0,0,-.17),(0,0,.32),.157,iron,.128)
rod((0,0,.32),(0,0,6.54),.094,zinc,.061)
rod((0,0,6.39),(0,1.63,7.14),.054,iron,.041,6)
rod((0,0,5.86),(0,1.14,6.91),.026,zinc,n=5)
bar(0,1.97,7.14,.36,1.1,.139,iron)
bar(0,1.97,7.057,.288,.93,.036,'fff4dc')
save('lamp')
bar(0,0,1.43,.074,.074,3.15,zinc)
bar(0,0,2.63,.61,.077,.79,'19599a')
for s in (-1,1):
    bar(0,s*.044,2.691,.526,.014,.528,lime)
    bar(0,s*.056,2.69,.303,.016,.335,'21313b')
    bar(0,s*.071,2.727,.256,.016,.152,lime)
    for k in (-1,1):
        bar(k*.099,s*.071,2.568,.052,.016,.041,lime)
        bar(k*.111,s*.059,2.507,.057,.024,.062,iron)
bar(0,0,1.49,.348,.112,.51,iron)
bar(0,.068,1.49,.312,.034,.46,lime)
for j in range(6):
    bar(0,.088,1.62-j*.048,.253,.009,.012,zinc)
save('bus')
# Compact signal head carried on the existing zebra sign post.
bar(0,0,1.83,.303,.176,.706,'232625')
for z,c in [(2.055,'762927'),(1.83,'785633'),(1.605,'40c883')]:
    rod((0,.086,z),(0,.121,z),.106,iron,n=10)
    rod((0,.121,z),(0,.13,z),.083,c,n=10)
    bar(0,.158,z+.101,.224,.164,.019,iron)
save('signal')
bm.free()
bpy.ops.wm.save_as_mainfile(filepath=str(root/'models/city-kit.blend'),compress=True)
(root/'maps/assets/cityKit.js').write_text('const cityKit='+json.dumps(kit,separators=(',',':'))+'\n')
