"""House 5, Torhova Square. Local +Y faces the square, in metres."""
import json
from math import atan2, cos, sin, pi, hypot
from mesh_kit import bm,slot_for,bar,rod
from site_export import root,scene,finish,export

scene['osm']='146485666'
a=atan2(14.61,-15)
def local(x,z):
    return ((x-644.41)*cos(a)+(z-37.995)*sin(a),(x-644.41)*sin(a)-(z-37.995)*cos(a))
verts,faces,slope,tone=json.loads((root/'maps/roof-data.js').read_text().split('=',1)[1])[scene['osm']]
rows=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
path=next(r[1] for r in rows if len(r)>4 and r[4]==146485666)
plan=[local(*map(float,s.split(','))) for s in path[1:].split()[:-1]]
from square_kit import face,rotate,window,iron
white='f3eee1'
blue='629bd1'
dark='34333b'
base='51494a'
width=hypot(15,14.61)
m=width/2
def disc(x,y,z,r,c):
    rod((x,y,z),(x,y+.095,z),r,c,n=16)
def hoop(x,y,z,w,h,c):
    def point(q):return (x+w*cos(q),y,z+h*sin(q))
    for j in range(10):rod(point(j*pi/5),point((j+1)*pi/5),.021,c,n=5)
for i,(x,y) in enumerate(plan):
    u,v=plan[(i+1)%len(plan)]
    l=hypot(u-x,v-y)
    prior=set(bm.verts)
    for low,high,c in ((-2,.59,base),(.59,8.73,blue if i==1 else 'cec6b6')):
        face([(0,0,low),(0,0,high),(l,0,high),(l,0,low)],c)
    for h,w,d in ((.62,.16,.12),(3.96,.21,.13),(8.44,.36,.15),(8.68,.64,.22)):
        bar(l/2,.016,h,l+.12,w,d,white)
    if i!=1:
        n=max(1,int(l/3.15))
        for j in range(n):
            t=l*(j+.5)/n
            for z in (2,6.12):
                if i==0 and j==n-2 and z==2:
                    bar(t,.12,1.42,1.6,.24,2.88,dark)
                    bar(t,.74,3.06,2.52,1.6,.17,iron)
                    for s in (-1,1):rod((t+s*1.1,.12,2.14),(t+s*1.1,1.42,2.97),.042,iron)
                else:
                    window(t,z,1.39,2.02)
                    bar(t,.16,z+1.23,1.89,.34,.15,white)
        if l>6:rod((.27,.14,.12),(.27,.14,8.6),.084,'766f66')
    rotate(prior,atan2(v-y,u-x),x,y)
for indices in faces:
    f=bm.faces.new([bm.verts.new((*local(*verts[i][:2]),8.76+verts[i][2]*slope)) for i in indices])
    f.normal_update()
    if f.normal.z<0:f.normal_flip()
    f.material_index=slot_for(tone)
# The paired piers frame the centre bay and carry a small rooftop grille.
for x in (-m+.36,-2.46,2.46,m-.36):
    middle=abs(x)<3
    w=2.24 if middle else .68
    bar(x,.14,4.8,w,.38,8.53,white)
    bar(x,.23,9.12,w+.17,.52,.86,white)
    for s in (-1,1) if middle else (0,):
        disc(x+w*.35*s,.43,9.5,.32,white)
        disc(x+w*.35*s,.535,9.5,.17,'ded9cd')
    if middle:
        bar(x,.37,8.33,.89,.16,1.45,blue)
        disc(x,.35,7.63,.442,blue)
        bar(x,.46,8.06,.39,.2,.96,white)
        for z in (4.11,4.61,7.37,8.91):bar(x,.41,z,2.37,.23,.145,white)
        for s in (-1,1):
            for j in range(4):bar(x+s*.87,.42,4.34+j*.22,.48,.23,.17,'dedbd1')
for z in (8.89,9.38):bar(0,.29,z,3.18,.074,.061,iron)
for j in range(-3,4):hoop(j*.44,.3,9.14,.229,.338,iron)
for s in (-1,1):
    for j in range(15):
        x=s*(3.87+.424*j)
        p=[(x-.207,.265,8.42),(x,.265,8.02),(x+.207,.265,8.42)]
        face(p[::-1],white)
        disc(x,.185,7.99,.062,white)
    bar(s*6.79,.23,4.66,6.15,.42,.18,white)
    for j in range(8):bar(s*(4.08+.773*j),.18,4.49,.22,.38,.31,white)
    for j in range(3):
        x=s*(4.86+j*1.92)
        bar(x,.18,6.13,1.98,.32,2.81,white)
        bar(x,.41,7.54,2.01,.31,.23,white)
for x in (0,-2.46,2.46,-4.86,-6.78,-8.7,4.86,6.78,8.7):
    prior=set(bm.verts)
    window(x,6.11,1.26 if abs(x)==2.46 else 1.41,2.09)
    for vert in set(bm.verts)-prior:vert.co.y+=.49 if abs(x)==2.46 else .34
# Balcony with linked iron rings, side returns and brackets.
x=-6.78
bar(x,.79,4.46,3.32,1.63,.16,iron)
for j in range(-4,5):hoop(x+.345*j,1.56,4.99,.185,.347,iron)
for h in (4.62,5.37):
    bar(x,1.56,h,3.18,.08,.063,iron)
    for s in (-1,1):bar(x+s*1.57,.82,h,.07,1.48,.06,iron)
for j in range(10):bar(x-1.56+.347*j,1.56,4.99,.036,.045,.84,iron)
for s in (-1,1):
    rod((x+s*1.21,.2,3.86),(x+s*1.21,1.37,4.42),.053,iron)
    for j in range(5):bar(x+s*1.57,.42+j*.23,4.99,.04,.05,.79,iron)
for x in (8.65,4.91):
    bar(x,.21,1.96,1.96,.39,2.98,white)
    for s in (-1,1):
        bar(x+s*.39,.44,1.86,.75,.13,2.43,'305d8a')
        for z in (.86,2.81):bar(x+s*.39,.526,z,.71,.075,.09,'23476b')
for x in (m-3.68,2.46,5.22-m):
    bar(x,.32,1.69,1.86,.42,3.31,white)
    bar(x,.57,1.59,1.51,.19,3.05,'303443')
    bar(x+.46,.69,1.48,.053,.1,.36,'c1aa84')
    bar(x,.68,2.71,1.54,.085,.064,iron)
bar(2.46,.79,3.55,2.41,1.6,.13,'343e59')
for x in (-9.05,-7.16,-3.04,-.99,.84):
    bar(x,.15,1.85,1.96,.37,2.88,white)
    bar(x,.39,1.78,1.55,.14,2.37,'3b4352')
    bar(x,.49,.97,1.53,.1,.61,'804244')
    for s in (-1,1):disc(x+s*.37,.56,.98,.18,'c55d51')
for x,w in ((-8.05,3.84),(-5.22,1.77),(-1.22,5.84)):
    bar(x,.49,3.47,w,.35,.61,'a45154')
for x,z in ((-5.8,7.56),(-1.06,7.54),(3.79,7.56),(0,4.11),(8.42,4.13)):
    bar(x,.51,z,.84,.42,.55,'bcb8ae')
    disc(x-.08,.74,z,.216,'514f4b')
    for j in range(-2,3):bar(x-.08,.85,z+.072*j,.37,.036,.02,white)
# Facade service pipes, AC grilles and the flag bracket above the shop.
for x in (-2.46,2.46):
    rod((x+.99,.489,3.91),(x+.99,.489,7.34),.043,'32597a',n=6)
    for h in (4.72,6.88):bar(x+.99,.51,h,.138,.08,.046,white)
for x,z in ((-5.8,7.56),(-1.06,7.54),(3.79,7.56),(0,4.11),(8.42,4.13)):
    for j in range(-2,3):bar(x-.08,.846,z+.069*j,.33,.027,.02,'c7c4be')
    for s in (-1,1):bar(x+s*.29,.44,z-.31,.05,.79,.07,iron)
rod((-2.46,.56,3.82),(-1.8,1.83,5.35),.032,iron,n=5)
finish('squareFiveHouse','building')

# Open courtyard passage. Gate piers follow the gap to the adjacent ochre house.
for s in (-1,1):
    x=-15.55+s*2.86
    bar(x,-.34,1.41,.63,.74,3.25,'814940')
    bar(x,-.34,3.07,.82,.95,.18,white)
    for j in range(3):
        t=x+s*(.64+.65*j)
        h=2.06-.62*j
        bar(t,-.34,(h-.51)/2,.65,.45,h+.51,'93544b')
        bar(t,-.34,h,.69,.56,.11,white)
        bar(t+s*.31,-.34,h-.34,.084,.5,.75,white)
        for k in (-1,0,1):bar(t+k*.205,-.34,h+.45,.036,.045,.93,iron)
        bar(t,-.34,h+.69,.66,.05,.058,iron)
    for j in range(7):bar(x,-.34,.27+j*.37,.67,.78,.045,'d0bfa9')
    for j in range(10):bar(x-s*.31,-.45-j*.26,1.31,.05,.05,2.8,iron)
    for h in (.28,1.57,2.58):bar(x-s*.31,-1.62,h,.065,2.53,.075,iron)
for j in range(18):
    def arch(k,h):
        t=(k-9)/3
        return (-15.55+t,-.34,h+.86-.095*t*t)
    for z in (3.09,3.48):rod(arch(j,z),arch(j+1,z),.059,iron)
    rod(arch(j,3.09),arch(j,3.48),.032,iron)
for x in (-8.01,.18,5.25):
    bar(x,4.24,-.05,1.31,.98,.36,'564538')
    for s in (-1,1):bar(x+s*.65,4.24,.088,.12,1.13,.25,'d5cdba')
# Pollarded centre tree and whitewashed base in the Commons photograph.
rod((.18,4.24,-.41),(.18,4.24,1.12),.205,'e3ded2',r2=.17)
rod((.18,4.24,1.11),(.16,4.21,3.54),.17,'635144',r2=.122)
for u,v,z in ((-.86,.2,4.35),(.89,.22,4.28),(.11,-.68,4.53)):
    rod((.16,4.21,2.72),(.18+u,4.24+v,z),.136,'5b4b42',r2=.094)
for x in (-8.01,.18,5.25):
    for s in (-1,1):
        for k in (-1,0,1):bar(x+.402*k,4.24+s*.49,.084,.39,.116,.22,'d5cdba')
finish('squareFiveYard','site')
export('square-five-146485666.blend','squareFiveKit')
