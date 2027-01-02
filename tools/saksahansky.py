"""Saksahansky Theatre, Club Lane 1. Local +Y faces the lane, in metres."""
import json
from math import atan2, cos, sin, pi, hypot
from mesh_kit import bm,slot_for,bar,rod
from site_export import root,scene,finish,export

scene['osm']='108637774'
a=atan2(-62.82,-61.1)
def local(x,z):
    return ((x-535.60)*cos(a)+(z-173.23)*sin(a),(x-535.60)*sin(a)-(z-173.23)*cos(a))
rows=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
path=next(r[1] for r in rows if len(r)>4 and r[4]==108637774)
plan=[local(*map(float,s.split(','))) for s in path[1:].split()[:-1]]
from square_kit import face,rotate
wine='8c2732'
stucco='dfab91'
base='8d4435'
iron='543c33'
bronze='ab7044'
glass='434751'
def deck(ring,z,tone):
    f=bm.faces.new([bm.verts.new((x,y,z)) for x,y in ring])
    f.normal_update()
    if f.normal.z<0:f.normal_flip()
    f.material_index=slot_for(tone)
def shell(ring,b,h,tone,roof):
    for (x,y),(u,v) in zip(ring,ring[1:]+ring[:1]):
        face([(x,y,b),(x,y,h),(u,v,h),(u,v,b)],tone)
    deck(ring,h,roof)

shell(plan,-2,1.08,base,base)
shell(plan,1.08,5.72,stucco,'74635a')
# Raised stage within the rear projection. Keep the low street elevation.
stage=plan[4:8]+[(plan[7][0],-11),(plan[4][0],-11)]
shell(stage,5.72,12.12,'bf8f79','615654')
shell(stage,12.12,12.42,'886954','645652')
length=hypot(61.1,62.82)
for s in [-1,1]:
    face([(0,-5+s*5,5.74),(length,-5+s*5,5.74),(length-5,-5,8.17),(5,-5,8.17)][::(-s)],'786b5d')
face([(0,0,5.74),(5,-5,8.17),(0,-10,5.74)],'786b5d')
face([(length,0,5.74),(length,-10,5.74),(length-5,-5,8.17)],'786b5d')
for j in range(160):
    t=(j+.5)*length/160
    d=min(t,length-t,5)
    rod((t,0,5.76),(t,-d,5.76+.486*d),.026,'988878',n=4)
def window(t):
    bar(t,.058,2.88,1.43,.14,2.45,'b98170')
    bar(t,.149,2.86,1.26,.105,2.33,wine)
    bar(t,.21,2.89,1.065,.044,2.09,glass)
    bar(t,.25,2.38,1.14,.074,.098,wine)
    bar(t,.25,3.16,.06,.073,1.59,wine)
    bar(t,.19,1.67,1.47,.36,.113,'752633')
for i,(x,y) in enumerate(plan[:-1]):
    u,v=plan[i+1]
    l=hypot(u-x,v-y)
    prior=set(bm.verts)
    bar(l/2,.016,5.58,l+.12,.29,.26,bronze)
    if i<13:
        for j in range(int(l/4)):window((j+.5)*l/int(l/4))
    rotate(prior,atan2(v-y,u-x),x,y)
bar(length/2,.22,5.18,length,.56,1.22,bronze)
bar(length/2,.24,4.59,length,.64,.088,iron)
for j in range(28):
    t=1.77+j*3.1
    if 38<t<46 or j==1:continue
    for s in [-1,1]:bar(t+s*1.12,.06,4.03,.22,.21,1.12,'d39d86')
    if j==15:
        bar(t,.12,2.91,1.12,.25,1.52,'55463c')
        bar(t,.27,2.99,.89,.12,1.14,'716257')
    else:window(t)
for t in [10.5,26.31,50,73.11,85.3]:
    rod((t,.255,.53),(t,.255,4.61),.086,'844f3a',n=7)
    rod((t,.255,.53),(t,.49,.25),.086,'844f3a',n=7)
for t in [12.49,24.77,35,60.5]:
    bar(t,.34,4.04,.98,.69,.78,'e1d7c6')
    rod((t,.69,4.04),(t,.73,4.04),.292,'726b65',n=10)
# Projecting glass vestibule, with side doors opening onto the landings.
bar(42,2.06,3.15,5.26,4.12,4.22,'494149')
for j in range(5):
    t=42+(j-2)*1.02
    bar(t,4.15,3.26,.956,.12,4.24,['484750','64504c','50505a'][j%3])
    bar(t,4.24,2.94,1.02,.09,.092,iron)
for s in [-1,1]:
    t=42+s*2.7
    bar(t,4.03,3.31,.31,.52,4.48,'623e32')
    for j in range(4):
        d=.53+j*.96
        bar(t,d,3.13,.14,.933,4.18,wine)
        bar(t+s*.086,d,2.46,.06,.797,2.49,'654949')
        bar(t+s*.09,d,4.48,.06,.8,1.32,glass)
        bar(t+s*.16,d,2.53,.08,.063,2.53,wine)
        bar(t+s*.21,d+.31,2.12,.08,.054,.51,bronze)
bar(42,2.11,6.01,5.97,4.48,1.67,'9e6d50')
for j in range(6):bar(39.56+j*.974,4.37,6.05,.963,.078,1.54,'b48661')
bar(42,2.13,6.88,6.13,4.61,.12,iron)
# Small service door near the red gate.
bar(4.87,.125,2.4,1.42,.27,2.78,'5d3d34')
bar(4.87,.86,3.96,2.58,1.87,.112,'684f42')
# Mullions on the forward glazing, drainpipes at the corners and the red wall plaques.
for k in range(6):
    bar(39.45+k*1.02,4.228,3.18,.084,.093,4.01,wine)
for z in (2.03,3.96):bar(42,4.235,z,5.08,.087,.079,wine)
for s in (-1,1):
    t=42+s*2.85
    rod((t,4.29,1.08),(t,4.29,5.21),.056,'514541',n=6)
    bar(42+s*4.86,.13,3.18,.54,.078,.86,'7e302c')
    for j in range(4):bar(42+s*4.86,.177,3.31-.092*j,.31,.024,.021,'c39b66')
finish('saksahanskyHall','building')
bar(42,2.15,.12,10,4.3,1.94,base)
for s in [-1,1]:
    for j in range(7):
        bar(42+s*(5.17+.34*j),3.12,.934-.156*j-.57,.345,2.36,1.14,'a45843')
    for j in range(5):
        t=42+s*(3.02+.421*j)
        for k in (-1,1):
            rod((t-k*.168,4.291,1.24),(t+k*.168,4.291,2.07),.016,iron,n=4)
    for j in range(11):
        bar(42+s*(2.92+.19*j),4.27,1.57,.045,.052,.96,iron)
    for z in [1.23,2.09]:bar(42+s*3.94,4.27,z,2.18,.076,.068,iron)
# Ramp descending towards the service gate, with a second handrail.
for j in range(55):
    bar(36.9-j*.2,1.01,1.09*(1-(j+.5)/55)-.71,.204,1.83,1.42,'9a5546')
for d in [.136,1.878]:
    for j in range(12):
        t=37-j
        rod((t,d,1.09-j*1.09/11),(t,d,2.03-j*1.09/11),.033,iron,n=6)
    for h in [.54,.94]:rod((37,d,h+1.09),(26,d,h),.043,iron,n=6)
for t in [14.2,21.6,56.6,70.2]:
    for x in [t-.83,t+.83]:bar(x,1.46,.19,.175,.58,.52,iron)
    for j in range(4):bar(t,1.18+.16*j,.491,2.47,.14,.115,'80543b')
for t in [9.44,18.3,53.42,65.53,79.18]:
    bar(t,1.36,.15,1.71,1,.49,base)
    for j in range(4):bar(t-.59+.39*j,1.36,.48,.44,.89,.29+.1*cos(t+j),'576239')
for t in [12,31,51,73]:
    rod((t,3.15,-.22),(t,3.15,5.11),.071,iron,n=8)
    for s in [-1,1]:
        rod((t,3.15,4.32),(t+s*.49,3.15,4.84),.044,iron,n=6)
        rod((t+s*.49,3.15,4.82),(t+s*.49,3.15,5.24),.186,'eed5a1',r2=.23,n=6)
        rod((t+s*.49,3.15,5.24),(t+s*.49,3.15,5.51),.31,iron,r2=.04,n=6)
for t in [32.7,52.4]:
    bar(t,2.48,1.06,1.01,.22,2.24,iron)
    bar(t,2.61,1.25,.88,.054,1.56,'28374a')
    for j in range(6):bar(t,2.66,.68+.16*j,.68-.1*(j%3),.028,.036,'e7c796')
finish('saksahanskyApproach','site')
export('saksahansky-108637774.blend','saksahanskyKit')
