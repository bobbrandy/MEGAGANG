"""Generate open-sided, pitched steel shelters in Blender at OSM scale."""
import csv,json,math,sys
from pathlib import Path
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'tools'))
from mesh_kit import bpy,bm,kit,bar,rod,save,zinc,iron
sites=[]
for i,x,z,a,w,d,state in list(csv.reader((root/'survey/canopies.csv').open()))[1:]:
    if state!='estimated':continue
    x,z,a,w,d=map(float,(x,z,a,w,d))
    name='canopy'+i
    sites.append([int(i),name,x,z,a,w,d])
    h=2.65 if d<5 else 3.15 if w<15 else 4.25
    tone=('617e80','8e5647','687684','647969')[int(i)%4]
    # Sloped sheets meet under a ridge cap. Local ridge follows the long axis.
    rise=min(.94,d*.104)
    pitch=math.atan2(rise,d/2)
    bays=math.ceil((w-.65)/5)
    for s in (-1,1):
        for j in range(bays+1):
            u=(w-.65)*(j/bays-.5)
            v=s*(d/2-.34)
            bar(u,v,h/2-.21,.126,.126,h+.42,iron)
            bar(u,v,-.09,.32,.32,.59,'96938a')
            bar(u,v,.24,.21,.21,.08,zinc)
            for t in (-1,1):
                if 0<=j+t<=bays:
                    rod((u,v,h-.71),(u+t*.66,v,h-.115),.052,zinc,n=4)
            if s==1:
                bar(u,0,h-.065,.12,d-.32,.121,iron)
                rod((u,0,h),(u,0,h+rise),.049,zinc,n=4)
        bar(0,v,h-.09,w-.18,.14,.18,iron)
        bar(0,s*(d/2-.04),h+.04,w,.09,.16,zinc)
        start=set(bm.verts)
        length=math.hypot(d/2,rise)
        bar(0,0,0,w,length,.092,tone)
        ribs=math.ceil(w/1.1)
        for j in range(1,ribs):
            bar(w*(j/ribs-.5),0,.058,.039,length,.032,tone)
        from mathutils import Matrix,Vector
        for vert in set(bm.verts)-start:
            vert.co=Matrix.Rotation(-s*pitch,3,'X')@vert.co+Vector((0,s*d/4,h+.089+rise/2))
    bar(0,0,h+.155+rise,w,.22,.077,zinc)
    save(name)
    obj=bpy.data.objects[name]
    obj.location=(x,-z,0)
    obj.rotation_euler.z=a
bm.free()
bpy.ops.wm.save_as_mainfile(filepath=str(root/'models/canopies.blend'),compress=True)
out=root/'maps/assets/canopies.js'
out.write_text('// © OpenStreetMap contributors, ODbL. Approximate shelters.\nconst canopySites='+json.dumps(sites,separators=(',',':'))+'\nObject.assign(districtKit,'+json.dumps(kit,separators=(',',':'))+')\n')
