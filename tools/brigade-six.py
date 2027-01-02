"""BNAU hall and the adjacent service yard. Local X follows the footprint."""
import json,sys
from math import hypot,atan2
from random import Random
from mesh_kit import bar,bm,rod
from square_kit import face,rotate
from site_export import root,scene,finish,export

osm=sys.argv[1]
key={'108637777':'dormSix','1057999255':'sixStore'}[osm]
scene['osm']=osm
data=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
path=next(r[1] for r in data if len(r)>4 and r[4]==int(osm))
p=[tuple(map(float,s.split(','))) for s in path[1:].split()]
X,Z=p[0]
brick,stone,trim,glass,iron='a9694f','796d61','dbd9cd','506379','493e37'
rng=Random(6)
paths=[]
def mask(i,t,d,w,b):
    x,z=p[i]
    u,v=p[i+1]
    L=hypot(u-x,v-z)
    dx,dz=(u-x)/L,(v-z)/L
    paths.append([round(q,5) for q in (x+t*dx+d*dz,z+t*dz-d*dx,dx,dz,w/2,b/2)])

def wall(i):
    x,z=p[i]
    u,v=p[i+1]
    return hypot(u-x,v-z),(atan2(z-v,u-x),x-X,Z-z)

def pane(t,d,y,w,height,n=3,grille=False):
    bar(t,d+.05,y,w+.2,.14,height+.13,'6f574a')
    bar(t,d+.14,y,w,.09,height,trim)
    for k in range(n):
        bar(t+w*((k+.5)/n-.5),d+.198,y,w/n-.083,.052,height-.14,glass if k%2 else '677585')
    bar(t,d+.18,y-height/2,w+.21,.35,.08,stone)
    if grille:
        for j in range(9):bar(t+w*(j-4)/9,d+.27,y,.026,.032,height,iron)
        for s in (-1,1):
            rod((t+s*w*.45,d+.28,y),(t,d+.28,y+.65),.022,trim,n=4)
            rod((t+s*w*.45,d+.28,y),(t,d+.28,y-.65),.022,trim,n=4)

def courses(t,d,w,bottom,top):
    for j in range(int((top-bottom)/.138)):
        z=bottom+j*.138
        for k in range(int(w/.38)):
            if rng.random()>.22:continue
            u=t-w/2+.38*k+.16*(j%2)
            if u+.36>t+w/2:continue
            face([(u,d,z),(u,d,z+.12),(u+.36,d,z+.12),(u+.36,d,z)],rng.choice(('b57a5a','995841','b17050')))

def hall():
    h=11.04
    for i in range(4):
        L,axis=wall(i)
        m=L/2
        prev=set(bm.verts)
        end=i%2==0
        high=h+3.18 if end else h
        bar(m,-.13,high/2-.8,L,.3,high+1.6,brick)
        bar(m,.12,.17,L,.27,1.34,stone)
        bar(m,.16,high-.03,L+.21,.6,.16,iron)
        courses(m,.026,L,.9,high)
        if end:
            pane(m,.06,8.35,1.16,4.14,2)
            pane(m,.06,12.35,1.14,1.48,1)
        else:
            bar(m,.24,(h+2.87)/2,11.02,.55,h+2.87,brick)
            bar(m,.26,h+2.91,11.2,.68,.12,iron)
            courses(m,.52,11,.86,h+2.87)
            for s in (-1,1):
                for j in range(6):
                    for k,y in enumerate((2.72,6.12,9.45)):
                        pane(m+s*(7.63+j*3.4),0,y,1.94,1.76,3,k==0)
                for y in (2.72,6.12,9.45):pane(m+s*3.51,.52,y,1.94,1.76)
                bar(m+s*5.79,.32,h*.5,.135,.16,h,'685448')
            for z in (4.36,7.7):
                pane(m,.52,z+1.41,1.93,2.65)
                bar(m,1.33,z,4.46,1.94,.23,'938879')
                for s in (-1,1):
                    bar(m+s*1.61,2.22,z+.55,1.16,.19,1.02,'9e9589')
                    bar(m+s*2.15,1.36,z+.55,.16,1.74,1.02,'9e9589')
                bar(m,2.23,z+1.04,4.42,.09,.09,iron)
                for j in range(-6,7):bar(m+j*.16,2.23,z+.55,.037,.05,.97,iron)
            bar(m,1.1,2.42,5.08,1.38,3.8,'b38973')
            bar(m-.54,1.84,2.4,1.54,.15,2.88,'543f35')
            for j in range(9):bar(m-1.22+j*.17,1.93,2.4,.026,.04,2.84,'765648')
            bar(m-.08,1.99,2.29,.058,.11,.52,'b5a68e')
        rotate(prev,*axis)
    for i in (1,3):
        L,axis=wall(i)
        prev=set(bm.verts)
        for j in range(54):
            t=L*j/54
            rod((t,.42,h),(t,-8.71,h+2.83),.032,'803e3a',n=4)
        q=[(0,.42,h),(0,-8.74,h+2.82),(L,-8.74,h+2.82),(L,.42,h)]
        face(q,'9a4540')
        face(q[::-1],'6e423b')
        rotate(prev,*axis)
    finish(key+'House','building')
    for i in (1,3):
        L,axis=wall(i)
        prev=set(bm.verts)
        for j in range(6):
            depth=4.05-j*.32
            bar(L/2,depth/2,(j+1)*.16-.39,5.96,depth,.78,'867f76')
            bar(L/2,depth-.044,(j+1)*.16,5.992,.13,.026,'c7c0ad')
        rotate(prev,*axis)
    # At every tread centre the highest surface must match squareLanding.
    for i in (1,3):
        L,(a,x,y)=wall(i)
        from math import sin,cos
        for j in range(6):
            d=4.05-.32*j-.16
            surfaces=[]
            for f in bm.faces:
                pts=[((v.co.x-x)*cos(a)+(v.co.y-y)*sin(a),
                      (v.co.y-y)*cos(a)-(v.co.x-x)*sin(a),v.co.z) for v in f.verts]
                us,ds,zs=zip(*pts)
                if min(us)<L/2<max(us) and min(ds)<d<max(ds):surfaces.append(max(zs))
            assert abs(max(surfaces)-.16*(j+1))<.001
        mask(i,L/2,4.2,6.54,8.4)
    finish(key+'Stairs','site')
    for i in (1,3):
        L,axis=wall(i)
        prev=set(bm.verts)
        for j in range(4):bar(L/2,4.61+j*1.08,.029,6.54,1.065,.054,'a1998c' if j%2 else 'aaa49a')
        for s in (-1,1):
            for j in range(8):
                bar(L/2+s*(4+j*1.38),1.6,.096,1.365,.17,.18,'aba598')
        rotate(prev,*axis)

def store():
    white,roof='d7d4c8','66655f'
    for i in range(len(p)-1):
        L,axis=wall(i)
        prev=set(bm.verts)
        m=L/2
        bar(m,-.11,1.15,L,.24,4.45,white if i in (6,7,8,9) else 'aaa79b')
        bar(m,.04,.12,L,.14,.56,stone)
        bar(m,.04,3.38,L+.16,.32,.14,roof)
        if i==6:
            bar(m,.095,1.55,5.72,.15,3.14,'716e67')
            for s in (-1,1):bar(m+s*1.394,.19,1.54,2.75,.09,3.07,'909595')
            face([(0,0,3.36),(m,0,4.98),(L,0,3.36)],white)
            bar(m,.05,4.03,.86,.12,.9,stone)
            for j in range(5):bar(m,.13,3.74+.14*j,.74,.05,.038,trim)
            for a,b in ((-.23,m),(m,L+.23)):
                y1,y2=(3.42,5.05) if a<0 else (5.05,3.42)
                q=[(a,.36,y1),(b,.36,y2),(b,-18.54,y2),(a,-18.54,y1)]
                face(q,roof)
                face(q[::-1],roof)
                rod(q[0],q[1],.09,iron)
        elif i==9:
            for t in (4.85,8.37):bar(t,.07,1.82,.94,.18,1.69,'ebe8df')
            bar(.42,.19,1.73,.14,.15,3.38,'817c71')
        elif i==4:
            for j in range(6):
                t=(j+.5)*L/6
                bar(t,.08,1.49,4.9,.18,2.98,('777974','85877d','686e6c')[j%3])
                bar(t,.19,1.49,.05,.06,2.98,iron)
                bar(t,.24,3.09,5.22,.71,.12,roof)
        elif L>10:
            for j in range(int(L/4)):pane((j+.5)*L/int(L/4),0,2.46,1.34,.57,2)
        rotate(prev,*axis)
    face([(x-X,Z-z,3.38) for x,z in reversed(p[:-1])],roof)
    finish(key+'House','building')
    for i in (4,6):
        L,axis=wall(i)
        prev=set(bm.verts)
        mask(i,L/2,2.44,L-.25,4.88)
        for j in range(4):
            bar(L/2,.61+j*1.22,.023,L-.25,1.205,.044,'99968e' if j%2 else '9e9a94')
        rotate(prev,*axis)

if key=='dormSix':hall()
else:store()
finish(key+'Site','site')
export(f'{key}-{osm}.blend',key+'Kit',layout=True)
with (root/'maps/assets'/f'{key}Kit.js').open('a') as f:
    f.write('const '+key+'Paths='+json.dumps(paths)+'\n')
