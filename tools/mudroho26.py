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
grid=[[bm.verts.new((t,-d,.036)) for d in range(10)] for t in range(69)]
for t in range(68):
    for j in range(9):
        face=bm.faces.new([grid[t][j],grid[t][j+1],grid[t+1][j+1],grid[t+1][j]])
        face.material_index=slot_for('a29c93' if j!=5 else '948a7e')
    if t in range(19,26) or t in range(34,40) or t in range(46,54):continue
    for y in (.16,.84):
        box(t+.5,9,y,1,.044,.048,'923e39')
    box(t,9,.48,.061,.061,.97,cream)
    pts=[(t+.5+.35*cos(j*tau/10),-9,.5+.33*sin(j*tau/10)) for j in range(10)]
    for a,b in zip(pts,pts[1:]+pts[:1]):
        rod(a,b,.017,cream,n=4)
finish('mudroho26Walk','paving')
export('mudroho26-98662985.blend','mudroho26Site')
