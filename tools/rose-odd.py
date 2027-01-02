"""Roseva odd side, street panoramas 2011. Origin at first mapped vertex."""
from math import hypot,atan2,ceil
import json,sys
from mesh_kit import bar,bm,rod
from square_kit import face,rotate
from site_export import root,scene,finish,export

osm=sys.argv[1]
scene['osm']=osm
# number, street edge, openings, entrance, eaves, masonry, roof, trim, fence offset, path
no,edge,count,door,h,wall,cap,trim,depth,walk={
 '284493451':(9,2,4,3,3.98,'d2b88e','594d43','445979',4.5,8.7),
 '284493447':(11,0,3,0,3.28,'a16c55','52575a','eee9df',4.5,6.8),
 '284493445':(13,3,5,4,3.11,'d4cfc3','585459','668196',4.5,6.6),
 '284493442':(15,5,6,5,3.42,'b88267','48494a','eee8d7',.84,1.56)
}[osm]
key='roseOdd'+str(no)
rows=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
path=next(r[1] for r in rows if len(r)>4 and r[4]==int(osm))
p=[tuple(map(float,s.split(','))) for s in path[1:].split()]
X,Z=p[0]
reverse=sum(x*v-z*u for (x,z),(u,v) in zip(p,p[1:]))<0
for i,((x,z),(u,v)) in enumerate(zip(p,p[1:])):
    if reverse:x,z,u,v=u,v,x,z
    a,L=atan2(z-v,u-x),hypot(x-u,z-v)
    front=i==edge
    prior=set(bm.verts)
    bar(L/2,-.12,h/2-.75,L,.24,h+1.5,wall)
    bar(L/2,.016,.02,L+.03,.17,1.05,'75635a')
    bar(L/2,.095,h-.12,L+.18,.36,.19,'66615a' if no!=13 else trim)
    if no==13 and front:bar(L*.17,.018,h/2,L*.34,.06,h-.4,'b68a72')
    if no in (11,13):
        rod((0,.19,h-.56),(L,.19,h-.56),.028,'bc994c')
    for t in (.16,L-.16):
        rod((t,.22,.21),(t,.22,h-.08),.058,'736e67')
        rod((t,.22,.21),(t,.43,.13),.06,'736e67')
    n=count if front else max(1,round(L/3.82))
    if front and no!=9:
        # Projecting mortar courses and staggered vertical joints on the street face.
        joint={11:'b08b78',13:'8c8987',15:'bc9884'}[no]
        step=.34
        for row in range(1,int((h-.76)/.125)):
            level=.56+row*.125
            bar(L/2,.006,level,L,.009,.012,joint)
            for k in range(int(L/step)):
                t=(k+.25+.5*(row%2))*step
                if level<2.52 and abs(t-(int(t*n/L)+.5)*L/n)<.65:continue
                bar(t,.006,level+.062,.012,.009,.115,joint)
    for j in range(n):
        t=L*(j+.5)/n
        if front and j==door:
            entrance=t
            origin=(a,x-X,Z-z)
            frontage=L
            bar(t,.08,1.22,1.43,.22,2.44,'644637')
            bar(t,.21,1.77,.91,.06,.87,'495663')
            bar(t+.42,.29,1.13,.052,.09,.26,'c9b392')
            bar(t,.45,2.55,1.91,.99,.1,cap)
            for s in (-1,1):rod((t+s*.85,.15,2.1),(t+s*.85,.91,2.52),.032,'433e39')
        else:
            w={9:1.04,11:1.23,13:1.17,15:1.34}[no]
            H=2.14 if no==9 else 1.51
            y=.89+H/2
            bar(t,.048,y,w+.19,.12,H+.17,trim)
            glass='405f60' if no==11 else '544f49' if no==13 else '475764'
            bar(t,.13,y,w,.053,H,glass)
            if front and no==15:
                for side in (-1,1):bar(t+side*w*.25,.174,y,.042,.05,H,trim)
            if front and no==11:
                for slat in range(13):
                    bar(t-.25*w,.16,y+.62-slat*.095,w*.43,.016,.027,'71948a')
            bar(t,.17,y,.063,.043,H,trim)
            if no!=11:bar(t,.171,y+.23*H,w,.05,.061,trim)
            bar(t,.15,.8,w+.32,.37,.11,trim)
            if no==13:
                for k in range(9):bar(t+(k-4)*.154,.1,y+H/2+.15,.138,.19,.21,'92a9b5')
    if front:
        for t in {9:[4],11:[2.6,7.8],13:[5.6],15:[4.7,6.2,12.4]}[no]:
            rod((t,-2,h),(t,-2,h+2.18),.1,'898785')
            bar(t,-2,h+2.2,.37,.37,.08,'514b45')
    rotate(prior,a,x-X,Z-z)
plan=json.JSONDecoder().raw_decode((root/'maps/roof-data.js').read_text().split('"'+osm+'":')[1])[0]
verts=[(x-X,Z-z,h+d*{9:.36,11:.42,13:.54,15:.46}[no]) for x,z,d in plan[0]]
seams=set()
for ids in plan[1]:
    face([verts[j] for j in reversed(ids)],cap)
    for j,k in zip(ids,ids[1:]+ids[:1]):
        if max(j,k)>=len(p)-1:seams.add(tuple(sorted((j,k))))
for j,k in sorted(seams):rod(verts[j],verts[k],.057,'787670')
finish(key+'House','building')
prior=set(bm.verts)
n=ceil(walk/.68)
for j in range(n):
    for k in (-1,1):bar(entrance+k*.37,(j+.5)*walk/n,.018,.72,walk/n-.016,.055,'a9937e' if j%2 else 'b2a08c')
if no==9:
    # Gate leaves folded into the yard, clear of the pedestrian path.
    for side in (-1,1):
        tx=entrance+side*1.35
        blue='294b79'
        for y in (.16,.65,1.46,1.94):bar(tx,depth-.64,y,.066,1.29,.063,blue)
        for k in range(9):
            b=depth-.08-k*.145
            bar(tx,b,1.06,.034,.034,1.87,blue)
            if k%2:
                for sign in (-1,1):bar(tx,b+sign*.063,.84,.042,.037,.19,blue,0)
        bar(tx,depth-.66,1.69,.079,.88,.34,'ddd9cb')
if no==15:
    # Narrow paved verge between the masonry fence and street, flush at the gate.
    for j in range(24):
        t=(j+.5)*frontage/24
        if abs(t-entrance)<.88:continue
        bar(t,.8,.013,frontage/24-.012,1.59,.046,'b9ae9f' if j%3 else 'afa697')
        bar(t,1.57,.049,frontage/24-.008,.11,.099,'a2998a')
for lo,hi in [(0,entrance-1.42),(entrance+1.42,frontage)]:
    if hi-lo<.65:continue
    n=ceil((hi-lo)/2.3)
    w=(hi-lo)/n
    for j in range(n+1):
        t=lo+j*w
        if no==15:
            bar(t,depth,.85,.38,.38,1.98,'ad7354')
            for course in range(1,17):bar(t,depth+.19,course*.108,.38,.011,.012,'c0957a')
            for s in (-1,1):bar(t+s*.132,depth,1.95,.36,.57,.07,'908e86',s*.49)
        else:bar(t,depth,.82,.13,.18,1.89,'394e70' if no==9 else '675f54')
        if j==n:break
        t+=w/2
        if no==15:
            bar(t,depth,.76,w-.27,.1,1.64,'514840')
            for k in range(10):bar(t+w*((k+.5)/10-.5),depth+.07,.76,.032,.06,1.64,'675752')
        else:
            c='314e7a' if no==9 else '31554d' if no==11 or j!=1 else '885638'
            if no==9:bar(t,depth,.33,w,.2,1.17,'e4ded2')
            for k in range(13):bar(t+w*((k+.5)/13-.5),depth+.04,.8,.037 if no==9 else w/17,.067,1.69,c)
            for y in (.49,1.59):bar(t,depth,y,w,.1,.064,c if no==9 else 'abab9e')
            if no==9 and j==n-1:bar(t,depth+.12,1.34,.81,.045,.36,'dddcd7')
rotate(prior,*origin)
finish(key+'Site','site')
export(f'{key}-{osm}.blend',key+'Kit',layout=True)
