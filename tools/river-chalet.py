"""Chalet, Rosova 17. Local -X is the photographed gable, -Y faces the gate."""
from math import pi
from mesh_kit import bar,bm,rod
from square_kit import face,rotate
from site_export import scene,finish,export

scene['osm']='303381768'
oak,trim,rail,glass,stone='49312c','f4ecda','83543a','53646c','78736c'
bar(0,0,1.98,24,18.16,4.0,'e5be68')
bar(0,0,-.31,24.14,18.3,2.24,stone)
bar(0,0,5.91,24.19,18.39,4.04,oak)
for s in (-1,1):
    for j in range(18):
        bar(0,s*9.21,4.01+j*.215,24.22,.052,.025,'322323')
        bar(s*12.11,0,4.01+j*.215,.054,18.41,.025,'322323')
    pts=[(s*12.08,-9.2,7.88),(s*12.08,9.2,7.88),(s*12.08,0,11.31)]
    face(pts if s>0 else pts[::-1],oak)
    pts=[(-13.38,0,11.39),(13.38,0,11.39),(13.38,s*10.65,7.46),(-13.38,s*10.65,7.46)]
    face(pts if s>0 else pts[::-1],'504b47')
    face([pts[3],pts[2],pts[1],pts[0]] if s>0 else pts,'46312b')
    bar(0,s*10.65,7.43,26.86,.19,.21,oak)
    for x in (-13.31,13.31):
        rod((x,0,11.4),(x,s*10.65,7.47),.118,rail,n=6)
    for j in range(-10,11):
        rod((j*1.25,s*9.13,7.9),(j*1.25,s*10.61,7.35),.086,rail,n=5)
        if j%2==0:rod((j*1.25,s*9.13,6.69),(j*1.25,s*10.39,7.39),.072,oak,n=5)
bar(0,0,11.4,26.88,.27,.15,'665449')
bar(5.2,-1.65,10.93,.53,.68,2.23,'805b49')
bar(5.2,-1.65,12.08,.72,.86,.14,'483e39')

def pane(t,d,z,w,h,door=False):
    bar(t,-d,z,w+.32,.26,h+.32,trim)
    bar(t,-d-.16,z,w+.09,.117,h+.1,rail)
    for s in (-1,1):
        bar(t+s*w/4,-d-.242,z,w/2-.078,.063,h-.084,glass)
        if door:bar(t+s*.137,-d-.31,z,.052,.077,.47,'cbb897')
    bar(t,-d-.29,z+h*.26,w,.07,.07,rail)
    bar(t,-d-.17,z-h/2-.096,w+.42,.42,.09,trim)

def terrace(w,d,z,count):
    bar(0,-d-.95,z,w,2.02,.19,oak)
    for level in (.18,1.08):
        bar(0,-d-1.91,z+level,w,.11,.11,rail)
        for s in (-1,1):
            bar(s*w/2,-d-.97,z+level,.11,1.94,.11,rail)
    for i in range(count+1):
        t=w*(i/count-.5)
        bar(t,-d-1.91,z+.55,.109,.13,1.14,oak)
        if i<count:
            for a,b in [(.21,1.03),(1.03,.21)]:
                rod((t,-d-1.91,z+a),(t+w/count,-d-1.91,z+b),.048,rail,n=5)
    for s in (-1,1):
        for a,b in [(.2,1.05),(1.05,.2)]:
            rod((s*w/2,-d-.14,z+a),(s*w/2,-d-1.91,z+b),.05,rail,n=5)

for side in range(4):
    prev=set(bm.verts)
    if side%2:
        for t in (-3.04,3.04):
            pane(t,12.15,5.36,1.89,2.39)
            pane(t,12.15,8.48,1.75,2.22)
        for t in (-6.22,6.22):pane(t,12.15,5.51,1.02,1.73)
        if side==3:
            for t in (-2.03,0,2.03):pane(t,12.11,2.13,1.92,2.18,t==0)
            for z in (4.08,7.23):terrace(9.12,12.18,z,6)
            terrace(9.48,12.18,.97,6)
            for t in (-4.65,-2.36,0,2.36,4.65):bar(t,-14.01,.31,.16,1.0,1.19,rail)
            for i in range(5):bar(-4.94-i*.34,-13.1,.78-i*.18,.36,1.66,.19,rail)
        else:
            for t in (-6,-2,2,6):pane(t,12.06,2.04,1.65,1.97)
    else:
        for j in range(-3,4):
            t=j*3.18
            pane(t,9.24,5.34,1.79,2.34)
            pane(t,9.15,2 if abs(j)==3 else 1.59,1.85,1.55 if abs(j)==3 else 2.45,j==0)
        if side==0:
            terrace(18.76,9.21,3.95,11)
            for j in (-1,1):
                bar(j*3.72,-9.51,1.8,.34,.45,3.68,trim)
            bar(0,-9.44,3.31,7.78,.44,.68,oak)
    if side==3:
        # Pale balcony jambs and exposed edge of the upper slabs.
        for z in (4.08,7.23):
            bar(0,-14.17,z,9.21,.07,.17,'90735d')
            for x in (-3.04,3.04):
                bar(x,-12.49,z+1.31,.064,.071,2.18,rail)
        for t in (-3.8,0,3.8):
            bar(t,-12.32,3.52,.17,.13,.28,'f3e7c7')
        for s in (-1,1):
            t=s*8.88
            rod((t,-12.25,.27),(t,-12.25,7.72),.074,'392a27')
            rod((t,-12.25,.27),(t,-12.51,.15),.074,'392a27')
    rotate(prev,side*pi/2,0,0)
finish('riverChaletHouse','building')
for j in range(6):
    bar(0,-10.04-j*.73,.015,4.12,.71,.071,'ada699' if j%2 else 'bcb4a6')
for j in range(7):
    bar(-13.22+j*.58,6.65,.015,.565,1.78,.078,'b0a695')
for x in (-5.35,5.35):
    bar(x,-10.04,.24,1.98,.83,.5,'907e6d')
    bar(x,-10.04,.52,1.83,.72,.12,'483827')
    for j in range(7):
        rod((x+(j-3)*.23,-10.04,.55),(x+(j-3)*.23,-10.04,.72+.06*(j%3)),.19,'587341',.12,n=6)
# Green tubular bench facing the front terrace. Its position along the path
# is estimated, and the seat has a matching solid in west-bank.js.
x,y=-18.7,-1.5
metal='365344'
for k in range(5):
    bar(x-.22+k*.11,y,.465,.101,1.79,.059,'74503c')
for k in range(4):
    bar(x-.27-.025*k,y,.59+k*.106,.054,1.79,.093,'71513c')
for s in (-1,1):
    v=y+.79*s
    for t in (-.19,.19):
        rod((x+t,v,-.035),(x+t*.86,v,.47),.034,metal)
    rod((x-.365,v,.99),(x-.19,v,.39),.035,metal)
    rod((x-.23,v,.41),(x+.25,v,.41),.035,metal)
    rod((x+.22,v,.41),(x+.22,v,.67),.023,metal)
    rod((x+.22,v,.67),(x-.29,v,.67),.023,metal)
# Keep the edging inside the grass triangle between the cabin and the terrace.
bed_x,bed_y=-19.73,.54
for sign in (-1,1):
    bar(bed_x,bed_y+sign*.435,.037,2.25,.075,.098,'985b47')
    bar(bed_x+sign*1.09,bed_y,.037,.075,.82,.098,'985b47')
bar(bed_x,bed_y,.012,2.12,.8,.062,'6d5943')
for i in range(5):
    t=bed_x-.84+i*.42
    rod((t,bed_y,.046),(t,bed_y,.22+.06*(i%2)),.17,'587448',.106,n=7)
finish('riverChaletSite','site')
export('riverChalet-303381768.blend','riverChaletKit')
