"""Teatralna 3, 2011 street elevation. Rear openings and dimensions approximate."""
from pathlib import Path
import bpy,json,math
from mesh_kit import bar as b, rod, save, kit, bm
root=Path(__file__).resolve().parents[1]
scene=bpy.context.scene
scene['osm']='132224303'
def finish(name,section):
    save(name)
    ob=bpy.data.objects[name]
    ob.location=(0,0,0)
    col=bpy.data.collections.new('132224303 '+section)
    scene.collection.children.link(col)
    scene.collection.objects.unlink(ob)
    col.objects.link(ob)
    ob['osm']=scene['osm']
L=math.hypot(30,32.21)
m=L/2
b(m,-7,5.25,L,14,10.5,'a55d48')
b(m,-7,.36,L+.14,14.14,.75,'705b53')
b(m,-7,10.46,L+.45,14.5,.29,'704339')
b(m,-7,10.67,L+.84,14.88,.18,'484747')
for x in (10,32):
    b(x,-6,11.06,1.56,1.2,1.1,'935842')
    b(x,-6,11.66,1.72,1.35,.15,'665752')
for i in range(1,63):
    b(m,.006,.78+.15*i,L,.014,.014,'b3755b')
for x in (.31,L-.31):
    rod((x,.16,.13),(x,.16,10.5),.084,'766660')
def window(x,y,z,s,w,frame,glass):
    b(x,y,z,w,.16,1.95,frame)
    b(x,y+s*.09,z,w-.16,.045,1.78,glass)
    b(x,y+s*.15,z,.065,.09,1.81,frame)
    b(x,y+s*.15,z+.54,w-.1,.08,.062,frame)
    b(x,y+s*.14,z-.98,w+.25,.092,.27,'d0bdaa')
for j in range(3):
    y=1.92+3.32*j
    for i in range(14):
        x=2.15+i*(L-4.3)/13
        window(x,-14.05,y,-1,1.55,'d4c8b7','51555a')
    for i,x in enumerate((3.5,7,9.5,12.7,16,19,22,25,28,31.3,34.5,37,40.5)):
        if not j and (x<8 or x>36 or x==19):continue
        window(x,.11,y,1,2.1 if i%3==0 else 1.37,
               'dbd5c9' if (i+j)%4==0 else '573b31',('474951','394450','615455')[(i+2*j)%3])
for x,frames in [(3.5,['d1d6dc','808994']),(12.7,['783630','493b35']),
                 (31.3,['337390','5e4439']),(40.5,['b5ae9e','84766b'])]:
    for j,c in enumerate(frames):
        z=3.54+j*3.32
        b(x,.78,z,3.54,1.67,.2,'c8bfb2')
        b(x,.78,z+.61,3.34,1.55,1.1,c)
        b(x,.78,z+2.17,3.26,1.5,2.05,'4a5b69')
        for k in range(5):
            b(x-1.63+.815*k,1.57,z+2.18,.075,.105,2.16,c)
        for h in (1.17,2.7,3.19):
            b(x,1.57,z+h,3.34,.12,.08,c)
            for s in (-1,1):b(x+s*1.65,.78,z+h,.082,1.55,.08,c)
        b(x,.82,z+3.31,3.6,1.76,.12,'4c4542')
for x,s,color in [(3.92,1,'dfc897'),(L-3.92,-1,'deaf58')]:
    b(x,.18,1.83,7.85,.54,3.48,color)
    for j in range(6):b(x,.46,.99+.43*j,7.83,.04,.038,'ad8453')
    window(x-s*.56,.57,1.96,2,2.7,'e7ddcb','434748')
    b(x,.94,3.55,7.91,2.02,.16,'77483f' if s==1 else 'a68c64')
for x in (6.34,19,L-6.34):
    if x==19:
        b(x,.36,1.79,3.25,.84,3.56,'bd9c75')
        b(x,1.02,3.62,3.64,2.32,.37,'5e4d47')
    b(x,.82,1.94,1.51,.18,2.59,'e1d6c7')
    b(x,.93,1.94,1.28,.06,2.4,'37404a')
    b(x,.99,2.72,1.38,.09,.08,'ded7cb')
    b(x+.46,1.03,1.83,.045,.09,.45,'cdac76')
# Street-facing sign board, window grilles and a low metal guard on the landings.
b(3.5,1.99,3.98,3.93,.16,.85,'e3ded8')
for x in (9.5,12.7,16,22,25,28,31.3,34.5):
    w=2.1 if x in (12.7,22,31.3) else 1.37
    for j in range(7):
        b(x+(j-3)*w/8,.34,1.93,.024,.032,1.78,'453c38')
    for h in (1.36,2.38):b(x,.34,h,w,.035,.038,'483936')
finish('teatralnaThree','building')
for x in (6.34,19,L-6.34):
    for j in range(5):
        b(x,2.02-j*.18,.075+.15*j,2.64,2.38-j*.36,.15,'8b6960')
    for s in (-1,1):
        u=x+s*1.26
        for j in range(6):
            rod((u,3.05-.35*j,.13+.14*j),(u,3.05-.35*j,1.1+.14*j),.032,'4d4441',n=6)
        rod((u,3.05,1.1),(u,1.3,1.8),.049,'483d35',n=6)
for x in (2.4,L-2.4):
    b(x,1.56,.36,4.52,2.26,.72,'b79573')
    b(x,2.65,.99,4.52,.16,.57,'caab80')
    for k in range(4):
        b(x-1.95+1.3*k,2.65,1.48,.04,.05,.52,'514b42')
    for h in (1.42,1.71):b(x,2.65,h,4.05,.05,.05,'514b42')
finish('teatralnaSteps','site')
bm.free()
path=root/'models/teatralna-132224303.blend'
bpy.ops.wm.save_as_mainfile(filepath=str(path),compress=True)
bpy.ops.wm.open_mainfile(filepath=str(path))
for name,(coords,faces) in kit.items():
    ob=bpy.data.objects[name]
    assert ob['osm']=='132224303' and ob.location.length==0
    mesh=ob.data
    assert coords==[round(k,5) for v in mesh.vertices for k in (v.co.x,v.co.z,-v.co.y)]
    actual={}
    for tri in mesh.loop_triangles:
        actual.setdefault('#'+mesh.materials[tri.material_index].name,[]).extend(tri.vertices)
    assert actual==faces
(root/'maps/assets/teatralnaThree.js').write_text('const teatralnaThree='+json.dumps(kit,separators=(',',':'))+'\n')
