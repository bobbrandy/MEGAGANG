"""House 4/27, Torhova Square. Local +Y faces the square, in metres."""
import json
from math import atan2, cos, sin, pi, hypot
from mesh_kit import bm,slot_for,bar,rod
from site_export import root,scene,finish,export

scene['osm']='107843246'
a=atan2(49.21,47.61)
def local(x,z):
    return ((x-615.005)*cos(a)+(z-49.995)*sin(a),(x-615.005)*sin(a)-(z-49.995)*cos(a))
rows=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
path=next(r[1] for r in rows if len(r)>4 and r[4]==107843246)
plan=[local(*map(float,s.split(','))) for s in path[1:].split()[:-1]]
from square_kit import face,rotate,window,cream,iron,stone
from mathutils.geometry import tessellate_polygon
from mathutils import Vector
length=hypot(49.21,47.61)
mint='90cfbd'
dark='3b4149'
glass='425463'
roof=15.4
# Flat roof and end walls. The offset near the centre of the plan is retained.
for i,(x,y) in enumerate(plan):
    u,v=plan[(i+1)%len(plan)]
    l=hypot(u-x,v-y)
    prior=set(bm.verts)
    for low,high,c in ((-2,.66,'785247'),(.66,roof,mint)):
        face([(0,0,low),(0,0,high),(l,0,high),(l,0,low)],c)
    for z,b,h,c in ((.66,.25,.13,stone),(15.36,.42,.3,'b0d7c6'),(15.56,.54,.11,dark)):
        bar(l/2,0,z,l+.18,b,h,c)
    if i in (0,1):
        # The two street segments meet at a shallow angle. Follow both planes.
        for j in range(1,round(l/.45)):
            t=l*j/round(l/.45)
            face([(t,.009,3.49),(t,.009,15.2),(t+.012,.009,15.2),(t+.012,.009,3.49)],'76b2a1')
        for j in range(26):
            z=3.55+j*.45
            face([(0,.01,z),(0,.01,z+.012),(l,.01,z+.012),(l,.01,z)],'76b2a1')
    if i in (2,5):
        for j in range(5):
            for t in (l*.31,l*.74):
                if i==5 and j<3 and t>l*.5:continue
                window(t,2.01+2.94*j,1.51,1.43)
    rotate(prior,atan2(v-y,u-x),x,y)
top=[Vector((x,y,roof)) for x,y in plan]
for triangle in tessellate_polygon([top]):
    pts=[top[j] for j in triangle]
    if (pts[1]-pts[0]).cross(pts[2]-pts[0]).z<0:pts.reverse()
    face(pts,'646866')

# Front balcony stacks vary in frame colour, glazing and cladding.
step=length/8
for j in range(8):
    t=(j-3.5)*step
    for k in range(4):
        z=3.63+2.94*k
        for s in (-1,1):
            if (j,s) in ((0,-1),(7,1)):continue
            window(t+s*2.83,z+1.39,1.12 if s>0 else 1.36,1.46)
        frame=(cream,'cac9bc','654e45','ddd8ce')[(k+3*j)%4]
        cladding=('d5d9d3','80505b','b4b1a6','553e3e','dce2db')[(j+2*k)%5]
        if j==7:cladding=('d2d3cb','464452','e0e1dc','72555a')[k]
        if j==5 and k==0:cladding='733b49'
        bar(t,.72,z,3.54,1.56,.15,'887f75')
        bar(t,.7,z+.58,3.39,1.39,1.04,cladding)
        if cladding in ('80505b','733b49','72555a'):
            for q in range(-10,11):
                x=t+q*.155
                face([(x,1.402,z+.11),(x,1.402,z+1.07),(x+.034,1.402,z+1.07),(x+.034,1.402,z+.11)],'623d46')
        bar(t,.69,z+1.91,3.33,1.36,1.65,('546375','465560','75818a')[(k+j)%3])
        for a in range(5):
            bar(t+(a-2)*.829,1.4,z+1.92,.066,.094,1.72,frame)
        for h in (1.11,2.76):bar(t,.72,z+h,3.47,1.51,.092,frame)
        if (j+k)%3==0:bar(t,1.41,z+2.32,3.4,.07,.058,frame)
        if k==3:bar(t,.74,z+2.87,3.6,1.6,.105,dark)
        if (j*7+k)%5==0:
            bar(t-1.96,.29,z+.47,.77,.53,.49,'dad5c6')
            rod((t-2.06,.53,z+.47),(t-2.06,.6,z+.47),.19,'52545a',n=10)
for x in (-32.89,-17.1,0,17.1,32.89):
    rod((x,.2,.17),(x,.2,15.38),.079,'65706d')
# Six shop sections and a recessed timber screen by the glazed awning.
for i,(lo,hi,c) in enumerate(((-33.9,-25,'49464a'),(-25,-8,'ae9b7a'),(-8,2,'746355'),(2,11,'cfcaba'),(11,24,'292c35'),(26,33.9,'32373b'))):
    t=(lo+hi)/2
    w=hi-lo
    bar(t,.37,1.58,w,.8,3.18,'654638')
    bar(t,.81,1.65,w-.14,.13,1.93,glass)
    n=round(w/1.53)
    for j in range(n+1):bar(lo+.05+(w-.1)*j/n,.91,1.66,.074,.115,2.07,cream)
    bar(t,.91,.67,w,.26,.12,cream)
    bar(t,.81,3.03,w,.49,.73,c)
    bar(t,.8,3.46,w,1.6,.115,dark)
    if i==3:t=10.66
    bar(t,.98,1.3,1.95,.18,2.63,cream)
    for s in (-1,1):
        bar(t+s*.454,1.11,1.3,.855,.12,2.46,glass)
        bar(t+s*.115,1.23,1.15,.048,.11,.44,'b19765')
# Deep fascia and dark bands above the arcade.
for t in (-28,-15,6,16,30):
    for k in (-1,1):
        bar(t+k*1.14,1.12,2.77,.31,.16,.08,'d9d4bb')
for j in range(8):bar(2.07+j*.166,1.03,1.37,.102,.15,2.65,'885940')
for j in range(12):
    def arch(a,d):return (10.66+1.79*cos(a),d,2.54+.71*sin(a))
    p,q=j*pi/12,(j+1)*pi/12
    pts=[arch(p,.95),arch(p,2.43),arch(q,2.43),arch(q,.95)]
    face(pts,'385c95')
    face(pts[::-1],'304670')
    if j%3==0:rod(arch(p,.95),arch(p,2.43),.029,dark,n=5)
    rod(arch(p,2.43),arch(q,2.43),.034,dark,n=6)

# Courtyard layout inferred from the four equal stairwell sections.
rear=plan[3]
prior=set(bm.verts)
for i in range(4):
    t=(2*i+1)*step
    for j in range(5):
        z=1.94+2.94*j
        if j:window(t,z-.46,1.43,1.71)
        for s in (-1,1):
            for dx in (3.17,6.42):window(t+dx*s,z,1.59 if dx<5 else 1.88,1.47)
    bar(t,.14,1.34,1.91,.37,2.68,stone)
    bar(t,.38,1.21,1.55,.18,2.43,dark)
    bar(t-.43,.49,1.21,.067,.12,.58,cream)
    bar(t,.82,2.8,3.26,1.84,.17,stone)
    bar(t,-5,roof+.51,2.12,1.3,1.14,stone)
    bar(t,-5,roof+1.15,2.45,1.55,.14,iron)
rotate(prior,pi,*rear)
finish('squareFourHouse','building')
for x in (-28,-22,-12,-6,0,6,9,16,19,25,31):
    rod((x,5.43,-.44),(x,5.43,.68),.113,iron,n=10)
    for z in (.52,.61):rod((x,5.43,z),(x,5.43,z+.029),.121,'cabd98',n=10)
for x in (8.96,12.36):
    rod((x,2.29,-.17),(x,2.29,2.73),.052,dark)
for x in (4.11,4.52,4.93,5.34):
    rod((x,1.47,.54),(x,2.38,.05),.031,stone)
    rod((x,1.47,.54),(x,1.47,.02),.031,stone)
for x in (1.47,2.38):bar(4.72,x,.06,1.48,.065,.09,stone)
finish('squareFourSite','site')
export('square-four-107843246.blend','squareFourKit')
