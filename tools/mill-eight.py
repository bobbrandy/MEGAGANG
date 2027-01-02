"""Mlynova 8. Roof and rear estimated. DIM.RIA 33449105 overrides 2011 bank finishes."""
import json
from math import atan2,hypot
from flats_joinery import pane,white,glass,metal
from mesh_kit import bar,bm,rod
from square_kit import rotate,face
from site_export import root,scene,finish,export,check_eaves

osm='95929665'
scene['osm']=osm
data=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
p=[tuple(map(float,s.split(','))) for s in next(r[1] for r in data if len(r)>4 and r[4]==int(osm))[1:].split()]
X,Z=p[0]
h=7.68
brick='b67c59'
zinc='625f59'
axes=[]
lengths=[]
# OSM edges 1 and 3 face the southern lawn and Preobrazhenska respectively.
entries=[(1,3.54,1.58,3.46,3.41,3),(3,3.27,1.08,2.98,2.59,2),(3,13.05,1.16,3.4,2.99,3)]
def shutter(t):
    bar(t,.095,1.78,1.49,.21,1.96,white)
    for j in range(13):bar(t,.212,.9+j*.144,1.34,.04,.131,'ccc9bf')
    for j in range(8):
        x=t+(j-3.5)*.177
        rod((x,.26,2.65),(x,.26,1.47),.019,white,n=4)
        rod((x,.26,1.47),(x,.46,1.03),.019,white,n=4)
        rod((x,.46,1.03),(x,.28,.87),.019,white,n=4)
    for d,y in ((.26,2.55),(.26,1.48),(.46,1.04),(.28,.87)):
        bar(t,d,y,1.43,.052,.044,white)
    bar(t,.216,2.76,1.61,.26,.18,'c1bbb1')

def loggia(t,glazed=False):
    bar(t,.13,5.24,1.47,.24,2.82,'50382b')
    for s in (-1,1):
        bar(t+s*.34,.27,5.56,.59,.071,1.89,glass)
        bar(t+s*1.35,.72,4.03,.09,1.45,1.19,white)
        if glazed:bar(t+s*1.35,.77,5.65,.074,1.31,2,glass)
        bar(t+s*1.33,1.38,5.19,.065,.076,3.42,metal)
        rod((t+s*1.33,.79,6.85),(t+s*1.33,1.38,6.21),.037,metal)
    for j in range(9):bar(t,1.43,3.54+j*.132,2.78,.11,.128,'e1dfd7')
    bar(t,.68,3.47,2.86,1.62,.16,'b4a892')
    if glazed:
        bar(t,1.36,5.67,2.68,.074,2.15,glass)
        for j in range(5):bar(t-1.34+j*.67,1.44,5.66,.067,.054,2.17,white)
        bar(t,1.45,6.23,2.71,.075,.069,white)
    bar(t,.78,6.88,2.96,1.75,.09,'575952')
    for j in range(16):bar(t-1.42+j*.19,.78,6.94,.04,1.76,.054,'797a70')

def porch(t,d,w,c,closed):
    bar(t,d/2,1.19,w,d,2.96,'c7c1af')
    for s in (-1,1):
        bar(t+s*w/2,d/2,1.69,.06,d-.26,1.42,glass)
        bar(t+s*w*.339,d+.06,1.69,w*.235,.1,1.48,glass)
    bar(t,d+.09,1.46,1.34,.12,2.86,white)
    if closed:
        for j in range(20):bar(t,d+.18,.36+.119*j,1.32,.08,.113,'c1c0b9')
    else:
        bar(t,d+.17,1.73,1.11,.07,1.67,glass)
        bar(t+.42,d+.24,1.46,.046,.09,.38,metal)
    a=w/2+.24
    bar(t,d/2,2.81,2*a,d+.56,.17,white)
    q=[(t-a,-.24,2.91),(t+a,-.24,2.91),(t+a,d+.28,2.91),(t-a,d+.28,2.91)]
    for j,start in enumerate(q):
        peak=(t,.22,3.91)
        face([start,q[(j+1)%4],peak],c)
        rod(start,peak,.041,c,n=5)

for i,((u,v),(x,z)) in enumerate(zip(p,p[1:])):
    prev=set(bm.verts)
    L=hypot(u-x,v-z)
    m=L/2
    axes.append((atan2(z-v,u-x),x-X,Z-z))
    lengths.append(L)
    bar(m,-.13,h/2-.85,L,.27,h+1.7,brick)
    bar(m,.03,.01,L,.17,.89,'484141')
    for j in range(4):bar(m,.058+j*.041,h-.57+j*.155,L+.14,.21+j*.078,.123,'a36849')
    count=round(L/.36)
    for j in range(count):bar(L*(j+.5)/count,.134,h-.44,.159,.18,.211,'c38860')
    if i==2:
        for a,b,c in [(0,10.43,'898d92'),(10.43,L,'685049')]:
            bar((a+b)/2,.036,2.08,b-a,.083,3.26,c)
            for y in (1.42,2.32,3.2):bar((a+b)/2,.084,y,b-a,.012,.018,'bbb5ad')
        for j,t in enumerate((3.75,8.35,12.88,17.42,21.92)):
            shutter(t)
            if j in (1,3):loggia(t)
            else:pane(t,5.65,1.33,metal if j==4 else white,1.87)
        bar(3.43,.16,3.38,6.72,.24,.89,white)
        bar(3.43,.29,2.99,6.72,.068,.11,'338551')
        bar(10.94,.38,3.35,.89,.52,.62,white)
        rod((10.94,.65,3.35),(10.94,.7,3.35),.232,'757775',n=12)
        rod((10.37,.162,.1),(10.37,.162,h),.092,'594131',n=7)
    elif i in (1,3):
        length=8.77 if i==1 else L
        bar(length/2,.017,2.01,length,.076,3.15,'b58b83' if i==1 else '91877d')
        for j,t in enumerate((3.36,6.86,10.14,13.38)):
            if j in (0,3):loggia(t,i==1)
            else:pane(t,5.57,1.29,'674839' if i==3 else white,1.81)
            if i==1 and j>1:pane(t,1.73,1.28,white)
            elif j in (1,2):shutter(t)
        for k,t,d,w,depth,n in entries:
            if k==i:porch(t,d,w,'445f79' if i==1 else '344749',i==3 and t>10)
        rod((m,.19,.16),(m,.19,h),.083,'71645c',n=7)
        if i==3:
            bar(m,.254,2.87,L,.083,.061,'ae8643')
            bar(6.78,.19,3.24,2.85,.22,.52,'285447')
    else:
        for j in range(7):
            t=(j+.5)*L/7
            if j==3:
                bar(t,.14,1.23,1.59,.32,2.51,'594339')
                bar(t+.52,.35,1.21,.074,.1,.4,white)
                bar(t,.65,2.69,2.11,1.51,.13,zinc)
            else:pane(t,1.86,1.28,white)
            if j in (1,5):loggia(t,True)
            else:pane(t,5.62,1.26,white,1.81)
    rotate(prev,*axes[i])
verts,faces,slope,_=json.loads((root/'maps/roof-data.js').read_text().split('=',1)[1])[osm]
check_eaves([(x-X,Z-z) for x,z in p],verts,lambda x,z:(x-X,Z-z))
pts=[(x-X,Z-z,h+d*slope*.73) for x,z,d in verts]
for ids in faces:face([pts[j] for j in reversed(ids)],zinc)
rod(pts[4],pts[5],.09,zinc)
for x,y,z in pts[-2:]:
    bar(x,y,z-.41,.91,.78,2.48,brick)
    bar(x,y,z+.84,1.08,.93,.12,'705042')
prev=set(bm.verts)
for t in (7.94,17.82):
    bar(t,-1.34,8.26,1.66,1.25,1.39,'985c43')
    bar(t,-.69,8.55,1.04,.086,.57,metal)
    for j in range(4):bar(t,-.62,8.35+j*.126,1.08,.067,.048,'86614d')
    bar(t,-1.28,9.01,2.01,1.74,.117,zinc)
rotate(prev,*axes[2])
finish('millEightHouse','building')
for i,t,d,w,depth,n in entries:
    assert depth-.32*(n-1)-d>1.16  # leave standing room beyond the player radius
    prev=set(bm.verts)
    for j in range(n):
        D=depth-j*.32
        bar(t,D/2,(j+1)*.142-.51,w+.21,D,1.02,'aaa295')
    rotate(prev,*axes[i])
finish('millEightStairs','site')
for i in range(4):
    prev=set(bm.verts)
    L=lengths[i]
    if i==0:
        for j in range(9):bar(L/2,.33+j*.66,.031,2.19,.64,.079,'a59784')
        for t in (3.4,8.1,17.48,21.93):
            for j in range(7):rod((t+j*.39,3.21,0),(t+j*.39,3.21,.72+.15*(j%3)),.38,'6b7042',.26,6)
    else:
        width=(0,3.58,2.4,2.76)[i]
        for j in range(round(L)):bar((j+.5)*L/round(L),width/2,.024,L/round(L)-.01,width,.056,'9d9183')
        if i==1:
            for j in range(19):rod((7.53+j*.45,4.2,0),(7.53+j*.45,4.2,.79+.07*(j%3)),.4,'697044',.26,7)
    rotate(prev,*axes[i])
finish('millEightSite','site')
export('millEight-95929665.blend','millEightKit',layout=True)
with (root/'maps/assets/millEightKit.js').open('a') as f:
    f.write('const millEightPlot='+json.dumps([[lengths[0]/2],[],[[lengths[0]/2,2.97,2.19,5.94]]])+'\n')
    f.write('const millEightEntries='+json.dumps(entries)+'\n')
