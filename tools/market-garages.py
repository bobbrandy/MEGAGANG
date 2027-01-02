"""Market courtyard. Footprints from the game, bay spacing estimated."""
import json,sys
from math import atan2,hypot
from mesh_kit import bm,bar
from square_kit import face,rotate
from site_export import root,scene,finish,export

osm=sys.argv[1]
scene['osm']=osm
key,wall,roof,bays={
    '1058021525':('marketLong','c69879','757576',{2:22,4:24}),
    '1058021527':('marketShort','b4b1a3','736762',{2:9})
}[osm]
rows=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
path=next(r[1] for r in rows if len(r)>4 and r[4]==int(osm))
p=[tuple(map(float,s.split(','))) for s in path[1:].split()]
X,Z=p[0]
h=3.1
iron='393c3b'
paints=['586f70','764c41','74756c','52615a','895d50','54677b','535554']
face([(x-X,Z-z,h) for x,z in reversed(p[:-1])],roof)
for site in (False,True):
    for i,((x,z),(u,v)) in enumerate(zip(p,p[1:])):
        prior=set(bm.verts)
        l=hypot(u-x,v-z)
        if not site:
            face([(0,0,-2),(0,0,h),(l,0,h),(l,0,-2)],wall)
            bar(l/2,0,h,l+.12,.19,.16,iron)
            bar(l/2,0,-.32,l,.13,1,'68635e')
        n=bays.get(i,0)
        # Wing 1058021526 closes the last three pitches on the east wall.
        closed=3 if key=='marketLong' and i==2 else 0
        for j in range(n-closed):
            pitch=l/n
            t=(j+.5)*pitch
            if site:
                bar(t,.84,.005,pitch-.025,1.71,.075,['928f87','a19b91','99968e'][j%3])
                bar(t,1.78,.008,pitch,.135,.034,iron)
                if j%4==1:
                    for k in range(7):bar(t+k*.08,1.78,.03,.042,.16,.018,'87827b')
                continue
            colour=paints[(j*j+3*j+i+int(osm))%len(paints)]
            w=pitch-.49
            bar(t,.07,1.27,w+.16,.13,2.52,iron)
            for sign in (-1,1):
                bar(t+sign*w/4,.14,1.26,w/2-.025,.095,2.38,colour)
                for a in (.43,2.09):
                    bar(t+sign*(w/2-.09),.2,a,.21,.05,.083,iron)
            if j%3==1:
                bar(t+.59,.19,1.09,.93,.055,1.99,iron)
                bar(t+.59,.22,1.09,.85,.047,1.91,colour)
            # Estimated hardware, the street view stops at the perimeter wall.
            for sign in (-1,1):
                bar(t+sign*(w/2-.055),.235,1.27,.048,.045,2.32,iron)
            bar(t-.115,.226,1.26,.043,.053,2.28,'575650')
            bar(t,.262,1.025,.105,.055,.13,'998366')
            if j%3==1:bar(t+.87,.28,1.09,.13,.06,.048,iron)
            bar(t,.22,1.11,.29,.07,.095,iron)
            bar(t,.08,2.79,.46,.07,.15,'464646')
            bar(t,.14,2.57,w+.32,.37,.075,'666663')
            if j%4==0:bar(j*pitch+.12,.12,1.52,.11,.14,3.05,'807c72')
        rotate(prior,atan2(z-v,u-x),x-X,Z-z)
    finish(key+('Site' if site else 'House'),'site' if site else 'building')
export(f'{key}-{osm}.blend',key+'Kit')
