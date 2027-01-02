"""West of the stage. One street building and a two-roof courtyard building."""
import json,sys
from math import hypot,atan2,pi,cos,sin
from mesh_kit import bar,bm,rod
from square_kit import rotate,face
from site_export import root,scene,finish,export

osm=sys.argv[1]
scene['osm']=osm
key={'147741369':'brigadeSeventeen','1070812859':'parkTwin'}[osm]
twin=key=='parkTwin'
rows=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
path=next(r[1] for r in rows if len(r)>4 and r[4]==int(osm))
p=[tuple(map(float,s.split(','))) for s in path[1:].split()]
X,Z=p[0]
cream,glass,base='ede7d7','445b69','514e49'
wall,h=('d4ad8e',4.28) if twin else ('d4d7d4',6.92)
doors=[]
def edge(i):
    (x,z),(u,v)=p[i:i+2]
    if not twin:x,z,u,v=u,v,x,z
    return x-X,Z-z,atan2(z-v,u-x),hypot(u-x,v-z)

def pane(t,y,z,w):
    bar(t,y+.056,z,w+.22,.15,1.94,cream)
    bar(t,y+.15,z,w,.071,1.76,glass)
    for s in (-1,1):bar(t+s*w/6,y+.202,z,.059,.055,1.76,cream)
    bar(t,y+.203,z+.39,w,.051,.056,cream)
    bar(t,y+.17,z-.99,w+.36,.34,.086,'99958a')
    if not twin:
        bar(t,y+.13,z+1.06,w+.39,.28,.14,cream)
        bar(t,y+.11,z+1.21,w+.16,.17,.13,'afb4ac')

def entry(t,y,w):
    bar(t,y+.09,1.37,w+.28,.23,2.76,cream)
    bar(t,y+.23,1.32,w,.11,2.64,'333a3c')
    for s in (-1,1):
        u=t+s*w/4
        bar(u,y+.32,1.33,w/2-.055,.09,2.57,'67594b' if twin else '435d6b')
        bar(u,y+.385,1.69,w/2-.24,.052,1.45,glass)
        bar(t+s*.105,y+.45,1.13,.052,.09,.38,'c5af81')
    bar(t,y+.55,2.85,w+.64,1.35,.13,'4d5557')
    for s in (-1,1):
        u=t+s*(w/2+.1)
        rod((u,y+.19,2.24),(u,y+1.03,2.8),.044,'4d5557')
    if twin:
        for s in (-1,1):
            bar(t+s*w/4,y+.4,.49,w/2-.11,.048,.55,'514638')
    else:
        bar(t,y+.44,2.33,w-.11,.05,.082,cream)
        for s in (-1,1):bar(t+s*(w/2+.13),y+.21,1.35,.17,.27,2.77,'d4e0e1')
    doors.append((x+t*cos(a)-y*sin(a),z+t*sin(a)+y*cos(a),a,w))

for i in range(4):
    x,z,a,L=edge(i)
    prev=set(bm.verts)
    bar(L/2,-.12,h/2-.76,L,.24,h+1.52,wall)
    bar(L/2,.006,-.13,L+.07,.2,1.44,base)
    bar(L/2,.05,h-.14,L+.25,.38,.26,cream)
    if not twin:bar(L/2,.05,3.55,L+.22,.29,.15,cream)
    for t in (.26,L-.26):
        bar(t,.076,h/2,.44,.17,h,cream)
        rod((t,.29,.3),(t,.29,h-.15),.066,'706e68')
    if not twin:
        n=9 if i%2 else 5
        for j in range(n):
            t=L*(j+.5)/n
            if i==1 and j==4:entry(t,0,2.46)
            else:pane(t,0,1.99,1.46)
            pane(t,0,5.08,1.46)
    elif i!=2:
        for j in range(5):
            t=L*(j+.5)/5
            if (i,j) in ((0,1),(1,2)):entry(t,0,1.86)
            else:pane(t,0,1.96 if i==3 else 2.69,1.75)
    if twin and i==2:
        w=L-.54
        bar(L/2,7.425,.76,w,14.85,4.72,'c8c0af')
        bar(L/2,7.425,.31,w+.1,14.95,.62,base)
        bar(L/2,7.425,3.19,w+.46,15.37,.25,'a6a59c')
        for j in range(18):bar(L/2+(j-8.5)*w/18,7.425,3.33,.042,15.36,.06,'858983')
        for t in [2.4,6.45,10.48,14.53]:pane(t,14.85,1.75,2.04)
    elif twin and i in (1,3):
        for j in range(4):
            t=(j+.5)*14.85/4
            if i==1:t=L+t
            else:t=-t
            if i==3 and j==2:entry(t,-.27,2.85)
            else:pane(t,-.27,1.75,2.12)
    rotate(prev,a,x,z)

if twin:
    x,z,a,L=edge(0)
    prev=set(bm.verts)
    d=edge(1)[3]
    rise=L*.277/2
    for y in (0,-d):
        pts=[(0,y,h),(L/2,y,h+rise),(L,y,h)]
        face(pts[::-1] if y==0 else pts,wall)
    for s in (-1,1):
        bar(L/2+s*L/4,-d/2,h+rise/2,hypot(L/2,rise)+.61,d+.64,.14,'914d40',s*atan2(rise,L/2))
    bar(L/2,-d/2,h+rise+.09,.21,d+.7,.15,'6a453b')
    rotate(prev,a,x,z)
else:
    plan=json.JSONDecoder().raw_decode((root/'maps/roof-data.js').read_text().split('"'+osm+'":')[1])[0]
    verts=[(u-X,Z-v,h+d*.38) for u,v,d in plan[0]]
    for indices in plan[1]:face([verts[j] for j in reversed(indices)],'655f55')
    for i,j in [(0,5),(1,5),(2,4),(3,4),(4,5)]:rod(verts[i],verts[j],.084,'79736b')
finish(key+'House','building')
for x,z,a,w in doors:
    prev=set(bm.verts)
    for j in range(5):
        bar(0,.44+.78*j,.01,w+.56,.764,.068,'aaa599' if j%2 else 'b2ac9e')
        for s in (-1,1):bar(s*(w/2+.33),.44+.78*j,.046,.09,.77,.1,'989489')
    rotate(prev,a,x,z)
finish(key+'Site','site')
export(f'{key}-{osm}.blend',key+'Kit')
