"""House 2/1, Torhova Square. Local +Y faces the square, in metres."""
import json
from math import atan2, cos, sin, pi, hypot
from mesh_kit import bm,slot_for,bar,rod,Matrix,Vector
from site_export import root,scene,finish,export

scene['osm']='108642983'
a=atan2(36.91,35.8)
def local(x,z):
    return ((x-723.71)*cos(a)+(z-164.375)*sin(a),(x-723.71)*sin(a)-(z-164.375)*cos(a))
verts,faces,slope,tone=json.loads((root/'maps/roof-data.js').read_text().split('=',1)[1])[scene['osm']]
rows=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
path=next(r[1] for r in rows if len(r)>4 and r[4]==108642983)
plan=[local(*map(float,s.split(','))) for s in path[1:].split()[:-1]]
cream='efe8d7'
ochre='d9b677'
blue='465460'
base='756f69'
def face(points,c):
    bm.faces.new([bm.verts.new(p) for p in points]).material_index=slot_for(c)

def rotate(prior,angle,x,y):
    matrix=Matrix.Rotation(angle,3,'Z')
    for v in set(bm.verts)-prior:v.co=matrix@v.co+Vector((x,y,0))

def window(x,z,w=1.38,h=1.91):
    bar(x,.046,z,w+.19,.11,h+.16,cream)
    bar(x,.111,z,w,.051,h,('51616b','4a5861','617078')[round(x*4+z)%3])
    bar(x,.151,z,.061,.05,h,cream)
    bar(x,.152,z+h*.22,w,.05,.065,cream)
    bar(x,.13,z-h/2-.078,w+.34,.33,.109,cream)

# Retain the courtyard recesses and the hipped roof of the mapped footprint.
iron='39383b'
stone='897e73'
pitch=hypot(35.8,36.91)/15
def balcony(x,z,closed):
    bar(x,.6,z,2.4,1.26,.15,stone)
    if closed:
        bar(x,.61,z+.52,2.31,1.2,.95,'d5d4cb')
        bar(x,.61,z+1.83,2.29,1.16,1.67,'63727c')
        for d in (-1.11,-.37,.37,1.11):bar(x+d,1.2,z+1.83,.07,.09,1.72,cream)
        bar(x,.6,z+2.7,2.52,1.37,.1,'64656a')
    else:
        for h in (.18,.94):bar(x,1.17,z+h,2.27,.066,.07,iron)
        for k in range(-6,7):bar(x+k*.182,1.17,z+.52,.034,.036,.89,iron)
        for s in (-1,1):
            bar(x+s*1.12,.6,z+.94,.06,1.18,.06,iron)
            for k in range(1,6):bar(x+s*1.12,k*.19,z+.52,.035,.038,.9,iron)

for i,(x,y) in enumerate(plan):
    u,v=plan[(i+1)%len(plan)]
    length=hypot(u-x,v-y)
    before=set(bm.verts)
    for z,h,c in ((-.69,2.52,base),(7.32,13.54,'c18c6b')):
        face([(0,0,z-h/2),(0,0,z+h/2),(length,0,z+h/2),(length,0,z-h/2)],c)
    for z,w,h,c in ((.56,.19,.12,stone),(13.35,.35,.19,cream),(13.68,.56,.52,'d6c6ad'),(14,.86,.19,cream)):
        bar(length/2,.016,z,length+w*.65,w,h,c)
    n=15 if i==5 else max(1,round(length/3.6))
    for j in range(n):
        t=length*(j+.5)/n
        for k,z in enumerate((2.02,5.32,8.55,11.78)):
            if i==5 and not k and j in (1,2,3,7,10,11,12):continue
            if i==5 and j>=13 and k<3:continue
            deck=k and ((i==5 and j in (1,4,7,9,12)) or (i==6 and j in (1,4)) or (i==1 and j==2))
            window(t,z-.16 if deck else z,1.38,2.32 if deck else 1.86)
            if deck:balcony(t,z-1.42,(j,k) in ((1,1),(1,2),(4,1),(9,2),(9,3),(12,1)))
            if i==5 and k:bar(t,.105,z+1.1,1.78,.28,.13,'a27255')
    if length>10:rod((.45,.22,.21),(.45,.22,13.37),.081,blue)
    rotate(before,atan2(v-y,u-x),x,y)
for indices in faces:
    f=bm.faces.new([bm.verts.new((*local(*verts[i][:2]),14.08+verts[i][2]*slope)) for i in indices])
    f.normal_update()
    if f.normal.z<0:f.normal_flip()
    f.material_index=slot_for('55585c')

# Ground-floor arcade and residential door.
for x in (-5*pitch,4*pitch):
    for j in (-1,0,1):
        t=x+j*pitch
        bar(t,.12,1.28,2.91,.25,2.56,cream)
        bar(t,.27,1.24,2.57,.1,2.48,'41505a')
        for k in range(16):
            p,q=k*pi/16,(k+1)*pi/16
            def arc(r,a):return (t+r*cos(a),.33,2.4+r*.75*sin(a))
            face([(t,.33,2.4),arc(1.3,q),arc(1.3,p)],'455663')
            face([arc(1.3,q),arc(1.46,q),arc(1.46,p),arc(1.3,p)],cream)
        for d in (-.68,0,.68):bar(t+d,.36,1.65,.062,.1,3.05,cream)
        bar(t,.36,2.4,2.65,.11,.08,cream)
        if not j:
            for d in (-.14,.14):bar(t+d,.45,1.14,.048,.12,.58,'c09c54')
        if j:bar(t,.36,.45,2.64,.25,.88,stone)
    bar(x,.45,3.49,5.34,.15,.54,'374a42')
bar(0,.15,1.47,1.98,.32,2.94,cream)
bar(0,.34,1.39,1.72,.13,2.78,'56342e')
bar(.55,.45,1.24,.05,.1,.38,'cba771')
for j in range(12):
    p,q=j*pi/12,(j+1)*pi/12
    def hood(a,d):return (1.14*cos(a),d,2.85+.68*sin(a))
    face([hood(p,.02),hood(p,1.48),hood(q,1.48),hood(q,.02)],'344a90')
    face([(0,1.48,2.85),hood(q,1.48),hood(p,1.48)],'394b87')
for t in (-10.9,8.7,21.7):
    rod((t,.16,.28),(t,.16,13.43),.077,'574638')
    for h in (1,4,7,10,13):bar(t,.14,h,.2,.3,.06,stone)
for x,z in ((-11.78,4.52),(-3.92,7.61),(12.48,4.35)):
    bar(x,.29,z,.86,.54,.59,'e1dac6')
    rod((x-.1,.56,z),(x-.1,.61,z),.22,'655f58',n=12)
    for k in range(-2,3):bar(x-.1,.62,z+.07*k,.38,.03,.021,cream)
finish('squareTwoHouse','building')

# Open-sided metal terrace. Keep a central gap in the stone parapet.
m=-5*pitch
for j in range(8):
    d=j*.56
    bar(m,d+.28,3.93-.034*d*d,13.15,.59,.115,'635247')
for dx in (-6,-2,2,6):
    bar(m+dx,4,1.68,.14,.14,3.36,iron)
    for s in (-1,1):rod((m+dx,4,2.36),(m+dx+s*.91,4,3.36),.047,iron)
    rod((m+dx,4,2.45),(m+dx,3.02,3.54),.05,iron)
    bar(m+dx,4,.35,.43,.43,.7,stone)
for s in (-1,1):
    for z,h,c in ((.27,.68,'746963'),(.63,.09,'b0a191')):
        bar(m+s*3.86,4,z,4.27,.38,h,c)
        bar(m+s*6,2,z,.38,4,h,c)
    for j in range(4):
        t=m+s*(2.25+j*1.03)
        bar(t,4.2,.29,.88,.04,.32,'94837a')
    bar(m+s*3.8,2,.8,1.44,.95,.1,'815c46')
    bar(m+s*3.8,2,.4,.15,.15,.8,iron)
bar(m,4,3.36,12.85,.18,.19,iron)
# Low hoop rail and young conifers seen at the north end of the terrace.
bar(-24.4,2.75,.035,2.52,.19,.33,'dfdbca')
for j in range(4):
    x=-25.3+.6*j
    for s in (-1,1):bar(x+.29*s,2.75,.35,.038,.045,.45,iron)
    for k in range(8):
        def hoop(q):return (x+.29*cos(q),2.75,.56+.22*sin(q))
        rod(hoop(k*pi/8),hoop((k+1)*pi/8),.022,iron,n=5)
for t,h in ((-24.93,1.53),(-23.76,1.19)):
    rod((t,1.77,0),(t,1.77,h),.055,'574136')
    for j in range(5):
        for k in range(7):
            a0=k*2*pi/7+.61*j
            r=(.57-.076*j)*h/1.53
            z=(.21+.145*j)*h
            rod((t,1.77,z+.16),(t+r*cos(a0),1.77+r*sin(a0),z),r*.32,
                ('36523d','446448','496853')[(j+k)%3],r2=.023,n=5)
finish('squareTwoTerrace','site')
export('square-two-108642983.blend','squareTwoSite')
