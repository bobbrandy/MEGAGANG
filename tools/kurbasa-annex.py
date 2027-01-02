"""Kurbasa courtyard annex. Local +Y faces the square, in metres."""
import json
from math import atan2, cos, sin, hypot
from mesh_kit import bm,bar,rod
from site_export import root,scene,finish,export

scene['osm']='1058021521'
a=atan2(-4.8,5.4)
def local(x,z):
    return ((x-600.60)*cos(a)+(z-240.44)*sin(a),(x-600.60)*sin(a)-(z-240.44)*cos(a))
rows=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
path=next(r[1] for r in rows if len(r)>4 and r[4]==1058021521)
plan=[local(*map(float,s.split(','))) for s in path[1:].split()[:-1]]
from square_kit import face,rotate
plan=[plan[i] for i in (3,0,1,2)]
brick='9d5842'
stone='83776c'
iron='514944'
def panel(a,b,z,h,c=brick):
    if b>a:bar((a+b)/2,-.149,(z+h)/2,b-a,.30,h-z,c)
def course(a,b,z,h):
    panel(a,b,z,h)
    for k in range(int((h-z)/.105)):
        t=a+.15+.15*(k%2)
        while t+.14<b:
            if sin(t*31+k*23)>.05:
                face([(t+dx,.004,z+.105*k+dz) for dx,dz in [(-.14,.005),(-.14,.097),(.14,.097),(.14,.005)]],
                     ['b27051','91523f','aa6047'][int(17*t+k)%3])
            t+=.3

for i,(x,y) in enumerate(plan):
    u,v=plan[(i+1)%4]
    l=hypot(u-x,v-y)
    prior=set(bm.verts)
    panel(0,l,-1.7,.34,stone)
    if i==0:
        for a,b in [(0,.45),(2.02,3.8),(6.86,l)]:course(a,b,.34,3.05)
        course(3.8,6.86,.34,.73)
        panel(0,l,3.05,3.36,'9b9288')
        for a,b in [(0,.42),(1.69,2.08),(3.48,4.0),(5.62,l)]:
            course(a,b,3.36,5.83)
        for a,b in [(.42,1.69),(4,5.62)]:course(a,b,3.36,4.08)
        panel(0,l,5.83,6.03,'91877a')
        course(0,l,6.03,6.42)
        for t in (2.12,3.42):bar(t,.064,4.57,.108,.13,2.45,'997755')
        for s in [-1,1]:
            rod((2.77-s*.65,.142,3.47),(2.77+s*.65,.142,5.68),.065,'b79472',n=5)
    elif i==3:
        panel(0,l,.34,3.29,'89776b')
        for k in range(5):bar(l/2,.016,.54+k*.56,l,.037,.045,'625752')
        panel(0,l,3.29,4.21)
        panel(0,8.05,4.21,6.19)
        panel(9.92,l,4.21,6.19)
        panel(8.05,9.92,5.85,6.19)
        for k in range(10):
            for left,right in [(0,8.05),(9.92,l)]:
                bar((left+right)/2,.011,4.3+.19*k,right-left,.026,.025,'814934')
        bar(l/2,-.12,6.22,l,.39,.1,iron)
    else:
        panel(0,l,.34,6.2,'894c38')
        bar(l/2,-.11,6.25,l,.38,.1,iron)
    rotate(prior,atan2(v-y,u-x),x,y)
for h,c in [(.28,'5e554d'),(3.25,'73685d'),(6.01,'514a43')]:
    face([(x,y,h) for x,y in reversed(plan)],c)
    face([(x,y,h-.12) for x,y in plan],'443c34')
# Recesses keep the unfinished openings dark at street level.
bar(3.57,-1.94,3.16,6.69,.2,5.69,'382f2a')
bar(.98,-8.32,4.94,.18,2.94,2.39,'42342e')
# Stair flight visible in the unglazed right opening, behind the facade.
for j in range(7):
    bar(1.24,-.17-.26*j,.35+.166*j,1.41,.27,.173,'645a50')
    bar(1.24,-.052-.26*j,.426+.166*j,1.43,.052,.044,'897b69')
for x in (2.12,3.42):
    for z in (3.53,5.63):bar(x,.155,z,.18,.059,.127,'706458')
for z in (3.48,5.72):bar(2.77,.115,z,1.46,.112,.097,'aa896b')
finish('kurbasaAnnexShell','building')
for k in range(2):
    bar(1.24,.65-.16*k,.07+.14*k,1.63,1.3-.32*k,.14,stone)
for j in range(7):
    bar(2.62+.66*j,.46,.045,.65,.82,.09,'938775' if j%3 else '9b9389')
# Rail parallel to the yard lane. Keep the centre clear.
for t in range(7):
    bar(-.29,-.46-1.42*t,.71,.065,.065,1.47,iron)
for z in [.26,1.36]:bar(-.29,-4.72,z,.054,8.52,.052,iron)
for t in range(48):bar(-.29,-.46-t*.1775,.81,.026,.03,1.1,iron)
finish('kurbasaAnnexLane','site')
export('kurbasa-annex-1058021521.blend','kurbasaAnnexKit')
