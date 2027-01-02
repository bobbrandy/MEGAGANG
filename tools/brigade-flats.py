"""Courtyard blocks. The north gable of #25 is visible from Hetmanska."""
import json,sys
from math import hypot,atan2
from mesh_kit import bar,bm,rod
from square_kit import face,rotate
from site_export import root,scene,finish,export

osm=sys.argv[1]
number={'132151666':25,'132151672':21}[osm]
scene['osm']=osm
north=number==25
key='brigadeFlat'+str(number)
data=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
path=next(r[1] for r in data if len(r)>4 and r[4]==int(osm))
p=[tuple(map(float,s.split(','))) for s in path[1:].split()]
X,Z=p[0]
wall='a67259' if north else 'c49571'
base='574d47' if north else '82786d'
cream,iron='e9e5d9','514d45'
h=15.24
entry=2 if north else 3

def pane(t,y,w,depth=0,frame=cream):
    bar(t,depth+.045,y,w+.19,.14,1.67,'665851')
    bar(t,depth+.13,y,w,.08,1.54,frame)
    for s in (-1,1):
        bar(t+s*w*.235,depth+.19,y,w*.423,.05,1.38,'53616a' if s==1 else '65757c')
    bar(t,depth+.23,y-.795,w+.2,.32,.076,'c5bca9')

def balcony(t,z,style):
    bar(t,.61,z,2.77,1.48,.15,'8d887c')
    if style<2:
        tone=('c1bba8','7e6454')[style]
        bar(t,.72,z+.56,2.6,1.22,1.06,tone)
        for k in (-1,0,1):pane(t+.85*k,z+1.86,.8,1.26,cream if style==0 else iron)
        for s in (-1,1):bar(t+s*1.28,.72,z+1.87,.09,1.23,1.58,'69808a')
        bar(t,.73,z+2.72,2.74,1.47,.1,iron)
    else:
        for s in (-1,1):bar(t+s*1.27,.68,z+.59,.08,1.24,1.04,'978d80')
        for k in range(13):bar(t+(k-6)*.208,1.29,z+.58,.038,.06,1.04,iron)
        bar(t,1.29,z+1.12,2.65,.11,.075,iron)
        if style==3:bar(t,1.24,z+.49,2.5,.075,.72,'79928a')

for i,((x,z),(u,v)) in enumerate(zip(p,p[1:])):
    if north:x,z,u,v=u,v,x,z
    L=hypot(u-x,v-z)
    orientation=atan2(z-v,u-x),x-X,Z-z
    prior=set(bm.verts)
    bar(L/2,-.12,h/2-.65,L,.25,h+1.3,wall)
    bar(L/2,.055,.17,L,.17,1.12,base)
    bar(L/2,.08,h-.09,L+.34,.42,.21,'b5ada0')
    bar(L/2,.1,h+.08,L+.43,.53,.13,'68635b')
    for t in (.37,L-.37):
        bar(t,.22,h/2,.13,.14,h,iron)
        for k in range(1,5):bar(t,.22,3*k,.18,.21,.08,'a0998c')
    n=12 if L>20 else 2
    for j in range(n):
        t=L*(j+.5)/n
        door=i==entry and j in (3,9)
        for k in range(5):
            if k==0 and door:
                bar(t,.13,1.29,1.8,.29,2.58,base)
                bar(t,.32,1.24,1.52,.11,2.47,'40544f' if north else '64463b')
                bar(t+.42,.42,1.18,.065,.09,.38,cream)
                bar(t,.86,2.76,2.55,1.85,.17,'8e8982')
                for s in (-1,1):rod((t+s,0,2.01),(t+s,1.44,2.7),.045,iron)
                continue
            y=1.96+k*3
            frame=cream if (j*7+k+i)%5 else '847267'
            pane(t,y,1.43 if n==12 else 1.26,0,frame)
            if n==12 and k and j in ((2,4,8,10) if north else (1,4,7,10)):
                balcony(t,y-1.42,(k+j*3+i+number)%4)
            elif n==12 and (j*7+k*11+i+number)%17==0:
                bar(t+1.12,.3,y-.54,.74,.5,.49,'dfdbce')
                for q in range(4):bar(t+1.12,.56,y-.68+.09*q,.51,.04,.027,iron)
    rotate(prior,*orientation)
if north:
    face([(x-X,Z-z,h+.12) for x,z in p[:-1]],'70675e')
    for t in (8,28):
        bar(t*.376+5,-t*.927,h+.62,1.4,1.26,1.08,wall)
        bar(t*.376+5,-t*.927,h+1.2,1.61,1.47,.13,iron)
else:
    plan=json.JSONDecoder().raw_decode((root/'maps/roof-data.js').read_text().split('"'+osm+'":')[1])[0]
    verts=[(x-X,Z-z,h+d*plan[2]) for x,z,d in plan[0]]
    for ids in plan[1]:face([verts[j] for j in reversed(ids)],plan[3])
    rod(verts[4],verts[5],.1,iron)
finish(key+'House','building')
paths=[]
for i,((x,z),(u,v)) in enumerate(zip(p,p[1:])):
    if north:x,z,u,v=u,v,x,z
    L=hypot(u-x,v-z)
    if L<20:continue
    prior=set(bm.verts)
    walk=5 if i==entry else 6.5
    width=2.45 if i==entry else 3.85
    def mask(t,d,w,b):
        dx,dz=(u-x)/L,(v-z)/L
        paths.append([round(q,5) for q in (x+t*dx+d*dz,z+t*dz-d*dx,dx,dz,w/2,b/2)])
    mask(L/2,walk,L+6,width)
    for k in range(23):
        bar(-3+(k+.5)*(L+6)/23,walk,.031,(L+6)/23-.013,width,.058,'aaa498' if k%3 else 'a7a092')
    if i==entry:
        doors=[L*(j+.5)/12 for j in (3,9)]
        for t in doors:
            mask(t,1.88,2.18,3.76)
            for k in range(4):bar(t,.47+k*.94,.032,2.18,.925,.058,'b1a99e')
            for side in (-1,1):
                bar(t+side*2.35,2.04,.14,1.66,1.26,.27,'7b746a')
                for q in (-1,0,1):bar(t+side*2.35+q*.5,2.04,.41,.56,1.16,.5+.13*q,'52683f')
        if not north:
            mask(L+3,-7.6,2.45,22.8)
            for k in range(11):bar(L+3,3.8-(k+.5)*22.8/11,.033,2.45,22.8/11-.01,.058,'ada699')
    rotate(prior,atan2(z-v,u-x),x-X,Z-z)
finish(key+'Site','site')
export(f'{key}-{osm}.blend',key+'Kit',layout=True)
with (root/'maps/assets'/f'{key}Kit.js').open('a') as f:
    f.write('const '+key+'Doors='+json.dumps(doors)+'\n')
    f.write('const '+key+'Paths='+json.dumps(paths)+'\n')
