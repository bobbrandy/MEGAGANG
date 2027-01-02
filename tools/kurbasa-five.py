"""Kurbasa 5. Local +Y faces the square, in metres."""
import json
from math import atan2, cos, sin, pi, hypot
from mesh_kit import bm,slot_for,bar,rod
from site_export import root,scene,finish,export

scene['osm']='108639479'
a=atan2(-37.51,42.01)
def local(x,z):
    return ((x-607.70)*cos(a)+(z-237.44)*sin(a),(x-607.70)*sin(a)-(z-237.44)*cos(a))
verts,faces,slope,tone=json.loads((root/'maps/roof-data.js').read_text().split('=',1)[1])[scene['osm']]
rows=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
path=next(r[1] for r in rows if len(r)>4 and r[4]==108639479)
plan=[local(*map(float,s.split(','))) for s in path[1:].split()[:-1]]
from square_kit import face,rotate,window,iron
plan=[plan[i] for i in (0,3,2,1)]
cream='e8ded1'
brick='a94d36'
steel='483938'
span=hypot(42.01,37.51)
mid=span/2

def arch(t,y,z,r,trim):
    for j in range(14):
        a,b=j*pi/14,(j+1)*pi/14
        def pt(q):return (t+r*cos(q),y,z+r*sin(q))
        face([(t,y,z),pt(b),pt(a)],'475462')
        rod(pt(a),pt(b),.073,trim,n=5)

def rail(t,d,z,w,tone):
    bar(t,d,z+1,w,.063,.071,tone)
    bar(t,d,z+.12,w,.048,.045,tone)
    n=round(w/.21)
    for j in range(n+1):bar(t+w*(j/n-.5),d,z+.55,.034,.04,.89,tone)
    for s in [-1,1]:bar(t+s*w/2,d/2,z+1,.065,d,.071,tone)

for i,(x,y) in enumerate(plan):
    u,v=plan[(i+1)%4]
    l=hypot(u-x,v-y)
    prior=set(bm.verts)
    for low,high,c in [(-2,1.05,'62524b'),(1.05,10.94,brick)]:
        face([(0,0,low),(0,0,high),(l,0,high),(l,0,low)],c)
    for z,b,h,c in [(1.04,.21,.12,'86736b'),(4,.14,.12,'853f30'),(10.47,.36,.19,'8e5945'),(10.8,.61,.32,'cab59b'),(10.98,.72,.084,'504a48')]:
        bar(l/2,.01,z,l+.14,b,h,c)
    if i==0:bar(l-5.77,.028,2.46,11.55,.09,2.85,"a68e80")
    n=17 if i%2==0 else 3
    for j in range(n):
        t=(j+.5)*l/n
        for k,z in enumerate([2.58,5.75,8.94]):
            if i==0 and k==0 and j in [2,7,8,9,14]:continue
            if i==0 and j in (7,8,9) and k==2:continue
            balcony=(i==0 and k==2 and j in (2,4,6,12,14)) or (i==2 and k and j in (3,7,11,15))
            w=1.65 if balcony or j%2 else 1.12
            trim=cream if (j+k)%3 else '533433'
            bar(t,.05,z,w+.21,.13,2.1,'783a2b')
            bar(t,.13,z,w,.071,1.91,trim)
            bar(t,.18,z,w-.129,.045,1.78,['485467','5a6674','394351'][(j+k)%3])
            bar(t,.21,z+.49,w,.05,.052,trim)
            for s in ([-1,1] if w>1.3 else [0]):bar(t+s*w/6,.21,z,.052,.04,1.79,trim)
            bar(t,.18,z-.99,w+.14,.26,.085,'bda48d')
            if balcony:
                bar(t,.62,z-1.11,2.61,1.33,.16,'876257')
                if j==14:
                    bar(t,1.23,z-.61,2.54,.12,1,'a2a3a2')
                    for m in range(4):bar(t+(m-1.5)*.62,1.22,z+.68,.57,.1,1.51,'607081')
                else:rail(t,1.23,z-1.03,2.45,steel)
                bar(t,.71,z+1.54,2.75,1.53,.1,'604642')
    for t in [.32,l-.32]:
        rod((t,.16,.51),(t,.16,10.85),.077,'887770',n=6)
    rotate(prior,atan2(v-y,u-x),x,y)
for indices in faces:
    f=bm.faces.new([bm.verts.new((*local(*verts[i][:2]),10.94+verts[i][2]*slope)) for i in indices])
    f.normal_update()
    if f.normal.z<0:f.normal_flip()
    f.material_index=slot_for('625b56')
# Central projecting gable and covered loggia.
face([(mid-6.24,.39,10.24),(mid,.39,13.84),(mid+6.24,.39,10.24)],brick)
bar(mid,.19,9.17,11.86,.42,2.62,'cc875a')
for s in [-1,1]:
    p=mid+s*6.24
    rod((p,.53,10.66),(mid,.53,13.96),.14,'785746',n=6)
    face([(p,.66,10.68),(mid,.66,13.98),(mid,-5.76,13.57),(p,-.05,10.94)][::s],'61534b')
    bar(mid+s*5.96,.21,5.68,.22,.46,10.13,'873e2f')
    bar(mid+s*1.02,.465,11.73,.86,.12,.87,'4b4444')
    arch(mid+s*1.02,.54,12.16,.43,cream)
for t in [mid-3.27,mid,mid+3.27]:
    bar(t,.46,8.64,1.62,.16,1.79,cream)
    bar(t,.57,8.64,1.4,.09,1.72,'4a5a66')
    bar(t,.65,8.64,.077,.07,1.79,cream)
    arch(t,.57,9.53,.76,cream)
bar(mid,.99,7.79,11.1,2.03,.22,'bdac98')
rail(mid,1.94,7.91,10.96,cream)
bar(mid,1.19,10.63,11.39,2.43,.13,'998b7c')
for t in [6,17,37,48]:
    bar(t,-4.88,13.08,.72,.87,2.34,'985944')
    bar(t,-4.88,14.28,.88,1,.11,steel)
for t,w in [(mid,8.1),(14.5*span/17,3.8),(2.5*span/17,2.6)]:
    bar(t,.16,1.98,w,.35,3.88,'71645e')
    n=round(w/1.26)
    for j in range(n):
        q=t+(j-(n-1)/2)*w/n
        bar(q,.38,1.95,w/n-.053,.11,2.58,cream)
        bar(q,.46,2,w/n-.15,.063,2.32,'394756')
        bar(q,.51,2.74,w/n,.04,.07,cream)
    for sign in (-1,1):
        bar(t+sign*.14,.595,1.61,.042,.14,.56,cream)
    bar(t,1.07,3.46,w+.57,2.22,.16,'565157')
    bar(t,.41,3.88,w+.11,.18,.72,'4e3830' if t!=mid else '304338')
for t in [mid-4.7,mid+4.7,mid-1.6,mid+1.6]:
    rod((t,.52,10.41),(t,2.33,10.53),.046,steel,n=5)
for t in [mid-2.29,mid+4.64,span-9.6]:
    bar(t,.61,7.23,.9,.49,.59,cream)
    rod((t,.86,7.23),(t,.91,7.23),.217,'646462',n=10)
    for j in range(-2,3):
        bar(t,.925,7.23+j*.069,.334,.021,.022,cream)
    for side in (-1,1):
        bar(t+side*.31,.53,6.91,.067,.76,.074,steel)
finish('kurbasaFiveHouse','building')
for j in range(4):
    d=3.12-.34*j
    bar(mid,d/2,.15*(j+1)-.116,6.6,d,.232,'827974')
for s in [-1,1]:
    t=mid+3.26*s
    for d,z in [(.6,.6),(2.08,.6),(3.04,.15)]:
        rod((t,d,z),(t,d,z+.94),.038,cream,n=6)
    rod((t,.4,1.54),(t,2.08,1.54),.05,cream,n=6)
    rod((t,2.08,1.54),(t,3.04,1.09),.05,cream,n=6)
    for t in [mid+s*7.1,mid+s*13.9]:
        bar(t,1,.12,4.52,1.35,.47,'76635c')
        for j in range(8):bar(t+(j-3.5)*.53,1,.52,.62,1.27,.64+.19*sin(j+t),'536337')
        bar(t,1.7,.338,4.59,.094,.084,'b7a791')
        for side in (-1,1):bar(t+side*2.24,1,.338,.11,1.4,.084,'b7a791')
finish('kurbasaFiveSite','site')
export('kurbasa-five-108639479.blend','kurbasaFiveKit')
