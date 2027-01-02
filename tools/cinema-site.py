"""Generate the editable Dovzhenko cinema and pavement in Blender (local metres)."""
from pathlib import Path
import bpy,sys,json,math
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'tools'))
from mesh_kit import bar,rod,save,kit,bm
scene=bpy.context.scene
scene['osm']='108643516'
scene['anchor_xz']=[972.13,75.78]
scene['yaw']=.7595
def group(name):
    col=bpy.data.collections.new(name)
    scene.collection.children.link(col)
    return col
building=group('108643516 building')
site=group('108643516 site')
instances=[]
def place(obj,col,t=0,d=0,h=0,ground=False):
    col.objects.link(obj)
    obj.location=(t,-d,h)
    obj['osm']=scene['osm']
    obj['follow_terrain']=ground
    instances.append([obj.data.name,t,d,h,ground])
def finish(name,col):
    save(name)
    obj=bpy.data.objects[name]
    scene.collection.objects.unlink(obj)
    place(obj,col)
def box(t,d,z,w,h,b,color):
    bar(t,-d,z,w,b,h,color)
# T-plan. Recessed core meets the existing OSM collision shell.
box(0,-5.7,3.33,56.92,6.7,11.44,'b7a18d')
box(12.07,-28.31,6.74,24.28,13.6,46.02,'d7c7ad')
box(12.07,-28.31,13.66,24.82,.38,46.50,'434447')
box(11,-2.61,10.09,24.46,6.90,6.14,'deccba')
box(11,-2.61,13.64,24.9,.26,6.42,'817872')
# Exposed tile bands, clear of the clerestory.
for bottom,top in [(7.36,9.20),(11.54,13.50)]:
    for j in range(1,81):
        box(-1.23+j*24.46/81,.469,(bottom+top)/2,.014,top-bottom,.022,'bda895')
    for j in range(1,6):
        box(11,.47,bottom+j*(top-bottom)/6,24.46,.014,.025,'b39d8b')
box(0,.15,3.49,57.22,7.04,.55,'947664')
box(0,.51,.51,57.35,1.02,.37,'534f4f')
box(0,.33,6.78,57.45,1.14,.91,'efebe4')
finish('cinemaShell',building)
box(11,.55,3.36,25,5.84,.37,'273543')
for k in range(18):
    t=-.9+k*1.4
    box(t,.79,4.87,1.315,2.2,.079,'3b4e56' if k%3 else '475a65')
    box(t,.85,4.88,1.38,.076,.087,'263340')
    box(t-.69,.85,4.84,.06,2.38,.09,'263340')
    if min(abs(t-x) for x in (5.4,16.6))<1.32:continue
    box(t,.781,1.99,1.37,3.11,.104,'d1d2cd')
    box(t,.86,2.03,1.24,2.89,.081,'394950')
    for sign in (-1,1):
        box(t+sign*.655,.922,2.01,.052,3.13,.052,'e1e2dd')
    for y in (1,3.08):box(t,.93,y,1.33,.053,.04,'d6d5ca')
box(10.7,2.46,6.16,28.3,.99,5.47,'ede7e5')
for i in range(15):box(-3+i*1.94,2.46,5.65,.138,.049,5.47,'6f6963')
box(10.7,5.19,6.65,28.36,.073,.105,'6b6058')
for h in (6.88,7.44):box(10.7,4.92,h,18.12,.033,.044,'8a8078')
for i in range(10):box(1.7+2*i,4.92,7.06,.044,.83,.052,'82786e')
finish('cinemaLobby',building)
# Teatralna elevation. Positive distance runs from the corner towards the rear.
def side(t,d,z,w,h,b,color):
    box(t,-d,z,b,h,w,color)
side(24.38,27.28,6.77,48.32,13.47,.36,'d4c7b3')
side(24.63,25.9,10.36,37.2,2.2,.18,'754c3b')
side(24.64,48.54,10.36,5.83,2.2,.21,'754c3b')
box(12.12,-51.52,6.75,24.9,13.54,.48,'d5c6b0')
box(12.12,-51.81,10.36,24.94,2.23,.13,'784938')
box(12.12,-51.79,.49,24.95,1.08,.14,'76695d')
for j in range(5):side(24.65,4.0,9.35+j*.51,7.23,.085,1.05,'584941')
for j in range(19):
    side(24.57,27.46,.75+.67*j,47.9,.018,.032,'b8aa99')
    box(12.12,-51.77,.75+.67*j,24.84,.018,.026,'b8aa99')
for j in range(33):side(24.57,4.32+j*1.43,6.8,.019,13.27,.029,'b6a894')
# Lower return of the foyer and a side display case.
side(29.08,6.15,3.54,11.74,7.12,.51,'b29d89')
side(29.42,6.1,.55,11.76,1.1,.25,'585257')
side(29.44,3.6,3.28,6.23,4.36,.22,'334654')
for j in range(5):side(29.59,.55+1.53*j,3.24,.081,4.43,.107,'bfc4be')
for z in (1.38,3.51,4.86):side(29.59,3.58,z,6.2,.076,.101,'c6cbc8')
# Rear access ladder with stand-offs and a pale, weathered base course.
box(12.12,-51.81,1.58,24.94,1.23,.155,'c5afa1')
for i in range(20):
    box(.47+1.23*i,-51.78,6.8,.019,13.2,.03,'ada494')
for x in (8.9,9.52):
    box(x,-52.24,8.52,.052,11.23,.06,'504743')
    for z in (3.18,5.75,8.3,10.87,13.36):
        box(x,-51.94,z,.062,.055,.635,'574944')
for j in range(36):
    box(9.21,-52.24,3.04+j*.307,.66,.032,.04,'493e3a')
for z in (3.27,5.83,8.38,10.95,13.44):
    for j in range(8):
        def cage(i):
            a=i*3.14159265/8
            return (9.21+.46*math.cos(a),52.2+.63*math.sin(a),z)
        rod(cage(j),cage(j+1),.019,'58483e',n=4)
finish('cinemaReturn',building)
# Street-side concessions, approximate widths. Shop units remain outside the circulation path.
side(24.96,32.15,1.63,29.9,3.31,.84,'293f70')
side(25.24,32.15,3.48,30.34,.42,1.39,'bc9883')
side(25.48,32.15,.12,30.06,.22,.35,'726250')
for i in range(112):side(25.4,17.34+i*.266,1.72,.035,3.07,.062,'365182')
for d in (22.7,30.1,37.4):
    side(25.49,d,1.36,1.18,2.5,.16,'e3e1d7')
    side(25.61,d,1.64,.94,1.73,.09,'435765')
    side(25.68,d+.32,1.19,.043,.41,.075,'bdb7ad')
    side(25.51,d+.08,2.74,1.56,.092,.65,'d7d4cb')
    if d<25:continue
    for i in range(3):
        q=d+1.28+i*1.29
        side(25.5,q,1.95,1.315,1.35,.17,'f0ebdd')
        side(25.6,q,1.95,1.17,1.16,.09,'475456')
        side(25.67,q,2.24,1.18,.05,.05,'e3ddcf')
    side(25.57,d+2.49,2.69,4.13,.098,.68,'dcd9d3')
for d in (43.62,45.71):
    side(25.5,d,1.36,1.26,2.55,.18,'dddcd7')
    side(25.64,d+.45,1.33,.047,.18,.081,'64605a')
for d in (18.7,20.43,25.68,27.53):
    side(25.52,d,1.99,1.53,1.18,.15,'cdc6bc')
    side(25.62,d,1.99,1.38,1.03,.095,'8d5351')
finish('cinemaShops',building)
for j,t in enumerate([-24,-17,-10,1.2,10.9,21]):
    d,w,y=(.66,4.7,3.58) if t<0 else (1.04,1.82,2.16)
    box(t,d,y,w+.2,2.81,.162,'393839')
    box(t,d+.09,y,w,2.61,.045,['9d573c','597587','82524a','935343','6d7277','4c6972'][j])
    for k in range(3):box(t,d+.125,y-.88-k*.104,w*(.72-k*.14),.054,.02,'dfcfb2')
finish('cinemaPosters',building)
for j in range(4):
    box(11,2.65-j*.37,.055+j*.11,26.8-j*.2,.11,4.28-j*.74,'aea599')
    box(11,4.79-j*.74,.099+j*.11,26.79-j*.2,.024,.038,'d6cec1')
# Dark stone cheeks and steel handrails at the two ends of the landing.
for sign in (-1,1):
    x=11+sign*13.47
    box(x,2.69,.34,.31,.71,4.32,'625e59')
    box(x,2.69,.714,.34,.052,4.36,'8a8782')
    for d in (1.01,2.63,4.25):
        rod((x,-d,.72),(x,-d,1.25),.027,'64615f',n=6)
    rod((x,-.91,1.25),(x,-4.36,1.25),.035,'b5af9e',n=8)
    for j in range(1,4):
        box(x+sign*.155,.53+j*1.08,.35,.018,.69,.024,'494744')
for step in range(4):
    for j in range(-9,10):
        box(11+1.36*j,4.42-.74*step,.11*(step+1),.015,.009,.73,'80786f')
finish('cinemaLanding',site)
for d in (22.7,30.1,37.4,43.62,45.71):
    side(25.77,d,.068,1.48,.136,.74,'a99d8d')
# Poster stand near the corner.
for d in (8,9.45):
    side(30.47,d,1.28,.074,2.58,.073,'444649')
    side(30.47,d,.055,.23,.11,.68,'59534e')
side(30.47,8.725,1.65,1.55,2.03,.18,'484742')
side(30.58,8.725,1.65,1.42,1.88,.085,'536e7c')
side(30.67,8.725,.91,1.15,.13,.052,'dbceb0')
finish('cinemaSideWalk',site)
with bpy.data.libraries.load(str(root/'models/city-kit.blend')) as (_,dst):
    dst.meshes=['cinemaRail','cinemaLouvers','cinemaDoors']
rail,louver,doors=dst.meshes
for i in range(7):
    place(bpy.data.objects.new('Sunshade',louver),building,round(.32+i*3.56,2),.57,9.2)
for t in (5.4,16.6):
    place(bpy.data.objects.new('Entrance',doors),building,t,.925,.44)
for i in range(16):
    t=round(-24+2.48*i,2)
    if abs(t-5.4)<2.7 or abs(t-12)<2.2:continue
    place(bpy.data.objects.new('Kerb rail',rail),site,t,10.85,0,True)
# Yard viewed through the trees. Door offsets and landing depth are estimates.
side(-.35,31.9,6.73,38.9,13.55,.66,'d3c3a9')
side(-.71,31.9,10.36,38.9,2.2,.09,'744b39')
side(-.72,31.9,.45,38.9,.98,.12,'746957')
side(-.6,31.9,13.65,38.98,.37,.53,'434447')
for i in range(1,23):
    side(-.688,31.9,.56*i,38.87,.022,.023,'bcae96')
for d in (14,29,49):
    rod((-.81,d,.17),(-.81,d,13.47),.081,'847d71',n=8)
side(-.81,34,1.77,3.55,3.08,.14,'484541')
for sign in (-1,1):
    side(-.91,34+sign*.833,1.76,1.62,2.86,.09,'48869a')
    for i in range(5):
        side(-.97,34+sign*(.26+.29*i),1.75,.026,2.8,.032,'6099a7')
    side(-1,34+sign*.12,1.45,.045,.36,.078,'383f43')
side(-1.43,34,3.41,4.1,.13,1.6,'646767')
box(-14.35,-12.1,3.35,28.14,6.78,1.49,'b69f88')
box(-14.35,-12.94,6.63,28.23,.31,.32,'69584d')
box(-14.35,-12.92,.36,28.2,.8,.21,'766759')
box(-9,-13.06,1.35,1.64,2.68,.16,'50453e')
box(-9,-13.16,1.34,1.43,2.5,.1,'814a36')
box(-9.48,-13.24,1.19,.18,.04,.12,'c5bca4')
finish('cinemaWest',building)
for i in range(3):
    side(-1.9+i*.18,34,.05+i*.1,3.95,.1,2.45-i*.36,'a49c90')
box(-9,-13.7,.075,2.1,.15,1.27,'a79e92')
finish('cinemaService',site)
trees=[[929,49,0,13,.4],[927,56,0,14.4,2],[931,55,0,12.7,4],[936,65,0,14,1],[941,71,0,11.8,5]]
green=group('108643516 planting')
with bpy.data.libraries.load(str(root/'models/city-kit.blend')) as (_,dst):
    dst.meshes=['tree0_1']
bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2)
proxy=bpy.context.object
crown=proxy.data
bpy.data.objects.remove(proxy,do_unlink=True)
leaf=bpy.data.materials.new('Crown proxy')
leaf.diffuse_color=(.11,.26,.08,1)
crown.materials.append(leaf)
a=scene['yaw']
for x,z,v,h,r in trees:
    t=math.cos(a)*(x-972.13)-math.sin(a)*(z-75.78)
    d=math.sin(a)*(x-972.13)+math.cos(a)*(z-75.78)
    for mesh,name,y,scale in [(dst.meshes[0],'Trunk',0,(h*.1,)*3),(crown,'Crown',h*.66,(h*.21,h*.21,h*.34))]:
        ob=bpy.data.objects.new(name,mesh)
        green.objects.link(ob)
        ob.location=(t,-d,y)
        ob.scale=scale
        ob.rotation_euler.z=r-a
        ob['tree']=[float(k) for k in (x,z,v,h,r)]
bm.free()
assert len(site.objects)>10 and len(building.objects)==15
bpy.ops.wm.save_as_mainfile(filepath=str(root/'models/cinema-108643516.blend'),compress=True)
data={'trees':trees,'meshes':kit,'placements':instances,'anchor':list(scene['anchor_xz']),'yaw':scene['yaw']}
(root/'maps/assets/cinemaSite.js').write_text('const cinemaSite='+json.dumps(data,separators=(',',':'))+'\n')
