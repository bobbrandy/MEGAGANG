"""Two entrances facing the street beside the museum. Local X runs left to right."""
import json
from math import hypot,atan2
from mesh_kit import bar,rod,bm,slot_for,paint
import bmesh
from site_export import root,scene,finish,export
from mathutils import Matrix
scene['osm']='98649872'
nodes,rings,slope,tone=json.loads((root/'maps/roof-data.js').read_text().split('=',1)[1])[scene['osm']]
length=hypot(23.61,19.2)
cream,stone,trim,glass='b36549','934a3b','eee9df','455765'
def local(x,z,r):
    dx,dz=x-375.29,z-601.92
    return ((23.61*dx-19.2*dz)/length,(-19.2*dx-23.61*dz)/length,6.5+r*slope)
points=[local(*v) for v in nodes]
roof=[bm.verts.new(v) for v in points]
for ring in rings:
    f=bm.faces.new([roof[j] for j in ring])
    f.normal_update()
    if f.normal.z<0:f.normal_flip()
    f.material_index=slot_for(tone)
for a,b in [(0,4),(1,4),(2,5),(3,5),(4,5)]:
    rod(points[a],points[b],.074,'57565a',n=6)
def box(t,d,y,w,r,h,c):
    bar(t,-d,y,w,r,h,c)
def pane(t,y,w,h,d=.2,c=trim):
    box(t,d,y,w,.16,h,c)
    box(t,d+.09,y,w-.14,.07,h-.14,glass)
    box(t,d+.16,y,.061,.061,h,c)
    box(t,d+.16,y+.23*h,w,.058,.061,c)
    box(t,d+.1,y-h/2,w+.21,.35,.091,c)

def balcony(t,y,c):
    box(t,.68,y-1.11,3.54,1.58,.18,'aba098')
    for s in (-1,1):
        box(t+s*1.63,.69,y,.1,1.43,2.1,c)
    box(t,1.36,y-.58,3.35,.17,1.06,c)
    for k in (-1,0,1):
        pane(t+k*1.08,y+.54,1.08,1.26,1.38,c)
    box(t,.72,y+1.23,3.54,1.64,.13,'666262')
for i in range(4):
    x,y,_=points[(i+1)%4]
    u,v,_=points[i]
    l=hypot(u-x,v-y)
    prior=set(bm.verts)
    box(l/2,-.12,3.23,l,.24,6.54,cream)
    box(l/2,.02,.32,l,.13,.69,'756864')
    box(l/2,0,6.46,l+.45,.49,.19,'544d48')
    for t in (.19,l-.19):
        rod((t,-.17,.23),(t,-.17,6.43),.055,'686562',n=6)
        rod((t,-.17,.23),(t,-.39,.12),.056,'686562',n=6)
    if i==1:
        for j in range(1,43):
            box(l/2,.006,.68+.13*j,l,.009,.011,'a55b43')
        for t in (6.4,13.7,17.3,23.9):
            pane(t,1.81,1.83,1.62)
            if 10<t<20:
                for k in range(-4,5):box(t+k*.185,.407,1.81,.023,.023,1.54,'453e38')
                for level in (1.39,2.1):box(t,.409,level,1.79,.029,.026,'453e38')
            if 10<t<20:pane(t,4.93,1.91,1.62)
        balcony(6.4,4.77,trim)
        balcony(23.9,4.77,'81958b')
        for k in range(12):
            box(22.36+.28*k,1.46,4.18,.042,.044,.92,'435953')
        for t in (9.8,20.9):
            pane(t,4.77,1.18,1.43,.14,'774c36')
            box(t,.04,1.24,1.82,.14,2.52,'332823')
            box(t,.12,1.13,1.25,.079,2.21,'503a30')
            box(t+.41,.19,1.12,.05,.1,.33,'c1ac89')
            for side in (-1,1):
                box(t+side*.88,.23,1.28,.19,.52,2.57,stone)
                rod((t+side*.83,0,1.94),(t+side*.83,-1.23,2.49),.04,'493d32',n=5)
            for k in range(13):
                a=t+(k-6)*.18
                rod((a,0,2.89),(a,-1.49,2.47),.114,'727575',n=8)
        box(15.3,-1.86,7.36,1.63,2.32,1.15,stone)
        pane(15.3,7.45,.81,.76,-.67)
        for k in range(6):
            box(15.3,-1.86,7.97+.08*k,1.63-.25*k,2.32,.09,stone)
        for side in (-1,1):
            plane_start=set(bm.verts)
            box(0,0,0,1.25,2.71,.12,'68554b')
            roof_plane=Matrix.Translation((15.3+side*.51,1.8,8.15)) @ Matrix.Rotation(side*.55,4,'Y')
            for vert in set(bm.verts)-plane_start:vert.co=roof_plane @ vert.co
    elif i==3:
        for t in (5,8,12,16,20,24):
            for h in (1.81,4.93):pane(t,h,1.54,1.58)
    transform=Matrix.Translation((x,y,0)) @ Matrix.Rotation(atan2(v-y,u-x),4,'Z')
    for vert in set(bm.verts)-prior:vert.co=transform @ vert.co
finish('museumHomeHouse','building')
for t in (9.8,20.9):
    box(t,.76,.072,2.24,1.54,.16,'978f82')
    box(t,3.44,.012,1.62,3.86,.049,'afa89c')
    prior=set(bm.verts)
    box((t+15.3)/2,6.7,.009,6.35,1.62,.047,'afa89c')
    mid=Matrix.Translation(((t+15.3)/2,-6.7,0))
    rot=mid @ Matrix.Rotation(atan2(-2.86,15.3-t),4,'Z') @ mid.inverted()
    for vert in set(bm.verts)-prior:vert.co=rot @ vert.co
for start in (1,18):
    for k in range(7):
        t=start+2*k
        box(t,8.5,.51,.08,.08,1.08,'453c32')
        if k<6:
            for h in (.18,.54,.91):box(t+1,8.5,h,2,.037,.04,'57493b')
            for j in range(1,6):box(t+j/3,8.5,.54,.026,.03,.77,'554c40')
# Keep a gap beside both paths and at the central gate.
for j,t in enumerate((2.3,3.8,5.2,6.6,8.2,22.7,24.3,25.9,27.5,28.9)):
    for k in (-1,0,1):
        m=Matrix.Translation((t+k*.41,-7.61+.15*k,.37)) @ Matrix.Diagonal((.65,.53,.46+.09*((j+k)%4),1))
        paint(bmesh.ops.create_icosphere(bm,subdivisions=1,radius=1,matrix=m),('526338','6b7846','78864a')[(j+k)%3])
finish('museumHomeYard','site')
export('museum-home-98649872.blend','museumHomeSite')
