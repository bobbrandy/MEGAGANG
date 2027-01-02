"""Corner block and glass arcade. Local X follows frontage, positive Y faces out."""
import json,sys
from math import hypot,atan2,pi,sin,cos
from mesh_kit import bm,bar,rod
from square_kit import rotate,face
from site_export import root,scene,finish,export

osm=sys.argv[1]
scene['osm']=osm
key={'108639471':'clinic513','108639473':'crystal3'}[osm]
white,iron,stone,glass='eae7db','41494c','948d82','405664'
if key=='clinic513':
    rows=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
    path=next(r[1] for r in rows if len(r)>4 and r[4]==int(osm))
    p=[tuple(map(float,s.split(','))) for s in path[1:].split()]
    X,Z=p[0]
    h=15.59
    face([(x-X,Z-z,h) for x,z in reversed(p[:-1])],'767571')
    def edge(i):
        (x,z),(u,v)=p[i:i+2]
        return hypot(u-x,v-z),atan2(z-v,u-x),x-X,Z-z
    def pane(t,z,w,frame):
        bar(t,.08,z,w+.14,.18,1.56,frame)
        bar(t,.19,z,w,.06,1.43,glass)
        bar(t,.24,z,.061,.05,1.46,frame)
        bar(t,.17,z-.81,w+.25,.32,.073,white)
    def stack(t,f,closed,width):
        base=3.95+(f-1)*2.91
        bar(t,.65,base,width+.13,1.44,.15,stone)
        c=white if closed else 'a59785'
        bar(t,1.32,base+.56,width,.11,1.01,c)
        bar(t,1.39,base+1.09,width+.06,.12,.064,iron)
        for s in (-1,1):
            bar(t+s*(width/2-.05),.66,base+.56,.1,1.31,1.02,c)
        if closed:
            bar(t,1.32,base+1.94,width,.1,1.72,glass)
            for s in (-1,1):bar(t+s*(width/2-.05),.66,base+1.94,.1,1.3,1.7,glass)
            for q in range(5):bar(t+width*(q/4-.5),1.4,base+1.94,.07,.07,1.78,c)
            bar(t,1.41,base+2.42,width,.053,.06,c)
        if i==4:
            if not closed:
                for s in (-1,1):
                    for j in range(4):
                        bar(t+s*(width/2-.08-j*.105),1.405,base+.56,.032,.04,.96,'695449')
                bar(t,1.396,base+.98,width,.043,.046,iron)
            else:
                for s in (-1,1):
                    for j in range(3):
                        bar(t+s*width/2,.27+j*.46,base+1.94,.075,.061,1.72,c)
                    bar(t+s*width/2,.66,base+2.42,.09,1.32,.06,c)
                for j in (-1,0,1):bar(t+j*width/4,1.39,base+.56,.027,.039,.93,'beb9ab')
        if f==4:bar(t,.66,base+2.84,width+.23,1.6,.135,stone)
    for i,n in enumerate([2,16,2,3,7,21]):
        l,a,x,y=edge(i)
        prior=set(bm.verts)
        wall='e2d9bf' if i in (4,5) else 'bf8968'
        face([(0,0,-2),(0,0,h),(l,0,h),(l,0,-2)],wall)
        bar(l/2,0,h,l+.21,.32,.16,'605d59')
        bar(l/2,0,-.7,l,.16,2.4,stone)
        for b in range(n):
            t=[3.09,6.35,9.42,12.41,15.38,18.19,21.45][b] if i==4 else l*(b+.5)/n
            for f in range(5):
                if not f and (i==4 and t>4 or i==5 and t<16 or i==1 and min(abs(t-12),abs(t-35))<1.6 or i==0):continue
                z=1.81 if not f else 5.44+(f-1)*2.91
                w=1.14 if i==4 and b in (1,4,5) else 1.65
                c='497b98' if i==4 and f==1 and b>=3 else (white if (b+f)%5 else '79614f')
                pane(t,z,w,c)
                if i==4:
                    bar(t,.24,z+.4,w,.055,.048,c)
                    if c=='497b98':bar(t,.275,z-.72,w+.13,.082,.084,c)
        if i==4:
            for t in (1.01,7.83):
                rod((t,.16,.47),(t,.16,h),.066,'8d8a84')
                for j in range(5):bar(t,.14,1.3+2.91*j,.19,.19,.062,iron)
            for t,glazed in [(3.09,[2,3,4]),(12.41,[2]),(15.38,[3,4]),(21.45,[2])]:
                for f in (2,3,4):stack(t,f,f in glazed,2.91)
            for z in (9.1,14.61):
                bar(17.06,.28,z,.68,.56,.5,'bcb8ac')
                for j in range(6):bar(16.81+j*.061,.57,z,.028,.04,.37,iron)
                for s in (-1,1):bar(17.06+s*.23,.26,z-.27,.06,.57,.07,iron)
        if i in (1,5):
            for t in ([3.8] if i==1 else [9.6,13,16.3,28,31.4,49]):
                for f in range(1,5):stack(t,f,(f+int(t))%5!=0,3.04)
            for t in (.29,l*.48,l-.28):bar(t,.21,h/2,.14,.15,h,'8a8985')
        if i in (4,5,0):
            start,end={4:(4.4,l),5:(0,15.8),0:(.7,l-.7)}[i]
            mid=(end+start)/2
            bar(mid,.12,1.62,end-start,.24,2.32,glass)
            count=round((end-start)/1.44)
            for b in range(count+1):bar(start+b*(end-start)/count,.26,1.66,.08,.08,2.43,white)
            bar(mid,.26,1.08,end-start,.08,.08,white)
            bar(mid,.21,3.11,end-start,.31,.81,'96314a' if i else '59463e')
            bar(mid,.4,3.57,end-start+.16,.91,.12,white)
        for t in {1:[12,35],4:[15.6],0:[6.5]}.get(i,[]):
            bar(t,.29,1.32,1.95,.32,2.66,iron)
            bar(t,.49,1.36,1.71,.095,2.44,glass)
            bar(t,.56,1.36,.087,.07,2.49,white)
            for s in (-1,1):bar(t+s*.17,.65,1.15,.048,.12,.59,white)
            if i==1:bar(t,.97,2.88,3.1,2.15,.17,stone)
        for t in ([9,24,39,48] if i==1 else [4,18] if i==4 else []):
            bar(t,-1.62,h+.79,.89,1.58,1.83,'b48162')
        rotate(prior,a,x,y)
    finish(key+'House','building')
    for i,doors in [(4,[15.6]),(1,[12,35]),(0,[6.5])]:
        l,a,x,y=edge(i)
        prior=set(bm.verts)
        for t in doors:
            for q in range(5):bar(t,.42+q*.84,.017,3.12,.83,.07,'aaa397')
        if i==4:
            for t in (3.4,8.35,21.81):
                for j in range(3):bar(t,2.4+j*.18,.49,2.32,.16,.08,'76543c')
                for s in (-1,1):bar(t+s*.89,2.6,.24,.14,.5,.49,iron)
        rotate(prior,a,x,y)
else:
    h,d,r=9.54,57.14,3.38
    metal='9ca6a8'
    bar(0,d/2,-.97,19.04,d,2,stone)
    for s in (-1,1):
        t=s*6.445
        bar(t,d/2,h/2,6.13,d,h,'858887')
        bar(t,d/2,h,6.31,d+.21,.24,metal)
        bar(t,0,h/2,6.13,.22,h,'344a55')
        for q in range(5):bar(s*(r+q*1.5325),-.15,h/2,.075,.09,h,metal)
        for q in range(8):bar(t,-.16,h*q/7,6.14,.11,.075,metal)
        for j in range(20):
            y=(j+.5)*d/20
            for z in (2.26,6.85):
                bar(s*9.54,y,z,.09,2.77,3.54,glass if j<4 else '777e7f')
                bar(s*(r-.04),y,z,.12,2.72,3.86,glass)
            bar(s*9.62,y-1.39,h/2,.18,.092,h,metal)
        bar(s*2.67,d/2,4.52,1.51,d,.22,stone)
        for z in (4.94,5.54):bar(s*1.98,d/2,z,.06,d,.06,iron)
        for j in range(19):
            y=d*j/18
            bar(s*1.98,y,5.06,.075,.08,1.04,iron)
            bar(s*r,y,h/2,.16,.16,h,iron)
    for j in range(16):
        a=(j+.5)*pi/16-pi/2
        bar(r*sin(a),d/2,h+r*cos(a),.674,d,.083,glass,a)
        b=j*pi/16-pi/2
        bar(r*sin(b),d/2,h+r*cos(b),.069,d,.079,metal)
        for y in (-.12,.86,d-.1):
            bar(r*sin(a),y,h+r*cos(a),.688,.19,.18,iron,a)
        if j%2==0:
            rod((r*sin(b),-.14,h+r*cos(b)),(2.07*sin(b),-.14,h+2.07*cos(b)),.045,metal)
    for j in range(8):
        a=(j+.5)*pi/8-pi/2
        bar(2.07*sin(a),-.17,h+2.07*cos(a),.85,.18,.13,iron,a)
    for sign in (-1,1):
        for j in range(3):
            bar(sign*(.71+j*1.23),-.16,1.31,.088,.12,2.62,metal)
        bar(sign*1.82,-.15,1.31,2.42,.09,2.59,'30414a')
    # Suspended entry canopy and a pair of sliding panels across the portal.
    bar(0,-.99,2.8,6.52,2.04,.12,'677e86')
    bar(0,-2.01,2.78,6.56,.11,.21,metal)
    for s in (-1,1):
        for x in (1.12,2.94):
            bar(s*x,-.99,2.71,.075,2.04,.085,iron)
            rod((s*x,-.09,4.45),(s*x,-1.92,2.87),.034,metal)
        bar(s*.66,-.13,1.3,1.25,.049,2.55,'3e535c')
        bar(s*.63,-.2,1.04,1.24,.05,.06,metal)
        bar(s*.03,-.21,1.29,.055,.05,2.56,metal)
        for j in range(20):
            y=(j+.5)*d/20
            for z in (2.26,6.85):bar(s*9.62,y,z,.086,2.76,.065,metal)
            bar(s*9.62,y,h/2,.089,.073,h,metal)

    bar(0,d,h/2,19,.23,h,glass)
    for j in range(-3,4):bar(j*r/3,-.05,h/2,.06,.07,h,iron)
    for z in (2.58,4.45,6.21,8.05,h):bar(0,-.06,z,r*2,.07,.075,iron)
    for s in (-1,1):bar(s*.21,-.17,1.15,.047,.09,.55,metal)
    finish(key+'House','building')
    for j in range(6):bar(0,-.45-j*.9,.014,18.97,.89,.06,'aca598')
    for s in (-1,1):
        for j in range(4):bar(s*2.3,-1-j*1.14,.49,.071,.071,.98,iron)
        for z in (.52,.97):bar(s*2.3,-2.71,z,.07,3.53,.056,iron)
finish(key+'Site','site')
export(f'{key}-{osm}.blend',key+'Kit')
