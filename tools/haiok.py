"""Haiok 224-B. Local X follows the long wall, Y points northeast.
LUN images 53299, 42196, 53296, 42189, 42194, 53301. Metres.
"""
import json
from math import cos,sin,tau
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from mesh_kit import bpy,bm,slot_for,bar,save,kit,rod

root=Path(__file__).resolve().parents[1]
brick,cream,white,roof,base='ac6448','e9d8b8','fcf7ed','92372e','756859'
glass=['475d6b','698796','526b7a','89959a']

def face(points,c):
    bm.faces.new([bm.verts.new(p) for p in points]).material_index=slot_for(c)

def facade(a,b,surface,sign,count,door=False,end=False):
    # Local projection keeps glazing and brick bands facing out on all four sides.
    def panel(x,z,w,h,color,d=.015):
        y=surface+sign*d
        pts=[(x+u*w/2,y,z+v*h/2) for u,v in [(-1,-1),(1,-1),(1,1),(-1,1)]]
        if end:pts=[(y,x,z) for x,y,z in pts]
        face(pts if (sign<0)!=end else pts[::-1],color)
    def sill(x,z,w,d,h,c):
        y=surface+sign*d/2
        if end:bar(y,x,z,d,w,h,c)
        else:bar(x,y,z,w,d,h,c)
    span=(b-a)/count
    for i in range(count):
        x=a+(i+.5)*span
        bay=(i in (1,count-2) if count<=7 else i%6 in (1,4))
        if bay or (end and i in (2,3)):
            panel(x,5.25,span*.96,9.3,brick)
            for z in (3.81,6.91,9.82):
                sill(x,z,span,.17,.13,white)
        if end and count>2 and 0<i<count-1:
            panel(x,10.97,span,2.19,brick if bay else cream)
            panel(x,11.02,1.58,1.53,white,.05)
            for k in (-1,1):
                panel(x+k*.37,11.02,.66,1.4,glass[0],.07)
            sill(x,10.24,1.69,.2,.08,white)
        if i%4==0:sill(x-span*.46,5.3,.11,.14,9.5,'ded5c7')
        for floor in range(3):
            z=2.41+floor*3.1
            if door and i==count//2:
                if not floor:
                    panel(x,1.58,2,2.52,'48453f',.05)
                    panel(x,1.65,.07,2.35,'827769',.07)
                    for k in range(3):sill(x,.07+k*.13,2.8,1.55-k*.32,.14,base)
                    sill(x,2.98,3.2,1.6,.19,roof)
                    for k in (-1,1):
                        bar(x+k*.79,surface+sign*.8,3.24,1.76,1.66,.14,roof,k*.32)
                        panel(x+k*.47,2.1,.69,.79,glass[0],.09)
                        panel(x+k*.13,1.5,.045,.45,white,.105)
                    for side in (-1,1):bar(x+side*1.35,surface+sign*1.4,1.55,.09,.09,2.9,'55493d')
                    continue
                z-=.62
            w=min(span*.83,2.68 if bay else 1.65)
            h=1.88 if bay else 1.62
            panel(x,z,w,h,white,.04)
            n=3 if bay else 2
            for k in range(n):
                panel(x+w*((k+.5)/n-.5),z,w/n-.086,h-.15,glass[(i*3+k//2+floor)%4],.064)
            sill(x,z-h/2,w+.14,.21,.062,white)
            if bay:panel(x,z+.4,w,.055,white,.081)
        if i%2==0 and not end:
            # Small gabled dormers set into the lower mansard slope.
            y=surface-sign*.4
            bar(x,y,10.76,1.92,1.24,2.05,cream)
            panel(x,10.88,1.62,1.39,white,.24)
            for k in (-1,1):
                panel(x+k*.37,10.88,.665,1.23,glass[1],.26)
                bar(x+k*.54,y,11.96,1.24,1.66,.14,roof,k*.43)
            face([(x+u,surface+sign*.23,h) for u,h in [(-1,11.74),(1,11.74),(0,12.23)][:: -sign]],cream)

# The recessed wings share a continuous long wall. Roof sections meet over party walls.
parts=[(-42.9,-29.4,-9.6,5),(-29.4,-11.4,-2.4,6),(-11.4,10.5,-11.4,7),
       (10.5,27.3,-3.7,6),(27.3,40.5,-12.2,5)]
back=8.7
for i,(a,b,y,n) in enumerate(parts):
    x=(a+b)/2
    bar(x,(y+back)/2,4.45,b-a,back-y,10.9,cream)
    bar(x,(y+back)/2,-.18,b-a+.02,back-y+.08,1.66,base)
    facade(a,b,y,-1,n,i%2==0)
    # Steep red eaves and shallow upper planes.
    cross=[(y-.36,9.82),(y+1.06,12.29),(2,13.93),(back-1.06,12.29),(back+.36,9.82)]
    for (v,h),(w,k) in zip(cross,cross[1:]):
        face([(a,v,h),(b,v,h),(b,w,k),(a,w,k)],roof if h!=12.29 else 'a04132')
    for u in (a,b):
        face([(u,v,h) for v,h in (cross if u==a else cross[::-1])],brick)
    for t in (y-.32,back+.32):bar(x,t,9.83,b-a,.16,.17,'653629')
    for k in (-1,1):
        bar(x+k*(b-a)*.28,1.8,13.87,.69,.79,1.22,brick)
        bar(x+k*(b-a)*.28,1.8,14.52,.83,.94,.13,base)
    if i%2:
        facade(parts[i-1][2],y,a,1,2,end=True)
        facade(parts[i+1][2],y,b,-1,2,end=True)
facade(-42.9,40.5,back,1,28)
facade(-9.6,back,-42.9,-1,6,end=True)
facade(-12.2,back,40.5,1,6,end=True)
save('haiok224')
bpy.data.objects['haiok224']['osm']='192912485'

# Shared, terrain-mounted modules. The complete placement is in districts.blend.
def flowerbed():
    bar(0,0,.005,5.94,1.52,.49,'526437')
    for side in (-1,1):
        bar(0,side*.77,.01,6,.08,.54,'e1dfd0')
        bar(side*2.96,0,.01,.08,1.52,.54,'e1dfd0')
    for h in (.33,.59):
        bar(0,.81,h,6,.04,.05,'dadcd3')
    for k in range(40):
        x=(k-19.5)*.15
        h=.73+.07*cos(k*tau/10)
        bar(x,.85,(h+.16)/2,.087,.043,h-.16,white)
        face([(x+.045,.876,h),(x-.045,.876,h),(x,.876,h+.068)],white)
        face([(x-.045,.824,h),(x+.045,.824,h),(x,.824,h+.068)],white)
    for j in range(24):
        u,v=-2.8+j*.244,-.46+(j%4)*.31
        z=.43+.057*(j%5)
        color=('dc9832','a33228','f2bd46','ecbd81','ce4b35')[j%5]
        for k in range(5):
            angle=k*tau/5+j
            def point(r,h,t=0):
                return (u+r*cos(angle+t),v+r*sin(angle+t),h)
            face([(u,v,.23),point(.17,z-.13,-.39),point(.29,z-.06),point(.17,z-.13,.39)],
                 '789537' if k%2 else '476331')
            face([(u,v,z-.07),point(.095,z,-.56),point(.126,z+.04),point(.095,z,.56)],color)
        face([(u-.04,v-.02,z),(u+.04,v-.02,z),(u,v+.05,z)],'f8c943')
flowerbed()
save('haiokBed')
green='23644e'
for x in (-1,1):
    bar(x,0,.54,.055,.055,1.55,green)
    rod((x,0,1.3),(x,0,1.42),.06,green,.009,6)
for h in (.17,.85):
    bar(0,0,h,2,.035,.038,green)
for i in range(1,14):
    x=i/7-1
    bar(x,0,.525,.022,.023,.72,green)
# Two arched hoops per span, with a central brace.
for x in (-.5,.5):
    for j in range(8):
        def arc(k):
            a=k*tau/16
            return (x+.5*cos(a),0,.85+.34*sin(a))
        rod(arc(j),arc(j+1),.019,green,n=5)
    bar(x,0,1.02,.024,.024,.34,green)
save('haiokRail')
# Dense clipped bushes between the lawn and the railing.
for j in range(7):
    x=(j-3)*.29
    y=.12*cos(j*2.7)
    h=.67+.26*sin(j*2)
    for k in range(7):
        def tip(i,r,z):
            a=i*tau/7+j
            return (x+r*cos(a),y+r*sin(a),z)
        face([tip(k,.23,-.16),tip(k+1,.23,-.16),tip(k+1,.34,h*.61),tip(k,.34,h*.61)],'39582c')
        face([tip(k,.34,h*.61),tip(k+1,.34,h*.61),tip(k+1,.19,h),tip(k,.19,h)],
             ('567736','537335','69853e')[k%3])
        face([tip(k,.19,h),tip(k+1,.19,h),(x,y,h+.09)],'819745')
save('haiokHedge')
for name,pos in [('haiokBed',(1,13,0)),('haiokRail',(1,18,0)),('haiokHedge',(1,17,0))]:
    bpy.data.objects[name].location=pos
bpy.ops.wm.save_as_mainfile(filepath=str(root/'models/haiok.blend'),compress=True)
(root/'maps/assets/haiok.js').write_text('// Generated by tools/haiok.py\nObject.assign(districtKit,'+json.dumps(kit,separators=(',',':'))+')\n')
