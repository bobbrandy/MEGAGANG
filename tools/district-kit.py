"""Rebuild the city-wide modules in Blender. All dimensions in metres."""
import sys,json
from math import sin,cos,pi
from pathlib import Path
from mathutils import Vector
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'tools'))
from mesh_kit import bpy,bm,slot_for,kit,bar,rod,save,stone,lime,brass,zinc,iron

glass='426076'
cream='f3e5c4'
blue='185c91'
rust='844536'

def face(points,c):
    f=bm.faces.new([bm.verts.new(p) for p in points])
    f.material_index=slot_for(c)

def ring(r,z,w,c,n=32):
    def point(j):
        return r*cos(2*pi*j/n),r*sin(2*pi*j/n),z
    for j in range(n):
        rod(point(j),point(j+1),w,c,n=5)

def drum(x,y,z,h,r,c,R=None,n=16):
    rod((x,y,z),(x,y,z+h),r,c,R,n)

def arch(x,y,z,r,w,c,n=16):
    for i in range(n):
        def p(j,d):
            return (x+d*cos(j*pi/n),y,z+d*sin(j*pi/n))
        points=[p(i,r),p(i+1,r),p(i+1,r+w),p(i,r+w)]
        face(points if r else points[1:],c)

# The ruled surface is formed by two opposing families of straight bars.
for j in range(24):
    a=2*pi*j/24
    for s in (-1,1):
        b=a+s*2.08
        rod((7.05*cos(a),7.05*sin(a),.3),(4.9*cos(b),4.9*sin(b),37.8),.096,rust,n=5)
for j in range(12):
    t=j/11
    r=((7.05*(1-t)+4.9*t*cos(2.08))**2+(4.9*t*sin(2.08))**2)**.5
    ring(r,.3+37.5*t,.112,rust,24)
drum(0,0,-1,1.52,7.19,'85786c',n=32)
drum(0,0,.4,37.4,.51,'6b5245')
for z,h,r,R,c in [(37.6,.39,5.7,5.7,iron),(37.99,2.7,4.6,6.53,'49574a'),
                  (40.69,7.1,6.53,6.53,'62796a'),(47.79,.4,6.8,6.8,zinc),(48.19,1.81,6.8,.9,'50615b')]:
    drum(0,0,z,h,r,c,R,32)
for z in [40.7,43,45.45,47.78,49.05]:
    ring(6.6,z,.087,iron)
for j in range(32):
    a=2*pi*j/32
    drum(6.61*cos(a),6.61*sin(a),47.8,1.3,.047,iron,n=5)
    drum(6.52*cos(a),6.52*sin(a),40.7,7,.055,'849081',n=5)
for j in range(120):
    a=j*.175
    rod((.46*cos(a),.46*sin(a),j*.31),(1.54*cos(a),1.54*sin(a),j*.31),.092,zinc,n=4)
save('shukhov')

# Bila Tserkva railway station. OSM 95943974, local +Y faces the square.
# Photographic references and unresolved details in survey/photo-references.csv.
ochre,ivory,plinth,roof='d48847','f5eee1','73504a','29645e'
pane='385261'

def station_window(x,y,bottom,width,spring,door=False):
    r=width/2
    h=spring-bottom
    bar(x,y+.075,bottom+h/2,width+.39,.16,h,ivory)
    bar(x,y+.17,bottom+h/2,width,.074,h,pane)
    arch(x,y+.212,spring,0,r,pane)
    arch(x,y+.216,spring,r,.2,ivory)
    for dx in (-r,0,r):
        bar(x+dx,y+.23,bottom+h/2,.076,.064,h,ivory)
    for z in (spring,spring-h*.26,bottom+.08):
        bar(x,y+.23,z,width+.18,.075,.09,ivory)
    for k in (1,2,3):
        t=k*pi/4
        rod((x,y+.231,spring),(x+r*cos(t),y+.231,spring+r*sin(t)),.027,ivory,n=4)
    if door:
        bar(x,y+.26,1.31,width+.12,.14,2.62,ivory)
        bar(x,y+.34,2.82,width+.17,.13,.23,ivory)
        for side in (-1,1):
            bar(x+side*width*.242,y+.342,1.71,width*.429,.056,1.66,pane)
            bar(x+side*.12,y+.396,1.14,.043,.063,.42,brass)
        bar(x,y+.46,.015,width+.4,.94,.18,stone)
    else:
        bar(x,y+.2,bottom-.09,width+.52,.42,.18,ivory)

def station_gable(x,y,half,eave,rise):
    face([(x-half,y,eave),(x,y,eave+rise),(x+half,y,eave)],ochre)
    for side in (-1,1):
        bar(x+side*half/2,y+.13,eave+rise/2,((half+.25)**2+rise**2)**.5,.51,.28,ivory,side*atan2(rise,half))

def station_roof(x,half,depth,eave,rise):
    for side in (-1,1):
        bar(x+side*half/2,-.44,eave+rise/2+.12,(half**2+rise**2)**.5,depth,.21,roof,side*atan2(rise,half))
    bar(x,-.44,eave+rise+.25,.32,depth,.13,'356f66')

def pilot(x,y,height):
    bar(x,y+.09,height/2,.6,.35,height,ivory)
    for z,w,h in [(.41,.84,.82),(height-.68,.71,.18),(height-.33,.89,.26)]:
        bar(x,y+.17,z,w,.47,h,plinth if z<1 else ivory)

from math import atan2
from mathutils import Matrix
# Stepped massing, with the wings and the projecting entrance at different depths.
bar(1.29,-.53,3.21,74.77,21.92,8.48,ochre)
bar(0,-.045,4.14,15.78,25.32,10.48,ochre)
station_roof(0,8.08,26.8,9.42,3.68)
for x in (-31.49,34.07):station_roof(x,4.89,23.77,7.61,2.14)
for side in (-1,1):
    y=10.43 if side==1 else 11.49
    mid=12.615 if side==1 else 12.705
    old=set(bm.verts)
    station_gable(0,mid+.035,7.96,9.36,3.68)
    for x in (-2.82,0,2.82):
        station_window(x,mid,.71,2.45,7.06,x!=0 or side==1)
        if x==0 and side==-1:
            bar(x,mid+.28,2.73,2.5,.19,.28,ivory)
    for s in (-1,1):
        pilot(s*7.53,mid,9.38)
        bar(s*5.96,mid+.08,2.04,1.73,.19,2.41,ivory)
        bar(s*5.96,mid+.21,2.07,1.46,.1,2.14,pane)
        for dx in (-.26,.26):bar(s*5.96+dx,mid+.29,2.06,.062,.07,2.19,ivory)
        bar(s*5.96,mid+.29,2.63,1.49,.07,.07,ivory)
        bar(s*6.06,mid+.18,6.52,3.74,.47,.29,ivory)
        bar(s*6.06,mid+.1,.33,3.68,.37,1.12,plinth)
    bar(0,mid+.14,11.42,.78,.17,1.03,'8a4136')
    bar(0,mid+.24,11.42,.39,.07,.49,'dfb871')
    # The centre of the plan is offset 1.29 m from the doors.
    for s in (-1,1):
        end=32.78+s*side*1.29
        length=end-4.63-7.89
        x=s*(7.89+length/2)
        for z,h,d,color in [(.28,1.04,.23,plinth),(6.34,.17,.33,ivory),(7.13,.37,.45,ivory),(7.42,.16,.68,ivory)]:
            bar(x,y+.08,z,length,d,h,color)
        for k in range(5):
            u=s*(7.89+length*(k+.5)/5)
            station_window(u,y,.98,1.73,5.04,k==2)
            if k:pilot(s*(7.89+length*k/5),y,6.39)
        for u in (end-4.28,end+4.28):pilot(s*u,y,7.55)
        station_gable(s*end,y+.024,4.76,7.5,2.14)
        arch(s*end,y+.12,7.02,0,1.04,pane)
        arch(s*end,y+.15,7.02,1.04,.26,ivory)
        bar(s*end,y+.02,3.5,9.27,.12,7,ochre)
        for dx in (-2.5,2.5):
            xx=s*end+dx
            bar(xx,y+.14,2.17,1.23,.19,2.44,ivory)
            bar(xx,y+.26,2.17,.92,.07,2.05,pane)
            bar(xx,y+.31,2.17,.052,.04,2.05,ivory)
            bar(xx,y+.31,2.69,.99,.04,.055,ivory)
            face([(xx-.75,y+.26,3.44),(xx,y+.26,4.34),(xx+.75,y+.26,3.44)],ivory)
        bar(s*end,y+.13,3.48,.21,.23,6.96,ivory)
        bar(s*end,y+.2,1.27,1.56,.16,2.54,ivory)
        bar(s*end,y+.16,5.79,1.21,.17,2.36,pane)
        bar(s*end,y+.31,5.79,.075,.07,2.36,ivory)
        bar(s*end,y+.31,6.35,1.27,.07,.074,ivory)
        bar(s*end,y+.22,6.76,8.53,.28,.18,ivory)
        bar(s*end,y+.14,.26,9.24,.19,1.12,plinth)
        bar(s*end,y+.31,1.41,.054,.04,2.26,stone)
        bar(s*end,y+.34,1.21,.17,.05,.04,iron)
        # Roof vents over the arched windows.
        for k in (1,3):
            u=s*(7.89+length*(k+.5)/5)
            rod((u,y-4.1,8.07),(u,y-.91,8.07),.74,roof,n=16)
            rod((u,y-.92,8.07),(u,y-.88,8.07),.62,iron,n=16)
        p,q=7.76,10.24
        front=y+.29
        back=-side*.53
        face([(s*7.88,front,p),(s*7.88,back,q),(s*(end-4.48),back,q),(s*(end-4.48),front,p)],roof)
        bar(x,y+.25,7.66,length+.22,.31,.21,roof)
        bar(x,y+.045,7.58,length,.28,.31,ivory)
        for k in range(1,19):
            u=s*(7.88+length*k/19)
            rod((u,front,p),(u,back,q),.035,'36736d',n=4)
    if side<0:
        rotation=Matrix.Rotation(pi,3,'Z')
        for v in set(bm.verts)-old:v.co=rotation@v.co
# Side elevations reconstructed from the visible corner returns.
for s in (-1,1):
    old=set(bm.verts)
    for dx in (-7.9,-3.95,0,3.95,7.9):
        station_window(dx,0,1.02,1.63,5.04)
    for z,h,d,color in [(.29,1.05,.26,plinth),(6.34,.17,.34,ivory),(7.13,.37,.45,ivory),(7.42,.16,.68,ivory)]:
        bar(0,.12,z,22.03,d,h,color)
    for dx in (-10.53,10.53):pilot(dx,0,7.56)
    transform=Matrix.Translation((1.29+s*37.39,-.53,0))@Matrix.Rotation(-s*pi/2,4,'Z')
    for v in set(bm.verts)-old:v.co=transform@v.co
    # Close attic returns between the raised roofs and lower wings.
    join=1.29+s*28.11
    face([(join,-11.76,7.53),(join,-.53,10.24),(join,10.72,7.53)],roof)
    bar(s*7.85,-.045,9.37,.13,25.26,.62,ivory)
    for x in (s*5.25,1.29+s*32.78):
        h=10.9 if abs(x)<7 else 9.84
        bar(x,-1,h,.61,.64,1.08,roof)
        bar(x,-1,h+.59,.85,.83,.11,'41766b')
save('station')

# Raised planting beds alongside benches on the platform.
bar(0,0,-.045,4.35,1.59,.31,'594b41')
for s in (-1,1):
    bar(0,s*.81,-.015,4.57,.14,.46,'b3ab97')
    bar(s*2.22,0,-.015,.14,1.49,.46,'ada791')
for j in range(7):
    x=.56*(j-3)
    drum(x,0,.1,.24,.21,'405437',.265,7)
    drum(x,0,.34,.19+.065*(j%3),.265,'627747',.103,7)
save('stationBed')

# Rosava. Thin paired uprights and high recessed glazing behind a deep soffit.
bar(0,.02,6.65,98.61,.41,13.34,'ddd8c9')
bar(0,.325,7.11,79.8,.24,7.97,'344f60')
bar(0,.24,1.68,74,.18,3.36,'263d48')
for j in range(-20,21):
    bar(j*1.98,.49,7.31,.078,.11,8.3,'839391')
    if abs(j)<19:
        bar(j*1.98,.37,1.52,.101,.16,3.09,'928e7d')
for z in [3.23,5.22,7.24,9.36,11.16]:
    bar(0,.5,z,80,.145,.093,'889698')
for s in (-1,1):
    for j in range(5):
        bar(s*(26.7+j*3.24),2.88,5.79,1.1,2.08,11.58,'f0ebdc')
    for j in range(3):
        bar(s*(43.1+j*2.22),.34,6.43,.36,.33,12.86,stone)
    for j in range(4):
        bar(s*(1.9+3.8*j),.51,1.53,3.5,.25,3.06,'57707c')
        bar(s*(1.9+3.8*j),.67,1.51,.1,.09,3.01,lime)
bar(0,2.21,11.82,89.86,4.6,1.51,'e4ded1')
bar(0,4.57,12.69,90,.16,.28,lime)
bar(0,2.12,3.36,49,4.28,.4,'e7e1d6')
bar(0,4.25,3.55,49,.09,.16,'b39471')
for i in range(-10,11):
    bar(i*2.1,2.15,3.115,.14,3.9,.12,'b8afa1')
save('rosava')
# Folded market canopy, including a continuous glazed shopfront.
bar(0,0,4.51,44.1,.38,9.02,'cbc9bd')
bar(0,.27,3.69,43.9,.28,6.88,'3e6474')
for j in range(-13,14):
    bar(j*1.67,.43,3.74,.092,.17,6.85,'c3d6d5')
for z in (1,2.4,4.15,5.48,6.87):
    bar(0,.43,z,44,.16,.085,'d2dfdb')
for j in range(-4,5):
    x=4.9*j
    for s in (-1,1):
        bar(x+s*1.225,-1.69,8.38,3.16,9.54,.18,'2072a8' if s>0 else '358cc0',s*.667)
    bar(x,1,7.33,4.84,3.78,.24,'1e4f68')
bar(0,1.48,3.49,43.93,3.17,.23,'51727a')
bar(0,3.09,3.96,44,.22,1.19,'1869a4')
for x in (-3.81,3.81):
    bar(x,1.95,1.79,.29,.36,3.58,'ebe9da')
for i in range(-2,3):
    bar(i*1.26,.62,1.54,1.19,.21,3.08,'e2e8de')
    bar(i*1.26,.76,1.54,1.045,.09,2.88,'354c55')
save('market')
bar(0,0,5.56,67.26,.48,11.12,'dee4e6')
for j in range(-32,33):
    bar(j,.259,5.62,.038,.045,10.91,'a3aeb4')
bar(0,.344,5.73,66.94,.18,1.07,blue)
bar(0,.411,3.68,24,.24,7.36,'294962')
for j in range(-7,8):
    bar(j*1.56,.553,3.56,.073,.13,7.12,'cad9da')
for z in (1.34,2.81,4.29,5.93,7.22):
    bar(0,.56,z,24,.11,.083,'b4c6cf')
for x in (-12.45,12.45):
    bar(x,.53,4.51,1.12,1.46,9.02,blue)
bar(0,.53,8.31,26,1.53,1.57,'edf0eb')
bar(0,1.24,3.1,10.8,2.4,.26,blue)
save('arena')

# Historic brick storehouse bay.
bar(0,0,2.08,4.36,.34,4.16,'ac6643')
bar(-1.97,.2,2,.44,.47,4,'cf895e')
bar(0,.21,1.22,1.92,.1,2.44,'49382c')
arch(0,.28,2.43,0,.96,'49382c')
arch(0,.31,2.43,.96,.19,'d09568')
for j in range(-3,4):
    bar(j*.266,.28,1.17,.026,.067,2.31,'78503d')
for z in (3.77,4.08):
    bar(0,.23,z,4.37,.56,.135,'e0a57b')
save('storeBay')

# Park masonry, arcade, column and memorial bench.
for s in (-1,1):
    x=s*7.61
    bar(x,0,3.72,9.45,7.68,7.44,'987d63')
    for j in range(9):
        h=.21+.88*sin(j*7+s)**2
        bar(x+(j-4)*1.03,0,7.4+h/2,1.01,7.66,h,'917560')
    for y in (3.9,-3.9):
        for j in range(4):
            bar(x+(j-1.5)*2.21,y,4.59,.48,.41,6.75,'b89977')
            bar(x+(j-1.5)*2.21,y,3.35,.86,.46,1.52,'483c30')
        bar(x,y,6.25,9.61,.79,.37,'c4a381')
    bar(s*21.85,0,1.67,19.5,1.3,3.34,'96806b')
    bar(s*21.85,0,3.34,19.6,1.6,.2,'cfb598')
for j in range(7):
    x=(j-3)*.95
    bar(x,0,5.88,.167,1.07,4.7,lime)
    if j<6:
        for y in (-.58,.58):
            arch(x+.475,y,7.59,.395,.126,lime,8)
for z in (3.62,8.15,8.36):
    bar(0,0,z,6.22,1.39,.19,lime)
save('ruins')
for i in range(3):
    w=3.12-.33*i
    bar(0,0,.13*i,w,w,.21,stone)
bar(0,0,1.14,1.58,1.58,1.67,'e1d3b5')
for z,h,r,R,c in [(1.94,.21,1.32,1.32,lime),(2.15,.33,.79,.56,stone),
                  (2.48,7.25,.56,.425,'f5eddb'),(9.73,.27,.46,.74,lime),
                  (10,.15,.78,.78,stone),(10.15,.32,.54,.42,lime)]:
    drum(0,0,z,h,r,c,R,28)
for j in range(12):
    a=j*pi/12-pi/2
    b=a+pi/12
    drum(0,0,11.06+.6*sin(a),.6*(sin(b)-sin(a)),.6*cos(a),'ddd3b8',.6*cos(b),24)
save('column')
for x in (-1.15,1.15):
    for y in (-.31,.31):
        rod((x,y,0),(x*.95,y*.78,.62),.068,iron)
        drum(x,y,0,.066,.123,zinc)
    for j in range(17):
        a,b=j*pi/17,(j+1)*pi/17
        rod((x,.36*cos(a),.57+.32*sin(a)),(x,.36*cos(b),.57+.32*sin(b)),.033,iron)
for j in range(5):
    bar(0,j*.137-.274,.54,2.72,.124,.088,'554538')
for j in range(15):
    bar((j-7)*.177,-.31,.826,.027,.049,.51,iron)
for z in (.61,1.07,1.16):
    bar(0,-.31,z,2.63,.085,.057,zinc)
save('bench',.006)
# Static aircraft memorial, no game actors.
for y,h,r,R,c in [(-16,6,.29,1.45,'c8cfcd'),(-10,20,1.45,1.46,'e4e6e3'),
                  (10,3,1.46,1.22,'e4e6e3'),(13,1.6,1.22,.92,glass),(14.6,2,.92,.16,'c6cecb')]:
    rod((0,y,4),(0,y+h,4),r,c,R,20)
for s in (-1,1):
    for points in [[(0,7,4),(s*16.6,-5.5,4.38),(s*16.6,-7.2,4.38),(0,-1,4)],
                   [(0,-9,4.25),(s*6.1,-13.6,4.3),(s*6.1,-15,4.3),(0,-12.1,4.25)]]:
        face(points,'e4e7e5')
        face([(x,y,z-.21) for x,y,z in reversed(points)],'a6afaf')
        for a,b in zip(points,points[1:]+points[:1]):
            face([a,b,(b[0],b[1],b[2]-.21),(a[0],a[1],a[2]-.21)],'b7c1c2')
    rod((s*2.12,-4,4),(s*2.12,6.57,4),1.09,'cbd0d1',.98,16)
    rod((s*2.12,6.57,4),(s*2.12,6.69,4),.84,iron,n=16)
    bar(s*3,-1,1.75,1.21,1.24,4.6,stone)
    face([(s*.14,-8,4),(s*.14,-14.5,10),(s*.14,-16,10),(s*.14,-14.8,4)][::s],'ccd3d5')
bar(0,10,1.38,.83,.92,3.81,stone)
save('plane')

# Reusable gabled roof, scaled to local footprint.
for s in (-1,1):
    face([(-.5,s*.5,0),(.5,s*.5,0),(.5,0,1),(-.5,0,1)][::s],'73665d' if s>0 else zinc)
    face([(s*.5,-.5,0),(s*.5,.5,0),(s*.5,0,1)][::s],stone)
save('ridge')
# Welded double-leaf garage doors. White areas accept per-instance paint.
bar(0,0,.5,1,.12,1,iron)
for s in (-1,1):
    bar(s*.239,.073,.496,.469,.049,.934,'ffffff')
    for j in range(1,5):
        bar(s*j*.094,.102,.492,.006,.02,.901,'ced7d6')
    for z in (.17,.79):
        bar(.463*s,.12,z,.051,.056,.067,zinc)
bar(0,.15,.46,.088,.082,.062,iron)
bar(.045,.191,.46,.009,.054,.04,brass)
save('garage')
# Smooth steel leaves, inset pedestrian wicket and folded sheet visor.
# The shared tint changes per door. Width and height are normalised.
for hood in (False,True):
    bar(0,0,.5,1,.12,1,iron)
    for s in (-1,1):
        bar(s*.239,.075,.495,.469,.056,.941,'ffffff')
        for z in (.15,.81):
            bar(.466*s,.126,z,.033,.056,.075,'b7b9b6')
    bar(.004,.126,.495,.016,.047,.934,'c8c9c4')
    bar(.035,.17,.46,.068,.084,.052,iron)
    bar(.047,.214,.45,.012,.05,.058,zinc)
    if hood:
        for x in (.064,.394):
            bar(x,.114,.45,.012,.026,.81,iron)
        for z in (.05,.86):
            bar(.229,.114,z,.34,.026,.014,iron)
        bar(.095,.167,.435,.013,.087,.074,iron)
        face([(-.54,.02,1.04),(-.54,.65,.981),(.54,.65,.981),(.54,.02,1.04)],'e0dfd8')
        bar(0,.65,.972,1.08,.044,.024,zinc)
        for x in (-.43,.43):
            rod((x,.03,.87),(x,.59,.98),.009,iron,n=4)
    save('garageHood' if hood else 'garagePlain')
# Origin at the highest supported corner of the roof opening.
bar(0,0,-.04,.43,.42,2.38,'955e48')
bar(0,0,.04,.47,.46,.165,zinc)
bar(0,0,1.09,.49,.48,.12,'76483b')
bar(0,0,1.19,.54,.52,.095,stone)
bar(0,0,1.285,.31,.30,.103,iron)
bar(0,0,1.37,.39,.39,.067,zinc)
save('chimney')
bar(0,0,0,.092,.13,1,zinc)
for z in (-.39,0,.39):
    bar(0,0,z,.127,.21,.014,iron)
save('drain')
for kind in ('rail','picket','wire','hedge','masonry'):
    if kind=='hedge':
        bar(0,0,.43,3.04,.63,.94,'486338')
        bar(0,0,.89,2.95,.49,.21,'627943')
        for j in range(5):
            drum(-1.2+j*.6,0,.13,.86+.084*sin(j*4),.45,'55763d' if j%2 else '4d6d3d',.29,6)
    elif kind=='masonry':
        bar(0,0,.45,3,.2,1.02,'af9581')
        for side in (-1,1):
            for z in (.19,.45,.71):
                bar(0,side*.102,z,3,.009,.014,'746154')
        bar(0,0,.96,3,.25,.06,zinc)
        bar(-1.41,0,.49,.29,.32,1.11,'917565')
    else:
        bar(-1.46,0,.48,.079,.095,1.09,iron)
        for z in (.18,.83):
            bar(0,0,z,3,.055,.042,iron)
        if kind=='wire':
            for j in range(6):
                bar(0,0,.12+j*.154,3,.014,.009,zinc)
        else:
            for j in range(14):
                bar(-1.34+.212*j,0,.536,.177 if kind=='picket' else .032,.036,.909,'886344' if kind=='picket' else zinc)
    save(kind)
bar(0,0,.95,.26,.26,2.04,'967362')
bar(0,0,1.98,.33,.33,.095,zinc)
save('gatepost')

for j,name in enumerate(kit):
    bpy.data.objects[name].location=(110*(j%4),55*(j//4),0)
bm.free()
bpy.ops.wm.save_as_mainfile(filepath=str(root/'models/district-kit.blend'),compress=True)
(root/'maps/assets/districtKit.js').write_text('const districtKit='+json.dumps(kit,separators=(',',':'))+'\n')
