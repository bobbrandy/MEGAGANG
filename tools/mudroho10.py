"""Mudroho 10. SW along the front, -Y towards the street."""
from mesh_kit import bar,rod,bm,slot_for
from site_export import scene,finish,export
from math import hypot,sin,cos,pi
scene['osm']='95928823'
L=hypot(39.4,35.81)
D=hypot(9.4,10.3)
h=15.95
iron,stone,cream='44494a','938e83','e8e3d8'
def b(t,d,y,w,r,height,c):
    bar(t,-d,y,w,r,height,c)
def face(pts,c):
    f=bm.faces.new([bm.verts.new(p) for p in pts])
    f.material_index=slot_for(c)
# Two different roof coverings, estimated pitch. Cover the mapped block.
ridge=D/2
for s in (-1,1):
    y=ridge+s*(ridge+.42)
    for j,c in enumerate(('626d73','89685c')):
        x1,x2=(-.18,L/2) if not j else (L/2,L+.18)
        pts=[(x1,y,h+.38),(x2,y,h+.38),(x2,ridge,h+1.76),(x1,ridge,h+1.76)]
        face(pts if s<0 else pts[::-1],c)
    b(L/2,-y,h+.32,L+.38,.19,.23,'5c5b58')
    for j in range(61):
        x=j*L/60
        rod((x,y,h+.41),(x,ridge,h+1.79),.036,'595757',n=4)
    x=0 if s<0 else L
    pts=[(x,-.42,h+.36),(x,D+.42,h+.36),(x,ridge,h+1.76)]
    face(pts if s>0 else pts[::-1],'cbbca5')
b(L/2,-ridge,h+1.78,L+.51,.35,.17,'555452')
for t in (6,14,23,30,39,47):
    b(t,1-ridge,h+1.6,1.34,.89,2.1,'a79c8d')
    b(t,1-ridge,h+2.7,1.57,1.11,.14,iron)
for s in (1,-1):
    d0=0 if s==1 else -D
    def box(t,d,y,w,r,height,c):
        b(t,d0+s*d,y,w,r,height,c)
    box(L/2,.081,.495,L,.19,.99,'8e8982')
    box(L/2,.14,.98,L,.26,.12,'b1aa9c')
    for t in (L*.315,L*.685):
        box(t,.146,h/2,.095,.12,h-.28,'8a8882')
        for k in range(4):box(t,.155,3.95+k*3,.15,.17,.064,iron)
    if s<0:
        # Weathered concrete plinth below the brickwork on the yard side.
        for j in range(21):
            box((j+.5)*L/21,.183,.93,L/21-.025,.045,.099,('9a9686','7a7b6c','a49a87')[j%3])
        for j in (3,10):
            t=L*(j+.5)/14
            box(t,.09,1.52,2.38,.23,3.04,'595854')
            box(t,.23,1.27,1.67,.12,2.5,'273b3b')
            box(t+.57,.36,1.18,.05,.08,.43,'bdb9ac')
            box(t-.99,.29,1.42,.19,.11,.3,'232828')
            box(t,.23,2.76,1.68,.09,.37,'415765')
            box(t,.91,3.07,3.18,1.92,.21,stone)
            box(t,.48,2.92,.51,.22,.09,'fff5d4')
            box(t,.69,.01,2.74,1.41,.19,stone)
    # Different enclosure types, counted from the NE end.
    stacks={3:'wbow',5:'owww',7:'bbow',9:'wood'} if s>0 else {1:'owwb',4:'bwow',7:'wboo',9:'obww',12:'wwbo'}
    for j,styles in stacks.items():
        t=L*(j+.5)/14
        for k,style in enumerate(styles):
            y=3.95+3*k
            box(t,.62,y+.035,3.21,1.36,.17,stone)
            box(t,1.24,y+1.06,3.19,.12,.075,iron)
            if style=='o':
                for i in range(-8,9):
                    box(t+i*.19,1.24,y+.57,.029,.03,.92,iron)
                for side in (-1,1):
                    box(t+1.53*side,.62,y+1.06,.046,1.24,.06,iron)
                    for i in range(6):box(t+1.53*side,.2*i,y+.57,.03,.03,.94,iron)
                continue
            c={'w':cream,'b':'796356','d':'3f5950'}[style]
            box(t,1.22,y+.56,3.12,.09,.92,c)
            if s>0:
                for rib in range(-6,7):box(t+rib*.235,1.272,y+.56,.024,.026,.89,c)
            box(t,1.216,y+1.93,3.1,.042,1.7,'51616a')
            for side in (-1,1):
                box(t+side*1.52,.62,y+.56,.09,1.22,.92,c)
                box(t+side*1.52,.62,y+1.93,.077,1.2,1.7,'5b6972')
            for i in range(-2,3):box(t+i*.765,1.265,y+1.94,.075,.075,1.77,c)
            box(t,1.27,y+2.45,3.12,.09,.065,c)
            box(t,.64,y+2.83,3.23,1.36,.12,'726f67')
# Street canopy with a shallow ribbed green edge and round entrance posts.
b(L/2,.76,3.88,L+.23,1.59,.13,'405b4d')
for j in range(6):
    b(L/2,1.03+j*.11,3.96-j*.034,L+.23,.123,.066,'526c58')
for t in (43.15,45.98):
    rod((t,-1.62,0),(t,-1.62,3.82),.135,'a9a8a6',n=12)
finish('mudroho10House','building')
# Paved forecourt and cycle rack, heights relative to local terrain.
for j in range(53):
    for k in range(5):
        pts=[(j+a,-d,.041) for a,d in [(0,k+1),(1,k+1),(1,k),(0,k)]]
        face(pts,'aaa296' if (j+k)%3 else 'a59d91')
for j in range(5):
    t=47+j*.54
    pts=[(t,-1.02,0)]+[(t,-1.38+.36*cos(i*pi/8),.64+.36*sin(i*pi/8)) for i in range(9)]+[(t,-1.74,0)]
    for p,q in zip(pts,pts[1:]):rod(p,q,.024,iron,n=5)
for a,end in [(1,6),(12,28),(36,41),(48,52)]:
    b((a+end)/2,7.44,.012,end-a,3.47,.12,'718149')
    for d in (5.71,9.17):
        for y in (.16,.64):b((a+end)/2,d,y,end-a,.038,.045,iron)
        for i in range((end-a)*3+1):
            b(a+i/3,d,.37,.023,.023,.62,iron)
    for t in (a,end):
        for d in (5.71,9.17):
            b(t,d,.4,.082,.082,.79,iron)
            b(t,d,.81,.11,.11,.064,stone)
        for y in (.16,.64):b(t,7.44,y,.046,3.46,.045,iron)
        for i in range(11):b(t,5.75+i*.335,.37,.026,.026,.66,iron)
finish('mudroho10Court','site')
export('mudroho10-95928823.blend','mudroho10Site')
