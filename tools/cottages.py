"""One-storey apartment buildings. Mapped footprints, partly estimated storey counts and elevations."""
import csv,sys,math,json
from pathlib import Path
from mathutils import Vector,Matrix
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'tools'))
from mesh_kit import bpy,bm,slot_for,kit,bar,rod,save
city=json.loads((root/'maps/avenue-data.js').read_text().split('const avenueData=')[1].strip().rstrip(';'))
with (root/'survey/buildings.csv').open() as f:
    ids={int(r['osm']) for r in csv.DictReader(f) if r['type']=='apartments' and r['levels']=='1' and r['status']=='game'}
with (root/'survey/haiok-levels.csv').open() as f:
    estimated={int(r['osm']) for r in csv.DictReader(f) if r['model_levels']=='1'}
ids.update(estimated)
def face(points,color):
    bm.faces.new([bm.verts.new(p) for p in points]).material_index=slot_for(color)
def access(p,q):
    centre=(p+q)*.5
    normal=Vector(((q-p).y,(p-q).x)).normalized()
    best=200
    for width,foot,bridge,line in city['roads']:
        if bridge:continue
        for j in range(0,len(line)-2,2):
            x,z,u,v=line[j:j+4]
            if abs(x-x0)>150+abs(u-x) or abs(z-z0)>150+abs(v-z):continue
            d=Vector((u-x,z-v))
            r=Vector((x-x0,z0-z))-centre
            r+=d*max(0,min(1,-r.dot(d)/max(.001,d.length_squared)))
            if r.dot(normal)>1:best=min(best,r.length+(.0 if foot else 2))
    return best
sites={}
for i,_,n,h,q in city['homes']:
    if i not in ids:continue
    assert n==1
    x0,z0=q[:2]
    pts=[Vector((x-x0,z0-z)) for x,z in zip(q[::2],q[1::2])]
    if sum(p.cross(t) for p,t in zip(pts,pts[1:]+pts[:1]))<0:pts.reverse()
    edges=list(zip(pts,pts[1:]+pts[:1]))
    lengths=[(t-p).length for p,t in edges]
    entry=min((j for j,l in enumerate(lengths) if l>=max(lengths)*.72),key=lambda j:access(*edges[j]))
    wall=['d5c6a9','bfa38b','ddd1b9','c3c0ac','d0b38b'][i%5]
    trim=['597271','f5eedb','81614a','d9e3da'][i%4]
    cap=['765853','677477','7a8277','8d5745','5f6668'][i%5]
    doors=[]
    twin=i in (283851613,283851653)
    for j,(p,t) in enumerate(edges):
        initial=set(bm.verts)
        l=lengths[j]
        bar(0,-.08,1.88,l,.16,3.2,wall)
        bar(0,-.055,-.55,l+.055,.16,1.78,'80796c')
        bar(0,.085,3.36,l+.23,.32,.16,'e4d7ba')
        if l>3.1:
            count=max(1,round(l/(3.35+.18*(i%3))))
            slots={count//4,count-1-count//4} if twin else {count//2}
            for k in range(count):
                x=(k+.5)*l/count-l/2
                if j==entry and k in slots:
                    doors.append(x)
                    bar(x,.06,1.48,1.34,.16,2.38,trim)
                    bar(x,.16,1.47,1.08,.105,2.21,'654738')
                    bar(x,.225,2.13,.77,.04,.62,'354c55')
                    bar(x+.38,.25,1.42,.15,.07,.045,'d5b372')
                    for m in range(3):bar(x,.59+.38*m,-.45-.065*m,1.95,1.14,1.6-.13*m,'a29380')
                    for s in (-.87,.87):
                        bar(x+s,1.11,1.57,.075,.075,2.48,trim)
                    bar(x,.72,2.85,2.19,1.56,.14,cap)
                    if i in estimated:
                        for side in (-1,1):
                            rod((x+side*.87,.34,1.31),(x+side*.87,1.67,1.04),.037,trim)
                            rod((x+side*.87,1.67,.11),(x+side*.87,1.67,1.04),.035,trim)
                        bar(x+.92,.19,2.19,.23,.21,.21,'dfd5ad')
                else:
                    w=min(l/count-.55,1.34+.16*((i+k)%3))
                    bar(x,.045,1.87,w+.22,.13,1.69,trim)
                    bar(x,.119,1.87,w,.06,1.51,'f0e9d8')
                    for s in (-1,1):
                        bar(x+s*w/4,.164,1.87,w/2-.09,.04,1.36,'426076' if (i+k)%3 else '354c55')
                    bar(x,.201,2.18,w,.047,.061,'ece7d8')
                    bar(x,.16,1.03,w+.36,.34,.075,'cfc6ac')
            rod((-l/2+.24,.15,-.15),(-l/2+.24,.15,3.39),.057,'626862')
        transform=Matrix.Translation(((p.x+t.x)/2,(p.y+t.y)/2,0)) @ Matrix.Rotation(math.atan2(p.y-t.y,p.x-t.x),4,'Z')
        if j==entry:
            sites[i]=[x0,z0]
            normal=transform.to_3x3()@Vector((0,1,0))
            assert normal.xy.dot(Vector(((t-p).y,(p-t).x)))>0
            for door in doors:
                approach=transform@Vector((door,1.55,0))
                sites[i].extend([round(x0+approach.x,3),round(z0-approach.y,3),round(normal.x,6),round(-normal.y,6)])
            assert len(sites[i])==(10 if twin else 6)
        for vertex in set(bm.verts)-initial:vertex.co=transform@vertex.co
    def top(p,h=3.48):return (p.x,p.y,h)
    if len(pts)==4:
        start=(lengths.index(max(lengths))+1)%4
        a,b,c,d=[pts[(start+k)%4] for k in range(4)]
        left,right=(a+b)/2,(c+d)/2
        rise=min(2.85,(a-b).length*.22)
        inset=.14 if i%3 else .03
        u,v=top(left.lerp(right,inset),3.48+rise),top(right.lerp(left,inset),3.48+rise)
        for corners in [(top(a),top(b),u),(top(b),top(c),v,u),(top(c),top(d),v),(top(d),top(a),u,v)]:face(corners,cap)
        rod(u,v,.087,cap)
        if i in estimated:
            # Roof seams follow the hipped planes between the two triangular ends.
            total=max(2,round((right-left).length*(1-2*inset)/1.08))
            for k in range(total+1):
                f=inset+(1-2*inset)*k/total
                ridge=top(left.lerp(right,f),3.49+rise)
                for eave in (a.lerp(d,f),b.lerp(c,f)):
                    rod(top(eave,3.49),ridge,.023,cap,n=4)
            for p,t in edges:rod(top(p),top(t),.082,'696965',n=6)
            if twin:
                second=left.lerp(right,.79)
                bar(*second,3.58+rise,.56,.45,1.68,'986b55')
                bar(*second,4.43+rise,.68,.57,.13,'696563')
        chimney=left.lerp(right,.32+.1*(i%4))
        bar(*chimney,3.58+rise,.56,.45,1.68,'9c6047')
        bar(*chimney,4.43+rise,.68,.57,.13,'696563')
    else:face([top(p) for p in pts],cap)
    name='cottage'+str(i)
    save(name)
    bpy.data.objects[name].location=(x0,-z0,0)
    bpy.data.objects[name]['osm']=str(i)
assert set(sites)==ids
for area in bpy.context.screen.areas:
    if area.type=='VIEW_3D':
        view=area.spaces.active
        view.clip_end=20000
        view.region_3d.view_location=(-4328,1353,2)
        view.region_3d.view_distance=64
        view.shading.color_type='MATERIAL'
bpy.ops.wm.save_as_mainfile(filepath=str(root/'models/cottages.blend'),compress=True)
def dump(data):return json.dumps(data,separators=(',',':'))
(root/'maps/assets/cottages.js').write_text('// Generated by tools/cottages.py\nObject.assign(districtKit,'+dump(kit)+')\nconst cottages='+dump(sites)+'\n')
