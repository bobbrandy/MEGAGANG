"""Hotel and terrace. Street axis runs from the north-east corner to the south-west."""
from mesh_kit import bar,rod,bm,slot_for
from site_export import scene,finish,export
from math import hypot,sin,cos,tau
scene['osm']='96712814'
L=hypot(20.8,19.4)
dark,white,orange,glass,frame='393637','eceae6','ea7638','4b6571','252729'
def b(t,d,y,w,r,h,c):
    bar(t,-d,y,w,r,h,c)
def window(t,d,y,w,h,n,sign=1):
    b(t,d,y,w,.15,h,frame)
    b(t,d+sign*.083,y,w-.14,.052,h-.15,glass)
    for j in range(1,n):
        b(t+w*(j/n-.5),d+sign*.123,y,.066,.059,h,frame)
    b(t,d+sign*.115,y+h*.27,w,.069,.062,frame)
    for side in (-1,1):
        for j in range(3):
            b(t+side*(w/2-.16-.095*j),d+sign*.115,y-.13,.094,.023,h-.6,
              'a49f91' if j%2 else 'bcb9ad')
# Upper volume, yard and end elevations estimated from the outline and 2011 shell.
b(L/2,-7.12,4.81,L,14.24,9.62,white)
b(L/2,-10.01,11.12,L,8.46,3.04,white)
for d,y,r in [(-10,12.68,8.62),(-2.87,9.65,5.87)]:
    b(L/2,d,y,L+.15,r,.14,dark)
for t in (6.2,21.3):
    b(t,-9.6,13.07,1.52,1.15,.72,'787778')
    b(t,-9.6,13.46,1.68,1.26,.1,frame)
for j in range(8):
    t=L*(j+.5)/8
    for k in range(4):
        window(t,-14.29,1.94+3.04*k,1.7,1.82,2,-1)
    window(t,-5.7,11.18,1.64,1.78,2)
for x,side in [(0,-1),(L,1)]:
    for d in (-2.4,-7.7,-11.9):
        for k in range(3 if d>-5 else 4):
            y=1.94+3.04*k
            b(x,d,y,.2,1.64,1.83,frame)
            b(x+side*.12,d,y,.08,1.48,1.66,glass)
            b(x+side*.18,d,y,.06,.062,1.7,frame)
# Project the orange upper storey over the recessed glass entrance.
b(2.07,.42,4.78,4.14,.86,9.56,dark)
b(12.99,.53,5.78,17.7,1.14,4.48,orange)
b(12.99,1.13,5.99,17.68,.083,2.13,dark)
b(10.94,.52,8.76,21.88,1.16,1.48,white)
for t in (6.32,12.88,19.35):
    window(t,1.23,6,2.52,2.11,3)
for t in (23.55,26.8):
    b(t,.075,4.75,2.68,.2,9.5,white if t<25 else dark)
    for k in range(3):
        window(t,.25,1.99+3*k,1.27,1.79,2)
for j in range(3):
    window(6.11+3.88*j,.24,2.03,3.88,3.09,4)
b(16.06,.78,2.02,.54,.73,3.07,'56504f')
window(18.9,.14,1.99,4.76,3.07,4)
for t in (18.71,19.09):
    b(t,.39,1.71,.045,.099,.96,'c9c4b8')
for t in (5,10,15,20):
    for z in (4.69,7.53):b(t,1.324,z,.106,.017,.19,'eee6cd')
    b(t,1.23,7.53,.125,.18,.28,'ada8a2')
    b(t,1.23,4.69,.125,.18,.28,'ada8a2')
finish('cityPark14Hotel','building')
stone='55575b'
b(14.55,2.49,.085,23.5,5,.79,stone)
for j in range(4):
    depth=6.55-j*.39
    b(18.84,(depth+4.99)/2,.06+j*.12,5.74,depth-4.99,.12,stone)
    b(18.84,depth,.106+j*.12,5.76,.062,.032,'b0aca5')
for a,end in [(2.8,15.95),(21.72,26.3)]:
    for h in (.84,1.14,1.44):
        b((a+end)/2,4.96,h,end-a,.055,.061,'a3a6a4')
    for j in range(5):
        b(a+(end-a)*j/4,4.96,.97,.061,.061,1,'949998')
for t in (5,7.6,10.2,12.8):
    rod((t,-4.24,.48),(t,-4.24,1.07),.24,'ad7149',.36)
    for j in range(9):
        a=j*tau/9
        rod((t,-4.24,1),(t+.42*cos(a),-4.24+.42*sin(a),1.59+.27*sin(3*a)),.125,
            ['53733e','889d47','486935'][j%3],.012,n=5)
# Joints in the outdoor paving, ending at the lip of the top step.
for k in range(1,39):b(2.8+k*.6,2.49,.481,.012,4.98,.005,'7a7c7e')
for k in range(1,9):b(14.55,k*.6,.481,23.5,.012,.005,'7a7c7e')
b(18.9,.78,.49,3.25,.78,.021,'343537')
for j in range(18):b(17.37+j*.18,.78,.504,.023,.76,.01,'636568')
# Terrace lounge furniture and fabric parasol.
x,d=24,2.8
rod((x,-d,.48),(x,-d,3.66),.044,'735038')
for j in range(8):
    p,q=[(x+2.25*cos(a),-d+2.25*sin(a),3.12) for a in (j*tau/8,(j+1)*tau/8)]
    face=bm.faces.new([bm.verts.new(v) for v in [(x,-d,3.66),p,q]])
    face.material_index=slot_for('41444a')
    rod((x,-d,2.8),((x+p[0])/2,(-d+p[1])/2,3.36),.022,'88583b',n=5)
    rod((x,-d,3.61),p,.029,'825937',n=5)
for t in (22.52,25.48):
    b(t,d,.75,.91,2.25,.48,'473b38')
    for side in (-1,1):
        b(t,d+side*.54,1.02,.89,1.055,.15,'645462')
        b(t+(.25 if t>x else -.25),d+side*.54,1.31,.2,.93,.49,'554253')
    b(t+(.41 if t>x else -.41),d,1.22,.14,2.26,.73,'453c39')
    for s in (-1,1):
        b(t,d+s*1.08,1.04,.92,.126,.46,'453c39')
b(x,d,.8,1,1.6,.59,'493d3a')
b(x,d,1.12,1.08,1.67,.065,'62706d')
# Slope only along the approach. Keep both edges at the same elevation.
before=set(bm.verts)
for j in range(7):
    b(18.84,6.55+(j+.5)*.51,-.14,5.74,.51,.28,'999692' if j%2 else '959192')
for vert in set(bm.verts)-before:
    vert.co.z+=.07*(vert.co.y+6.55)
    if vert.co.z>-.27:
        assert abs(vert.co.z-.07*(vert.co.y+6.55))<.001
for j in range(8):
    a=j*tau/8
    q=(x+2.25*cos(a),-d+2.25*sin(a),3.12)
    r=(x+2.25*cos(a+tau/8),-d+2.25*sin(a+tau/8),3.12)
    face=bm.faces.new([bm.verts.new(v) for v in [(x,-d,3.63),r,q]])
    face.material_index=slot_for('413831')
finish('cityPark14Terrace','site')
export('citypark-96712814.blend','cityPark14Site')
