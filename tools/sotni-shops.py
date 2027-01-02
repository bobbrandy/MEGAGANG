"""Generate one independent Blender scene per invocation. Pass 56 or 58."""
import sys,json
from math import hypot,atan2,cos,sin
from mesh_kit import bm,bar,rod,slot_for
from site_export import root,scene,finish,export
from square_kit import face,rotate
num=sys.argv[1]
osm={'56':288204932,'58':288154265}[num]
scene['osm']=str(osm)
small=num=='56'
rows=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
path=next(r[1] for r in rows if len(r)>4 and r[4]==osm)
points=[tuple(map(float,s.split(','))) for s in path[1:].split()[:-1]]
X,Z=points[2]
angle=atan2(points[1][1]-Z,points[1][0]-X)
def local(x,z):
    return ((x-X)*cos(angle)+(z-Z)*sin(angle),(x-X)*sin(angle)-(z-Z)*cos(angle))
plan=[local(*points[(2-j)%len(points)]) for j in range(len(points))]
w=plan[1][0]
cream='e6dfca'
white='f2eee3'
timber='653832'
iron='393739'
glass='425161'
roof='696b6c'
h=3.48 if small else 3.95
def pane(t,z,width,height,trim):
    bar(t,.08,z,width+.18,.17,height+.19,trim)
    bar(t,.173,z,width,.064,height,white)
    bar(t,.218,z,width-.135,.044,height-.15,glass)
def roofFace(*pts):
    f=bm.faces.new([bm.verts.new(p) for p in pts])
    f.normal_update()
    if f.normal.z<0:f.normal_flip()
    f.material_index=slot_for(roof)
for i,(x,y) in enumerate(plan):
    u,v=plan[(i+1)%len(plan)]
    l=hypot(u-x,v-y)
    prior=set(bm.verts)
    for low,high,c in [(-2,.35,'928578'),(.35,h,cream if not small else 'ded6c9')]:
        face([(0,0,low),(0,0,high),(l,0,high),(l,0,low)],c)
    bar(l/2,.017,h-.084,l+.16,.32,.17,iron)
    if i==0 and small:
        for t in [.32,3.37,w-.32]:
            rod((t,.16,.17),(t,.16,3.39),.144,'d5ad71',n=10)
            for z in [.26,3.27]:bar(t,.14,z,.43,.39,.19,white)
        pane(1.82,1.66,2.52,2.24,white)
        for t in [1.32,2.17]:bar(t,.265,1.65,.066,.08,2.24,white)
        bar(1.82,.269,1.36,2.5,.087,.078,white)
        pane(4.63,1.38,1.51,2.62,white)
        bar(4.63,.25,.55,1.43,.07,.83,white)
        bar(4.15,.309,1.27,.048,.075,.53,iron)
        for x in (.46,3.13):
            bar(x,.297,1.66,.31,.06,2.2,'dfc89f')
            for k in range(3):bar(x,.338,.99+.61*k,.27,.03,.43,('b26235','935643','ca9354')[k])
        bar(w/2,.187,3.24,w+.2,.43,.24,white)
    elif i==0:
        for t in [1.45,3.72,6.54,8.77,15.52,17.92,20.43,22.83]:
            pane(t,1.94,1.13,1.78,timber)
            for s in [-1,1]:
                a=t+s*.69
                bar(a,.158,1.73,.088,.09,2.16,timber)
                for k in range(5):bar(a,.176,.62+.51*k,.148,.11,.14,'794537')
            for j in range(-3,4):bar(t+j*.208,.146,2.94-.014*j*j,.212,.123,.114,timber)
            for side in (-1,1):
                x=t+side*.69
                for level in (.51,2.71):
                    bar(x,.205,level,.157,.081,.157,'744637',.785)
                rod((x,.16,.58),(x,.16,.31),.057,timber,r2=.012,n=5)
        bar(12.16,.08,1.89,3.87,.17,3.13,timber)
        pane(12.16,1.79,1.66,2.71,white)
        bar(12.16,.265,1.8,.072,.054,2.65,white)
        bar(12.16,.25,.74,1.62,.056,.54,'ccc4ad')
        bar(l/2,.65,3.77,l+.39,1.8,.12,roof)
        for j in range(25):
            for s in [-1,1]:
                rod((j+.2,1.47,3.29),(j+.2+s*.49,1.47,3.71),.022,cream,n=4)
        for t in [.25,5.1,10.23,14.09,19.3,l-.25]:
            rod((t,.15,2.76),(t,1.47,3.68),.044,cream,n=6)
        for t in [10.23,14.09]:bar(t,1.47,2,.099,.099,3.62,timber)
    elif i==2 or (not small and i==4):
        for j in range(int(l/4)):pane(2+j*4,1.92,1.03,1.49,'968c7e')
    rotate(prior,atan2(v-y,u-x),x,y)
if small:
    for d in [0,plan[2][1]]:
        tri=[(0,d,h-.04),(w/2,d,5.05),(w,d,h-.04)]
        if d:
            tri[0]=(*plan[3],h-.04)
            tri[2]=(*plan[2],h-.04)
        face(tri if d==0 else tri[::-1],white)
    for t in [-.27,w+.27]:
        roofFace((t,.48,h-.12),(w/2,.48,5.1),(w/2,-17.07,5.1),(t,-17.07,h-.12))
        rod((t,.48,h-.12),(w/2,.48,5.1),.093,iron,n=6)
        rod((t,.4,h-.35),(w/2,.4,4.87),.049,'9c9183',n=5)
else:
    # Fit the stepped rear extension beneath a separate lean-to.
    a,b,c,d=(-.32,.37,h),(w+.32,.37,h),(w+.32,-13.84,h),(-.32,-13.84,h)
    r,s=(4.5,-6.8,6.21),(w-4.5,-6.8,6.21)
    for poly in [(a,b,s,r),(b,c,s),(c,d,r,s),(d,a,r)]:roofFace(*poly)
    roofFace((w-8.67,-12.1,4.27),(w+.27,-12.1,4.27),(w+.27,-16.67,h),(w-8.67,-16.67,h))
    for j in range(115):
        t=.19+j*.21
        rod((t,.37,h),(max(4.5,min(t,w-4.5)),-6.8,6.21),.019,'838584',n=4)
    for t in (6.6,17.9):
        bar(t,-7.41,6.18,.54,.69,1.36,'81503e')
        bar(t,-7.41,6.88,.64,.78,.12,'724838')
finish('sotni'+num+'House','building')
if small:
    for t,x,z,col in [(0,517.7,57.3,'663f35'),(w,501.6,68.8,iron)]:
        u,v=local(x,z)
        l=hypot(u-t,v)
        prior=set(bm.verts)
        if t==0:
            bar(l/2,0,1.11,l,.082,2.39,col)
            for j in range(56):bar((j+.5)*l/56,.051,1.11,.043,.048,2.39,'785144')
        else:
            for j in range(15):bar(j*l/14,0,.73,.041,.045,2.56,col)
            for z in [.27,1.81]:bar(l/2,0,z,l,.065,.06,col)
        rotate(prior,atan2(v,u-t),t,0)
    for j in range(6):
        for k in range(3):bar(3.51+j*.45,.45+k*.41,-.185,.442,.404,.385,'ad9785')
    bar(5.96,.74,.34,.39,.41,.69,'23584c')
    bar(5.96,.74,.7,.43,.46,.075,iron)
else:
    for j,d in enumerate([2.31,1.97,1.63]):
        bar(12.16,d/2,.06+j*.12,3.97,d,.12,'b8a790')
    for s in [-1,1]:
        t=12.16+s*1.83
        for j in range(8):bar(t,.29+j*.183,.84,.106,.123,.99,'814032')
        bar(t,.92,1.36,.16,1.57,.097,timber)
    bar(5.1,.66,1.05,3,1.17,2.1,'ce3834')
    for i in range(6):
        for j in range(6):bar(3.88+i*.49,1.26,.19+j*.29,.47,.045,.27,'e4dfd9')
    for t in [8,17.3]:
        bar(t,1.24,-.065,3.55,1.32,.16,'776444')
        for k in range(13):
            for j in range(3):
                x=t-1.56+k*.26
                bar(x,1.24+.38*(j-1),.108,.29,.41,.26+.11*cos(4*k+t+j),['818044','7e793b','73713b'][(k+j)%3])
finish('sotni'+num+'Site','site')
export(f'sotni-{num}-{osm}.blend','sotni'+num+'Kit')
