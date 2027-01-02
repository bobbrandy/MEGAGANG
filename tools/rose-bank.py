"""Roseva 6, historical street elevation. Side and rear bays estimated."""
from math import atan2,hypot,sin,cos,pi
from mesh_kit import bar,bm,rod
from square_kit import face,rotate,window
from site_export import scene,finish,export

scene['osm']='284493402'
p=[(230.19,285.15),(234.39,297.85),(245.09,294.45),(240.89,281.65)]
X,Z=p[0]
tile,trim,roof,iron='d6d1c5','eeeae1','534e49','443f39'
for i,((u,v),(x,z)) in enumerate(zip(p,p[1:]+p[:1])):
    a,L=atan2(z-v,u-x),hypot(x-u,z-v)
    prior=set(bm.verts)
    bar(L/2,-.12,4.4,L,.24,12.4,tile)
    bar(L/2,.016,.06,L,.12,1.26,'857464')
    bar(L/2,.06,10.48,L+.22,.42,.29,trim)
    bar(L/2,.06,10.68,L+.36,.49,.13,roof)
    for k in range(3):
        for j in range(4):
            t=2.14+2.01*j if i==1 else (j+.5)*L/4
            if i==2 and j<2:continue
            if i==1 and k==0 and j==3:continue
            y=2.02+3.32*k
            window(t,y,1.07,1.72)
            if not k and i==1:
                for n in range(-3,4):bar(t+n*.136,.215,y-.23,.02,.03,1.2,iron)
                for n in range(3):bar(t,.212,y-.68+n*.44,1.08,.03,.021,iron)
    if i==1:
        origin=(a,x-X,Z-z)
        # Square tile joints and projecting plaque on the 2011 elevation.
        for j in range(1,int(L/.308)):
            t=j*.308
            face([(t,.016,.69),(t,.016,10.32),(t+.014,.016,10.32),(t+.014,.016,.69)],'aaa599')
        bar(.23,.48,3.54,.12,.91,.65,trim)
        bar(.23,.48,3.27,.14,.93,.1,'318568')
        bar(5.14,.11,2.04,.76,.13,1.05,'3c937f')
        for k in range(6):bar(5.14,.19,2.38-k*.13,.56,.02,.025,trim)
        for k in range(1,32):
            y=.64+k*.308
            # Recessed mortar bands between the three window rows.
            if all(abs(y-2.02-j*3.32)>1 for j in range(3)):
                bar(L/2,.006,y,L,.015,.022,'aba59a')
        for t,y in ((2.5,4.03),(6.68,5.75)):
            bar(t,.32,y,.93,.49,.6,'ddd5c5')
            for n in range(8):bar(t,.58,y-.21+n*.06,.49,.024,.031,'666565')
            rod((t,.26,y-.33),(.52,.25,y-.33),.03,iron)
        bar(4.91,.24,3.54,6.52,.38,1.04,'1e7954')
        bar(4.91,.24,4.42,1.22,.37,1.05,'62a685')
        bar(9.54,.12,1.82,1.97,.25,3.12,'402f27')
        for s in (-1,1):
            bar(9.54+s*.45,.27,1.91,.79,.06,2.44,'425659')
            bar(9.54+s*.12,.34,1.66,.047,.09,.46,trim)
            t=9.54+s*1.59
            rod((t,3.32,.42),(t,3.32,3.24),.108,iron)
            bar(t,1.85,.56,.27,3.7,1.16,trim)
            bar(9.54+s*.83,1.92,4.08,2.19,4.14,.135,roof,s*.69)
            bar(9.54+s*.83,4.02,4.08,2.24,.15,.17,trim,s*.69)
        for n in range(20):
            def arc(j,r):
                q=j*pi/20
                return (9.54+r*cos(q),3.97,3.11+r*sin(q))
            face([arc(n,1.04),arc(n+1,1.04),arc(n+1,1.43),arc(n,1.43)],trim)
            rod(arc(n,1.04),arc(n+1,1.04),.054,trim)
        for vertex in set(bm.verts)-prior:
            if vertex.co.y>.5:vertex.co.y*=.54
        bar(9.54,1.04,.17,2.98,2.08,.57,'878071')
        for j in range(3):bar(9.54,2.25+j*.34,.152-j*.06,2.96,.35,.36-j*.12,'877f71')
    rotate(prior,a,x-X,Z-z)
face([(x-X,Z-z,10.68) for x,z in p],roof)
finish('roseBankHouse','building')
prior=set(bm.verts)
for k in range(6):
    bar(9.54+(k-2.5)*.51,3.18,.009,.5,.18,.055,'a89783' if k%3 else 'afa493')
rotate(prior,*origin)
finish('roseBankSite','site')
export('roseBank-284493402.blend','roseBankKit',layout=True)
