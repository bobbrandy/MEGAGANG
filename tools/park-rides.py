"""Shevchenko park tunnel and carousel. Track and horses stay in park-rides.js."""
import sys
from math import sin,cos,pi
from mesh_kit import bar,rod
from square_kit import face
from site_export import scene,finish,export

osm=sys.argv[1]
scene['osm']=osm
key={'491969485':'railStop','1058021519':'roundRide'}[osm]
if key=='railStop':
    green,edge='395447','263c35'
    for s in (-1,1):
        bar(0,s*1.17,.84,12.5,.17,2.52,green)
        bar(0,s*1.17,.12,12.53,.22,.33,edge)
        bar(0,s*1.17,2.07,12.56,.23,.09,edge)
        for j in range(10):
            bar(j*1.25-5.625,s*1.258,1.15,1.21,.016,1.65,
                ['40594a','435f50','42594b'][j%3])
        # Yellow poster boards facing the northern avenue.
        x=s*5.52
        bar(x,1.31,1.57,1.39,.075,2.87,edge)
        bar(x,1.355,1.57,1.29,.026,2.77,'d4ce69')
        for h,c in [(2.17,'88abac'),(.96,'d1e1bd')]:
            rod((x,1.37,h),(x,1.39,h),.55,c,n=16)
            for k in range(3):
                bar(x+.24*(k-1),1.405,h,.19,.02,.22+k*.1,
                    ['588e68','e7ac4c','bf6251'][k])
    def arch(x,w,inner,outer,c):
        def p(j,r,t):
            a=pi*j/20
            return (x+t*w/2,r*cos(a),2.1+r*sin(a))
        for j in range(20):
            for r,t,R,T in [(outer,-1,outer,1),(outer,1,inner,1),
                            (inner,1,inner,-1),(inner,-1,outer,-1)]:
                face([p(j,r,t),p(j+1,r,t),p(j+1,R,T),p(j,R,T)],c)
    for s in (-1,1):
        for j in range(11):
            bar(j*1.25-6.25,s*1.28,1.14,.047,.054,1.91,edge)
        for z in (.38,1.99):bar(0,s*1.28,z,12.56,.055,.06,edge)
    arch(0,12.5,1.1,1.26,green)
    for j in range(-5,6):
        arch(j*1.25,.05,1.08,1.284,edge)
    finish(key+'House','building')
    for s in (-1,1):
        bar(0,s*1.34,.005,13,.44,.07,'777366')
    for j in range(-5,6):
        bar(j*1.25,1.57,.43,.042,.042,.94,edge)
    for h in (.18,.72):
        bar(0,1.57,h,12.54,.038,.038,edge)
else:
    gold,cream='e9b644','ffedc3'
    for h,r,d,c in [(.04,5.51,.48,'635852'),(.38,5.15,.22,gold),
                    (.52,5.11,.12,'ad6245'),(2,1.14,3.8,'2f8d8c'),
                    (3.84,5.3,.48,cream),(3.58,5.36,.1,gold),
                    (4.09,5.37,.1,gold),(5.43,.092,1.42,gold)]:
        rod((0,0,h-d/2),(0,0,h+d/2),r,c,n=40)
    def polar(a,r,h):
        return (r*sin(a),-r*cos(a),h)
    for j in range(20):
        a=(j-.5)*pi/10
        c=cream if j%2 else ['d34b60','22928c','7063ac','dc9c31'][j//2%4]
        for k in range(4):
            u=a+k*pi/40
            v=u+pi/40
            face([polar(u,5.41,4.12),polar(v,5.41,4.12),
                  polar(v,.28,5.58),polar(u,.28,5.58)],c)
        for z in (3.68,3.99):
            rod(polar(a,5.32,z),polar(a+pi/10,5.32,z),.035,gold,n=5)
        u=a+pi/20
        rod(polar(u,5.26,3.84),polar(u,5.36,3.84),.126,c,n=8)
        rod(polar(u,5.36,3.84),polar(u,5.39,3.84),.073,cream,n=8)
        rod(polar(a,5.41,4.12),polar(a,.28,5.58),.032,gold)
        rod(polar(a,1.14,3.41),polar(a,5.28,3.51),.052,gold)
    rod((0,0,5.56),(0,0,5.77),.33,gold,.12,16)
    finish(key+'House','building')
    for j in range(40):
        a=j*pi/20
        b=a+pi/20
        c='a56d54' if j%5==0 else 'aaa194'
        face([polar(a,5.48,.036),polar(a,6.15,.036),
              polar(b,6.15,.036),polar(b,5.48,.036)],c)
        face([polar(a,6.15,-.04),polar(b,6.15,-.04),
              polar(b,6.15,.036),polar(a,6.15,.036)],c)
finish(key+'Site','site')
export(f'{key}-{osm}.blend',key+'Kit')
