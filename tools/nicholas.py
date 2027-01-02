"""St Nicholas, Mlynova 10. Survey photos 2009–21. Local +X points to the altar."""
from math import atan2,cos,sin,pi,hypot
import json
from mesh_kit import bar,bm,rod
from square_kit import face,rotate
from site_export import root,scene,finish,export

osm='95929666'
scene['osm']=osm
data=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
p=[tuple(map(float,s.split(','))) for s in next(r[1] for r in data if len(r)>4 and r[4]==int(osm))[1:].split()]
X,Z=p[0]
cx,cz=[sum(values)/4 for values in zip(*p[:4])]
a=atan2(Z-p[3][1],p[3][0]-X)
W=hypot(X-p[3][0],Z-p[3][1])/2
B=hypot(X-p[1][0],Z-p[1][1])/2
wall,trim,base='f3eee4','fffaf1','807d83'
zinc,seam,gold='929fa6','62747c','edb638'
dark='343333'

def centered():
    rotate(set(),a,cx-X,Z-cz)

def roof(x,y,w,b,z,rise):
    # Hipped zinc roof, with raised seams carried to the hip lines.
    bar(x,y,z,w*2,b*2,.13,seam)
    dx=w-b
    for s in (-1,1):
        q=[(x-w,y+s*b,z),(x+w,y+s*b,z),(x+dx,y,z+rise),(x-dx,y,z+rise)]
        face(q if s<0 else q[::-1],zinc)
        tri=[(x+s*w,y-b,z),(x+s*w,y+b,z),(x+s*dx,y,z+rise)]
        face(tri if s>0 else tri[::-1],zinc)
        for t in (-1,1):rod((x+s*w,y+t*b,z),tri[2],.062,seam,n=5)
        for j in range(1,24):
            u=w*(j/12-1)
            k=min(b,w-abs(u))
            rod((x+u,y+s*b,z),(x+u,y+s*(b-k),z+rise*k/b),.023,seam,n=4)
    rod((x-dx,y,z+rise),(x+dx,y,z+rise),.072,seam)

def arch(t,y,z,r,c):
    for j in range(16):
        def pt(i):return (t+r*cos(i*pi/16),y,z+r*sin(i*pi/16))
        face([pt(j),(t,y,z),pt(j+1)],c)

def window(t):
    arch(t,.072,4.76,1.08,'c6c4bd')
    arch(t,.082,4.66,1.04,trim)
    bar(t,.073,3.24,2.1,.043,2.91,trim)
    arch(t,.129,3.94,.76,'374450')
    bar(t,.11,2.78,1.52,.05,2.34,'374450')
    for s in (-1,1):
        bar(t+s*.81,.162,2.8,.112,.12,2.46,wall)
        for x in (.31,.61):
            rod((t,.174,3.92),(t+s*x,.174,3.92+(.76**2-x*x)**.5),.033,trim,n=4)
    for x in (-.48,0,.48):bar(t+x,.17,2.81,.056,.09,2.34,trim)
    for z in (1.69,2.38,3.19,3.93):bar(t,.165,z,1.53,.1,.075,trim)
    for j in range(7):bar(t+(j-3)*.212,.237,2.64,.019,.02,1.88,dark)
    bar(t,.18,1.57,1.92,.41,.13,seam)

def entrance(t,low):
    c=seam if low else gold
    bar(t,.13,1.53,1.96,.29,3.04,'493022')
    for s in (-1,1):
        for j in range(3):bar(t+s*.46,.293,.61+j*.84,.78,.062,.69,'73503a')
        bar(t+s*.13,.37,1.49,.05,.1,.32,gold)
        rod((t+s*1.18,.03,2.36),(t+s*1.18,1.03,3.12),.043,c,n=6)
        rod((t+s*1.18,.1,3.13),(t+s*1.18,.1,2.26),.046,c)
    for j in range(16):
        def pt(i,d):
            u=i/8-1
            return t+u*1.43,d,3.06+(.54 if low else .85)*(1-abs(u))**1.5
        face([pt(j,0),pt(j+1,0),pt(j+1,1.29),pt(j,1.29)],c)
        rod(pt(j,1.29),pt(j+1,1.29),.052,c,n=6)
        x,y,z=pt(j+.5,1.29)
        for side in (-1,1):rod((x,y,z-.19),(x+side*.09,y,z),.018,gold,n=4)
    if low:
        for s in (-1,1):
            bar(t+s*1.33,.16,2.08,.46,.39,4.15,trim)
            bar(t+s*1.33,.225,4.08,.69,.52,.17,trim)
        bar(t,.2,4.25,3.61,.53,.19,trim)
        for j in range(24):
            def top(i):
                q=i/12-1
                return t+2.21*q,.19,4.32+1.12*(1+cos(pi*q))/2
            x,_,z=top(j)
            u,_,v=top(j+1)
            face([(x,.19,4.3),(x,.19,z),(u,.19,v),(u,.19,4.3)],trim)
            rod(top(j),top(j+1),.093,wall,n=5)
    else:
        bar(t,.33,4.49,.28,.27,.39,'ebd3a0')
        rod((t,.33,4.68),(t,.33,4.92),.27,dark,.027,6)
        bar(t,.16,4.48,.06,.36,.069,dark)

def cupola(y,z,k):
    x=W-1.09
    def point(v):return (x,y,z+v*k)
    for lo,hi,r,c in [(-.16,1.67,.66,wall),(.07,.25,.76,trim),(1.41,1.56,.74,trim),(1.56,1.69,.82,gold)]:
        rod(point(lo),point(hi),r*k,c,n=20)
    rings=[(.69,1.69),(.86,1.92),(.9,2.19),(.84,2.41),(.68,2.65),(.32,2.97),(.12,3.29),(.047,3.57)]
    for (r,h),(R,H) in zip(rings,rings[1:]):
        for j in range(24):
            def pt(i,r,h):return x+k*r*cos(i*pi/12),y+k*r*sin(i*pi/12),z+k*h
            face([pt(j,r,h),pt(j+1,r,h),pt(j+1,R,H),pt(j,R,H)],['dca126','f6c750','efb943'][j%3])
    rod(point(3.43),point(5.16),.046*k,gold,n=6)
    for h,b in [(4.52,.57),(4.87,.28)]:
        bar(x,y,z+h*k,.085*k,2*b*k,.092*k,gold)
    for s in (-1,1):
        rod((x,y+s*.42*k,z+4.49*k),point(4.09),.023*k,gold,n=4)
        rod((x,y+s*.51*k,z+4.41*k),(x,y+s*.51*k,z+4.65*k),.029*k,gold,n=5)

bar(0,0,-.32,W*2,B*2,2.64,base)
bar(0,0,1.01,2*W+.32,2*B+.32,.16,'615e62')
bar(0,0,1.13,2*W+.23,2*B+.23,.11,'a8a2a3')
for y,b,h in [(-2.39,B-2.39,7.02),(B-2.39,2.39,5.6)]:
    bar(0,y,(h+1.13)/2,2*W,b*2,h-1.13,wall)
    for j in range(3):bar(0,y,h-.31+j*.132,2*W+.2+j*.21,b*2+.2+j*.21,.119,trim)
    roof(0,y,W+.44,b+.38,h+.09,1.63 if y<0 else .92)
for i,(angle,x,y) in enumerate([(pi/2,-W,0),(pi,0,-B),(-pi/2,W,0),(0,0,B)]):
    prev=set(bm.verts)
    if i==0:
        entrance(-4.11,False)
        entrance(5.23,True)
        # The central bay rises between the two door surrounds.
        bar(-.68,.125,3.21,4.22,.28,4.11,wall)
        for j in range(3):bar(-.68,.153+j*.067,5.19+j*.105,4.32+j*.18,.41+j*.086,.109,trim)
        face([(-3.12,.62,5.48),(1.76,.62,5.48),(1.76,-.07,5.81),(-3.12,-.07,5.81)],zinc)
    if i==1:
        for t in (-3.82,-.82,4.49):window(t)
        for t in (-6.89,1.86,7.47):bar(t,.06,3.96,.72,.24,5.68,trim)
    if i==2:
        # Raised altar end and stepped pediment below the central drum.
        bar(2.39,-1.02,4.72,10.64,2.14,7.17,wall)
        for y in (2.37,4.77,-.03):
            bar(y,.085,5.9,1.24,.091,1.85,'dedbd4')
            arch(y,.136,6.82,.62,'dedbd4')
            bar(y,.148,5.94,1.05,.05,1.76,trim)
        for t in (-6.21,-4.13):bar(t,.13,3.18,.49,.32,4.19,trim)
        for j in range(2):
            lo=8.24+j*1.29
            width=3.36-j*1.12
            bar(2.39,-1.02,lo-.52,2*width,2.24,1.23,wall)
            face([(2.39-width,.104,lo),(2.39,.104,lo+1.21),(2.39+width,.104,lo)],trim)
            face([(2.39+width,-2.14,lo),(2.39,-2.14,lo+1.21),(2.39-width,-2.14,lo)],trim)
            for s in (-1,1):
                u=2.39+s*width
                face([(u,-2.4,lo),(u,.33,lo),(2.39,.33,lo+1.21),(2.39,-2.4,lo+1.21)],zinc)
                rod((u,.33,lo),(2.39,.33,lo+1.21),.085,seam)
        bar(2.39,-1.03,10.3,1.93,2.16,.83,trim)
    if i==3:
        for t in (-6.9,-2.33,2.33,6.9):bar(t,.075,3.27,.41,.21,4.25,trim)
    if i in (1,3):
        for t in (-7.37,7.37):
            rod((t,.28,.35),(t,.28,7 if i==1 else 5.61),.086,seam,n=8)
            rod((t,.28,.35),(t,.61,.18),.086,seam,n=8)
    rotate(prev,angle,x,y)
for y,z,k in [(-2.39,10.65,1),(-6.48,8.26,.91),(1.7,8.26,.91)]:cupola(y,z,k)
centered()
finish('nicholasHouse','building')
for j in range(27):
    bar(-W-1.74,(j-13)*.56,.03,3.53,.55,.067,'ac7763' if j%3 else 'a36e60')
for t in (-4.11,5.23):bar(-W-.45,t,.084,.92,2.32,.16,'b2a898')
for j in range(28):
    bar((j-13.5)*.57,-B-.29,.028,.56,.58,.062,'a97763')
for y in (-B-1.16,B+1.2):
    for j in range(16):
        x=-5.7+j*.71
        rod((x,y,0),(x,y,.29+j%4*.048),.39,'6a7947',.22,n=7)
        for d in (-.16,.15):rod((x+d,y,.26),(x+d,y,.4+j%4*.05),.072,'c49842',.126,n=5)
# Green twin lantern on the south lawn, seen in the 2009 view.
green='365c44'
y=-B-2.46
x=2.61
rod((x,y,-.17),(x,y,.45),.189,green,.116)
rod((x,y,.39),(x,y,4.54),.074,green,.047)
bar(x,y,3.63,1.36,.068,.071,green)
for side in (-1,1):
    u=x+side*.62
    rod((x,y,3.05),(u,y,3.65),.034,green)
    rod((u,y,3.63),(u,y,4.21),.155,'f4e3b2',.249,6)
    for j in range(6):
        c,s=cos(j*pi/3),sin(j*pi/3)
        rod((u+.155*c,y+.155*s,3.63),(u+.25*c,y+.25*s,4.21),.023,green,n=4)
    rod((u,y,4.21),(u,y,4.46),.348,green,.063,6)
    rod((u,y,4.43),(u,y,4.59),.046,green,n=5)
for t in (-5.53,-3.96,-2.36,2.1,4.03,5.72):
    for j in range(5):
        u=t+.34*cos(j*2*pi/5)
        v=B+1.92+.34*sin(j*2*pi/5)
        rod((u,v,.01),(u,v,.54+.093*j),.49,'527349' if j%2 else '476b44',.21,n=6)
centered()
finish('nicholasSite','site')
export('nicholas-95929666.blend','nicholasKit',layout=True)
