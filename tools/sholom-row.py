"""One independent Blender file per lot, one browser asset per house."""
import json,sys
from math import hypot,atan2,cos,sin
from mesh_kit import bm,bar,rod
from square_kit import face,rotate
from site_export import root,scene,finish,export
spec=json.loads((root/'maps/sholom-row.js').read_text().split('const sholomRow=')[1].split('\nfunction')[0])
osm=sys.argv[1]
scene['osm']=osm
n,i,front_end,h,levels,wall,roof,door,d,fence=spec[osm]
key='sholomRow'+str(n)
rows=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
path=next(r[1] for r in rows if len(r)>4 and r[4]==int(osm))
p=[tuple(map(float,s.split(','))) for s in path[1:].split()[:-1]]
x,z=p[i]
u,v=p[front_end]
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
    # Six axes including the entrance. The canopy replaces the lower opening.
    centres=[l*(b+.5)/count for b in range(count)]
    if front:
        centres=[1.57,3.98,6.42,door,12.92,15.14]
        assert min(b-a for a,b in zip(centres,centres[1:]))>2
        for t in (2.78,8.52,14.04):
            for j in range(9):bar(t,.134,.78+j*.365,.62,.31,.294,cream)
            for s in (-1,1):
                bar(t+s*.21,.122,5.92,.109,.29,3.25,cream)
                bar(t+s*.135,.12,7.19,.102,.28,.61,cream)
            bar(t,.128,7.37,.55,.3,.19,cream)
        for t in (door-1.08,door+1.08):
            bar(t,.137,2.1,.19,.3,3.29,cream)
    for t in centres:
        for floor in range(2):
            z=2.15+floor*3.76
            if front and not floor and t==door:continue
            pane(t,z,1.33,1.99,c='a69881' if floor else 'd5d0bc')
            for side in (-1,1):bar(t+side*.78,.081,z,.16,.22,2.14,cream)
            bar(t,.11,z+1.14,1.74,.26,.24,cream)
            if floor:
                bar(t,.151,z-1.36,1.31,.17,.34,'af614c')
                bar(t,.149,z-1.135,1.61,.26,.073,cream)
            for side in (-1,1):
                rod((t+side*.88,.251,z+1.25),(t,.251,z+1.46),.053,cream,n=4)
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
    front=k==front_end and (k+1)%4==i
    if n==8 and k!=1:historic(l,front)
    elif not front:
        for b in range(round(l/3.6)):
            for floor in range(levels):pane(l*(b+.5)/round(l/3.6),1.85+floor*3.76,1.18)
    elif n==4:
        for t in (2.41,13.89):
            for z in (1.66,4.87):pane(t,z,2.77,1.98,bays=3)
            bar(t,.15,3.28,2.78,.31,.89,'958675')
        # Projecting glazed bay and covered entry
        bar(6.94,.39,3.18,3.55,.84,6.37,wall)
        for z in (1.72,4.82):pane(6.94,z,2.52,2.26,.83,bays=3)
        for z in (3.17,6.29):
            face([(4.86,1.43,z),(7.02,-.16,z+.96),(9.05,1.43,z)],roof)
            for t in (4.86,9.05):face([(t,1.43,z),(t,-.35,z),(7.02,-.16,z+.96)],roof)
            bar(6.96,1.41,z,4.26,.14,.12,roof)
        for t in (.14,l-.14):bar(t,.13,3.24,.14,.16,6.58,'65554a')
    elif n==6:
        for j in range(24):bar(l/2,.015,.59+j*.115,l,.039,.012,'c5866b')
        for t in (1.66,4.78,8.52,12.58):pane(t,1.95,1.27,1.62,c=trim if t<6 else '5d6260')
        rod((1.14,.24,2.91),(9.51,.24,2.91),.036,'735642')
        rod((6.82,.24,2.91),(6.82,.24,.63),.036,'735642')
        for t in (1.66,4.78,8.52,12.58):bar(t,.143,.996,1.62,.31,.09,'685d51')
        bar(door,.61,2.76,3.58,1.47,.16,'756c66')
        bar(door+1.27,.47,1.37,1.03,.96,2.77,'985842')
    elif n==7:
        bar(3.43,.34,1.55,6.74,.76,3.54,wall)
        for t,y0 in [(3.4,.74),(10.2,0),(13,0)]:
            pane(t,1.9,1.34,1.65,y0)
            for j in range(3):bar(t,y0+.129,2.76+j*.083,1.48+j*.164,.26,.085,'4986ad')
            for side in (-1,1):bar(t+side*.782,y0+.1,1.92,.105,.23,1.83,'5282a5')
            bar(t,y0+.11,2.91,1.89,.28,.18,'477fb3')
        face([(0,.91,3.38),(3.4,-1.7,4.99),(6.9,.91,3.38)],roof)
        for t in [0,6.9]:face([(t,.91,3.38),(3.4,-1.7,4.99),(t,-2,3.38)],roof)
        bar(door,.51,2.63,2.08,1.22,.13,roof)
    else:
        pane(6.78,1.81,1.46,1.51,c='799a89')
        bar(3.72,.1,1.42,.84,.24,2.85,'9b583d')
        for j in range(22):bar(6.55,.026,.55+j*.12,4.97,.032,.011,'c08666')
    rotate(prior,atan2(v-y,u-x),x,y)
rise={4:3.64,6:2.1,7:2.49,8:1.75,10:1.77}[n]
P,Q=(L*.29,-D/2,h+rise),(L*.71,-D/2,h+rise)
A,B,C,E=(-.25,.33,h),(L+.25,.33,h),(L+.25,-D-.24,h),(-.25,-D-.24,h)
if n==4:
    ridge=L/2
    for side in (-1,1):
        edge=ridge+side*(ridge+.39)
        face([(ridge,.55,h+rise),(edge,.55,h),(edge,-D-.4,h),(ridge,-D-.4,h+rise)][::-side],roof)
        for y in (.52,-D-.39):
            rod((edge,y,h),(ridge,y,h+rise),.12,'aea9a2')
        pane(ridge+side*.81,h+1.16,1.38,1.57,c='bab4ae',bays=1)
    for y in (0,-D):face([(0,y,h),(ridge,y,h+rise),(L,y,h)][::1 if y==0 else -1],wall)
else:
    for poly in [[B,A,P,Q],[C,B,Q],[E,C,Q,P],[A,E,P]]:face(poly,roof)
    rod(P,Q,.078,roof)
    if n in (6,7,10):
        count=round(L/.245)
        for k in range(count):
            f=(k+.5)/count
            rod((A[0]+f*(B[0]-A[0]),A[1],h),(P[0]+f*(Q[0]-P[0]),P[1],h+rise),.029,roof,n=5)
        rod(A,B,.079,'878783')
        for t in (.15,L-.15):
            rod((t,.33,h),(t,.19,h-.23),.065,trim)
            rod((t,.19,h-.23),(t,.19,.29),.065,trim)
            for z in (.54,2.41):bar(t,.14,z,.17,.25,.056,stone)
bar(L*.54,-D*.48,h+rise,.56,.63,1.55,'875a4b')
bar(L*.54,-D*.48,h+rise+.76,.69,.76,.14,'5a4f49')
bar(door,.16,1.29,1.46,.34,2.65,'35688a' if n==7 else '56382c')
bar(door,.36,1.86,1.08,.06,1.15,glass)
bar(door-.49,.4,1.13,.06,.09,.33,'b39968')
if n==8:
    bar(door,.27,2.99,1.41,.13,.58,'664235')
    bar(door,.363,2.98,1.24,.08,.42,glass)
    for s in (-1,1):bar(door+s*.21,.415,2.98,.049,.043,.43,'65453b')
    bar(door,.68,3.42,2.42,1.49,.12,roof)
    for s in (-1,1):rod((door+s,.16,2.76),(door+s,1.21,3.36),.041,'48403c')
if n==10:
    bar(door,.65,2.87,2.42,1.49,.12,roof)
    for s in (-1,1):rod((door+s,.16,2.29),(door+s,1.21,2.86),.036,'48403c')
finish(key+'House','building')
if n==4:
    # Separate garage to the left of the house
    bar(19.8,1,1.27,5.6,6,3.08,'e0d9c9')
    bar(19.8,4.05,1.23,4.62,.15,2.58,'63585d')
    for t in (17.43,22.17):
        bar(t,4.09,1.31,.12,.19,2.62,'544c4f')
        for k in range(8):bar(t,4.21,.23+k*.289,.137,.076,.065,stone)
    bar(19.8,4.13,2.62,4.91,.27,.15,'66565b')
    for b in range(13):bar(19.8,4.14,.14+b*.19,4.58,.05,.024,'918481')
    for side in (-1,1):
        bar(19.8+side*1.48,1,3.41,3.29,6.53,.17,'35554b',side*.39)
    for y in (4,-2):face([(17,y,2.8),(19.8,y,4.07),(22.6,y,2.8)],'d2cdbc')
    # Fieldstone panels, capped piers, separate pedestrian gap and steel gate
    for lo,hi,bays in [(-4,8.29,5),(10.51,11.38,1),(15.62,22.6,3)]:
        w=(hi-lo)/bays
        for j in range(bays+1):
            t=lo+j*w
            bar(t,d,1,.43,.48,2.42,wall)
            bar(t,d,2.22,.55,.59,.12,stone)
            for s in (-1,1):
                face([(t-.3,d+s*.32,2.28),(t,d,2.5),(t+.3,d+s*.32,2.28)],stone)
                face([(t+s*.3,d-.32,2.28),(t,d,2.5),(t+s*.3,d+.32,2.28)],stone)
            if j==bays:continue
            bar(t+w/2,d,.91,w,.28,2.12,'756c63')
            bar(t+w/2,d,1.99,w,.36,.15,'aba49c')
            if w>1:
                for r in range(6):
                    for c in range(3):
                        x=t+.23+(w-.46)*(c+.5)/3
                        bar(x,d+.151,.21+.308*r,(w-.55)/3,.046,.273,('897969','887f73','766e65','a18e78')[(r*7+c+j)%4],.045*sin(r+c))
    for j in range(31):
        u=(j-15)/15
        height=1.84+.67*(1-u*u)
        bar(13.5+2.03*u,d,height/2,.137,.16,height,fence)
        bar(13.5+2.03*u,d+.09,height+.11,.026,.036,.36,'302e2e')
    for j in range(15):bar(13.49,4.25+.74*j,.009,3.94,.735,.07,'9c9186')
elif d:
    for lo,hi in [(0,door-1.11),(door+1.11,L)]:
        w=hi-lo
        height={6:1.27,7:1.87,8:1.42}[n]
        bays=max(1,round(w/2.5))
        for k in range(bays+1):
            t=lo+w*k/bays
            if n==8:
                bar(t,d,.695,.28,.28,1.65,'797370')
                for j in range(7):bar(t,d,.23+j*.17,.292,.294,.023,'948d85')
                bar(t,d,1.57,.35,.34,.087,stone)
            bar(t,d,height/2,.12,.15,height+.15,trim if n==6 else fence)
        for z in (.19,height-.1):bar((lo+hi)/2,d,z,w,.078,.073,fence)
        pitch={6:.29,7:.155,8:.17}[n]
        for j in range(round(w/pitch)):
            t=lo+pitch*(j+.5)
            if n==6 and t>6:
                for s in (-1,1):bar(t,d,.7,.021,.023,1.13,'b6b3ab',s*.27)
            else:bar(t,d+.05,height/2,.14 if n==7 else .092,.052,height,fence)
# Continue from the gate to the existing sidewalk across each verge.
walk={4:14.4,6:3.0,7:11.2,8:4.7,10:6.4}[n]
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
    for z in (.18,1.61):bar(4.29,.588,z,2.96,.07,.095,'334a43')
    for j in range(16):bar(2.94+j*.18,.58,1.74,.033,.039,.41,'435f59')
    for t in (2.86,4.29,5.72):bar(t,.61,.82,.076,.084,1.85,'32453e')
finish(key+'Site','site')
export(f'{key}-{osm}.blend',key+'Kit')
