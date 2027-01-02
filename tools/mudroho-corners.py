"""Square frontages. Coordinates in metres relative to the first footprint node."""
import json,sys
from math import hypot,atan2,pi,sin,cos
from mesh_kit import bm,bar,rod
from square_kit import face,rotate
from site_export import root,scene,finish,export

osm=sys.argv[1]
scene['osm']=osm
corner=osm=='96712815'
assert corner or osm=='96712880'
key='square16' if corner else 'square18'
h=12.95 if corner else 9.95
rows=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
path=next(r[1] for r in rows if len(r)>4 and r[4]==int(osm))
p=[tuple(map(float,s.split(','))) for s in path[1:].split()]
X,Z=p[0]
white,iron,stone='eee8dc','494748','726c63'
def edge(i):
    (x,z),(u,v)=p[i-1:i+1]
    if corner:x,z,u,v=u,v,x,z
    return hypot(u-x,v-z),atan2(z-v,u-x),x-X,Z-z

def window(t,z,w,frame):
    bar(t,.08,z,w+.19,.18,1.94,frame)
    bar(t,.19,z,w,.071,1.76,'526772')
    bar(t,.24,z,.061,.071,1.78,frame)
    bar(t,.24,z+.46,w,.071,.066,frame)
    bar(t,.15,z-.99,w+.36,.4,.095,white)
    bar(t,.13,z+1.02,w+.32,.31,.11,'b8a78d')

def arch(t,entry):
    r,y=1.28,2.14
    base=.05 if entry else .62
    face([(t-r,.15,base),(t-r,.15,y)]+[(t-r*cos(a*pi/16),.15,y+r*sin(a*pi/16)) for a in range(1,17)]+[(t+r,.15,base)],'405759')
    for s in (-1,1):
        bar(t+s*(r+.09),.21,(base+y)/2,.23,.47,y-base,white)
        bar(t+s*r,.26,y,.46,.54,.17,white)
    for k in range(16):
        a=(k+.5)*pi/16
        bar(t-1.37*cos(a),.21,y+1.37*sin(a),.231,.43,.279,white, a)
    for k in (-1,0,1):
        bar(t+.63*k,.24,(base+y)/2,.057,.12,y-base,white)
    bar(t,.24,y,2*r,.12,.08,white)
    if entry:
        for s in (-1,1):bar(t+s*.13,.36,1.05,.05,.07,.45,'b89c65')
    if not entry:bar(t,.21,base,2.93,.48,.13,white)
    for k in range(1,8):
        a=k*pi/8
        rod((t,.24,y),(t+r*cos(a),.24,y+r*sin(a)),.021,white)

for i in range(1,len(p)):
    prior=set(bm.verts)
    l,a,x,y=edge(i)
    wall='c7b49b' if corner else ('ece2cb' if i in (1,2) else 'e1b976')
    face([(0,0,-2),(0,0,h+.37),(l,0,h+.37),(l,0,-2)],wall)
    bar(l/2,0,-.62,l,.12,2.36,stone)
    bar(l/2,.12,h+.25,l+.45,.2,.2,iron)
    bar(l/2,.34,h+.18,l+.22,.14,.125,'73716c')
    count=max(1,round(l/(3.2+int(osm)%7*.18)))
    for k in range(count):
        t=(k+.5)*l/count
        for level in range(4 if corner else 3):
            if corner:
                if level and ((i==3 and k in (1,4,7,10,12)) or (i==5 and k in (1,3,6,9,11,14,16)) or (i==6 and k in (1,4))):continue
                if not level and i==3 and k in (2,6):continue
                if not level and i==5 and k in (0,1,2,6,7,8,13,14,15):
                    arch(t,k in (1,7,14))
                    continue
            else:
                if not level and ((i==3 and abs(t-l/2)<3.55) or (i==4 and t>17) or (i==1 and k==count//2)):continue
                if level and i==3 and abs(t-l/2)<3.55:continue
            window(t,2.04 if level==0 else 5.41+3*(level-1),1.37 if corner else 1.48,white if (k+level)%7 else '937a64')
    if (corner and i in (4,5,6)) or (not corner and i in (1,2,7)):
        for b in range(round(l/.85)):
            bar(.41+.85*b,.3,h-.14,.22,.71,.29,white)
        bar(l/2,.24,h+.06,l+.64,.82,.16,white)
        for z in (.52,.97):bar(l/2,-.12,h+z,l,.052,.049,iron)
        for j in range(round(l/.38)):bar(.19+.38*j,-.12,h+.65,.032,.039,.71,iron)
    if (corner and i==5) or (not corner and i==1):
        for t in (1.14,l-1.14):
            rod((t,.29,.45),(t,.29,h-.82),.076,'777977')
            rod((t,.29,h-.82),(t,.68,h-.24),.076,'777977')
            rod((t,.29,.45),(t,.49,.28),.076,'777977')
            for j in range(1,int(h),3):bar(t,.21,j,.19,.36,.065,iron)
        if corner:
            for k in (0,2,6,8,13,15):
                t=(k+.5)*l/count
                for j in range(5):
                    x0=t+(j-2)*.49
                    for s in (-1,1):
                        rod((x0-s*.24,.32,.71),(x0+s*.24,.32,1.39),.014,iron,n=5)
                        rod((x0+s*.24,.32,1.39),(x0-s*.24,.32,2.07),.014,iron,n=5)
        else:
            for k in range(1,count):
                t=k*l/count
                for s in (-1,1):bar(t+s*.29,.046,6.65,.083,.12,5.25,white)
                for z in (4.06,9.24):bar(t,.046,z,.64,.12,.08,white)
    rotate(prior,a,x,y)

verts,polys,slope,tone=json.loads((root/'maps/roof-data.js').read_text().split('=',1)[1].splitlines()[0].rstrip(';'))[osm]
roof=[(x-X,Z-z,h+.37+r*slope) for x,z,r in verts]
for poly in polys:
    face([roof[k] for k in reversed(poly)],tone)
    for u,v in zip(poly,poly[1:]+poly[:1]):
        if u<v and max(verts[u][2],verts[v][2])>0:rod(roof[u],roof[v],.074,iron)
finish(key+'House','building')

if corner:
    # Three approaches to the arch groups. Preserve the existing garden and ATM.
    l,a,x,y=edge(5)
    prior=set(bm.verts)
    for k in (1,7,14):
        t=(k+.5)*l/17
        for j in range(7):bar(t,.41+.81*j,.012,2.56,.795,.061,'aa9f90')
        for side in (-1,1):
            bar(t+side*1.31,2.83,.04,.11,5.63,.127,'92897d')
    rotate(prior,a,x,y)
else:
    # Blue courtyard railings. Keep a wide central opening.
    l,a,x,y=edge(1)
    prior=set(bm.verts)
    for lo,hi in [(1.2,l/2-2.6),(l/2+2.6,l-1.2)]:
        for z in (.25,1.59,2.74):bar((lo+hi)/2,4.35,z,hi-lo,.077,.068,'355d7d')
        for j in range(4):bar(lo+(hi-lo)*j/3,4.35,1.43,.098,.098,3.04,'396281')
        for j in range(int((hi-lo)/.18)):bar(lo+.13+.18*j,4.35,1.44,.028,.034,2.61,'537999')
    for k in range(9):bar(l/2,.36+k*.72,.017,3.12,.71,.063,'9b948b')
    rotate(prior,a,x,y)
finish(key+'Site','site')
export(f'{key}-{osm}.blend',key+'Kit')
