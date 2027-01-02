"""Apelsin, Yaroslav Mudry 1. Local origin at game X550 Z460."""
import re
from math import hypot,atan2,pi,sin,cos
from mesh_kit import Matrix,bm,bar,rod,slot_for
from site_export import root,scene,finish,export

scene['osm']='491969493'
path=re.search(r'"M([\d., -]+)", 0, false, 491969493,', (root/'maps/center.html').read_text())[1]
points=[tuple(map(float,p.split(','))) for p in path.split()]
assert len(points)==19 and points[0]==points[-1]
orange,white,dark,glass='ff982b','e9e9e6','36353a','455664'

def place(previous,x,z,angle):
    mat=Matrix.Translation((x-550,460-z,0)) @ Matrix.Rotation(angle,4,'Z')
    for v in set(bm.verts)-previous:
        v.co=mat @ v.co

def window(t,d,y,w,h):
    bar(t,d,y,w,.16,h,dark)
    bar(t,d+.09,y,w-.17,.07,h-.15,glass)
    bar(t,d+.135,y+h*.32,w-.18,.02,h*.27,'607686')
    bar(t,d+.16,y,.067,.08,h,dark)
    bar(t,d+.16,y+h*.16,w,.08,.063,dark)

def panel(t,width,j):
    # Four strips around a skew opening, lined returns, inset glazing.
    sign=(-1)**j
    y=5.45+(.58 if j%4 in (0,3) else -.53)
    w=width/2-.012
    outer=[(-w,3.27),(w,3.27),(w,7.53),(-w,7.53)]
    left,right=(.49,.89) if sign>0 else (.89,.49)
    offset=.24 if j%4 in (0,1) else -.24
    inner=[(-.54,y-left-offset),(.54,y-right+offset),
           (.54,y+right+offset),(-.54,y+left-offset)]
    def ring(poly,d):
        return [bm.verts.new((t+a,d,h)) for a,h in poly]
    a,b,c=ring(outer,2.08),ring(inner,2.08),ring(inner,1.66)
    for k in range(4):
        bm.faces.new([a[k],b[k],b[k-1],a[k-1]][::-1]).material_index=slot_for(white if j%3 else 'd7d9d9')
        bm.faces.new([b[k],c[k],c[k-1],b[k-1]][::-1]).material_index=slot_for('85898b')
    bm.faces.new(c[::-1]).material_index=slot_for(glass)
    bar(t,1.72,y,.055,.05,1.36,dark)

for i,((x,z),(u,v)) in enumerate(zip(points,points[1:])):
    length=hypot(u-x,v-z)
    prior=set(bm.verts)
    bar(length/2,-.12,4.76,length+.01,.26,9.54,'cccac2')
    bar(length/2,.055,.23,length,.16,.47,'645e58')
    curve=4<=i<=13
    if curve or i in (0,2):
        n=1 if curve else round(length/3.15)
        step=length/n
        bar(length/2,.15,6.35,length+.09,.33,6.42,orange)
        bar(length/2,.26,9.55,length+.15,.48,.17,white)
        for j in range(n):
            t=(j+.5)*step
            screen=i==2 or i==0 and j<4
            window(t,.25,1.59,step-.07,3.11)
            bar(j*step,.4,1.58,.27,.54,3.16,orange if curve else dark)
            for y in (4.84,7.91):
                if screen and y<5:continue
                window(t,.39,y,step-.5,1.88)
            if screen:
                for k in range(2):panel(t+(k-.5)*step/2,step/2,2*j+k)
                for h in (3.22,7.58):bar(t,1.15,h,step,1.9,.13,'959594')
                # Metal guard on the projecting white screen and ribbed lower trim.
                for h in (7.85,8.14):
                    bar(t,2.025,h,step,.048,.045,'686c6c')
                for dx in (-.43,0,.43):
                    bar(t+dx*step,2.025,7.89,.034,.042,.56,dark)
                for k in range(10):
                    bar(t+step*(k-4.5)/10,2.09,3.18,.094,.115,.118,white)
                if j==0 or j==(n-1 if i==2 else 3):
                    bar(t+(-1 if not j else 1)*(step/2-.04),1.2,5.4,.09,1.76,4.28,white)
        if curve:
            bar(length/2,.39,3.22,length+.14,.26,.54,orange)
            bar(length/2,.39,2.93,length+.14,.32,.068,white)
        else:
            for h in (9.82,10.15):bar(length/2,.21,h,length,.055,.05,dark)
            for j in range(n):bar(j*step,.21,9.9,.05,.05,.73,dark)
        if i==0:
            t=length*.61
            bar(t,-2.16,11.24,9.6,5.12,3.42,'626767')
            window(t,.51,11.23,9.35,3.02)
            for j in range(-2,3):bar(t+j*2.35,.71,11.24,.095,.11,3.28,white)
            for j in range(-3,4):
                bar(t+j*1.12,.47,13.18,.052,.07,.87,dark)
                rod((t+j*1.12,-.59,12.85),(t+j*1.12,.47,13.51),.038,dark)
            for s in (-1,1):
                bar(t+s*4.68,.56,11.31,.15,.25,3.35,dark)
            bar(t,.51,13.08,8.48,.09,.06,dark)
            bar(t,.65,3.21,6.2,1.74,.19,white)
            for s in (-1,1):
                bar(t+s*.71,.51,1.51,1.36,.12,3.03,glass)
                bar(t+s*.13,.64,1.41,.054,.09,.78,white)
    place(prior,x,z,atan2(z-v,u-x))

# Circular rooftop dining room and balcony.
for y,r,h,col in [(9.62,5.89,.23,white),(11.03,4.72,2.74,white),(12.52,5.31,.32,'d0ab71')]:
    rod((-.46,-1.24,y-h/2),(-.46,-1.24,y+h/2),r,col,n=48)
for j in range(16):
    prior=set(bm.verts)
    window(0,4.74,11.02,1.19,2.31)
    bar(0,5.75,10.05,.05,.05,.89,dark)
    for h in (9.97,10.45):bar(0,5.75,h,2.31,.05,.05,dark)
    place(prior,549.54,461.24,j*pi/8)
finish('apelsinFacade','building')

for t in (15.8,24.4):
    for j in range(-2,3):
        a=t+j*.68
        bar(a,3.72,.29,.67,.72,.58,'595854')
        bar(a,3.72,.59,.69,.76,.08,'a9a198')
        rod((a,3.72,.62),(a,3.72,1.24),.32,'354d29',.27)
        rod((a,3.72,1.24),(a,3.72,1.81-.09*abs(j)),.27,'52663a',.074)
for t in (17.95,22.28):
    rod((t,1.51,0),(t,1.51,3.12),.071,dark)
    rod((t,1.51,0),(t,1.51,.24),.146,dark,.097)
    for s in (-1,1):
        rod((t,1.51,2.21),(t+s*.33,1.51,2.56),.028,dark)
        rod((t+s*.33,1.51,2.56),(t+s*.33,1.51,2.8),.085,'efe6c8',.122)
        rod((t+s*.33,1.51,2.8),(t+s*.33,1.51,2.89),.147,dark,.032)
    for h in (2.49,2.78):
        rod((t,1.51,h),(t,1.51,h+.21),.139,'f7eac3',.11)
place(set(),586.2,420.38,atan2(-26.71,-19.3))
finish('apelsinPlanters','site')
export('apelsin-491969493.blend','apelsinSite')
