"""Котляревского. Уличные детали по панорамам, расположение во дворах оценочное."""
from math import cos,sin,pi
from mesh_kit import bar,rod
from square_kit import face
from flats_joinery import pane

def walls(key,L,street):
    m=L/2
    if key=='kot32':
        for t in (.22,L-.22):
            for j in range(16):
                bar(t,.07,.45+.37*j,.55 if j%2 else .41,.18,.35,'514845')
        if street:
            for t in (L*.19,m,L*.81):pane(t,4.59,1.26,'574f49',1.65)
            # Projecting garage and two sloping sheets.
            c=L*.67
            bar(c,.96,1.39,4.66,2.06,2.98,'e2dfd8')
            bar(c,2.02,1.34,3.54,.12,2.76,'564f4e')
            for j in range(14):bar(c,2.1,.1+j*.177,3.21,.06,.17,'dedfe2')
            face([(c-2.33,2,2.85),(c,2,4.02),(c+2.33,2,2.85)],'e1ded4')
            for sign in (-1,1):
                a=c+sign*2.52
                face([(c,0,4.06),(a,0,2.85),(a,2.22,2.85),(c,2.22,4.06)][::sign],'254772')
                for j in range(15):
                    f=j/14
                    rod((c+(a-c)*f,0,4.07-1.21*f),(c+(a-c)*f,2.23,4.07-1.21*f),.034,'315784',n=5)
        else:
            for t in (m-1.6,m+1.6):pane(t,4.68,1.18,'625952')
    if key=='kot36':
        for j in range(38):bar(m,.012,.39+j*.15,L,.018,.012,'b6b5ae')
        if street:
            pane(m,3.64,1.54,'f0f3f2',3.24,3)
            pane(L/6,4.56,1.45,'eaeaea',1.65,3)
            t=L*5/6
            for j in range(14):
                def pt(k):return t+.98*cos(pi*k/14),.38,2.23+.98*sin(pi*k/14)
                rod(pt(j),pt(j+1),.115,'cabfac',n=6)
            for x in (t-.98,t+.98):bar(x,.31,1.18,.21,.32,2.27,'a69988')
            bar(t,.49,3.46,2.16,1.18,.19,'9f9689')
            pane(t,4.69,1.32,'554133',2.24)
            for j in range(12):bar(t-.94+j*.17,1.02,3.97,.047,.052,.84,'523d32')
            bar(t,1.02,4.4,2.02,.08,.08,'433328')
        else:pane(m,4.72,1.31,'e6e5e0')
    if key=='kot30' and street:
        pane(m,4.56,1.31,'f6eee6',1.32)
        bar(m,.12,3.48,L+.22,.22,.11,'b85036')
    if key=='kot40':
        bar(m,.12,3.02,L+.26,.25,.13,'793a32')
        if street:
            for t in (L/6,L*5/6):pane(t,1.71,1.05,'3f8169',1.57)

def shell(L):
    # Recessed open bays. Dark backing keeps the non-playable interior closed.
    for t in (.22,L/2,L-.22):
        bar(t,-.14,3.1,.44,.49,6.32,'ad6649')
    for z in (.19,3.21,6.19):
        bar(L/2,-1.49,z,L,3.08,.17,'938b80')
    bar(L/2,-3.04,3.16,L,.16,6.22,'4e382f')
    for t in (L*.25,L*.75):
        for z in (1.45,4.48):bar(t,-2.91,z,1.05,.14,2.31,'281f1b')
    bar(L/2,.12,7.36,1.58,.27,1.52,'332b24')

def site(key,L,door,rails,areas):
    # Continue beyond the garden gate up to the mapped verge.
    end={'kot30':10.35,'kot32':9.95,'kot34':7.95,'kot36':4.68,'kot40':4.68}[key]
    if end>4.68:
        centre=(end+4.68)/2
        bar(door,centre,-.03,2.27,end-4.68,.083,'a09a90')
        areas.append([door,centre,2.27,end-4.68])
    if key=='kot32':
        c=L*.67
        rails.append([c,1,4.66,2])
        bar(c,end/2,-.04,3.88,end,.1,'928d87')
        areas.append([c,end/2,3.88,end])
    if key=='kot34':
        for t in (door-1.61,door+1.61):
            bar(t,2.08,.34,.21,4.16,.83,'908a84')
            rails.append([t,2.08,.21,4.16])
    if key=='kot30':
        for t in (.18,L-.18,door-1.55,door+1.55):
            bar(t,3.1,1.03,.39,.39,2.19,'b39682')
            bar(t,3.1,2.17,.48,.48,.14,'786357')
