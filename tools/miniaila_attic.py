"""Miniaila 2A, street elevation from the 2011 panorama. Rear estimated."""
from math import atan2,hypot,sin,cos,pi
from mesh_kit import bm,bar,rod
from square_kit import face,rotate,window
from site_export import finish,export

def build(plan,door):
    cream,trim,roof,iron='e2c9a7','fff7e6','41454c','48484a'
    w=plan[1][0]
    h,cap,peak=3.49,6.37,7.66
    # Short hips above the two upper lights. Roof ends share their exact vertices.
    corners=[(*p,h) for p in plan]
    ridge=[]
    for i,(x,y) in enumerate(plan):
        u,v=plan[(i+1)%4]
        l=hypot(u-x,v-y)
        prior=set(bm.verts)
        for low,high,c in [(-1,.41,'827365'),(.41,h,cream)]:
            face([(0,0,low),(0,0,high),(l,0,high),(l,0,low)],c)
        if i%2==0:
            f=.218
            face([(0,0,h),(l*f,0,cap),(l*(1-f),0,cap),(l,0,h)],cream)
            for a,b in [(0,l*f),(l,l*(1-f))]:
                rod((a,.12,h),(b,.12,cap),.116,trim,n=6)
            bar(l/2,.12,cap-.045,l*(1-2*f),.32,.14,trim)
            for t in [l*.385,l*.615]:
                bar(t,.05,4.92,1.64,.15,1.93,trim)
                bar(t,.14,4.92,1.43,.07,1.73,'667684')
                bar(t,.19,4.92,.075,.05,1.79,trim)
                bar(t,.17,3.98,1.74,.34,.1,trim)
            ridge.append([(x+(u-x)*t,y+(v-y)*t,cap) for t in [f,1-f]])
        if i:
            for t in ([l*.22,l*.5,l*.78] if i==2 else [l*.27,l*.69]):
                window(t,1.8,1.34,1.63)
        rotate(prior,atan2(v-y,u-x),x,y)
    (a,b),(c,d)=ridge
    def top(p,q):
        return ((p[0]+q[0])/2,p[1]+(q[1]-p[1])*.145,peak)
    m,n=top(plan[0],plan[3]),top(plan[3],plan[0])
    m=(m[0]+w*.5,m[1],peak)
    n=(n[0]+w*.5,n[1],peak)
    for panel in [[corners[0],corners[3],d,a],[corners[1],b,c,corners[2]],
                  [a,d,n,m],[b,m,n,c],[a,m,b],[c,n,d]]:
        face(panel,roof)
    for p,q in [(m,n),(a,m),(b,m),(c,n),(d,n),(a,d),(b,c)]:rod(p,q,.076,roof,n=6)
    for t in [.1,w-.1]:rod((t,.16,.17),(t,.16,h),.073,'97969a')
    # Four separate grilles, with linked rings and paired vertical bars.
    brass='b89d64'
    for t in [1.32,3.06,4.8,6.54]:
        bar(t,.061,1.78,1.49,.18,2.1,trim)
        bar(t,.162,1.78,1.23,.063,1.86,'45545b')
        bar(t,.209,1.78,.057,.063,1.86,trim)
        bar(t,.18,.72,1.59,.41,.09,trim)
        for j in range(6):
            bar(t+(j-2.5)*.216,.268,1.78,.021,.027,1.83,brass)
        for z in [1.67,1.88,2.61]:
            bar(t,.262,z,1.22,.033,.024,brass)
        for j in range(5):
            for k in range(8):
                angle=pi*k/4
                bar(t+(j-2)*.216+.098*cos(angle),.285,1.775+.098*sin(angle),.022,.028,.085,brass,-angle)
        # Smaller linked loops below the upper rail, viewed from the lane.
        for j in range(5):
            def loop(k):
                angle=pi*k/4
                return (t+(j-2)*.216+.083*cos(angle),.284,2.52+.09*sin(angle))
            for k in range(8):rod(loop(k),loop(k+1),.012,brass,n=4)
    bar(w/2,.055,3.21,w,.12,.064,'b09676')
    for t in (0,w):bar(t,.064,1.81,.16,.13,2.83,'c3a887')
    bar(door,.086,1.36,1.48,.21,2.67,'80513a')
    bar(door,.21,1.36,1.25,.1,2.45,'784332')
    bar(door-.49,.3,1.18,.18,.08,.048,iron)
    bar(door,.182,2.96,.21,.23,.26,trim)
    bar(door, .74,3.4,3.42,1.69,.2,cream)
    bar(w-.35,1.34,1.71,.51,.51,3.42,cream)
    bar(7.7,.117,2.99,.9,.071,.156,'d4ab46')
    bar(7.38,.162,2.99,.23,.041,.15,iron)
    finish('min2aHouse','building')
    bar(door,.71,-.18,2.13,1.42,.59,'888279')
    length=door-1.42
    bar(length/2,3.14,.73,length,.089,1.92,'676e7b')
    for j in range(48):
        bar((j+.5)*length/48,3.205,.73,.041,.055,1.91,'494f59')
    for j in range(4):bar(j*length/3,3.22,.76,.109,.147,2.04,'d0cfc6')
    bar(length/2,3.22,1.74,length,.16,.072,'c8c8bc')
    bar(length-.46,3.31,1.12,.49,.15,.4,'373b40')
    bar(length-.46,3.4,1.21,.39,.04,.038,'adada8')
    for t in [1.73,5.22]:
        bar(t,1.69,-.056,2.24,1.04,.21,'564636')
        for s in [-1,1]:bar(t,1.69+s*.52,.012,2.37,.085,.23,'888279')
        for end in (-1,1):bar(t+end*1.14,1.69,.012,.09,1,.23,'888279')
    finish('min2aSite','site')
    export('min2a-284291887.blend','min2aKit')
