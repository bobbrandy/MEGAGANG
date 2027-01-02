"""Нечуя-Левицкого. Панорамы 2011, дворы и размеры по оценке."""
import json,sys
from math import hypot,atan2,pi,sin,cos
from mesh_kit import bar,bm,rod
from square_kit import rotate,face
from site_export import root,scene,finish,export
from flats_joinery import pane,balcony

# street edge in original OSM order, eaves, masonry, roof, bays, entrance, fence
houses={
 '288015060':('nechNine',1,3.54,'e1dcd1','847863',4,0,'426452'),
 '288048006':('nechTen',3,5.87,'dedbd1','524f48',4,2,'a39e96'),
 '288015059':('nechEleven',1,3.73,'ede9de','858780',4,0,'8d806e'),
 '288048009':('nechTwelve',3,3.52,'af775e','666362',6,4,'686e65'),
 '288015058':('nechThirteen',1,3.66,'dbdada','596372',4,1,'747d78'),
 '288048008':('nechFourteen',3,3.45,'995d46','525052',3,1,'925346'),
 '154283279':('nechWorks',0,3.54,'b77f70','625b54',12,9,None),
 '288048002':('nechTwo',3,6.42,'af7052','504c48',7,1,None),
 '288015063':('nechThree',1,3.23,'cb8976','93918b',5,1,'345c4d'),
 '288048003':('nechFour',3,3.56,'ccad89','765143',4,2,'5c6e60'),
 '288015062':('nechFive',1,3.74,'ad5c35','817d70',5,2,'396655'),
 '288048005':('nechSix',3,3.33,'c4c9bd','554e47',3,1,'647565'),
 '288015061':('nechSeven',1,3.48,'e0ded3','494642',3,0,'aba99f'),
 '288048010':('nechEight',5,3.29,'d6d2c8','746c63',10,6,'405650')
}
osm=scene['osm']=sys.argv[1]
key,index,h,wall,cap,count,entrance,fence=houses[osm]
white,metal='ece7db','443f39'
data=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
p=[tuple(map(float,s.split(','))) for s in next(r[1] for r in data if len(r)>4 and r[4]==int(osm))[1:].split()]
X,Z=p[0]
assert sum(x*v-z*u for (x,z),(u,v) in zip(p,p[1:]))<0

def canopy(t,w,d):
    for j in range(10):
        def pt(k,a):
            return (t+w*(k/10-.5),a,2.64+.42*sin(pi*k/10))
        face([pt(j,0),pt(j+1,0),pt(j+1,d),pt(j,d)],'657884')
        rod(pt(j,d),pt(j+1,d),.039,metal,n=5)
    for s in [-1,1]:
        a=t+s*w/2
        rod((a,.1,2.05),(a,d,2.64),.034,metal,n=5)

for i,((u,v),(x,z)) in enumerate(zip(p,p[1:])):
    prev=set(bm.verts)
    L=hypot(u-x,v-z)
    axis=atan2(z-v,u-x),x-X,Z-z
    m=L/2
    street=i==index
    if street:front=axis;span=L
    bar(m,-.13,h/2-.65,L,.27,h+1.3,wall)
    bar(m,.04,-.11,L,.13,1.04,'786960')
    bar(m,.074,h-.12,L+.18,.26,.18,cap)
    rod((.19,.18,.23),(.19,.18,h),.059,'74675e',n=6)
    if street and key=='nechFive':bar(L*.73,.024,h/2+.18,L*.54,.054,h-.36,white)
    if street and key in ('nechSeven','nechTwo','nechEight'):
        rod((.1,.29,3.08),(L-.1,.29,3.08),.047,'ad853d',n=6)
        rod((L-.54,.29,.85),(L-.54,.29,3.08),.044,'ad853d',n=6)
        bar(L-.54,.24,.92,.4,.32,.49,'676560')
    if street and key=='nechWorks':
        for k in range(14):
            bar(k*L/14+.18,.09,1.73,.34,.21,3.35,'ac7160')
        for k in (3,5,7,10,12):
            bar(k*L/14+.76,.053,2.64,.29,.08,.91,'453633')
        for k in range(35):
            t=4.21+(k%7)*.33+(k//7%2)*.14
            bar(t,.05,1.2+(k//7)*.127,.312,.08,.113,('ab7056','bb8366','9d6956')[k%3])
    n=count if street else max(1,round(L/(5 if key=='nechWorks' else 3.55)))
    for j in range(n):
        t=L*(j+.5)/n
        if street and j==entrance:
            door=t
            bar(t,.15,1.42,1.38,.26,2.29,metal)
            bar(t,.3,1.45,1.21,.08,2.14,'624834' if not fence else fence)
            bar(t-.43,.39,1.29,.052,.09,.28,'c4b799')
            if key!='nechWorks':
                bar(t,.36,1.93,.84,.05,.79,'445761')
                canopy(t,2.04,1.29)
        elif street and key=='nechNine':
            pane(t,1.81,3.07 if j==2 else 1.14,'7d452a',1.57,5 if j==2 else 2)
            for k in range(10):
                bar(t,.207,1.29+k*.086,2.96 if j==2 else 1.01,.021,.017,'b4a577')
        elif street and key=='nechEleven' and j==3:
            bar(t,.12,h/2,L/4,.27,h,wall)
            bar(t,.45,h-.32,L/4+.12,1.06,.14,cap)
        elif street and key=='nechWorks':continue
        elif key=='nechWorks' and i==4 and j in (1,4,7):
            bar(t,.11,1.48,3.68,.22,3.09,'605952')
            for k in range(14):bar(t+(k-6.5)*.25,.25,1.5,.04,.05,2.94,'787268')
        elif not (key=='nechSix' and street and j==0):
            pane(t,1.72,1.02 if key=='nechFive' else 1.38,
                 '7195aa' if key=='nechSix' else white,1.43,3 if key=='nechSeven' else 2)
        if key=='nechTen':
            pane(t,4.52,1.49,white,1.47,3)
        if key=='nechTwo':
            if street and j in (1,5):
                balcony(t,3.28,2.76,'bdbeb7',white,cap=cap,nine=True)
            else:pane(t,4.91,1.28,white)
    if street and key=='nechSeven':
        rod((L-.91,.24,1.79),(L-.91,.24,h+1.23),.108,'87898a',n=9)
        bar(L-.91,.24,h+1.24,.38,.38,.07,metal)
    if street and key=='nechThree':
        canopy(L-3.1,4.66,2.45)
        for t in (L-5.43,L-.77):bar(t,2.38,1.18,.083,.083,2.91,metal)
    if street and key=='nechEleven':
        for j in range(26):
            bar((j+.5)*L/26,.16,h-.29,.17,.22,.21,'dad6c9')
    if street and key in ('nechTwelve','nechFourteen'):
        w=L*.48
        bar(w/2,.67,2.78,w,1.45,.16,cap)
        for j in range(19):bar((j+.5)*w/19,.67,2.86,.049,1.47,.05,'85817c')
        for a in (.12,w-.12):bar(a,1.32,1.18,.12,.12,3.11,'625546')
        rod((.58,.81,2.69),(.58,.81,4.37),.088,'827d77',n=8)
    if street and key=='nechNine':
        for j in range(11):bar(L-.37,.07,.63+j*.137,.49+.16*(j%2),.12,.116,'a26751')
        rod((0,.24,2.99),(L,.24,2.99),.042,'af8b43',n=6)
    rotate(prev,*axis)
verts,faces,slope,_=json.loads((root/'maps/roof-data.js').read_text().split('=',1)[1])[osm]
pts=[(x-X,Z-z,h+d*(.21 if key=='nechWorks' else slope)) for x,z,d in verts]
if key=='nechThirteen':
    # Ridge between the short gable ends. Preserve all four mapped corners.
    corners=[(x-X,Z-z,h) for x,z in p[:-1]]
    a,b,c,d=corners
    def peak(a,b):
        return ((a[0]+b[0])/2,(a[1]+b[1])/2,h+4.41)
    r,q=peak(b,c),peak(d,a)
    face([a,b,r,q],cap)
    face([r,c,d,q],cap)
    for u,v,w in ((b,c,r),(d,a,q)):
        face([u,v,w],wall)
        for t in (u,v):rod(t,w,.106,'404952',n=6)
    pts=[peak(q,r)]
else:
    for ids in faces:face([pts[j] for j in reversed(ids)],cap)
for x,y,z in pts[-1:]:
    bar(x,y,z+.23,.55,.72,1.52,'995c40')
    bar(x,y,z+1,.71,.86,.12,'745447')
finish(key+'House','building')
for j,d in enumerate((1.69,1.37)):bar(door,d/2,.14*(j+1)-.5,2.04,d,1,'92877c')
rotate(set(),*front)
finish(key+'Stairs','site')
rails=[]
areas=[(door,2.34,2.27,4.68)]
bar(door,2.34,-.03,2.27,4.68,.083,'a09a90')
if fence:
    for a,b in [(0,door-1.42),(door+1.42,span)]:
        w=b-a
        if w<.28:continue
        t=(a+b)/2
        rails.append([t,3.1,w,.17])
        bar(t,3.1,.77,w,.12,1.67,fence)
        for z in (.21,1.53):bar(t,3.19,z,w,.071,.074,metal)
        n=max(1,round(w/.31))
        for k in range(n):bar(a+(k+.5)*w/n,3.17,.82,.026,.032,1.54,'5a5951')
        for k in range(1+round(w/2.5)):
            bar(a+k*w/max(1,round(w/2.5)),3.1,.85,.14,.19,1.94,'827664')
    for s in (-1,1):bar(door+s*1.41,3.1,.9,.18,.21,2.04,metal)
    if key=='nechTen':
        for side in (-1,1):
            bar(door+side*1.52,3.1,1.04,.39,.39,2.33,'a5a29b')
        for j in range(16):
            def arc(k):
                return door+1.52*cos(pi*k/16),3.1,2.19+.65*sin(pi*k/16)
            rod(arc(j),arc(j+1),.18,'c6c2b9',n=7)
    if key=='nechEleven':
        for t in (4.11,7.36,9.98):bar(t,2.07,1.22,.065,.065,2.69,metal)
        for j in range(4):bar(7.05,2.07,1.81+j*.23,5.96,.041,.039,'74614c')
    for t in (1.3,span-1.3):
        if abs(t-door)<2:continue
        bar(t,1.25,.014,2.14,1.1,.12,'594535')
        for j in range(6):bar(t-.85+j*.34,1.25,.26,.38,.81,.41+.16*sin(j),'5b6d41')
else:
    bar(span/2,.89,-.043,span,1.78,.11,'a4988b')
    areas.append((span/2,.89,span,1.78))
    for j in range(int(span/2)):
        bar(j*2+.92,1.82,.028,1.97,.16,.17,'91897c')
rotate(set(),*front)
finish(key+'Site','site')
export(f'{key}-{osm}.blend',key+'Kit',layout=True)
with (root/'maps/assets'/f'{key}Kit.js').open('a') as f:
    f.write('const '+key+'Plot='+json.dumps([[door],rails,areas])+'\n')
