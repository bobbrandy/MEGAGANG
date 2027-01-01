"""Vega, 2A. Survey origin (860,-375), local +Y faces north."""
import json
from math import hypot,atan2,pi,sin,cos
from mesh_kit import bm,bar
from site_export import root,scene,finish,export
from square_kit import face,rotate

scene['osm']='223584625'
data=json.loads((root/'maps/avenue-data.js').read_text().split('const avenueData=')[1].splitlines()[0].rstrip(';'))
q=next(row[-1] for row in data['homes'] if row[0]==223584625)
plan=[(x-860,-375-z) for x,z in zip(q[::2],q[1::2])]
assert len(plan)==31
ivory,grey,navy,gold,steel='dddcd7','a9adb1','343840','d38e45','bbc5ca'
glass='354c55'
def wall(l,z,h,col):
    face([(0,0,z),(0,0,z+h),(l,0,z+h),(l,0,z)],col)
def grid(l,z,h,n,rows):
    wall(l,z,h,glass)
    for k in range(n+1):
        bar(k*l/n,.046,z+h/2,.083,.12,h,steel)
    for j in range(rows+1):
        bar(l/2,.053,z+h*j/rows,l,.13,.083,steel)
for i,(x,y) in enumerate(plan):
    u,v=plan[(i+1)%len(plan)]
    # Reverse clockwise boundary so positive local Y faces outdoors.
    x,y,u,v=u,v,x,y
    a,l=atan2(v-y,u-x),hypot(u-x,v-y)
    before=set(bm.verts)
    if 19<=i<=23:
        grid(l,-3,26,max(1,round(l/2.26)),8)
        bar(l/2,.1,23,l+.12,.42,.3,steel)
        if i==20:
            bar(l/2,.19,11,5.6,.36,5.3,steel)
            bar(l/2,.41,11,5.3,.16,5.02,'191e24')
            for t in (l*.22,l*.5,l*.78):bar(t,0,24,.13,.17,2,navy)
            for z in (23.55,24.38):bar(l/2,0,z,l+.4,.14,.12,navy)
    else:
        wall(l,-4,7.42,navy)
        wall(l,3.42,8.35,ivory if i in (18,26) else grey)
        if l>6:
            for z,h in [(11.77,2.1),(15.1,2.92)]:
                grid(l,z,h,max(1,round(l/2.4)),2 if h>2.5 else 1)
            wall(l,13.87,1.23,grey)
            wall(l,18.02,1.52,ivory)
            for j in range(max(1,round(l/7))):
                bar(j*l/max(1,round(l/7)),.08,11.44,.27,.25,16.2,ivory)
        else:
            wall(l,11.77,7.77,grey)
        bar(l/2,.05,19.54,l+.13,.34,.19,steel)
        if i in (18,24,26,28):
            n=max(1,int(l/3.6))
            for j in range(n):
                t=l*(j+.5)/n
                bar(t,.076,2.1,2.04,.175,2.16,steel)
                bar(t,.19,2.1,1.87,.1,1.99,glass)
            for j in range(int(l/6.4)):
                t=l*(j+.5)/int(l/6.4)
                for k in range(2):
                    bar(t,.13,5.77+3.46*k,5.81,.32,3.22,steel)
                    bar(t,.32,5.77+3.46*k,5.57,.13,2.98,
                        ['496089','c4b498','90504e','65776e'][(j+2*k+i)%4])
    rotate(before,a,x,y)
face([(*p,19.52) for p in plan][::-1],'888b8b')
face([(*plan[i],23) for i in range(19,25)][::-1],grey)
# Two projecting bays with narrow inset lights and shallow arches.
for x,y in [(15,-18),(13,15)]:
    bar(x,y,8.2,5.9,6.1,24.4,gold)
    bar(x+3.06,y,2.4,.15,2.49,1.08,navy)
    bar(x+3,y,16.8,.18,4,3.32,glass)
    for z in [4.6,8.9,16.8]:
        for d in (-1.24,1.24):
            if z<15:bar(x+3,d+y,z,.18,1.48,3.1,glass)
            bar(x+3.13,d+y,z,.09,1.52,.083,steel)
    bar(x+3.13,y,16.8,.1,.082,3.32,steel)
    for j in range(10):
        def rim(k,r):
            angle=pi*k/10
            return (x+3.02,y+r*cos(angle),11+.63*r*sin(angle))
        face([rim(j,2.25),rim(j+1,2.25),rim(j+1,2.1),rim(j,2.1)],'8e582e')
    corners=[(x+u,y+v,20.2) for u,v in [(3.3,3.35),(-3.3,3.35),(-3.3,-3.35),(3.3,-3.35)]]
    for j in range(4):face([corners[j-1],corners[j],(x,y,22.72)],'404655')
for j in range(10):
    def star(k):
        a=k*pi/5
        r=.69 if k%2 else 1.65
        return (25.98,-5+r*sin(a),26.2+r*cos(a))
    face([(25.98,-5,26.2),star(j+1),star(j)],'b33b37')
finish('vegaHouse','building')
# Centreline follows the marked footway from the east.
bar(26.56,-7,4.52,2.52,10.36,.34,'8b6037')
for j in range(6):
    t=-7+(j-2.5)*1.32
    bar(25.86,t,1.34,.66,1.34,4.48,navy)
    bar(26.24,t,1.48,.13,1.19,3.86,'263239')
    bar(26.36,t,2.76,.08,1.29,.1,steel)
    bar(26.37,t+.42,1.35,.11,.08,.75,steel)
for y in [-12,-2]:bar(26.36,y,1.5,.4,.4,6,gold)
for z,c in [(4.18,'906339'),(4.44,navy)]:
    bar(27.84,-7,z,.14,10.36,.18,c)
for y in [-12,-2]:
    bar(26.36,y,.28,.62,.62,.8,steel)
finish('vegaSite','site')
export('vega-223584625.blend','vegaKit')
