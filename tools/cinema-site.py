"""Generate the editable Dovzhenko cinema and pavement in Blender (local metres)."""
from pathlib import Path
import bpy,sys,json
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
box(11,-23.8,6.74,24.2,13.6,37,'d7c7ad')
box(11,-23.8,13.66,24.74,.38,37.48,'434447')
box(11,-2.61,10.09,24.46,6.90,6.14,'deccba')
box(11,-2.61,13.64,24.9,.26,6.42,'817872')
for i in range(25):box(i-1,.48,12.54,.022,1.92,.025,'ac9887')
for i in range(4):box(11,.48,11.8+.48*i,24.44,.023,.024,'b29d89')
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
    for y in (1,3.08):box(t,.93,y,1.33,.053,.04,'d6d5ca')
box(10.7,2.46,6.16,28.3,.99,5.47,'ede7e5')
for i in range(15):box(-3+i*1.94,2.46,5.65,.042,.049,5.47,'6f6963')
finish('cinemaLobby',building)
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
finish('cinemaLanding',site)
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
bm.free()
assert len(site.objects)>10 and len(building.objects)==12
bpy.ops.wm.save_as_mainfile(filepath=str(root/'models/cinema-108643516.blend'),compress=True)
data={'meshes':kit,'placements':instances,'anchor':list(scene['anchor_xz']),'yaw':scene['yaw']}
(root/'maps/assets/cinemaSite.js').write_text('const cinemaSite='+json.dumps(data,separators=(',',':'))+'\n')
