"""Hotel and green service court on Shevchenko Square, metres."""
import json,sys
from math import hypot,atan2,pi,cos,sin
from mesh_kit import bm,bar,rod
from site_export import root,scene,finish,export
from square_kit import face,rotate
osm=int(sys.argv[1])
scene['osm']=str(osm)
name={98662989:'lepsza',1058024647:'serviceYard'}[osm]
rows=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
path=next(r[1] for r in rows if len(r)>4 and r[4]==osm)
points=[tuple(map(float,s.split(','))) for s in path[1:].split()[:-1]]
cream,dark,glass,roof,gold='f4ead6','543b31','354c55','493e3b','bc9753'

def light(t,y,z,w,h,frame=dark):
    bar(t,y+.064,z,w+.14,.14,h+.14,frame)
    bar(t,y+.153,z,w,.071,h,glass)
    for k in [-1,1]:bar(t+k*w/4,y+.205,z,.066,.055,h,frame)
    bar(t,y+.205,z+h*.26,w,.061,.079,frame)
    bar(t,y+.15,z-h*.5-.09,w+.28,.34,.1,cream)

def rim(t,y,z,r,w,c):
    def p(i,r):return (t+r*cos(i*pi/16),y,z+r*sin(i*pi/16))
    for j in range(16):face([p(j,r),p(j,r-w),p(j+1,r-w),p(j+1,r)],c)

def hotel():
    x,z=points[3]
    l=hypot(points[2][0]-x,points[2][1]-z)
    d=hypot(points[4][0]-x,points[4][1]-z)
    m=l/2
    h=7.95
    bar(m,-d/2,h/2-1,l,d,h+2,'e6d9bd')
    bar(m,-d/2,-.44,l+.19,d+.19,2.77,'68534b')
    bar(m,-d/2,h-.16,l+.55,d+.57,.36,cream)
    for s in (-1,1):
        a,b=-d/2,-d/2+s*(d/2+.38)
        face([(-.32,a,h+3.68),(l+.32,a,h+3.68),(l+.32,b,h),(-.32,b,h)][::s],roof)
        t=m+s*m
        face([(t,-d,h),(t,0,h),(t,a,h+3.68)][::s],cream)
        bar(m,b,h,l+.68,.21,.23,roof)
    for j in range(-3,4):
        t=m+j*3.77
        rim(t,.033,6.12,1.52,.17,cream)
        for level in [2.4,5.87]:
            if j or level>3:light(t,0,level,2.03,2.1)
        bar(t,-2.36,h+1.23,2.44,3.2,2.52,'dfc99e')
        face([(t-1.22,-.76,h+2.49),(t,-.76,h+3.04),(t+1.22,-.76,h+2.49)],cream)
        for s in (-1,1):
            u=t+s*.46
            bar(u,-.718,h+1.42,.66,.11,1.35,dark)
            for k in range(8):
                face([(u,-.65,h+2.09)]+[(u+.33*cos(i*pi/8),-.65,h+2.09+.33*sin(i*pi/8)) for i in [k+1,k]],dark)
            bar(t+s*.71,-2.27,h+2.77,1.61,3.81,.16,roof,s*.39)
    bar(m,.65,3.91,l+.28,1.55,.18,roof)
    for j in range(49):bar(m+(j-24)*.55,.66,4.016,.054,1.56,.04,'795c49')
    # Brick gable and long courtyard elevation, visible from Smoliano-Rakytianska.
    for a,x,y,length,count in [(pi/2,0,-d,d,3),(pi,l,-d,l,9)]:
        before=set(bm.verts)
        bar(length/2,.017,4.25,length,.05,6.63,'bb8964')
        for k in range(4):bar(length/2,.074,7.23+.14*k,length,.15,.076,'cba77e')
        for j in range(count):
            t=length*(j+.5)/count
            for level in (2.32,5.67):light(t,.04,level,1.68,1.97)
        if count==9:
            for t in (5.87,18.3):
                rod((t,.42,1.7),(t,.42,9.34),.16,'959da0')
                for level in (3,6,9.34):bar(t,.38,level,.45,.48,.1,'64707a')
            bar(13.45,.29,1.42,1.82,.29,2.86,'644f41')
            bar(13.45,.71,2.92,2.18,1.52,.15,roof)
        rotate(before,a,x,y)
    finish('lepszaHouse','building')
    bar(m,.44,2.49,4.22,.94,3.11,dark)
    for s in (-1,1):
        bar(m+s*.85,.97,2.54,1.54,.16,2.97,'935934')
        bar(m+s*.85,1.09,2.82,1.26,.12,1.77,'694127')
        bar(m+s*.16,1.19,2.11,.057,.075,.45,gold)
        t=m+s*2.35
        bar(t,1.41,2.38,.096,.096,2.93,dark)
        for i in range(10):
            b=1.1+i*.29
            bar(t,b,min(.96,.16*(1+int((3.75-b)/.32)))+.48,.047,.047,.96,dark)
        rod((t,1,1.92),(t,1.94,1.92),.054,dark)
        rod((t,1.94,1.92),(t,3.74,1.05),.054,dark)
        bar(m+s*1.17,.96,4.33,2.64,1.7,.14,roof,s*.32)
        # Paired lancets follow the pitch of the stair handrail.
        for i in range(8):
            b=1.1+i*.29
            def tip(y):return (t,y,1.89-max(0,y-1.94)*.87/1.8)
            for y in (b,b+.29):
                rod((t,y,tip(y)[2]-.33),tip(b+.145),.018,dark,n=5)
        for z in (2.47,5.62):
            x=m+s*(5.65 if z>4 else 2.67)
            bar(x,.14,z,.14,.29,.26,dark)
            rod((x,.31,z),(x,.31,z+.3),.084,'ffe6aa',.144,n=6)
            rod((x,.31,z+.3),(x,.31,z+.41),.17,dark,.026,n=6)
        for x in (m+s*.81,m+s*1.58):
            bar(x,1.18,3.56,.058,.084,.61,dark)
        bar(m+s*.85,1.165,3.57,1.52,.045,.58,glass)
        bar(m+s*.85,1.21,3.57,1.52,.045,.038,dark)
        # Keep the gold edging behind the shop sign at 2.12 m.
        a,b,c=(m,1.82,4.76),(m+s*2.39,1.82,3.99),(m+s*2.65,1.82,3.58)
        for p,q in ((a,b),(b,c)):
            rod(p,q,.096,dark)
            rod((p[0],1.91,p[2]),(q[0],1.91,q[2]),.028,gold)
        face([(m,1.78,3.98),a,b][::s],cream)
    bar(m,1.82,3.96,4.86,.13,.11,dark)
    for i in range(6):
        depth=3.75-i*.32
        bar(m,depth/2,.16*(i+1)-.39,5.14,depth,.78,'867f76')
        bar(m,depth-.044,.16*(i+1),5.17,.13,.026,'c7c0ad')
    finish('lepszaSite','site')

def yard():
    x,z=points[1]
    a=atan2(points[2][1]-z,points[2][0]-x)
    plan=[((u-x)*cos(a)+(v-z)*sin(a),(u-x)*sin(a)-(v-z)*cos(a)) for u,v in points]
    for i,(u,v) in enumerate(plan):
        p,q=plan[(i+1)%len(plan)]
        l=hypot(p-u,q-v)
        before=set(bm.verts)
        bar(l/2,0,1.05,l,.16,4.9,'aec29e')
        bar(l/2,0,3.43,l+.18,.39,.18,cream)
        if i==1:
            for t in (3,6.8,12.6):light(t,.07,1.97,1.12,1.29,cream)
            bar(9.27,.12,1.24,1.57,.14,2.55,'526557')
        rotate(before,atan2(q-v,p-u),u,v)
    for i in range(len(plan)):
        face([(*plan[(i+1)%len(plan)],3.51),(*plan[i],3.51),(7,-5,5.16)],'a3a5a1')
    for t in (4,10.22):rod((t,-3,4),(t,-3,5.87),.12,'949b9d')
    for t in (4,10.22):
        rod((t,-3,5.87),(t,-3,5.99),.24,'747674',.028)
    finish('serviceYardHouse','building')
    for x,y,a,l in [(0,4.2,0,15.63),(15.63,4.2,-pi/2,4.2),(0,0,pi/2,4.2)]:
        before=set(bm.verts)
        bar(l/2,0,.68,l,.13,3.24,'305c38')
        bar(l/2,0,2.31,l,.18,.067,'6b806b')
        for i in range(round(l/.31)):bar(.15+i*.31,.076,.88,.042,.062,2.85,'43794c')
        rotate(before,a,x,y)
    for t in (8,10.18):
        bar(t,4.33,1.01,2.16,.11,2.31,'42744b')
        for z in (.14,2.13):bar(t,4.41,z,2.19,.07,.07,'273c2c')
        for s in (-1,1):bar(t+s*1.06,4.41,1.04,.07,.07,2.23,'273c2c')
        for s in (-1,1):
            for z in (.14,2.13):
                rod((t+s*1.02,4.41,z),(t+s*.78,4.41,z+(.25 if z<1 else -.25)),.027,'273c2c')
    bar(9.09,4.47,1.17,.43,.105,.086,'293931')
    # Side lane beside the hotel. Conform these parts to the sloping terrain.
    bar(17.99,3.55,.97,4.72,.15,2.77,'305c38')
    for j in range(19):bar(15.74+j*.25,3.65,1.08,.04,.063,2.45,'43794c')
    for j in range(8):
        y=4.55+j*2
        bar(20.35,y,.84,.13,2.01,2.39,'97866e')
        for h in (.35,1.56):bar(20.25,y,h,.09,2,.07,'726554')
        bar(20.24,y-.95,.94,.13,.13,2.29,'68584a')
        rod((20.04,y-1,2.28),(20.04,y+1,2.28),.061,'c9a240')
    for y in (3.55,11.55,19.55):rod((20.04,y,0),(20.04,y,2.28),.061,'c9a240')
    finish('serviceYardSite','site')
    for j in range(17):
        y=3.55+j
        for k in range(5):
            x=15.48+k*.96
            face([(x,y,.039),(x+.96,y,.039),(x+.96,y+1,.039),(x,y+1,.039)],'817f78')
    finish('serviceYardLane','site')

(hotel if osm==98662989 else yard)()
export(f'{name}-{osm}.blend',name+'Kit')
