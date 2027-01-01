"""One independent Blender file per lot, one browser asset per house."""
import json,sys
from math import hypot,atan2,cos,sin
from mesh_kit import bm,bar,rod
from square_kit import face,rotate
from site_export import root,scene,finish,export
spec=json.loads((root/'maps/sholom-row.js').read_text().split('const sholomRow=')[1].split('\nfunction')[0])
osm=sys.argv[1]
scene['osm']=osm
n,i,j,h,levels,wall,roof,door,d,fence=spec[osm]
key='sholomRow'+str(n)
rows=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
path=next(r[1] for r in rows if len(r)>4 and r[4]==int(osm))
p=[tuple(map(float,s.split(','))) for s in path[1:].split()[:-1]]
x,z=p[i]
u,v=p[j]
a=atan2(v-z,u-x)
plan=[((u-x)*cos(a)+(v-z)*sin(a),(u-x)*sin(a)-(v-z)*cos(a)) for u,v in p]
L=hypot(u-x,v-z)
D=-sum(y for x,y in plan)/2
assert D>5
trim='eeeae1'
glass,stone,cream='354c55','86796a','f6eddb'
if n==8:glass='74888e'
def pane(t,z,w=1.38,H=1.53,y=0,c=trim,bays=2):
    bar(t,y+.064,z,w+.14,.145,H+.16,c)
    bar(t,y+.149,z,w,.071,H,glass)
    for k in range(1,bays):bar(t+w*(k/bays-.5),y+.21,z,.066,.056,H,c)
    bar(t,y+.21,z+H*.23,w,.065,.064,c)
    bar(t,y+.128,z-H/2-.093,w+.26,.33,.083,c)

def historic(l,front):
    # White masonry bands and stepped cornice of No 8
    for z,b in [(3.97,.14),(4.13,.09),(7.81,.18)]:
        bar(l/2,.095,z,l,.39,b,cream)
    for k in range(round(l/.39)):
        t=(k+.5)*l/round(l/.39)
        bar(t,.125,7.53,.21,.31,.42,cream)
        bar(t,.093,7.25,.126,.22,.16,cream)
        bar(t,.121,3.8,.17,.27,.15,cream)
    for t in (.33,l-.33):
        for j in range(10):bar(t,.09,.65+j*.34,.68,.26,.27,cream)
        for s in (-1,1):bar(t+s*.21,.11,5.92,.17,.31,3.31,cream)
    count=6 if front else 5
    for b in range(count):
        t=l*(b+.5)/count
        for floor in range(2):
            z=2.15+floor*3.76
            if front and not floor and abs(t-door)<1:continue
            pane(t,z,1.33,1.99,c='a69881' if floor else 'd5d0bc')
            for side in (-1,1):bar(t+side*.78,.081,z,.16,.22,2.14,cream)
            bar(t,.11,z+1.14,1.74,.26,.24,cream)
            face([(t-.87,.19,z+1.25),(t,.19,z+1.46),(t+.87,.19,z+1.25)],cream)
            for s in (-1,1):bar(t+s*.74,.08,z-1.36,.1,.18,.43,cream)
            bar(t,.08,z-1.58,1.58,.18,.09,cream)

for k,(u,v) in enumerate(plan):
    x,y=plan[(k+1)%4]
    l=hypot(u-x,v-y)
    prior=set(bm.verts)
    face([(0,0,-2),(0,0,h),(l,0,h),(l,0,-2)],wall)
    bar(l/2,0,-.64,l,.14,2.37,stone)
    bar(l/2,0,h-.097,l+.19,.36,.19,roof)
    front=k==3 if n!=7 else k==1
    if n==8 and k!=1:historic(l,front)
    elif not front:
        for b in range(round(l/3.6)):
            for floor in range(levels):pane(l*(b+.5)/round(l/3.6),1.85+floor*3.76,1.18)
    elif n==6:
        for j in range(24):bar(l/2,.015,.59+j*.115,l,.039,.012,'c5866b')
        for t in (1.66,4.78,8.52,12.58):pane(t,1.95,1.27,1.62,c=trim if t<6 else '5d6260')
        bar(door,.61,2.76,3.58,1.47,.16,'756c66')
        bar(door+1.27,.47,1.37,1.03,.96,2.77,'985842')
    elif n==7:
        bar(3.43,.34,1.55,6.74,.76,3.54,wall)
        for t,y0 in [(3.4,.74),(10.2,0),(13,0)]:
            pane(t,1.9,1.34,1.65,y0)
            bar(t,y0+.11,2.91,1.89,.28,.18,'477fb3')
        face([(0,.91,3.38),(3.4,-1.7,4.99),(6.9,.91,3.38)],roof)
        for t in [0,6.9]:face([(t,.91,3.38),(3.4,-1.7,4.99),(t,-2,3.38)],roof)
        bar(door,.51,2.63,2.08,1.22,.13,roof)
    else:
        pane(6.78,1.81,1.46,1.51,c='799a89')
        bar(3.72,.1,1.42,.84,.24,2.85,'9b583d')
        for j in range(22):bar(6.55,.026,.55+j*.12,4.97,.032,.011,'c08666')
    rotate(prior,atan2(v-y,u-x),x,y)
rise={6:2.1,7:2.49,8:1.75,10:1.77}[n]
P,Q=(L*.29,-D/2,h+rise),(L*.71,-D/2,h+rise)
A,B,C,E=(-.25,.33,h),(L+.25,.33,h),(L+.25,-D-.24,h),(-.25,-D-.24,h)
for poly in [[B,A,P,Q],[C,B,Q],[E,C,Q,P],[A,E,P]]:face(poly,roof)
rod(P,Q,.078,roof)
bar(L*.54,-D*.48,h+rise,.56,.63,1.55,'875a4b')
bar(L*.54,-D*.48,h+rise+.76,.69,.76,.14,'5a4f49')
bar(door,.16,1.29,1.46,.34,2.65,'35688a' if n==7 else '56382c')
bar(door,.36,1.86,1.08,.06,1.15,glass)
bar(door-.49,.4,1.13,.06,.09,.33,'b39968')
if n in (8,10):
    bar(door,.65,2.87,2.42,1.49,.12,roof)
    for s in (-1,1):rod((door+s,.16,2.29),(door+s,1.21,2.86),.036,'48403c')
finish(key+'House','building')
if d:
    for lo,hi in [(0,door-1.11),(door+1.11,L)]:
        w=hi-lo
        height={6:1.27,7:1.87,8:1.42}[n]
        bays=max(1,round(w/2.5))
        for k in range(bays+1):
            t=lo+w*k/bays
            bar(t,d,height/2,.12,.15,height+.15,trim if n==6 else fence)
        for z in (.19,height-.1):bar((lo+hi)/2,d,z,w,.078,.073,fence)
        pitch={6:.29,7:.155,8:.17}[n]
        for j in range(round(w/pitch)):
            t=lo+pitch*(j+.5)
            if n==6 and t>6:
                for s in (-1,1):bar(t,d,.7,.021,.023,1.13,'b6b3ab',s*.27)
            else:bar(t,d+.05,height/2,.14 if n==7 else .092,.052,height,fence)
# Continue from the gate to the existing sidewalk across each verge.
walk={6:3.0,7:11.2,8:4.7,10:6.4}[n]
for j in range(round(walk/.43)):
    bar(door,.22+j*.43,.018,1.81,.426,.068,'a7a094' if j%3 else 'a1978b')
if n==7:
    for side in (-1,1):
        bar(door+side*.94,6.51,.045,.086,9.12,.122,'878178')
    for j in range(13):
        bar(3.41,.84,.83+j*.16,6.42,.022,.012,'dfded7')
if n==8:
    for j in range(8):
        bar(L+1.02,-.88-1.82*j,.015,1.82,1.815,.068,'91897c')

if n==10:
    bar(4.29,.49,.81,2.96,.14,1.79,fence)
    for t in (2.86,4.29,5.72):bar(t,.61,.82,.076,.084,1.85,'32453e')
finish(key+'Site','site')
export(f'{key}-{osm}.blend',key+'Kit')
