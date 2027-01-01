"""Heroiv 72-yi Bryhady 3. Origin at NW street corner. +Y towards the green."""
from math import hypot,pi
from mesh_kit import bar,bm,rod
from square_kit import face,rotate
from site_export import scene,finish,export

scene['osm']='132151223'
length=hypot(25.4,29.31)
depth=hypot(9.6,8.3)
wall,trim,base,roof='d9d4c9','ebe5d8','514d48','625e57'
door=22.3
def window(t,w):
    bar(t,.046,1.98,w+.24,.19,1.99,trim)
    bar(t,.157,1.98,w,.06,1.81,'3d4d55')
    for j in range(1,3):
        bar(t+w*(j/3-.5),.205,1.98,.058,.06,1.82,'bcb9ac')
    bar(t,.204,2.38,w,.06,.058,trim)
    bar(t,.16,1.01,w+.31,.39,.09,'918a7f')
    bar(t,.13,3.01,w+.36,.26,.12,trim)

bar(length/2,-depth/2,1.94,length,depth,3.88,wall)
bar(length/2,-depth/2,-.54,length+.16,depth+.16,1.92,base)
bar(length/2,-depth/2,.45,length+.22,depth+.22,.085,'989088')
for x,y,a,L,windows in [
    (0,0,0,length,[3.2,5.25,7.3,15.72,26.8,33.6,35.42]),
    (length,0,-pi/2,depth,[3.5,8.9]),
    (length,-depth,pi,length,[3,7,11,15,23,27,31,35]),
    (0,-depth,pi/2,depth,[4.3,8.2])]:
    prior=set(bm.verts)
    for t in windows:window(t,1.21 if t in (3.2,5.25,7.3,33.6,35.42) else 1.59)
    for t in (.32,L-.32):
        bar(t,.05,2.08,.46,.14,3.34,trim)
        rod((t,.29,.26),(t,.29,3.67),.061,'686662')
        rod((t,.29,.26),(t,.52,.17),.064,'686662')
    bar(L/2,.08,3.59,L,.19,.16,trim)
    bar(L/2,.16,3.79,L+.36,.42,.18,'aba493')
    bar(L/2,.35,3.88,L+.69,.11,.14,'504c46')
    rotate(prior,a,x,y)

# Hipped roof with standing seams, including short hips over the ends.
r=depth/2
corners=[(-.36,.36,3.93),(length+.36,.36,3.93),(length+.36,-depth-.36,3.93),(-.36,-depth-.36,3.93)]
left,right=(r,-r,6.51),(length-r,-r,6.51)
for i,ridge in enumerate([(left,right),(right,),(right,left),(left,)]):
    face([corners[(i+1)%4],corners[i],*ridge],roof)
    rod(corners[i],ridge[0],.067,'777169')
rod(left,right,.087,'787267')
for j in range(1,49):
    x=length*j/49
    run=min(x,length-x,r)
    for s in (-1,1):
        rod((x,-r+s*(r+.36),3.93),(x,-r+s*(r-run),3.93+2.58*run/(r+.36)),.014,'777269',n=5)

bar(door,.09,1.48,2.46,.22,2.85,trim)
bar(door,.21,1.46,2.13,.098,2.7,'304859')
for s in (-1,1):
    t=door+s*.515
    bar(t,.28,1.46,.99,.078,2.54,'46799b')
    for z in (.76,1.92):bar(t,.33,z,.77,.042,.92,'396685')
    bar(door+s*.105,.385,1.36,.043,.08,.32,'cbc7ba')
bar(door,.41,2.99,2.65,.85,.11,'626666')
bar(2,.13,2.45,.85,.09,.43,'38546b')
finish('brigadeThreeHouse','building')
for j in range(40):
    bar((j+.5)*length/40,1.23,.006,length/40-.012,1.65,.066,
        ['aaa397','a39e94','a8a598'][j%3])
for j in range(9):
    bar(door,2.49+j*.86,.007,2.44,.85,.071,'aba499')
    for s in (-1,1):bar(door+s*1.25,2.49+j*.86,.036,.096,.85,.11,'c6bfb1')
bar(door,.51,.092,2.63,.93,.21,'827b71')
finish('brigadeThreeSite','site')
export('brigadeThree-132151223.blend','brigadeThreeKit')
