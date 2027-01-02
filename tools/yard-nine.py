"""Five-storey courtyard block. Two entrances and balcony stacks are estimates."""
import json
from math import hypot,atan2,cos,sin
from mesh_kit import bm,bar
from square_kit import face,rotate
from site_export import root,scene,finish,export

osm='108639469'
scene['osm']=osm
spec=json.loads((root/'maps/coffee-row.js').read_text().split('const coffeeRow=')[1].split('\nfunction')[0])
i,j,h,levels,doors,wall,key=spec[osm]
rows=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
path=next(r[1] for r in rows if len(r)>4 and r[4]==int(osm))
p=[tuple(map(float,s.split(','))) for s in path[1:].split()[:-1]]
X,Z=p[i]
a=atan2(p[j][1]-Z,p[j][0]-X)
plan=[((x-X)*cos(a)+(z-Z)*sin(a),(x-X)*sin(a)-(z-Z)*cos(a)) for x,z in p]
cream,iron,glass='e9e3d8','474c49','445866'
face([(x,y,h) for x,y in plan],'696862')
for k,(u,v) in enumerate(plan):
    x,y=plan[(k+1)%4]
    l=hypot(u-x,v-y)
    prior=set(bm.verts)
    face([(0,0,-2),(0,0,h),(l,0,h),(l,0,-2)],wall)
    bar(l/2,0,-.52,l,.19,2.3,'786b60')
    bar(l/2,0,h-.19,l+.23,.42,.41,cream)
    bar(l/2,0,h+.03,l+.36,.51,.08,iron)
    for t in (.42,l-.42):bar(t,.15,h/2,.13,.15,h,'807c74')
    for b in range(20 if l>30 else 2):
        t=(b+.5)*l/20 if l>30 else l/2+(b-.5)*3.2
        stair=k==0 and b in (2,17)
        if stair:
            bar(t,.05,h/2,2.34,.19,h-.56,'bba68f')
            bar(t,.19,1.27,1.61,.27,2.52,iron)
            bar(t,.34,1.23,1.34,.06,2.35,'45605c')
            bar(t+.42,.41,1.07,.06,.12,.43,cream)
            bar(t,.82,2.63,2.53,1.78,.18,'827b71')
            bar(t-.97,.16,1.61,.22,.21,.36,'34383b')
            for n in range(3):bar(t-.97,.274,1.66-n*.058,.127,.02,.018,cream)
            bar(t,.55,2.51,.57,.27,.078,'f2e5c4')
            for side in (-1,1):
                bar(t+side*1.13,1.68,2.66,.08,.096,.23,iron)
        for floor in range(int(stair),levels):
            z=floor*h/levels
            c=cream if (floor+b+k)%6 else '79614f'
            mid=z+(.91 if stair else 1.77)
            bar(t,.13,mid,1.66,.15,1.63,c)
            bar(t,.225,mid,1.51,.06,1.46,glass)
            bar(t+.19,.27,mid,.066,.049,1.5,c)
            bar(t,.22,mid-.83,1.78,.36,.065,cream)
            if l<30 or b not in (1,5,8,12,18) or not floor:continue
            bar(t,.71,z+.18,2.95,1.52,.17,'938b80')
            cladding=['b1aa94','95a4a4','dac7ab','889786'][(floor+3*b+k)%4]
            bar(t,1.41,z+.77,2.88,.12,1.09,cladding)
            for s in (-1,1):bar(t+s*1.39,.76,z+.77,.1,1.34,1.09,cladding)
            bar(t,1.42,z+1.33,2.97,.16,.075,iron)
            if (floor+b+k)%3:
                bar(t,1.4,z+2.06,2.83,.08,1.43,glass)
                for s in (-1,1):bar(t+s*1.39,.76,z+2.06,.08,1.31,1.43,glass)
                for q in range(5):bar(t+(q-2)*.7,1.46,z+2.06,.063,.06,1.47,cream)
                bar(t,.77,z+2.83,2.94,1.51,.095,cream)
    rotate(prior,atan2(v-y,u-x),x,y)
for t in (8.5,23,42,59.4):
    bar(t,-6,h+.56,1.32,.93,1.12,'ab8264')
    bar(t,-6,h+1.13,1.53,1.15,.12,iron)
finish(key+'House','building')
for t in doors:
    for m in range(6):bar(t,.4+m*.8,.012,2.41,.789,.068,'a69f95')
    for side in (-1,1):
        for m in range(3):bar(t+side*(1.9+m*1.2),2.72,.085,1.18,.16,.21,'958c81')
        bar(t+side*2.28,1.47,.112,2.01,1.98,.25,'77604c')
        for m in range(4):
            bar(t+side*(1.55+m*.48),1.42,.37,.53,1.48,.5+.18*sin(m+t),'60723e')
finish(key+'Site','site')
export(f'{key}-{osm}.blend',key+'Kit')
