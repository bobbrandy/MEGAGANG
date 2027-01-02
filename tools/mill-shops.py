"""Mlynova 6, 7, 9. Street elevations from 2011, yards approximate."""
from functools import partial
from math import sin,cos,pi
from flats_joinery import pane,balcony as make_balcony
import json,sys
from math import hypot,atan2
from mesh_kit import bar,bm,rod
from square_kit import rotate,face
from site_export import root,scene,finish,export

osm=sys.argv[1]
scene['osm']=osm
from mill_arch import arch
key,h,wall,cap,index={
    '96712817':('millSix',13.49,'b58a6d','636064',4),
    '154283273':('millSeven',3.65,'dfad98','66655e',3),
    '154283274':('millNine',3.87,'b29883','885b45',0)
}[osm]
six=index==4
seven=index==3
balcony=partial(make_balcony,cap=cap,nine=True)
white,metal,glass='e4e0d6','463f38','52606b'
data=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
p=[tuple(map(float,s.split(','))) for s in next(r[1] for r in data if len(r)>4 and r[4]==int(osm))[1:].split()]
X,Z=p[0]
def entry(t,base,w=1.48,c=white):
    bar(t,.146,base+1.22,w,.24,2.44,c)
    for side in (-1,1):
        bar(t+side*w*.239,.28,base+1.31,w*.413,.06,2.06,'35444b')
        bar(t+side*.12,.34,base+1.18,.042,.09,.38,'aba492')

def grille(t,y,w,H):
    n=round(w/.19)
    for j in range(n):bar(t+w*((j+.5)/n-.5),.275,y,.023,.043,H,'aba89d')
    for s in (-1,1):bar(t,.276,y+s*H*.27,w,.04,.034,'aba89d')

def vault(t,y,r,d,c):
    def point(j,k):
        a=j*pi/14
        return t+r*cos(a),k,y+r*sin(a)
    for j in range(14):
        face([point(j,0),point(j+1,0),point(j+1,d),point(j,d)],c)
        for k in (.24,d):rod(point(j,k),point(j+1,k),.039,metal,n=5)

stairs=[]
signs=[]
doors=[]
for i,((u,v),(x,z)) in enumerate(zip(p,p[1:])):
    prev=set(bm.verts)
    L=hypot(u-x,v-z)
    axis=atan2(z-v,u-x),x-X,Z-z
    m=L/2
    bar(m,-.13,h/2-.85,L,.27,h+1.7,wall)
    bar(m,.03,.04,L,.14,.77,'706059')
    for j in range(3):bar(m,.06+j*.055,h-.34+j*.12,L+.18,.22+j*.071,.108,'baaa98' if six else cap)
    rod((.19,.13,.28),(.19,.13,h),.071,'705445',n=6)
    if i==index:front=axis;span=L
    if six and i==3:side=axis
    if six and i==4:
        for j in range(6):
            t=10.12+j*3.65
            arch(t,j in (1,4),1.21)
            if j in (1,4):
                stairs.append([t,2.54,1.31,2,.14])
            else:grille(t,1.54,2.31,1.77)
        vault(24.72,2.53,1.64,1.58,'243f97')
        signs.append(['Спортек',24.72,1.65,2.88,2.35,.39,'#253976'])
        entry(3.21,.64)
        stairs.append([3.21,3.1,2.38,4,.16])
        pane(6.54,2.09,1.44,white)
        grille(6.54,2.09,1.4,1.56)
        for t in (3.21,6.54):
            bar(t,.15,3.2,2.27,.39,.17,white)
            for s in (-1,1):bar(t+s*.93,.16,2.91,.17,.27,.54,white)
        for j in range(9):
            t=3.1+j*3.6
            pane(t,5.72,1.57,'674b38' if j in (4,5) else white,n=3)
            for k in range(2):
                if j%2:
                    closed=(j,k)!=(7,0)
                    balcony(t,7.23+k*3.01,2.67,'746354' if j==5 and not k else 'cbc7bb',
                            metal if not closed or (j==3 and k) else white,closed)
                    for q in range(6):bar(t+(q-2.5)*.44,.63,7.01+3.01*k,.1,1.23,.14,'968575')
                else:pane(t,8.73+k*3.01,1.56,white)
        for t,y in ((11.9,3.34),(15.6,6.32)):
            bar(t,.35,y,.89,.53,.58,white)
            rod((t,.62,y),(t,.65,y),.22,metal,n=10)
        rod((.77,.3,4.44),(.77,.52,4.44),.47,'bebdb6',.55,12)
    elif seven and i==3:
        bar(m,.09,1.9,L,.17,3.8,'dddacf')
        for j in range(11):
            t=L*(j+.5)/11
            if j in (0,9):
                entry(t,.3,1.28,'356152' if not j else white)
                stairs.append([t,1.85,1.42,2,.15])
            else:
                pane(t,1.7,1.29,white,2.02,1)
                grille(t,1.7,1.26,1.93)
        for label,t,w,c in [('ПРОСТОР',3.14,6,'#396481'),('КВІТИ',8.62,4.59,'#95475b'),('НОТАРІУС',13.11,4.06,'#383d75')]:
            bar(t,.23,3.32,w,.31,1,c[1:])
            signs.append([label,t,.41,3.32,w-.18,.66,c])
        for t in (12.52,14.48):
            rod((t,.24,3.76),(t,.26,4.64),.034,metal)
            rod((t,.25,4.41),(t,.39,4.47),.4,'979b9e',.49,14)
    elif not six and not seven and i==0:
        for j in range(14):bar((j+.5)*L/14,.03,1.79,.019,.066,3.52,'8e7768')
        for j in range(7):bar(m,.036,.51+j*.45,L,.067,.017,'8e7768')
        for t in (1.24,4.18,5.64,9.97):pane(t,2.02,1.04,'6c5142',1.68)
        for t in (2.68,7.94):
            entry(t,.6,1.42,'405444')
            stairs.append([t,2.49,2.18,4,.15])
        vault(7.94,3.1,1.21,1.95,'475e54')
        signs.append(['Кіт і пес',7.94,2.02,3.26,2.15,.42,'#4c7565'])
        for t in (6.82,9.06):
            rod((t,1.88,.5),(t,1.88,3.15),.041,'7d827b',n=6)
        for t in (7.5,8.38):
            bar(t,.36,1.88,.34,.03,.87,'e1d9bf')
            for j in range(5):bar(t,.38,2.14-.13*j,.27,.021,.027,metal)
        bar(2.68,.37,3.29,2.97,.94,.18,'834942')
    elif L>4.8:
        n=max(2,round(L/3.82))
        for j in range(n):
            t=L*(j+.5)/n
            if six and i==0 and j in (1,n-2):
                entry(t,0,c='655646')
                bar(t,.76,2.61,2.38,1.63,.18,cap)
            elif not six and i==1 and j==1:entry(t,0,c=metal)
            elif not seven or i==1:pane(t,1.96,1.21,white)
            if six:
                for k in range(3):
                    if i==3 and k and j in (0,n-1):
                        balcony(t,4.22+k*3.01,2.71,white,'88654e' if j==n-1 and k==2 else white)
                    else:pane(t,5.72+k*3.01,1.41,white)
    rotate(prev,*axis)
verts,faces,slope,_=json.loads((root/'maps/roof-data.js').read_text().split('=',1)[1])[osm]
pts=[(x-X,Z-z,h+d*(.16 if seven else slope)) for x,z,d in verts]
for ids in faces:face([pts[j] for j in reversed(ids)],cap)
for ids in faces:
    for a,b in zip(ids,ids[1:]+ids[:1]):
        if len(p)-1<=a<b:rod(pts[a],pts[b],.075,cap)
for x,y,z in pts[-2 if six else -1:]:
    bar(x,y,z-.43,.61,.8,2.26,'985e43')
    bar(x,y,z+.74,.79,.96,.13,'675547')
finish(key+'House','building')
areas=[]
for t,w,d,n,rise in stairs:
    doors.append(t)
    for j in range(n):
        depth=d-.32*j
        bar(t,depth/2,(j+1)*rise-.46,w,depth,.92,'999088')
    if n==4:
        for s in (-1,1):
            a=t+s*(w/2-.064)
            for j in range(n):bar(a,d-.16-.32*j,(j+1)*rise+.43,.05,.05,.88,metal)
            rod((a,d-.16,rise+.9),(a,d-.16-.32*(n-1),n*rise+.9),.042,metal)
            bar(a,.62,n*rise+.9,.08,1.32,.08,metal)
rotate(set(),*front)
finish(key+'Stairs','site')
areas.append((span/2,1.83,span,3.64))
for j in range(round(span)):
    bar(span*(j+.5)/round(span),1.83,.022,span/round(span)-.009,3.64,.054,'a6998a')
if seven:
    for t in (3.23,7.69):
        bar(t,4.31,.08,3.85,1.26,.17,'74604f')
        for s in (-1,1):bar(t,4.31+s*.63,.12,3.94,.09,.24,white)
        for j in range(9):rod((t-1.6+j*.4,4.3,.16),(t-1.6+j*.4,4.3,.61+j%3*.13),.38,'747849',.22,7)
elif not six:
    for t in (5.22,10.45):
        bar(t,2.62,.21,1.03,.62,.49,white)
        bar(t,2.62,.47,.86,.46,.04,'70513c')
        for side in (-1,1):
            bar(t,2.62+.274*side,.49,1.06,.08,.08,white)
            bar(t+.48*side,2.62,.49,.09,.49,.08,white)
            for k in range(5):
                bar(t+(k-2)*.184,2.62+.318*side,.24,.086,.051,.23,'c6c3b9')
    # Whitewashed trunk base by the central planter, on the shop side of the footway.
    rod((4.28,2.79,-.08),(4.28,2.79,1.08),.26,'dedbd1',.21,12)
else:
    for j in range(7):bar(8.27,.16+j*.181,.1,.18,.18,.24,'766356')
rotate(set(),*front)
solids=[]
if index==0:
    # Gate spans the gap between the street corners of 9 and 7.
    dx,dz=834.71-X,420.88-Z
    angle=atan2(-dz,dx)
    width=hypot(dx,dz)
    solids.append([0,angle,width/2,0,width,.19])
    for t in (0,width-4.54,width-2.27,width):
        bar(t,0,.98,.14,.19,2.1,'615e5d')
    bar((width-4.54)/2,0,.87,width-4.54,.12,1.88,'96969a')
    for t in (width-3.405,width-1.135):
        bar(t,0,.474,2.23,.12,1.02,'929292')
        for y in (.98,1.97):bar(t,0,y,2.27,.1,.049,'59585b')
        rod((t,-.07,1.46),(t,.09,1.46),.32,'777576',n=16)
        for k in range(18):
            a=2*pi*k/18
            r=min(1.11/max(.01,abs(cos(a))),.49/max(.01,abs(sin(a))))
            rod((t,0,1.46),(t+cos(a)*r,0,1.46+sin(a)*r),.019,'666367',n=4)
    rotate(set(),angle,0,0)
if six:
    # Low booth against the southern end, below the residential windows.
    bar(2,.92,1.27,3.8,1.94,2.74,'ab5c38')
    bar(2,1.04,2.7,4.04,2.29,.17,'ded4c5')
    bar(2,1.94,1.39,3.06,.16,1.75,white)
    for j in range(3):bar(1+j,2.05,1.4,.91,.07,1.57,glass)
    bar(2,1.98,2.46,3.42,.19,.24,'b9823c')
    bar(.025,.96,1.21,.17,1.49,2.42,white)
    bar(-.08,.96,1.44,.07,1.24,1.68,glass)
    rotate(set(),*side)
    solids.append([3,side[0],2,-.95,3.8,2])
finish(key+'Site','site')
export(f'{key}-{osm}.blend',key+'Kit',layout=True)
with (root/'maps/assets'/f'{key}Kit.js').open('a') as f:
    for suffix,data in [('Plot',[doors,[],areas]),('Shops',[stairs,signs,solids])]:
        f.write('const '+key+suffix+'='+json.dumps(data,ensure_ascii=False)+'\n')
