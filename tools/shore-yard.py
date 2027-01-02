"""Small buildings behind the beach parking area. Door locations estimated."""
import json,sys
from math import hypot,atan2,cos,sin
from mesh_kit import bar,bm,rod
from square_kit import face,rotate
from site_export import root,scene,finish,export

osm=sys.argv[1]
scene['osm']=osm
n=int(osm)-819827400
key='shoreYard'+str(n)
wall,roof,h={
 68:('c2824c','474548',2.92),69:('bc7944','514f50',2.86),
 70:('b47748','524e49',2.56),71:('c38753','4c4845',2.59),
 72:('b77b4a','54524e',2.57),78:('866344','4b504f',3.04),
 79:('e3e1d7','898780',2.84)}[n]
rows=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
path=next(r[1] for r in rows if len(r)>4 and r[4]==int(osm))
p=[tuple(map(float,s.split(','))) for s in path[1:].split()]
X,Z=p[0]
edges=[]
area=sum(x*v-z*u for (x,z),(u,v) in zip(p,p[1:]))
for (x,z),(u,v) in zip(p,p[1:]):
    if area<0:x,z,u,v=u,v,x,z
    L=hypot(u-x,v-z)
    dx,dz=(u-x)/L,(v-z)/L
    score=L*(1+.44*dz+.38*dx) if n==78 else dz+(-dx if n<70 else dx)
    edges.append((score,x-X,Z-z,atan2(-dz,dx),L))
front=edges[2] if n==79 else max(edges)
wood='50372a'
cabin=n in (68,69,70,71,72)


def casement(t,w,level):
    bar(t,.08,level,w+.16,.135,1.29,'734832')
    for s in (-1,1):
        bar(t+s*w/4,.168,level,w/2-.063,.046,1.16,'59696b' if s>0 else '445356')
        bar(t+s*w/4,.208,level+.42,w/2-.06,.031,.026,'946040')
    bar(t,.19,level,.052,.075,1.18,'815335')
    bar(t,.16,level-.686,w+.24,.32,.067,'554139')


def cladding(L,edge):
    # The 3 m cabins stand almost against each other. Short eaves and
    # inset trim keep the two roof edges separate in the shared gaps.
    exposed=n in (68,69) or edge in (front,edges[(edges.index(front)+2)%4])
    overhang=.24 if n in (68,69) else .089
    bar(L/2,overhang/2,h-.055,L+.1,overhang,.136,roof)
    bar(L/2,.037,.164,L,.092,.146,'88816f')
    rows=round((h-.28)/.165)
    step=(h-.28)/rows
    for j in range(rows):
        z=.245+step*j
        bar(L/2,.019,z,L,.048,.014,'865232')
        if exposed and (j+n)%4==0:
            t=L*(.13+.73*((j*13+n*5)%17)/17)
            bar(t,.03,z+.07,.076,.023,.023,'95572f')
    if edge!=front and exposed:
        if n in (68,69) and L>5:
            for t in (L*.26,L*.74):casement(t,1.24,1.54)
        else:casement(L/2,1.23 if n in (68,69) else 1.07,1.46)


for edge in edges:
    _,x,y,a,L=edge
    prior=set(bm.verts)
    m=L/2
    bar(m,-.07,h/2-.6,L,.14,h+1.2,wall)
    bar(m,0,-.11,L+.07,.18,.62 if n!=79 else 1.21,'433f39')
    bar(m,.04,h-.07,L+.16,.17,.15,roof)
    if cabin:
        cladding(L,edge)
    elif n!=79:
        if L>3.5:
            rod((.27,.13,.18),(.27,.13,h-.06),.068,'65564a')
            bar(L/2,.13,h-.12,L,.23,.13,'55483e')
        for j in range(1,13):
            bar(m,.018,.2+j*(h-.32)/13,L,.038,.019,'60452f')
        for t in (.066,L-.066):bar(t,.046,h/2,.132,.11,h,wood)
    elif edge==edges[1]:
        for t in (L*.33,L*.61):
            bar(t,.05,2.14,.91,.15,.78,'367457')
            for j in range(4):bar(t,.15,1.91+.15*j,.71,.09,.087,'173e34')
    if edge==front:
        for t in ([m-1.11,m+1.11] if n==79 else [m]):
            if n==79:
                for s in (-1,1):
                    bar(t+s*.646,.126,1.16,.058,.22,2.34,'e2e1d8')
                for z in (.28,1.98):bar(t-.47,.275,z,.27,.044,.08,'294739')
                bar(t,.28,2.39,1.47,.36,.069,'deded2')
            c='307b61' if n==79 else wood
            bar(t,.08,1.15,1.24,.21,2.33,c)
            for k in range(7):
                bar(t+(k-3)*.153,.214,1.13,.148,.065,2.15,c if n==79 else wall)
            if cabin:
                bar(t,.259,1.59,.84,.042,1.01,wood)
                for u in (-.18,.18):bar(t+u,.291,1.59,.32,.034,.89,'45535a')
                bar(t,.31,2.39,1.59,.66,.095,roof)
            elif n!=79:
                for z in (.35,1.91):bar(t,.26,z,1.13,.05,.098,wood)
                bar(t,.31,2.39,1.59,.66,.095,roof)
            bar(t+.42,.29,1.12,.06,.08,.19,'292b28')
        if n!=79 and L>4.1:
            for t in (m-L*.31,m+L*.31):
                if cabin:
                    casement(t,1.07,1.53)
                    continue
                bar(t,.087,1.53,1.02,.16,1.24,wood)
                bar(t,.191,1.53,.85,.063,1.06,'50616a')
                bar(t,.24,1.53,.06,.047,1.06,wood)
                bar(t,.2,.91,1.13,.32,.066,wood)
    rotate(prior,a,x,y)

if n==79:
    _,x,y,a,L=front
    prior=set(bm.verts)
    d=edges[1][4]
    for v in (0,-d):
        tri=[(0,v,h),(L/2,v,h+.91),(L,v,h)]
        face(tri[::-1] if v==0 else tri,wall)
    for s in (-1,1):
        angle=s*atan2(.91,L/2)
        bar(L/2+s*L/4,-d/2,h+.47,hypot(L/2,.91)+.31,d+.44,.116,roof,angle)
        for j in range(19):
            bar(L/2+s*L/4,-j*d/18,h+.544,hypot(L/2,.91)+.31,.026,.037,'a7a69c',angle)
    rod((L/2,.24,h+.99),(L/2,-d-.24,h+.99),.079,'73746e')
    rotate(prior,a,x,y)
else:
    plan=json.JSONDecoder().raw_decode((root/'maps/roof-data.js').read_text().split('"'+osm+'":')[1])[0]
    verts=[(x-X,Z-z,h+d*plan[2]) for x,z,d in plan[0]]
    for indices in plan[1]:
        face([verts[j] for j in reversed(indices)],roof)
    for j in range(len(edges)):
        ridge=min(verts[len(edges):],key=lambda v:hypot(v[0]-verts[j][0],v[1]-verts[j][1]))
        rod(verts[j],ridge,.046 if cabin else .036,'39373b' if cabin else '736454')
    if cabin:
        rod(verts[4],verts[5],.066,'403d3e')
        # Tile courses follow each hip, terminating against its diagonal caps.
        for indices in plan[1]:
            a,b=verts[indices[0]],verts[indices[1]]
            c,d=verts[indices[-1]],verts[indices[2]]
            for j in range(1,7):
                def lerp(p,q):
                    return tuple(x+(y-x)*j/7 for x,y in zip(p,q))
                rod(lerp(a,c),lerp(b,d),.018,'3e3a39',n=4)
finish(key+'House','building')
_,x,y,a,L=front
m=L/2
prior=set(bm.verts)
width=L-.17 if n==79 else min(L-.24,2.22)
if n==79:
    for t in (m-1.11,m+1.11):
        bar(t,.39,.064,1.31,.44,.101,'6b706a')
        for j in range(6):bar(t+(j-2.5)*.19,.39,.118,.165,.39,.016,'83847c')
for j in range(3):
    for k in range(4):
        bar(m+(k-1.5)*width/4,.31+j*.53,.008,width/4-.014,.514,.064,
            ['a59885','b5ab9a','a59d91'][(k+j+n)%3])
if cabin or n==78:
    # Fit the step between the jambs without narrowing the shared walk.
    bar(m,.39,.073,1.37,.41,.091,'756658')
    for j in range(7):
        bar(m+(j-3)*.178,.39,.124,.168,.396,.028,'976641' if cabin else '857f75')
    if n in (68,69,78):
        for s in (-1,1):
            t=m+s*1.194
            bar(t,.34,.165,.49,.45,.36,'815c42')
            bar(t,.34,.349,.53,.49,.047,'503f34')
            for k in (-1,0,1):
                rod((t+k*.127,.34,.36),(t+k*.15,.34,.62-.09*abs(k)),.102,'547044',.046,n=7)
rotate(prior,a,x,y)
finish(key+'Site','site')
export(f'{key}-{osm}.blend',key+'Kit')
entry=[round(X+x+m*cos(a),4),round(Z-y-m*sin(a),4),round(a,7)]
with (root/'maps/assets'/f'{key}Kit.js').open('a') as f:
    f.write('const '+key+'Entry='+json.dumps(entry)+'\n')
