"""No. 2. Square frontage runs southeast, street along negative local Y."""
import json
from math import hypot,atan2
from mesh_kit import bar,rod,bm,slot_for
from site_export import root,scene,finish,export
from mathutils import Matrix
scene['osm']='95928822'
nodes,rings,slope,tone=json.loads((root/'maps/roof-data.js').read_text().split('=',1)[1])[scene['osm']]
length=hypot(32.2,34.61)
def local(x,z,r):
    dx,dz=x-574.2,z-495.7
    return ((32.2*dx+34.61*dz)/length,(34.61*dx-32.2*dz)/length,12.3+r*slope)
points=[local(*v) for v in nodes]
roof=[bm.verts.new(v) for v in points]
for ring in rings:
    f=bm.faces.new([roof[j] for j in ring])
    f.normal_update()
    if f.normal.z<0:f.normal_flip()
    f.material_index=slot_for(tone)
cream,stone,trim,glass='e9dfc9','766c65','f8f3df','425362'
red,dark='913838','483539'
def box(t,d,y,w,r,h,c):
    bar(t,-d,y,w,r,h,c)

# Facade axes point away from the corner tower on each street.
def wing(t,d,y,w,r,h,c):
    bar(-d,t,y,r,w,h,c)

def pane(b,t,y,width,height,frame):
    b(t,.105,y,width+.17,.21,height+.17,frame)
    b(t,.23,y,width,.078,height,glass)
    b(t,.29,y,.06,.06,height,frame)
    b(t,.29,y+height*.24,width,.06,.062,frame)
    b(t,.23,y-height/2-.08,width+.32,.42,.085,trim)

for i in range(8):
    x,y,_=points[(i+1)%8]
    u,v,_=points[i]
    l=hypot(u-x,v-y)
    prior=set(bm.verts)
    box(l/2,-.12,6.12,l,.24,12.36,cream)
    box(l/2,.045,.36,l,.18,.74,stone)
    box(l/2,.1,11.63,l+.22,.31,1.43,red)
    box(l/2,.17,10.88,l+.23,.42,.13,dark)
    if i not in (2,3,4) and l>8:
        n=round(l/3.45)
        for j in range(n):
            for k in range(3 if i in (0,1) else 4):
                pane(box,(j+.5)*l/n,2.1+k*(3.25 if i in (0,1) else 2.45),1.69,1.56,stone)
    transform=Matrix.Translation((x,y,0)) @ Matrix.Rotation(atan2(v-y,u-x),4,'Z')
    for vert in set(bm.verts)-prior:
        vert.co=transform @ vert.co

for b,w,n in [(box,47.2,13),(wing,42.96,12)]:
    front=b==box
    for j in range(n):
        t=8.67+j*(2.78 if front else 2.68)
        if front:
            b(t,.055,5.08,2.19,.18,9.12,'aea597')
            b(t-1.39,.225,5.04,.5,.5,9.82,trim)
        for k in range(3 if front else 4):
            if k==0 and front and j>=11:continue
            y=(2,5.18,8.48)[k] if front else 1.79+2.56*k
            pane(b,t,y,1.78,2.33 if front and k==2 else 1.62,dark if front or not k else trim)
            if not k:
                for m in range(-4,5):b(t+.19*m,.37,y,.023,.04,1.62,stone)
                for dy in (-.43,.43):b(t,.37,y+dy,1.81,.032,.026,stone)
        if j in (2,6,9,10):
            b(t+.68,.57,3.8,.82,.55,.55,trim)
            b(t+.76,.86,3.8,.43,.04,.43,'7a7b77')
    for t in (7.2,w-3.1):
        b(t,.34,5.49,.117,.18,10.97,'726b62')
    for j in range(6):
        t=9.8+j*6.05
        b(t,.285,11.64,.95,.073,.72,'73312f')
        b(t,.31,11.64,.8,.09,.58,dark)
        for m in (-1,0,1):b(t,.39,11.64+m*.135,.72,.05,.04,stone)

box(3.43,-3.43,8.48,7.28,7.28,16.96,cream)
box(3.43,-3.43,16.65,7.55,7.55,1.59,red)
box(3.43,-3.43,15.87,7.71,7.71,.16,dark)
apex=bm.verts.new((3.43,3.43,19.7))
corners=[bm.verts.new((3.43+3.84*x,3.43+3.84*y,17.4)) for x,y in [(-1,-1),(1,-1),(1,1),(-1,1)]]
for j in range(4):
    bm.faces.new([corners[j-1],corners[j],apex]).material_index=slot_for(red)
rod((3.43,3.43,19.65),(3.43,3.43,22.63),.045,stone)
for y,c in [(22.29,'216aa3'),(21.87,'e7bf48')]:box(4.09,-3.43,y,1.31,.045,.42,c)
for b in (box,wing):
    b(3.12,.47,8.83,6.27,1.16,10.94,dark)
    for k in range(4):
        for j in range(5):
            b(.61+1.23*j,1.09,4.79+2.66*k,1.16,.11,2.04,'546978')
    b(3.23,1.03,3.27,6.9,2.73,.21,trim)
    b(3.23,.38,1.55,5.47,.38,3.12,trim)
    for k in range(4):
        b(3.12,1.16,3.72+2.66*k,6.26,.072,.077,'312e33')
    for j in range(5):
        b(1.11+j*1.06,.62,1.7,.98,.12,2.54,'50616b')
        b(1.11+j*1.06,.7,2.47,1.02,.051,.081,trim)
    for j in (0,4):
        b(1.11+j*1.06,.71,.36,1.02,.07,.63,trim)
    for t in (2.98,3.35):
        b(t,.77,1.29,.045,.086,.51,'d7d2c4')
# Recessed doors on the last two bays of the square frontage.
for x in (39.25,42.03):
    box(x,.34,1.55,1.78,.41,3.12,dark)
    box(x,.56,1.52,1.55,.09,2.86,'35454b')
    box(x-.59,.66,1.38,.05,.07,.55,trim)
for x in (37.6,40.64):box(x,.56,2.12,1.02,.08,.51,'263b69')
finish('mudroho2Office','building')
for x in (.46,6.34):
    rod((x,-1.95,0),(x,-1.95,3.23),.108,stone)
box(40.9,1.64,3.34,10.88,3.61,.21,'ad997c')
for x in (36.14,45.66):
    box(x,3.08,1.64,.23,.23,3.28,'bba68f')
    box(x,3.08,.17,.37,.37,.34,stone)
    box(x,3.08,3.16,.41,.41,.14,trim)
for j in range(10):box(36.4+j,1.66,3.228,.035,3.49,.032,'806c58')
finish('mudroho2Portico','site')
for j in range(26):
    t=8.5+j
    box(t,5.15,.016,1,3.7,.12,'798253')
    for d in (3.3,7):box(t,d,.065,1,.15,.19,'d4cbbc')
for t in (8,34):box(t,5.15,.065,.16,3.81,.19,'d4cbbc')
for t,h in [(10,.69),(13,.54),(18,1.28),(24,1.55),(29,.76),(32,.66)]:
    rod((t,-5.15,.04),(t,-5.15,h*.58),.31,'475d32',.61)
    rod((t,-5.15,h*.58),(t,-5.15,h),.61,'556e43',.25)
finish('mudroho2Lawn','grounds')
export('mudroho2-95928822.blend','mudroho2Site')
