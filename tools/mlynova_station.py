"""Млинова 10 и 25. Обмеры по контуру, реконструкция видимых сторон."""
import json,sys
from math import hypot,atan2,pi,sin,cos
from mesh_kit import bar,rod,bm
from square_kit import face,rotate
from flats_joinery import pane
from site_export import root,scene,finish,export

osm=scene['osm']=sys.argv[1]
key={'676054240':'mlStation','132154153':'mlClinic'}[osm]
station=key=='mlStation'
data=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
p=[tuple(map(float,v.split(','))) for v in next(r[1] for r in data if len(r)>4 and r[4]==int(osm))[1:].split()]
X,Z=p[0]
white,steel,roof='e7e7e1','525961','9d3836'
h=3.48 if station else 9.95

def lettering(word,t,d,y,size):
    strokes={'О':'0008484000','А':'00284840 1434','В':'000838473404 34413000','С':'48080040',
        'Т':'0848 2820','Н':'0008 0444 4840','Ц':'08004048 4000','І':'2820',
        'Я':'4048080444 2400','B':'000838473404 34413000','E':'48080040 0444',
        'L':'080040','A':'00284840 1434','D':'00082847312000','N':'00084048',
        'T':'0848 2820','2':'0748470040','3':'08484000 1444','4':'080444 4840'}
    for j,ch in enumerate(word):
        for line in strokes[ch].split():
            pts=[(t+size*((len(word)-1-2*j)*.395-(int(x)-2)*.13),d,y+size*(int(z)-4)/8)
                 for x,z in zip(line[::2],line[1::2])]
            for a,b in zip(pts,pts[1:]):rod(a,b,size*.061,'f9f6ec',n=5)

for i,((u,v),(x,z)) in enumerate(zip(p,p[1:])):
    prev=set(bm.verts)
    L=hypot(u-x,z-v)
    m=L/2
    axis=atan2(z-v,u-x),x-X,Z-z
    if i==(4 if station else 5):front=axis;centre=m
    bar(m,-.1,h/2-.65,L,.2,h+1.3,'c6c7bf' if station else white)
    bar(m,.04,.27,L,.11,.68,'777775')
    if station:
        bar(m,.04,h,L+.06,.27,.54,'a7a9a7')
        for j in range(int(L/.23)):
            bar(.1+.23*j,.19,h,.019,.035,.5,'777975')
        n=int(L/3.1)
        for j in range(n):
            t=(j+.5)*L/n
            if i==4 and j==1:
                bar(t,.08,1.27,1.73,.19,2.54,steel)
                for a in (-1,1):
                    bar(t+a*.4,.195,1.44,.72,.07,1.97,'465258')
                    bar(t+a*.12,.25,1.23,.036,.07,.45,white)
            else:pane(t,1.65,L/n-.49,steel,1.56,3)
            if i in (3,4):
                rod((t,.16,2.71),(t,1.86,3.04),.048,steel)
        if i in (3,4):
            bar(m,.94,3.1,L,1.94,.13,'684944')
            bar(m,1.92,3.07,L,.14,.24,'733f38')
        if i==4:
            bar(m,1.97,3.57,6.42,.19,.61,'53463a')
            lettering('АВТОСТАНЦІЯ',m,2.09,3.57,.443)
    else:
        bar(m,.04,3.65,L,.33,.32,'d6d8d1')
        bar(m,.04,h-.12,L,.38,.28,'dbcfc4')
        if i==5:
            pane(m,1.98,L-.71,white,2.55,6)
            for a in (-1,1):
                bar(m+a*.54,.25,1.86,1.06,.15,2.46,steel)
                bar(m+a*.54,.36,1.92,.94,.06,2.12,'465966')
                rod((m+a*.16,.45,1.59),(m+a*.16,.45,2.07),.032,white)
                rod((m+a*2.88,.69,0),(m+a*2.88,.69,3.47),.21,'babab2',n=12)
            bar(m,.46,3.67,L+.18,.78,.87,'436760')
            lettering('BELADENT',m,.89,3.71,.56)
        if 6<=i<=11:
            if L>2.2:
                for y in (1.96,5.63):pane(m,y,1.06,white,1.81,1)
        elif L>2.25:
            n=max(1,round(L/4.2))
            for j in range(n):
                t=L*(j+.5)/n
                if i!=5:pane(t,1.82,min(L/n-.71,2.37),white,2.07,3)
                for y in (5.37,8.35):
                    if i==5 and y>7:continue
                    pane(t,y,min(L/n-.62,3.18 if i<6 else 1.86),white,1.83,3)
            if i in (0,12,14):
                bar(m,.38,6.8,1.04,.59,.56,'c7c7bc')
                rod((m,.67,6.8),(m,.73,6.8),.22,steel,n=12)
        if i==5:
            for j in range(10):
                t=(j+.5)*L/10
                top=h+.43-1.21*(t/L)**2
                bar(t,.08,(top+7.13)/2,L/10-.067,.17,top-7.13,'607685')
                bar(t,.17,top,L/10+.01,.29,.17,white)
                bar(t,.2,top+.49,L/10+.01,.42,.18,roof)
    rotate(prev,*axis)
face([(x-X,Z-z,h-.06) for x,z in p[:-1]],'666a68' if station else 'a7453e')
if not station:
    # Main pitched wing. The rear roof beyond the round bay remains approximate.
    a,b,c,d=[(p[i][0]-X,Z-p[i][1],h) for i in (0,1,18,19)]
    def mid(x,y):return ((x[0]+y[0])/2,(x[1]+y[1])/2,h+1.85)
    left,right=mid(a,b),mid(c,d)
    face([a,left,right,d],roof)
    face([left,b,c,right],roof)
    face([a,b,left],white)
    face([c,d,right],white)
    # Hipped red roof above the convex wing, stopping short of the courtyard.
    contour=[(x-X,Z-z,h) for x,z in p[5:13]]+[(18,-14,h),(5.6,-14,h)]
    ridge=(13.8,-22.4,h+2.36)
    for a,b in zip(contour,contour[1:]+contour[:1]):
        face([a,b,ridge],roof)
        rod(a,b,.099,'733d39',n=6)
        rod(a,ridge,.068,'b95342',n=6)
    a,b,c,d=[(p[i][0]-X,Z-p[i][1],h) for i in (17,14,15,16)]
    r,q=mid(a,b),mid(c,d)
    face([a,r,q,d],roof)
    face([r,b,c,q],roof)
    face([a,b,r],white)
    face([c,d,q],white)
    for x in (11,15):
        face([(x-.8,-26,h+.32),(x+.8,-26,h+.32),(x,-26,h+1.38)],white)
        for side in (-1,1):
            a,b=(x,-26.12,h+1.46),(x+side*.92,-26.12,h+.25)
            face([a,b,(b[0],-24,h+.86),(x,-24,h+1.46)][::side],roof)
            rod(a,b,.068,'793837',n=5)
finish(key+'House','building')
if station:
    for j in range(3):
        t=2.69+j*5.61
        for a in (-1,1):bar(t+a*1.53,2.36,.52,.082,.084,1.05,steel)
        for y in (.39,.97):bar(t,2.36,y,3.14,.08,.074,'777b7b')
        bar(t,2.36,1.39,.082,.08,2.78,steel)
        bar(t,2.36,2.68,.79,.11,.69,'655536')
        lettering(str(j+2),t,2.44,2.68,.48)
else:
    for j in range(4):
        depth=2.53-j*.32
        bar(centre,depth/2,(j+1)*.162-.39,6.17,depth,.78,'867f76')
        bar(centre,depth-.044,(j+1)*.162,6.2,.13,.026,'c7c0ad')
rotate(set(),*front)
finish(key+'Site','site')
export(key+'-'+osm+'.blend',key+'Kit')
