"""Preobrazhenska 9 and 11. Street and end elevations from 2011. Rear estimated."""
import json,sys
from math import hypot,atan2
from mesh_kit import bar,bm,rod
from square_kit import rotate,face
from site_export import root,scene,finish,export

osm=sys.argv[1]
scene['osm']=osm
key,floors,h,wall,cap={
    '96712813':('preNine',2,6.83,'d4ad8e','73716b'),
    '96712810':('preEleven',3,9.96,'c69879','534b46')
}[osm]
nine=floors==2
white,metal,glass='e4e0d6','463f38','52606b'
data=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
p=[tuple(map(float,s.split(','))) for s in next(r[1] for r in data if len(r)>4 and r[4]==int(osm))[1:].split()]
X,Z=p[0]
def pane(t,y,w,c,H=1.61,n=2):
    bar(t,.056,y,w+.19,.14,H+.2,'88654f')
    bar(t,.136,y,w,.064,H,c)
    for j in range(n):
        a=t+w*((j+.5)/n-.5)
        bar(a,.181,y,w/n-.07,.043,H-.14,glass if j else '43535c')
    bar(t,.21,y+H*.23,w,.06,.062,c)
    bar(t,.176,y-H/2-.055,w+.24,.32,.11,'b7aa94')

def balcony(t,z,w,c,trim,closed=True,lattice=False):
    bar(t,.6,z-.09,w+.17,1.31,.19,'928a80')
    bar(t,.15,z+1.14,w-.53,.28,2.29,c)
    for s in (-1,1):
        bar(t+s*w*.196,.312,z+1.39,w*.34,.066,1.56,glass)
        bar(t+s*w/2,.67,z+.51,.06,1.15,1.02,trim)
        if closed:
            bar(t+s*w/2,.69,z+1.87,.054,1.11,1.61,glass)
            for d in (.16,.73,1.24):bar(t+s*w/2,d,z+1.89,.058,.068,1.76,trim)
        if lattice:
            for j in range(5):
                a=z+1.03+j*.31
                for d in (.19,.69):
                    for k in (-1,1):rod((t+s*w/2,d,a+.155*(1-k)),(t+s*w/2,d+.5,a+.155*(1+k)),.019,metal,n=4)
    if not lattice:bar(t,1.18,z+.5,w,.09,1,c)
    for y in (.075,.98):bar(t,1.26,z+y,w+.07,.084,.064,trim)
    n=round(w/.28)
    for j in range(n+1):
        x=t+w*(j/n-.5)
        bar(x,1.261,z+.52,.034,.052,.89,trim)
        if not nine and j<n:
            for s in (-1,1):
                rod((x+w/n*.5,1.271,z+.55),(x+w/n*(.5+s*.42),1.271,z+.78),.018,trim,n=4)
    if closed:
        bar(t,1.184,z+1.88,w,.072,1.75,glass)
        for j in range(5):bar(t+w*(j/4-.5),1.25,z+1.88,.059,.074,1.75,trim)
        bar(t,1.25,z+2.42,w,.055,.058,trim)
        bar(t,.69,z+2.81,w+.28,1.54,.12,cap)

for i,((u,v),(x,z)) in enumerate(zip(p,p[1:])):
    prev=set(bm.verts)
    L=hypot(u-x,v-z)
    axis=atan2(z-v,u-x),x-X,Z-z
    m=L/2
    bar(m,-.13,h/2-.85,L,.27,h+1.7,wall)
    bar(m,.025,.13,L,.15,.89,'958274' if nine else '8b8378')
    for r in range(3):bar(m,.058+r*.048,h-.36+r*.128,L+.23,.21+r*.083,.105,'9a7154' if nine else '745646')
    rod((.19,.13,.28),(.19,.13,h),.077,'6c5447',n=6)
    if not nine:
        for j in range(round(L)+1):bar(L*j/round(L),.07,h+.32,.028,.03,.68,metal)
        bar(m,.07,h+.63,L,.03,.035,metal)
    if i==1:
        front=axis
        span=L
        if nine:
            for j,t in enumerate([1.54,4.35,7.41,10.06,12.42,14.96,17.14,20.44,23.12,25.72]):
                pane(t,1.88,1.21,'82688b' if j in (2,3,4) else white,1.85)
                if j in (0,2,7,9):pane(t,5.07,1.19,white,1.89)
            for t,w,c,trim in [(4.35,2.44,'884c3a',white),(11.24,4.37,'aa8565','d6cebc'),(16.05,4.08,'966144','845433'),(23.12,2.65,'818584','ddd7ca')]:
                balcony(t,3.49,w,c,trim,closed=t!=16.05)
                if t==16.05:
                    bar(t,.69,6.42,w+.27,1.58,.11,cap)
                    for q in (-1,0,1):bar(t+q*w/2,1.24,5.41,.056,.06,1.92,metal)
                    bar(t,1.24,4.0,.084,.082,1.04,metal)
        else:
            for j,t in enumerate([1.83,5.84,9.74,13.63,17.48,21.52]):
                wide=j in (1,4)
                pane(t,1.94,2.17 if wide else 1.41,'6c538b' if j<3 else '9f937a',1.45,3 if wide else 2)
                if not wide:
                    pane(t,5.07,1.42,'466054' if j<3 else white)
                    pane(t,8.17,1.42,white)
            balcony(5.84,3.5,3.34,'555d54','666458',False,True)
            balcony(5.84,6.61,3.34,'806958','a48c6f')
            balcony(17.48,3.5,3.25,'888783','635e58')
            balcony(17.48,6.61,3.25,'bca783',white)
            rod((1.87,.3,8.67),(1.87,.45,8.67),.43,white,.34,16)
    elif i==3:
        rear=axis
        doors=[L*.25,L*.75]
        for t in doors:
            bar(t,.11,1.27,1.66,.25,2.55,metal)
            bar(t,.27,1.19,1.44,.12,2.38,'5c6157')
            bar(t+.51,.38,1.12,.058,.12,.32,white)
            bar(t,.68,2.61,2.11,1.43,.14,cap)
        for j in range(10):
            for k in range(floors):
                if not k and j in (2,7):continue
                pane((j+.5)*L/10,1.92+3.12*k,1.35,white)
    else:
        for k in range(floors):
            for t in (L*.25,L*.76):
                if not nine and i==0:continue
                pane(t,1.96+k*3.13,1.13,white,1.73)
                if nine and k:bar(t,.19,6.14,1.71,.32,.14,'875e42')
    if nine and i==1:
        for t in (6.1,21.2):
            bar(t,-1.47,h+.59,1.57,.96,.96,'865c43')
            bar(t,-.969,h+.76,1.08,.085,.51,metal)
            for j in range(4):bar(t,-.91,h+.56+j*.124,1.09,.064,.043,'a0856b')
            face([(t-.84,-.97,h+1.06),(t,-.97,h+1.66),(t+.84,-.97,h+1.06)],'ae805e')
            for side in (-1,1):
                a=t+side*1.03
                face([(t,-.76,h+1.68),(a,-.76,h+.99),(a,-2.16,h+.99),(t,-3.75,h+1.68)],cap)
                rod((t,-.76,h+1.68),(a,-.76,h+.99),.071,'705037',n=5)
    rotate(prev,*axis)
verts,faces,slope,_=json.loads((root/'maps/roof-data.js').read_text().split('=',1)[1])[osm]
pts=[(x-X,Z-z,h+d*slope) for x,z,d in verts]
for ids in faces:face([pts[j] for j in reversed(ids)],cap)
rod(pts[4],pts[5],.082,cap)
for x,y,z in pts[4:]:
    bar(x,y,z-.43,.61,.8,2.26,wall)
    bar(x,y,z+.74,.79,.96,.13,'675547')
finish(key+'House','building')
prev=set(bm.verts)
areas=[]
for t in doors:
    areas.append((t,2.78,2.16,5.56))
    for j in range(8):bar(t,.695*(j+.5),.03,2.16,.68,.064,'a39d92')
rotate(prev,*rear)
prev=set(bm.verts)
for j in range(30):
    bar((j+.5)*span/30,1.53,.031,span/30-.008,2.84,.069,'9e9589')
trees=[]
for t in ([2.15,8.4,19.86,25.3] if nine else [1.32,11.67,22.03]):
    trees.append([t,4.33,2 if t==19.86 else 1,(5.38 if t==19.86 else 4.77) if nine else 8.44])
    for s in (-1,1):
        for j in range(4):
            a=t+s*(.82+j*.37)
            rod((a,4.37,0),(a,4.37,.54+j*.073),.32,'667142',.17,6)
for d in (3.02,5.55):bar(span/2,d,.072,span,.132,.18,'aba397')
rotate(prev,*front)
prev=set(bm.verts)
if nine:
    # Screen fence at the west end, with openings between the uprights.
    for j in range(4):
        t=1.36+j*2.39
        bar(t,.68,.16,2.39,.24,.42,'966a51')
        for k in range(7):
            a=t+(k-3)*.33
            bar(a,.68,1.03,.124,.14,1.46,'c4baa3')
            for s in (-1,1):rod((a,.68,1.76),(a+s*.165,.68,1.93),.068,'c4baa3',n=4)
        for y in (.63,1.91):bar(t,.68,y,2.39,.16,.12,'bfb59c')
    for j in range(5):bar(.165+j*2.39,.68,1.09,.24,.29,2.18,'bfb59c')
    u,v=p[0]
    x,z=p[1]
    rotate(prev,atan2(z-v,u-x),x-X,Z-z)
finish(key+'Site','site')
export(f'{key}-{osm}.blend',key+'Kit',layout=True)
with (root/'maps/assets'/f'{key}Kit.js').open('a') as f:
    f.write('const '+key+'Plot='+json.dumps([doors,[],areas])+'\n')
    f.write('const '+key+'Garden='+json.dumps(trees)+'\n')
