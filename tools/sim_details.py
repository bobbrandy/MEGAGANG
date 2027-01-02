"""Street details for the south end of Symyrenka, surveyed from 2011 views."""
from math import sin,cos,pi
from mesh_kit import bar,rod
from square_kit import face

def street_details(key,L,h,door,cap,wall):
    m=L/2
    if key=='sim14':
        x=L*2/3
        bar(x,.42,1.51,3.46,.84,3.02,wall)
        bar(x,.45,3.09,3.68,1.03,.19,'343536')
        bar(x,.45,.39,3.54,.94,.78,'807973')
        bar(x,.88,1.78,3.17,.13,1.86,'958f87')
        for i in (-1,0,1):
            t=x+i
            bar(t,.96,1.78,.91,.06,1.64,'384c57')
            for z in (1.38,2.18):
                for a,b in ((-.4,0),(0,.4)):
                    for sign in (-1,1):
                        rod((t+a,1.01,z+sign*(abs(a)-.4)),(t+b,1.01,z+sign*(abs(b)-.4)),.018,'b4afa4',n=4)
    if key in ('sim14','sim16','sim18'):
        for t in (.38,L-.38):
            bar(t,.09,h/2,.45,.16,h,'92816c' if key=='sim14' else '6b80a2')
    if key in ('sim10','sim12','sim17'):
        for j in range(round(L/.28)):
            bar(.12+j*.28,.14,h-.28,.16,.17,.14,'e8e4d7')
    if key in ('sim13','sim14','sim30'):
        # Front gable on the projecting bay.
        w=min(3.4,m-.18)
        rise=2.22 if key=='sim13' else 1.65
        left,right=(m-w,.27,h),(m+w,.27,h)
        apex=(m,.27,h+rise)
        face([left,apex,right],'dfded7' if key=='sim13' else wall)
        for side,a in [(-1,left),(1,right)]:
            face([a,apex,(m,-3.6,h+rise),(a[0],-3.6,h)][::side],cap)
            rod(a,apex,.086,'53483d',n=6)
        if key=='sim13':
            bar(m,.29,h+.72,.78,.09,.96,'f0ede2')
            bar(m,.36,h+.72,.57,.07,.78,'505966')
    if key in ('sim15','sim17','sim26'):
        bar(door,.071,1.42,2.38,.13,2.96,'996548')
        bar(door,.86,2.88,2.52,1.76,.14,'844c37')
        for s in (-1,1):bar(door+s*1.14,1.56,1.29,.097,.097,3.14,'805237')
    if key=='sim17':
        for t in (.36,L-.36):bar(t,.13,1.67,.43,.28,3.41,'cf8675')
    if key=='sim20':
        bar(L*.75,.043,1.78,L*.5,.071,3.32,'534f4a')
        for t in (L*.5+.34,L-.37):
            for j in range(14):
                a=t+.085*(-1)**j
                rod((a,.12,.42+.19*j),(2*t-a,.12,.61+.19*j),.023,'ebe3d5',n=4)
    if key in ('sim20','sim13','sim21','sim26'):
        rod((.12,.34,2.98),(L-.13,.34,2.98),.04,'b69747',n=5)
        rod((.57,.34,.64),(.57,.34,2.98),.04,'b69747',n=5)
    if key in ('sim28','sim32'):
        for t in (.55,L-.55):
            bar(t,.15,1.58,.22,.21,3.32,'96674d')
        bar(m,.18,h-.36,L,.24,.14,'ede4d3')

def window_detail(key,t,y):
    if key in ('sim14','sim18','sim26'):
        for j in range(7):
            a=t+(j-3)*.18
            bar(a,.26,y,.024,.04,1.42,'403e3c')
            for k in (-1,1):
                rod((a,.26,y-.23),(a+.09*k,.26,y),.014,'42413f',n=4)
                rod((a,.26,y+.23),(a+.09*k,.26,y),.014,'42413f',n=4)
    if key in ('sim15','sim16'):
        bar(t,.16,y+.92,1.68,.22,.12,'deceaf')
    if key=='sim13':
        for j in range(4):bar(t,.14,y+1.06+j*.126,1.65,.17,.045,'95b9a2')

def posts(key,door):
    if key not in ('sim14','sim16','sim17','sim21','sim28'):return
    for s in (-1,1):
        a=door+s*1.56
        bar(a,3.1,.94,.34,.37,2.1,'9e8d78')
        bar(a,3.1,2.03,.47,.47,.095,'565453')
        if key in ('sim14','sim16'):
            rod((a,3.1,2.04),(a,3.1,2.27),.049,'3b3534')
            bar(a,3.1,2.35,.17,.17,.24,'f1dfb5')
            bar(a,3.1,2.51,.25,.25,.081,'393432')
