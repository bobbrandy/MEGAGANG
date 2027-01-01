"""Germes, Yaroslava Mudroho 40. Dimensions except footprint estimated."""
import bpy,json
from math import hypot,atan2,cos,sin
from mesh_kit import bm,bar,rod
from site_export import root,scene,finish,export
from square_kit import face,rotate

scene['osm']='91230519'
data=json.loads((root/'maps/avenue-data.js').read_text().split('const avenueData=')[1].splitlines()[0].rstrip(';'))
q=next(row[-1] for row in data['homes'] if row[0]==91230519)
plan=[(x-1227, -45-z) for x,z in zip(q[::2],q[1::2])]
assert len(plan)==23
silver,graphite,glass,red,gold='b6bfca','393c41','294962','e33914','efaf27'
def edge(i,j=None):
    x,y=plan[i]
    u,v=plan[(i+1)%len(plan) if j is None else j]
    return x,y,atan2(v-y,u-x),hypot(u-x,v-y)
def panel(l,z,h,col):
    face([(0,0,z),(0,0,z+h),(l,0,z+h),(l,0,z)],col)
for i in range(len(plan)):
    x,y,a,l=edge(i)
    before=set(bm.verts)
    arc=12<=i<=21
    front=i in (10,11)
    end=i in (8,9,22,0)
    panel(l,-5,5.25,graphite)
    if front or arc:
        for lo,hi,c in [(.25,4.4,glass),(4.4,5.1,graphite),(5.1,11.9,'354c55'),
                        (11.9,13.8,red if arc else silver),(13.8,15.7,glass),
                        (15.7,18.05,red if arc else silver)]:
            panel(l,lo,hi-lo,c)
        if 16<=i<=21:
            for z in [3.2,7.2,10.2]:bar(l/2,.055,z,l,.12,2.1,red)
        n=max(1,round(l/2.2))
        for k in range(n):
            bar(k*l/n,.04,6,.086,.16,12,graphite)
            bar(k*l/n,.04,14.75,.08,.14,1.9,graphite)
        bar(l/2,.04,8.5,l,.12,.1,graphite)
    else:
        panel(l,.25,17.8,'b8a78d' if end else 'a7a4a0')
        for z in [2.4,6.6,10.7,14.8]:
            bar(l/2,.065,z,l,.14,1.65 if end else .75,glass)
        for k in range(max(1,round(l/5))):
            bar(k*l/max(1,round(l/5)),.15,9,.14,.16,18,'ccc6bc')
    bar(l/2,.02,18.1,l+.1,.33,.23,graphite)
    rotate(before,a,x,y)
face([(*p,18) for p in plan][::-1], '787981')
for x,y,w,d in [(1,19,6,6),(-16,4,8,7),(12,-4,12,5)]:
    bar(x,y,19,w,d,2.1,'979fa6')
    bar(x,y,20.1,w+.3,d+.3,.2,graphite)
x,y,a,l=edge(10,12)
before=set(bm.verts)
# Cladding tower and tenant directory on the west end.
bar(14,.64,10,7.8,1.46,20,gold)
bar(20,.64,10.15,3.8,1.62,20.3,graphite)
for j in range(5):
    for k in range(2):
        bar(12.32+3.4*k,1.42,5.48+j*2.99,3.16,.19,2.7,
            ['447aab','e5dbbe','a33631','55545c','557770'][(j+2*k)%5])
for t in [1.2,9.1]:bar(t,.62,9.82,1.19,1.34,19.7,'bf5629')
bar(5.15,.62,19.3,9.1,1.34,.94,'bf5629')
for t in [30,39,48]:bar(t,.21,19.3,.14,.16,2.8,graphite)
bar(39,.21,20,18,.15,.13,graphite)
rotate(before,a,x,y)
finish('germesHouse','building')
supports=[]
# Door nodes 5228885942 and 5228885943 are vertices 11 and 7.
for i,canopy,width in [(10,49,21),(7,0,6.6)]:
    x,y,a,l=edge(i)
    before=set(bm.verts)
    t=l if i==10 else 0
    bar(canopy,1.38,4.77,width,3,.33,graphite)
    bar(canopy,2.87,4.76,width,.14,.51,'d68b2a')
    for s in [-1,1]:
        along=canopy+s*(width/2-.24)
        bar(along,2.48,1.52,.38,.38,6,gold)
        supports.append([round(1227+x+along*cos(a)-2.48*sin(a),3),
                         round(-45-y-along*sin(a)-2.48*cos(a),3)])
    for k in (-1,1):
        bar(t+k*2.7,.32,1.51,.25,.58,5.75,graphite)
        bar(t+k*1.12,.56,1.38,.092,.16,2.77,'f2d896')
    bar(t,.43,3.8,5.64,.52,1.06,graphite)
    for k in range(-2,3):
        bar(t+k*1.04,.26,1.25,1.04,.42,3.8,'24313c')
        bar(t+k*1.04-.5,.49,1.25,.075,.09,3.8,silver)
    bar(t,.49,3.16,5.28,.13,.16,silver)
    rotate(before,a,x,y)
finish('germesSite','site')
# Nine uncovered bicycle spaces at OSM node 5228877861, parallel to the facade.
for y in [-.46,.46]:
    bar(0,y,.051,5.42,.09,.102,'41484d')
for j in range(9):
    t=(j-4)*.60
    for side in (-1,1):
        x=t+side*.079
        for y in (-.46,.46):
            rod((x,y,.054),(x,y*.68,.71),.029,'aeb9bd',n=6)
        rod((x,-.313,.71),(x,.313,.71),.029,'aeb9bd',n=6)
finish('germesCycles','site')
rack=bpy.data.objects['germesCycles']
rack.location=(-43,17.7,0)
rack.rotation_euler.z=edge(10)[2]
export('germes-91230519.blend','germesKit',layout=True)
with (root/'maps/assets/germesKit.js').open('a') as f:
    f.write('const germesSupports='+json.dumps(supports)+'\n')
