"""Hotel Tsentralnyi. Street bay from the hotel photograph and 2011 panorama."""
import json
from math import hypot,atan2,pi,sin,cos
from mesh_kit import bmesh,bar,bm,rod,paint,Matrix
from square_kit import face,rotate
from site_export import root,scene,finish,export

scene['osm']='284493400'
data=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
path=next(r[1] for r in data if len(r)>4 and r[4]==284493400)
p=[tuple(map(float,s.split(','))) for s in path[1:].split()]
X,Z=p[0]
podium=p.copy()
podium[3]=(312.9,231.05)
levels=[0]+[3.95+3.12*i for i in range(5)]
h=levels[-1]
base=levels[1]-.59
frame,metal,brick,stone,glass='e4dfd4','3a393e','bd7852','a29e94','577185'

def pane(t,d,y,w,height,n=2):
    bar(t,d+.05,y,w+.12,.14,height+.13,'766f67')
    bar(t,d+.13,y,w,.08,height,frame)
    for k in range(n):
        bar(t+w*((k+.5)/n-.5),d+.19,y,w/n-.09,.06,height-.14,glass if k%2 else '667d8a')
    bar(t,d+.16,y-height/2,w+.17,.29,.085,frame)

def letters(word,t,d,y,size,color,side=0):
    strokes={'Г':'000848','О':'0008484000','Т':'0848 2820','Е':'48080040 0444',
             'Л':'00284840','Ь':'0800404404','Ц':'08004048 4120','Н':'0008 0444 4840',
             'Р':'0008484404','А':'00284840 0444','И':'08004840','Й':'08004740 172638',
             'P':'0008484404','B':'000838473404 34413000','a':'064640000444',
             'n':'00064640','k':'0800 460340',' ':'','O':'0008484000','T':'0848 2820'}
    for j,c in enumerate(word):
        for stroke in strokes[c].split():
            pts=[]
            for x,z in zip(stroke[::2],stroke[1::2]):
                u=(int(x)-2)*size*.131
                height=y+(int(z)-4)*size*.125
                pts.append((t+side*.11,d+side*u,height-j*.8) if side else
                           (t+((len(word)-1)/2-j)*size*.79-u,d,height))
            for a,b in zip(pts,pts[1:]):rod(a,b,size*.061,color,n=5)

def ac(t,y):
    bar(t,.25,y,.72,.45,.54,'dad2c5')
    bar(t,.48,y,.45,.05,.39,'5b5e5e')
    for j in range(5):bar(t,.52,y+(j-2)*.076,.46,.046,.023,'c6c1b6')

def orient(points,i):
    (u,v),(x,z)=points[i:i+2]
    return hypot(u-x,v-z),(atan2(z-v,u-x),x-X,Z-z)

for i in range(len(p)-1):
    prev=set(bm.verts)
    L,axis=orient(podium,i)
    bar(L/2,-.13,-.74,L,.27,2.52,'514341')
    bar(L/2,-.13,(.52+base)/2,L,.27,base-.52,stone)
    bar(L/2,.055,.53,L,.14,.08,frame)
    if i in (0,1,3,4):
        bar(L/2,.022,.89,L,.074,1.1,'67544a')
        bar(L/2,.054,1.43,L,.111,.065,'887466')
    if i==3:
        for t in (2.4,6.1,9.8,13.5):
            pane(t,-.045,2.23,1.43,1.31)
            bar(t,.12,2.98,.43,.26,.075,metal)
            bar(t,.14,2.93,.36,.19,.045,'fff0cf')
    rotate(prev,*axis)
    prev=set(bm.verts)
    L,axis=orient(p,i)
    m=L/2
    for low,high,c in [(base,levels[2],stone),(levels[2],h,brick)]:
        bar(m,-.13,(low+high)/2,L,.27,high-low,c)
    bar(m,.16,h-.29,L+.22,.54,.86,metal)
    bar(m,.23,h+.17,L+.34,.66,.095,'27272b')
    for y in levels[1:3]:bar(m,.066,y,L,.16,.095,frame)
    if i in (4,5):
        for j in range(55):
            y=7.14+j*.16
            bar(m,.019,y,L,.027,.016,'d9a583')
            for k in range(int(L/.41)):
                t=.41*(k+.25+.5*(j%2))
                face([(t,.033,y),(t,.033,y+.16),(t+.014,.033,y+.16),(t+.014,.033,y)],'cf916b')
        for j in range(7):bar(m,.028,.96+j*.97,L,.04,.039,'c7c0ad')
    if i==5:
        bar(.52,.05,h/2,1.04,.13,h-.8,'49464a')
        for y in levels[1:5]:pane(.63,.1,y+1.36,.74,1.86,1)
        for t,y in ((1.82,14.2),(2.65,14.2),(1.84,12.85),(1.85,9.95),(2.68,9.95),(2.23,6.1)):ac(t,y)
        for j in range(6):bar(.11,1.09,13.6-j*.8,.16,.87,.78,frame)
        for y in (9.4,13.8):bar(.11,.68,y,.07,1.42,.07,metal)
        for side in (-1,1):letters('ГОТЕЛЬ',.11,1.09,13.6,.59,'aa382f',side)
    elif i==6:
        bankAxis=axis
        bankWidth=L
        bar(m,.07,9.86,L,.18,12.79,metal)
        for j in range(1,5):
            y=levels[j]+1.43
            for s in (-1,1):pane(m+s*L*.235,.18,y,L*.417,2.28,3)
            for k in range(3):bar(m,.19,levels[j]+k*.94,L,.075,.05,'929596')
        peak=h+2.42
        face([(0,.17,h),(m,.17,peak),(L,.17,h)],metal)
        for k in range(3):
            bar(m+(k-1)*L*.276,.32,h-.25,.082,.09,1.91,frame)
        for j in range(6):
            t=m+(j-2.5)*L*.138
            top=peak-(abs(t-m)+L*.065)*2*(peak-h)/L-.14
            bar(t,.245,(top+h)/2,L*.127,.08,top-h,glass)
        for end in (0,L):
            rod((end,.23,h),(m,.23,peak),.15,metal,n=6)
            face([(m,.17,peak),(end,.17,h),(m,-3,h+.5)],metal)
        bar(m,.42,7.03,L-.2,.24,1.08,'376656')
        letters('OTP Bank',m,.6,7.03,.79,frame)
    elif L>3.5:
        for j in range(5):
            if i==3 and j==0:continue
            n=(2 if j in (0,1,4) else 4) if i==4 else round(L/2.65)
            for k in range(n):
                pane((k+.5)*L/n,.04,levels[j]+(1.39 if j else 2.28),L/n*(.56 if n==4 else .7),1.31 if j==4 else 1.49 if j==0 else 1.99 if j==1 else 1.63,1 if j>=2 and n==4 else 2)
    if i in (5,6):
        w=L-.6 if i==6 else 2.66
        pane(m,.1,1.51,w,2.93,8 if i==6 else 3)
        for s in (-1,1):
            bar(m+s*.11,.41,1.16,.038,.06,.61,metal)
            bar(m+s*.89,.33,1.22,.065,.09,2.44,metal)
        bar(m,.33,2.44,1.86,.09,.085,metal)
        bar(m,.65,3.06,w+.31,1.46,.16,'446960' if i==6 else metal)
    if i==4:
        ac(L-.48,6.38)
        for name,y,w in [('ГОТЕЛЬ',10.91,2.53),('ЦЕНТРАЛЬНИЙ',10.29,5.55)]:
            bar(m,.1,y,w,.18,.54,'895433')
            letters(name,m,.24,y,.43,'cd4938' if y>10.5 else frame)
    rotate(prev,*axis)

plan=json.JSONDecoder().raw_decode((root/'maps/roof-data.js').read_text().split('"284493400":')[1])[0]
verts=[(x-X,Z-z,h+d*plan[2]) for x,z,d in plan[0]]
for ids in plan[1]:face([verts[j] for j in reversed(ids)],plan[3])
# Link to the rounded corner. The clear span underneath remains walkable.
prev=set(bm.verts)
top=levels[3]+.52
deck=levels[2]+.16
bar(0,-1.86,(base+top)/2,1.93,3.72,top-base,stone)
bar(0,-1.86,base,1.96,3.79,.14,metal)
bar(0,-1.86,top,2.1,4.04,.37,metal)
pane(0,0,levels[1]+1.32,1.56,1.81,3)
bar(0,.11,(deck+top)/2,1.69,.27,top-deck,brick)
pane(0,.24,deck+1.14,1.12,2.18)
face([(-.85,.29,top),(0,.29,top+.79),(.85,.29,top)],brick)
for s in (-1,1):bar(s*.44,-1.77,top+.43,1.39,4.23,.12,metal,s*.745)
rod((0,.24,top-.24),(0,.35,top-.24),.22,frame,n=16)
rod((0,.35,top-.24),(0,.38,top-.24),.17,glass,n=16)
rod((0,.36,deck-.075),(0,.36,deck+.075),.74,stone,n=24)
for j in range(17):
    a=pi*j/16
    def point(b,y):return (.69*cos(b),.36+.69*sin(b),deck+y)
    rod(point(a,.06),point(a,1.04),.019,metal,n=5)
    if j:
        for y in (.22,.94,1.04):rod(point(a-pi/16,y),point(a,y),.027,metal,n=5)
rotate(prev,-pi/2,326.99-X,Z-232.88)
finish('central15House','building')
prev=set(bm.verts)
for j in range(6):
    for k in range(4):bar((j+.5)*bankWidth/6,.53+1.06*k,.026,bankWidth/6-.012,1.04,.05,'afa797' if (j+k)%3 else 'a69d91')
for t in (1.13,bankWidth-1.13):
    bar(t,2.28,.14,1.66,1.69,.27,'7c796f')
    rod((t,2.28,.26),(t,2.28,1.38),.09,'65513c')
    for j in range(8):
        a=j*pi/4
        matrix=Matrix.Translation((t+.46*cos(a),2.28+.46*sin(a),1.64+.11*(j%2)))
        paint(bmesh.ops.create_icosphere(bm,subdivisions=2,radius=.63,matrix=matrix),('667c38','516b32','587238')[j%3])
    paint(bmesh.ops.create_icosphere(bm,subdivisions=2,radius=.78,matrix=Matrix.Translation((t,2.28,1.96))),'657f40')
rotate(prev,*bankAxis)
finish('central15Site','site')
export('central15-284493400.blend','central15Kit',layout=True)
