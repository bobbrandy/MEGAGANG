"""Street elevation, shops and approach of Yaroslav Mudryi 26, 2011 reference."""
from mesh_kit import bar,rod,bm,slot_for
from site_export import scene,finish,export
from math import hypot,sin,cos,tau
scene['osm']='98662985'
length=hypot(50.6,46.22)
cream,metal,glass='f0ece1','534f4b','50616b'
def box(t,d,y,w,b,h,c):
    bar(t,-d,y,w,b,h,c)
def window(t,d,y,w,h,n,c):
    box(t,d,y,w+.09,.12,h+.12,c)
    box(t,d+.075,y,w,.05,h,glass)
    for j in range(1,n):
        box(t+w*(j/n-.5),d+.12,y,.046,.048,h,c)
    box(t,d+.08,y-h/2-.06,w+.21,.25,.068,c)
box(length/2,.055,7.63,length,.12,15.26,'aa634a')
box(length/2,.19,15.17,length,.5,.18,metal)
for t in (.32,17.1,34.2,51.3,length-.32):
    rod((t,-.245,0),(t,-.245,15.22),.072,'807873',n=6)
    for k in range(5):
        box(t,.25,2.4+3*k,.19,.18,.063,metal)
# Four sets of paired balcony stacks. Individual enclosures vary by floor.
for i in range(8):
    t=(i+.5)*length/8
    for k in range(4):
        y=3.24+k*3
        c=[cream,'75584c','d2cabe','9a9587'][(i*3+k)%4]
        for s in (-1,1):
            window(t+s*3.1,.156,y+1.53,1.26,1.46,2,cream if (i+s+k)%4 else c)
        box(t,.74,y+.11,3.54,1.46,.17,'93877b')
        box(t,1.4,y+.68,3.45,.12,1.05,c)
        if (i+k*3)%5 in (0,1):
            window(t,.19,y+1.4,2.61,1.83,3,'d9d3c4')
            box(t,1.46,y+1.22,3.55,.14,.08,metal)
            for s in (-1,1):
                box(t+1.68*s,.77,y+.66,.08,1.32,1,metal)
        else:
            window(t,1.39,y+2,3.34,1.51,5,c)
            box(t,.78,y+2.86,3.62,1.52,.11,metal)
            for s in (-1,1):
                box(t+1.69*s,.75,y+1.55,.085,1.29,2.61,c)
        for j in range(7):
            box(t+(j-3)*.455,1.47,y+.7,.029,.035,.94,'7b746d')
box(length/2,.16,.34,length,.29,.71,'846b65')
for t in (2,5,8,11,59,62,65.6):
    window(t,.36,1.77,1.55,1.38,2,cream)
box(54.7,.2,1.95,27.6,.17,2.52,'dee0de')
box(54.7,.2,.4,27.6,.29,.81,'625e60')
for start,end,door,accent in [(13,31,23,'a43542'),(31,41,37,'c1aa89'),(41,57,49,'878990')]:
    mid=(start+end)/2
    box(mid,.44,1.54,end-start,.57,3.07,cream)
    box(mid,.72,.36,end-start,.21,.73,accent)
    box(mid,.93,2.99,end-start,1.03,.22,metal)
    box(mid,1.43,2.81,end-start,.19,.57,cream)
    for t in range(start+1,end,2):
        if abs(t-door)<1.9:continue
        window(t,.8,1.67,1.91,1.57,2,cream)
    window(door,.81,1.53,1.83,1.98,2,'785943')
    box(door+.15,1,1.43,.055,.12,.43,'cbac73')
# Reuse the game's surveyed footprint and hip topology, in façade-local metres.
from site_export import root
from mathutils import Matrix
from math import atan2
import json
plan=json.loads((root/'maps/roof-data.js').read_text().split('=',1)[1])[scene['osm']]
nodes,rings,slope,tone=plan
def local(x,z,r):
    dx,dz=x-1018.92,z-77
    return ((-50.6*dx+46.22*dz)/length,(46.22*dx+50.6*dz)/length,15.61+r*slope)
points=[local(*v) for v in nodes]
roof=[bm.verts.new(p) for p in points]
for ring in rings:
    face=bm.faces.new([roof[j] for j in ring])
    face.normal_update()
    if face.normal.z<0:
        face.normal_flip()
    face.material_index=slot_for(tone)
for a,b in [(0,4),(1,5),(2,5),(3,4),(4,5)]:
    rod(points[a],points[b],.091,'858487',n=6)
for t in (8,21,34,48,61):
    box(t,-6.8,18.42,1.52,1.05,1.32,'aa634a')
    box(t,-6.8,19.11,1.68,1.18,.15,metal)
    for dx in (-.43,0,.43):
        box(t+dx,-6.25,18.82,.28,.09,.26,'383735')
# The rear door positions retain the previous three-section estimate.
for a,b in [(3,2),(2,1),(1,0),(0,3)]:
    x,y,_=points[a]
    u,v,_=points[b]
    span=hypot(u-x,v-y)
    prior=set(bm.verts)
    if a!=3:
        box(span/2,-.08,7.76,span,.16,15.62,'aa634a')
        box(span/2,.055,.32,span,.14,.64,'817971')
        if a==2:
            box(span/2,.067,1.94,span,.15,2.52,'dee0de')
            box(span/2,.09,.4,span,.22,.81,'625e60')
        if a==1:
            for i in range(3):
                t=span*(i+.5)/3
                for j in range(-3,4):
                    for k in range(5):
                        if not k and not j:
                            continue
                        window(t+j*span/21,.13,1.57+3*k+(.24 if k else 0),
                               1.67 if j else 1.28,1.44,3 if j else 2,cream if (i+j+k)%5 else '866e5e')
                box(t,.18,1.42,2.18,.38,2.84,'69615c')
                box(t,.41,1.34,1.75,.13,2.68,'383d3a')
                box(t,.49,1.55,1.48,.06,1.85,'484e49')
                box(t,.56,1.34,.075,.08,2.63,metal)
                box(t+.25,.6,1.11,.052,.09,.44,'c0ab76')
                box(t,.83,2.97,2.76,1.86,.18,'605e58')
                box(t,.85,.025,2.64,1.78,.16,'92877c')
                box(t-.96,.43,1.49,.16,.12,.29,'353435')
            for t in (.4,span/3,2*span/3,span-.4):
                rod((t,-.23,0),(t,-.23,15.3),.079,'796f63',n=6)
        else:
            for k in range(5):
                for side in (-1,1):
                    window(span/2+side*3,.22,1.56+k*3+(.24 if k else 0),1.38,1.43,2,cream)
    box(span/2,-.02,15.42,span+.16,.5,.38,'766d65')
    box(span/2,.154,15.23,span+.2,.32,.13,cream)
    m=Matrix.Translation((x,y,0)) @ Matrix.Rotation(atan2(v-y,u-x),4,'Z')
    for vert in set(bm.verts)-prior:
        vert.co=m @ vert.co
finish('mudroho26Street','building')
for t in (23,37,49):
    for j in range(4):
        d=3.26-.36*j
        box(t,d/2,j*.14+.07,3.66,d,.14,'8b8682')
        box(t,d,j*.14+.121,3.68,.09,.04,'cfc8ba')
    for s in (-1,1):
        for d,h in ((1.1,1.48),(2.1,1.48),(3.25,1.05)):
            box(t+s*1.76,d,h/2,.05,.05,h,metal)
        rod((t+s*1.76,-1.1,1.48),(t+s*1.76,-2.1,1.48),.035,metal)
        rod((t+s*1.76,-2.1,1.48),(t+s*1.76,-3.25,1.05),.035,metal)
# Landing and descending ramp to the right of the shop steps.
box(51.5,1.52,.28,1.38,1.33,.56,'96908b')
bar(55.2,-1.52,.247,6.04,1.33,.12,'aaa29a',.084)
for d in (.9,2.14):
    for j in range(5):
        box(52.2+j*1.5,d,.73-j*.063,.05,.05,1.46-j*.126,metal)
    rod((52.2,-d,1.46),(58.2,-d,.956),.035,metal)
finish('mudroho26Entries','site')
# Terrain-conforming sections use ground-relative heights.
rail=10.3
grid=[[bm.verts.new((t,-d,.036)) for d in [*range(10),rail]] for t in range(69)]
for t in range(68):
    for j in range(10):
        face=bm.faces.new([grid[t][j],grid[t][j+1],grid[t+1][j+1],grid[t+1][j]])
        face.material_index=slot_for('a29c93' if j!=5 else '948a7e')
    if t in range(19,26) or t in range(34,40) or t in range(46,54):continue
    for y in (.16,.84):
        box(t+.5,rail,y,1,.044,.048,'923e39')
    box(t,rail,.48,.061,.061,.97,'923e39')
    pts=[(t+.5+.46*cos(j*tau/10),-rail,.5+.33*sin(j*tau/10)) for j in range(10)]
    for a,b in zip(pts,pts[1:]+pts[:1]):
        rod(a,b,.017,cream,n=4)
for end in (19,34,46,68):
    box(end,rail,.48,.061,.061,.97,'923e39')
for x in (9,16,30,43,60):
    # Tree surrounds between the windows and the clear walking line.
    box(x,7.7,.053,1.52,1.32,.066,'685746')
    for s in (-1,1):
        box(x,7.7+s*.68,.096,1.64,.083,.086,'b4a897')
        box(x+s*.78,7.7,.096,.083,1.3,.086,'b4a897')
finish('mudroho26Walk','paving')
# Blue press booth at the north-east end, approximate size and setback.
box(1.7,2.27,1.24,2.76,2.26,2.5,'deded9')
box(1.7,2.27,.13,2.83,2.33,.27,'506176')
box(1.7,2.27,2.56,3.04,2.54,.46,'235a9e')
box(1.7,2.27,2.82,3.09,2.59,.08,'354e6d')
window(1.7,3.47,1.57,2.52,1.36,3,'275886')
for t in (.29,3.11):
    box(t,2.27,1.57,.14,2.06,1.42,'275886')
    box(t,2.27,1.57,.16,1.91,1.27,glass)
    for d in (1.35,2.27,3.19):
        box(t,d,1.57,.21,.066,1.36,cream)
for j in range(9):
    for k in range(3):
        box(.62+.27*j,3.615,1.1+k*.36,.238,.024,.314,
            ['b1a67d','c4cbd0','847e75','a96152','698290'][(j*3+k)%5])
box(1.7,3.68,.89,2.67,.35,.075,'345a89')
finish('mudroho26Press','kiosk')
export('mudroho26-98662985.blend','mudroho26Site')
