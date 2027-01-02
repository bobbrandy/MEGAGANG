"""Shevchenko Square 3 and 5. Origin at the southern end of the shopfront."""
import json,sys
from math import hypot,atan2,cos,sin,pi
from mesh_kit import bm,bar,rod
from site_export import root,scene,finish,export
from square_kit import face,rotate
osm=int(sys.argv[1])
scene['osm']=str(osm)
name={96712878:'kryla',96712879:'radon'}[osm]
big=name=='radon'
rows=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
path=next(r[1] for r in rows if len(r)>4 and r[4]==osm)
points=[tuple(map(float,s.split(','))) for s in path[1:].split()[:-1]]
X,Z=points[3]
u,v=points[1 if big else 2]
L=hypot(u-X,v-Z)
D=hypot(points[0][0]-u,points[0][1]-v)
cream,trim,glass,stone,wood='eee6ce','f3f0e5','354c55','958d80','844629'
wall='d7a48e' if big else 'eee8d8'
roof='535c66' if big else '788862'
H=8.85 if big else 8.15
bar(L/2,-D/2,H/2-1,L,D,H+2,wall)
bar(L/2,-D/2,-.32,L+.13,D+.13,2.4,stone)
for z,w,h,c in [(H-.91,.24,.21,trim),(H-.18,.43,.27,cream),(H,.64,.15,roof)]:
    bar(L/2,-D/2,z,L+w,D+w,h,c)
A,B,C,E=[(x,y,H+.06) for x,y in [(-.32,.32),(L+.32,.32),(L+.32,-D-.32),(-.32,-D-.32)]]
P,Q=(L*.32,-D/2,H+2.35),(L*.68,-D/2,H+2.35)
for f in [[B,A,P,Q],[C,B,Q],[E,C,Q,P],[A,E,P]]:face(f,roof)
for t in [L*.31,L*.74]:
    bar(t,-D*.53,H+2.2,.72,.72,1.25,roof)
    bar(t,-D*.53,H+2.88,.9,.9,.13,'414747')

def pane(t,z,w,h,n,y=0,c=glass):
    bar(t,y+.1,z,w+.14,.18,h+.16,trim)
    bar(t,y+.21,z,w,.08,h,c)
    for k in range(1,n):bar(t+w*(k/n-.5),y+.26,z,.073,.08,h,trim)
    bar(t,y+.26,z+h*.26,w,.1,.085,trim)
    bar(t,y+.16,z-h/2-.07,w+.27,.37,.11,cream)

def door(t,y=0):
    bar(t,y+.14,1.6,2.48,.23,3.2,wood)
    for s in [-1,1]:
        bar(t+s*.59,y+.27,1.86,1.06,.08,2.29,wood if big else glass)
        bar(t+s*.146,y+.35,1.58,.045,.093,.51,'d2b579')
    bar(t,y+.17,3.22,2.68,.37,.16,trim)

if big:
    # Blank west bay, sheltered gallery, projecting stair wing.
    for t in (8,13,18):pane(t,5.92,4.62,1.96,6,1.31)
    bar(13,1.38,5.9,15.2,.35,2.48,'98a28f')
    bar(13,.91,7.23,15.5,2.16,.19,roof)
    for t in [18.42]:pane(t,1.84,1.95,2.4,2)
    door(13)
    for t in [10.47,15.53]:
        bar(t,1.37,1.89,.69,.66,3.78,'88745b')
        for k in range(10):bar(t,1.37,.37+k*.32,.72,.7,.039,stone)
    bar(13,.84,3.94,15.3,1.88,1.38,'827056')
    for j in range(5):
        bar(13,1.81,3.37+.27*j,15.28,.07,.032,'b29773')
        for i in range(20):bar(5.72+i*.76+j%2*.38,1.81,3.51+.27*j,.029,.06,.24,'b29773')

    # Turned balusters across the gallery.
    for j in range(39):
        t=5.76+j*.38
        rod((t,1.94,3.47),(t,1.94,3.81),.093,cream,.055)
        rod((t,1.94,3.81),(t,1.94,4.1),.055,cream,.109)
    for z in (3.44,4.11):bar(13,1.94,z,15.1,.19,.09,trim)
    door(8.61)
    before=set(bm.verts)
    for t in [2.4,5.35,8.3]:pane(t,4.17,1.26,5.64,1)
    rotate(before,pi/2,0,-D)
else:
    for t in (4.39,L-4.39):
        pane(t,2.03,3.96,2.13,5)
        pane(t,5.91,3.96,2.27,3)
        bar(t,.16,3.96,4.14,.28,1.47,'a1b5b2')
        for z0 in (3.31,4.61):bar(t,.327,z0,4.06,.08,.066,trim)
        for s in (-1,1):
            bar(t+s*1.97,.329,3.96,.069,.083,1.32,trim)
            bar(t+s*1.91,.38,2.04,.063,.071,2.17,trim)
        for z0 in (1.01,3.07):bar(t,.38,z0,3.89,.073,.065,trim)
        for z in (1.3,1.99,2.69):bar(t,.38,z,3.96,.053,.041,trim)
        for j in range(14):
            x=t+(j-7)*.26
            for z in (1.3,1.99):
                for s in (-1,1):rod((x,.38,z+.34+s*.34),(x+.26,.38,z+.34-s*.34),.014,trim,n=4)
        for k in range(15):bar(t+(k-7)*.26,.34,2.05,.034,.05,2.1,trim)
    door(L/2)
    pane(L/2,5.91,3.35,2.27,3)
    before=set(bm.verts)
    for t in [2,4.2,6.4]:pane(t,2.05,1.03,1.78,2)
    rotate(before,pi/2,0,-D)
for x in [.21,L-.21]:bar(x,.16,H/2,.12,.17,H,trim)
before=set(bm.verts)
for j in range(5 if big else 3):
    for h in (2,5.84):pane(3+4*j,h,1.48,1.79,2)
rotate(before,pi,L,-D)
finish(name+'House','building')

def rail(start,end,y):
    n=round((end-start)/.34)
    for i in range(n+1):
        t=start+(end-start)*i/n
        bar(t,y,.78,.104,.11,1.08,trim)
        if big:bar(t,y,.82,.16,.17,.35,cream)
    bar((start+end)/2,y,1.36,end-start+.18,.22,.115,trim)

if big:
    for lo,hi in [(15.52,20.55)]:
        rail(lo,hi,1.63)
        bar((lo+hi)/2,.85,.08,hi-lo,1.73,.54,stone)
    bar(8.61,1.14,3.75,3.87,2.41,1.83,'827056')
    for t in [6.82,10.38]:bar(t,2.16,1.46,.21,.23,2.92,trim)
    # Fence between the shops, leaving the rear of the lane unmodelled.
    bar(L+3.47,-1.7,.88,6.95,.14,2.74,'882f29')
    for k in range(28):bar(L+.12+k*.25,-1.61,.91,.04,.05,2.66,'a94639')
else:
    for t in [L/2-2,L/2+2]:bar(t,.88,.68,.069,1.71,1.27,stone)
    bar(L/2,.8,3.24,4.3,1.75,.16,'667774')
for t,w,n,grade,rise in ([(13,4.34,3,-.17,.145),(8.61,3.32,8,-.735,.164)] if big else [(L/2,3.92,4,-.02,.132)]):
    for j in range(n):
        d=.91+(n-j)*.32
        top=grade+(j+1)*rise
        bar(t,d/2,(top-1.2)/2,w,d,top+1.2,'9f988c')
        bar(t,d,top-.016,w,.038,.033,cream)
    if n==8:
        from mesh_kit import rod
        for sign in (-1,1):
            x=t+sign*1.58
            for j in range(8):
                bar(x,1.07+j*.32,top+.46-j*rise,.095,.095,.92,trim)
            rod((x,1.07,top+.92),(x,3.31,top+.92-7*rise),.072,wood)
finish(name+'Site','site')
export(f'{name}-{osm}.blend',name+'Kit')
