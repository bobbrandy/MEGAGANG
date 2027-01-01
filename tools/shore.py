"""Riverside dining rooms. Local +X follows the long NW wall, +Y faces inland."""
from math import hypot,atan2,pi
import sys
from mesh_kit import bar,bm,rod
from square_kit import rotate,face
from site_export import scene,finish,export

osm=sys.argv[1]
scene['osm']=osm
key={'284503435':'shoreHall','284503439':'shoreDeck'}[osm]
cream,brick,stone,wood,roof='eee7dc','b65b39','736d67','453631','77423b'
def pane(x,y,z,w,h,j):
    bar(x,y,z,w,.16,h,wood)
    bar(x,y+.094,z,w-.115,.047,h-.14,['81929a','998e7c','72878c'][j%3])
    bar(x,y+.14,z+h*.32,w,.064,.071,wood)
    bar(x,y+.13,z-h/2,w+.07,.32,.082,cream)

def entry(x,y):
    bar(x,y,1.44,2.52,.23,2.88,cream)
    for s in (-1,1):
        t=x+s*.565
        bar(t,y+.17,1.37,1.12,.13,2.7,wood)
        bar(t,y+.26,1.57,.96,.08,1.94,'3f5158')
        bar(x+s*.15,y+.36,1.29,.048,.077,.59,'bd9d67')
    bar(x,y+.91,3.04,3.95,2.12,.17,wood)
    for s in (-1,1):
        rod((x+s*1.72,y+.19,2.32),(x+s*1.72,y+1.79,3),.054,wood)

def hip(x,y,w,d,h,r,c):
    points=[(x-w/2,y+d/2,h),(x+w/2,y+d/2,h),(x+w/2,y-d/2,h),(x-w/2,y-d/2,h)]
    a,b=(x-(w-d)/2,y,h+r),(x+(w-d)/2,y,h+r)
    for j,ridge in enumerate([(a,b),(b,),(b,a),(a,)]):
        face([points[(j+1)%4],points[j],*ridge],c)
        rod(points[j],ridge[0],.063,'614740')
    rod(a,b,.085,'644842')

def path(t,y):
    for j in range(6):
        for s in (-1,1):
            bar(t+s*.71,y+.37+j*.72,.016,1.41,.7,.075,'ada391' if j%2 else 'bcb2a2')
        for s in (-1,1):bar(t+s*1.48,y+.37+j*.72,.05,.1,.72,.12,stone)

if key=='shoreHall':
    L=hypot(30.8,24.31)
    # The river side is set back at the western corner.
    for left,front,d,h in [(0,0,14.95,5.25),(3.62,-14.95,15.58,4.52)]:
        w=L-left
        bar(left+w/2,front-d/2,h/2-.66,w,d,h+1.32,brick)
        bar(left+w/2,front-d/2,-.12,w+.13,d+.13,1.61,stone)
        bar(left+w/2,front-d/2,h-.13,w+.34,d+.34,.23,cream)
        hip(left+w/2,front-d/2,w+.67,d+.67,h,1.93,roof)
    bar(L/2,.055,2.86,L,.22,4.58,cream)
    for j in range(22):
        if j in (10,11):continue
        pane((j+.5)*L/22,.22,2.97,L/22-.078,2.73,j)
        bar((j+.5)*L/22,.38,2.97,.047,.065,2.71,wood)
    for j in range(4):
        count=57+j%2
        for k in range(count):
            bar((k+.5)*L/count,.205,.117+j*.198,L/count-.014,.092,.183,
                ['918a80','857970','a39a91','978b7d'][(k*7+j*k+j)%4])
    entry(L/2,.21)
    # Projecting white gable over the central bay.
    for y in (.63,-5):
        face([(L/2-2.85,y,4.21),(L/2,y,6.81),(L/2+2.85,y,4.21)],cream)
    for s in (-1,1):
        bar(L/2+s*1.43,-2.16,5.55,4.02,6.04,.18,roof,s*.736)
        bar(L/2+s*2.65,.43,2.47,.38,.53,4.62,cream)
    face([(L/2-2.13,.651,4.22),(L/2,.651,6.18),(L/2+2.13,.651,4.22)],'48585f')
    bar(L/2,.68,5.12,.095,.075,2.13,wood)
    for x,y,a,n in [(0,-14.95,pi/2,5),(L,0,-pi/2,9),(L,-30.53,pi,10)]:
        prev=set(bm.verts)
        for j in range(n):
            t=(j+.5)*(14.95 if n==5 else 30.53 if n==9 else L-3.62)/n
            pane(t,.05,2.32,1.78,1.95,j)
            bar(t,.18,2.32,.08,.08,1.95,cream)
        rotate(prev,a,x,y)
    for x in (.25,L-.25):rod((x,.34,.19),(x,.34,5.25),.09,stone)
    finish(key+'House','building')
    path(L/2,.18)
    for t in (3.8,9.3,14.4,25.4,30.3,35.8):
        rod((t,2.08,-.09),(t,2.08,.64),.075,'624934')
        for k,c in enumerate(('354c36','405d42','547051')):
            rod((t,2.08,.29+k*.46),(t,2.08,1.51+k*.43),.78-.145*k,c,.036,10)
    for j in range(32):
        bar((j+.5)*L/32,.72,.012,L/32-.022,1.45,.063,'ada496')
else:
    L=hypot(19.1,13.7)
    d=12.69
    bar(L/2,-d/2,.96,L,d,4.64,cream)
    bar(L/2,-d/2,.03,L+.15,d+.15,.68,stone)
    bar(L/2,-d/2,3.34,L+.47,d+.47,.27,wood)
    hip(L/2,-d/2,L+1.22,d+1.22,6.62,2.26,'624842')
    for x,y,a,w,n in [(0,0,0,L,7),(L,0,-pi/2,d,4),(L,-d,pi,L,7),(0,-d,pi/2,d,4)]:
        prev=set(bm.verts)
        for j in range(n):
            t=(j+.5)*w/n
            if j==3 and a==0:entry(t,0)
            elif j%2==0 and a in (pi,pi/2):
                bar(t,.066,1.28,1.21,.17,2.57,wood)
                bar(t+.42,.18,1.19,.06,.07,.29,'ceb590')
            else:pane(t,.06,1.91,1.54,1.65,j)
            bar(j*w/n+.11,-.11,4.95,.21,.21,3.21,wood)
            for k in range(10):
                bar((j+(k+.5)/10)*w/n,.015,3.99,.052,.054,.99,'59443a')
        for z in (3.56,4.52,6.51):bar(w/2,0,z,w+.28,.19,.16,wood)
        rotate(prev,a,x,y)
    bar(L/2,-d/2,6.54,L+.88,d+.88,.18,'463a36')
    finish(key+'House','building')
    path(L/2,0)
    for j in range(20):bar((j+.5)*L/20,-d-.77,.013,L/20-.014,1.54,.06,'a49987')
finish(key+'Site','site')
export(f'{key}-{osm}.blend',key+'Kit')
