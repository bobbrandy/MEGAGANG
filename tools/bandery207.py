"""Stepana Bandery 207. DIM.RIA 35135019, visible house number on the corner.
Local +Y faces the road. Rear elevation and veranda depth are estimates.
"""
import json,sys
from math import atan2,cos,sin,pi
from pathlib import Path
from mathutils import Matrix
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'tools'))
from mesh_kit import bpy,bm,slot_for,kit,bar,rod,save

blue='a8bbce'
white='eeeae1'
slate='626b74'
glass='426076'
tin='666560'
iron='393c40'
centre=-1.24

def face(points,c):
    bm.faces.new([bm.verts.new(p) for p in points]).material_index=slot_for(c)

def pane(x,y,z,w,h,cols,rows):
    bar(x,y+.04,z,w+.14,.12,h+.14,white)
    bar(x,y+.111,z,w,.041,h,glass)
    for k in range(1,cols):
        bar(x+w*(k/cols-.5),y+.15,z,.048,.045,h,white)
    for f in rows:
        bar(x,y+.15,z+h*(f-.5),w,.045,.042,white)
    bar(x,y+.135,z-h/2-.055,w+.24,.29,.068,slate)

def window(x,y):
    pane(x,y,1.79,1.15,1.62,2,[.57,.79])
    for s in (-1,1):
        for k in range(5):
            w=.085*(k+1)
            bar(x+s*(.64+w/2),y+.044,2.38+.112*k,w,.109,.114,white)
    for dx in (-.53,0,.53):
        for k in range(4):
            bar(x+dx,y+.055,.82-.085*k,.24-.047*k,.121,.081,white)

bar(centre,0,1.53,7.36,7.26,3.06,blue)
bar(centre,0,-.27,7.42,7.32,1.02,iron)
bar(centre,0,.29,7.43,7.33,.16,white)
bar(centre,0,3.07,7.49,7.4,.33,white)
for s in (-1,1):
    for d in (-1,1):
        bar(centre+s*3.54,d*3.5,1.69,.36,.36,2.81,white)
    face([(centre-3.68,s*3.63,3.17),(centre+3.68,s*3.63,3.17),(centre,s*3.63,5.86)],slate)
    for k in range(15):
        bar(centre,s*3.65,3.31+k*.163,7.02-k*.446,.056,.028,iron)
    angle=atan2(2.69,3.68)
    bar(centre+s*1.98,0,4.43,4.98,7.96,.14,tin,s*angle)
    for j in range(47):
        bar(centre+s*1.98,j*.17-3.91,4.518,4.96,.031,.044,'88857c',s*angle)
    for y in (-3.99,3.99):
        bar(centre+s*1.98,y,4.43,5.05,.1,.18,white,s*angle)
    rod((centre+s*3.88,-3.98,2.98),(centre+s*3.88,3.98,2.98),.085,slate)
rod((centre,-4,5.93),(centre,4,5.93),.105,'92928a')
bar(centre+.84,-1.23,5.47,.56,.63,1.56,'b1a38b')
bar(centre+.84,-1.23,6.26,.68,.74,.15,'928573')
for k in range(15):
    bar(centre+(k-7)*.486,3.716,2.93,.164,.1,.115,white)
for dx in (-1.68,1.68):
    window(centre+dx,3.63)
# Fanlight with three radial muntins above a double casement.
pane(centre,3.69,3.94,1.26,.74,2,[])
pivot=(centre,3.802,4.31)
def arc(a):
    return centre+.63*cos(a),3.802,4.31+.8*sin(a)
for j in range(16):
    a,b=arc(pi*j/16),arc(pi*(j+1)/16)
    face([pivot,b,a],glass)
    rod(a,b,.038,white,n=6)
    if j in (4,8,12):rod(pivot,a,.019,white,n=5)
rod(arc(0),arc(pi),.036,white)
# Set-back porch, side lights and a single sloping roof.
bar(3.66,-1.25,1.4,2.44,4.74,2.8,'b4c6ce')
bar(3.66,-1.25,-.3,2.46,4.8,1.06,iron)
bar(3.66,-1.22,2.91,2.87,5.38,.13,tin,.12)
bar(3.66,1.47,2.88,2.87,.08,.14,slate,.12)
bar(3.66,1.18,1.42,1.32,.16,2.33,white)
for s in (-1,1):
    bar(3.66+s*.297,1.29,1.395,.577,.1,2.26,'453531')
    bar(3.66+s*.096,1.36,1.2,.042,.08,.27,'ab8957')
    pane(3.66+s*.88,1.12,1.8,.29,1.37,1,[.19,.79])
bar(3.66,1.64,.112,2.39,.96,.22,'9b8b7b')
bar(3.66,1.52,.245,2.24,.64,.09,'b6a391')
for x in (2.43,-4.91):
    rod((x,3.8,.17),(x,3.8,3.09),.068,slate)
    rod((x,3.8,.17),(x,4.08,.12),.068,slate)
# Turn the local window planes to the side and back walls.
for x,y,a,w in [(2.44,2.38,-pi/2,1.06),(4.88,-1.25,-pi/2,2.7),
                 (-4.92,1.6,pi/2,1.15),(-4.92,-1.5,pi/2,1.15),
                 (-2.85,-3.63,pi,1.15),(.39,-3.63,pi,1.15)]:
    start=set(bm.verts)
    pane(0,0,1.76,w,1.48,5 if w>2 else 2,[.55,.8])
    transform=Matrix.Translation((x,y,0)) @ Matrix.Rotation(a,4,'Z')
    for vertex in set(bm.verts)-start:
        vertex.co=transform@vertex.co
# Narrow flashing below the boarded gable and downpipe at the porch.
face([(-4.95,3.69,3.45),(-4.95,4.17,3.19),(2.47,4.17,3.19),(2.47,3.69,3.45)],tin)
bar(centre,4.16,3.18,7.44,.07,.07,iron)
for j in range(43):
    x=-4.89+j*.173
    rod((x,3.69,3.46),(x,4.17,3.2),.012,'858581',n=4)
rod((2.55,3.47,.37),(2.55,3.47,2.77),.022,'b09043')
rod((2.55,3.47,2.77),(2.55,1.15,2.77),.022,'b09043')
# Small metal number plate. The observer faces local -Y, so digits run toward -X.
bar(2.18,3.714,1.99,.29,.025,.155,white)
for x,segments in [(2.263,'abged'),(2.18,'abcdef'),(2.097,'abc')]:
    for k,(dx,dz) in zip('abcdefg',[(0,1),(-1,.5),(-1,-.5),(0,-1),(1,-.5),(1,.5),(0,0)]):
        if k in segments:
            bar(x+.027*dx,3.735,1.99+.052*dz,.012 if dx else .06,.012,.054 if dx else .011,iron)
save('bandery207')
bpy.ops.wm.save_as_mainfile(filepath=str(root/'models/bandery207.blend'),compress=True)
(root/'maps/assets/bandery207.js').write_text('Object.assign(districtKit,'+json.dumps(kit,separators=(',',':'))+')\n')
