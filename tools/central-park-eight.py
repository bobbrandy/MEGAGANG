"""Kurbasa 8. Six levels in three sections. Facade rhythm estimated from progress photos."""
import bpy,json
from math import hypot,atan2,cos,sin
from mesh_kit import bm,bar,bmesh,Matrix,paint
from square_kit import face,rotate
from site_export import root,scene,finish,export

osm='1058017112'
scene['osm']=osm
rows=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
path=next(r[1] for r in rows if len(r)>4 and r[4]==int(osm))
p=[tuple(map(float,s.split(','))) for s in path[1:].split()]
X,Z=p[0]
top=18.95
cream,slate,brick,sand='e1dcd0','363b41','b76643','c9b394'
glass='4d626e'
def edge(i):
    (x,z),(u,v)=p[i:i+2]
    return x-X,Z-z,atan2(z-v,u-x),hypot(u-x,v-z)

# Blender linked meshes stay shared when packed into the browser layout.
def place(name,t,d,h):
    src=bpy.data.objects[name]
    if not src.get('placed'):
        ob=src
        ob['placed']=True
    else:
        ob=src.copy()
        src.users_collection[0].objects.link(ob)
    ob.location=(x+t*cos(a)-d*sin(a),y+t*sin(a)+d*cos(a),h)
    ob.rotation_euler.z=a

for name,w,h in [('cpLiving',2.24,2.38),('cpWindow',1.87,1.96),('cpTower',1.41,2.49)]:
    bar(0,.1,0,w+.18,.22,h+.16,slate)
    for s in (-1,1):bar(s*w/4,.24,0,w/2-.055,.07,h,glass)
    bar(0,.26,h*.29,w,.07,.07,slate)
    bar(0,.19,-h/2-.09,w+.29,.45,.085,slate)
    finish(name,'building')
for name,col in [('cpLight',cream),('cpDark',slate)]:
    bar(0,1.02,0,3.98,2.08,.24,col)
    for z in (.18,1.14):bar(0,1.93,z,3.94,.07,.065,slate)
    for k in range(21):bar((k-10)*.194,1.93,.65,.033,.039,.99,slate)
    for s in (-1,1):
        bar(s*1.95,1.07,.18,.065,1.74,.061,slate)
        for y0 in (.29,1.93):bar(s*1.95,y0,.63,.064,.066,1.09,slate)
        bar(s*1.95,1.07,1.14,.065,1.74,.061,slate)
        for k in range(8):bar(s*1.95,.36+k*.195,.65,.036,.035,.99,slate)
    finish(name,'building')
bar(0,.46,.02,.94,.71,.64,slate)
for j in range(8):bar((j-3.5)*.11,.84,.03,.046,.048,.61,'63676a')
for s in (-1,1):
    for k in range(4):bar(s*.48,.18+.18*k,.02,.055,.049,.65,'63676a')
for z0 in (-.31,.35):bar(0,.84,z0,1.01,.087,.063,slate)
finish('cpBasket','building')
face([(x-X,Z-z,top) for x,z in reversed(p[:-1])],'75736d')
# Each arrangement runs along one actual footprint edge.
patterns=['TLLWBBWT','TLLWBT','TBBWWT','TLLWBBT','TLLWBBWTLLWBBT','TLWT','TBBW','WLL','TWBBWT','W','WT']
doors={1:3,2:2,3:3,4:7,8:2}
access=[]
for i,pattern in enumerate(patterns):
    x,y,a,l=edge(i)
    prior=set(bm.verts)
    bay=l/len(pattern)
    face([(0,0,-2),(0,0,top),(l,0,top),(l,0,-2)],brick)
    bar(l/2,0,-.8,l,.17,2.14,slate)
    bar(l/2,.12,3.91,l+.18,.68,.26,cream)
    bar(l/2,0,top+.33,l+.21,.38,.72,cream)
    bar(l/2,0,top+.74,l+.26,.47,.12,slate)
    for j,c in enumerate(pattern):
        t=bay*(j+.5)
        entry=doors.get(i)==j
        tint=(brick if i%2 else sand) if c in 'WT' else (cream if c=='L' else sand)
        bar(t,.025,11.44,bay-.014,.113,15,tint)
        if c=='T':
            bar(t,.15,11.45,1.79,.48,15,slate)
        bar(t,.13,1.91,bay-.11,.28,3.65,slate)
        for k in (-1,0,1):
            bar(t+k*bay*.31,.31,1.89,bay*.294,.077,3.39,'354552' if entry else glass)
        bar(t,.38,2.96,bay,.063,.071,slate)
        bar(t-bay/2,.34,1.99,.39,.78,3.98,tint)
        if entry:
            access.append([i,round(t,4)])
            bar(t,1.21,3.31,bay+.3,2.52,.19,slate)
            for s in (-1,1):bar(t+s*.145,.44,1.25,.049,.09,.63,'d7bc93')
        for k in range(5):
            z=3.95+k*3
            if c in 'LB':
                place('cpLiving',t,.08,z+1.39)
                place('cpLight' if c=='L' else 'cpDark',t,0,z)
                if k==4:bar(t,1.02,top+.19,3.98,2.16,.83,cream if c=='L' else slate)
                if j and pattern[j-1]==c:
                    col=cream if c=='L' else slate
                    # Join neighbouring slabs with a full-height partition.
                    bar(t-bay/2,1.06,z+1.5,max(.34,bay-3.87),2.02,3,col)
                    if k==4:bar(t-bay/2,1.02,top+.19,max(.34,bay-3.87),2.16,.83,col)
            elif c=='T':place('cpTower',t,.35,z+1.55)
            else:
                place('cpWindow',t,.08,z+1.55)
                if bay>3.9:place('cpBasket',t+1.54,.06,z+.69)
    rotate(prior,a,x,y)
for u,v in [(516,191),(536,213),(549,237)]:
    prior=set(bm.verts)
    bar(0,0,top+1.83,7.2,5.6,3.66,cream)
    bar(0,0,top+3.72,7.52,5.94,.16,slate)
    for s in (-1,1):bar(s*2.08,0,top+2.42,1.63,5.68,.88,slate)
    rotate(prior,-.827,u-X,Z-v)
finish('cpShell','building')
for i,t in access:
    x,y,a,l=edge(i)
    prior=set(bm.verts)
    for k in range(6):bar(t,.38+k*.76,.008,3.14,.75,.062,'b3ab9f' if k%3 else 'a69d90')
    for s in (-1,1):
        bar(t+s*1.63,1.33,.038,.12,2.66,.14,'91897e')
        bar(t+s*1.39,.68,.045,.086,1.18,.12,'8b847b')
    rotate(prior,a,x,y)
    if i==8:
        # Courtyard planters flank the short walk.
        prior=set(bm.verts)
        for side in (-1,1):
            u=t+side*3.47
            bar(u,2.72,.22,2.34,.83,.5,'ada89f')
            bar(u,2.72,.48,2.11,.65,.043,'584d43')
            for j in range(5):
                for b in range(4):
                    pos=(u+(j-2)*.4+.12*cos(b*2+j),2.72+.126*sin(b*2+j),.65+.08*sin(j+side)+.035*b)
                    paint(bmesh.ops.create_icosphere(bm,subdivisions=2 if b==3 else 1,
                          radius=.226 if b==3 else .189,matrix=Matrix.Translation(pos)),
                          ('405532','526638','556d3e','637a44')[b])
        rotate(prior,a,x,y)
finish('cpPaths','site')
export('central8-1058017112.blend','central8Kit',layout=True)
with (root/'maps/assets/central8Kit.js').open('a') as f:
    f.write('const central8Doors='+json.dumps(access)+'\n')
