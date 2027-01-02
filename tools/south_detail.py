"""Southern edge. Street elevations, local coordinates in metres."""
from math import sin,cos,pi
from mesh_kit import bar,rod
from square_kit import face
from flats_joinery import pane

dark='42383a'
pale='e7e5d8'

def detail(key,L,h,i,street):
    m=L/2
    if key=='edgeDiamond':
        for t in (.11,L-.11):bar(t,.08,h/2,.22,.21,h,dark)
        bar(m,.12,h-.12,L,.29,.21,dark)
        if street:
            for j in range(38):
                bar(m,.018,.55+j*.14,L,.03,.013,'a6a18f')
            for j in range(-4,5):
                w=.24+.36*(4-abs(j))
                bar(.73*L,.075,4.63+.123*j,w,.14,.12,dark)
                if w>.74:bar(.73*L,.16,4.63+.123*j,w-.65,.04,.12,'c09d64')
            for x,z in [(m-.97,h+.53),(m+.97,h+.53),(m,h+1.24)]:
                rod((x,0,z),(x,.08,z),.197,dark,n=18)
                rod((x,.08,z),(x,.1,z),.15,'596371',n=18)
            for k in range(14):
                a=(k+.5)*pi/14
                bar(.75*L+.79*cos(a),.47,2.61+.28*sin(a),.19,1.08,.068,'554647')
    if key=='edgeKot28' and street:
        for j in range(18):
            bar((j+.5)*L/18,.13,h-.38,.26,.23,.115,pale)
            bar((j+.5)*L/18,.11,h-.51,.14,.19,.12,pale)
        bar(m,.16,h-.24,L,.37,.11,pale)
        pane(m,h+1.08,1.02,'79776e',1.31,2)
        for side in (-1,1):
            t=m+side*1.72
            pts=[(t-.33*side,.06,h+.27),(t+.33*side,.06,h+.27),(t-.33*side,.06,h+.91)]
            face(pts[::-side],'475260')
            for a,b in zip(pts,pts[1:]+pts[:1]):rod(a,b,.05,pale,n=5)
    if key in ('edgeZ14','edgeZ18','edgeDru') and street:
        for j in range(int((h-.7)/.16)):
            bar(m,.014,.56+j*.16,L,.029,.012,'a4a19b')
        for side in (-1,1):
            x=m+side*(m-.17)
            rod((x,.22,.22),(x,.22,h),.067,pale)
            rod((x,.22,.22),(x,.52,.11),.069,pale)
    if key in ('edgeFrank21','edgeFrank23') and street:
        for j in range(17):
            bar(.29+.085*(j%2),.052,.6+j*.144,.53+.17*(j%2),.12,.131,'bb8862')
    if key=='edgeBand' and street:
        bar(m,.14,h-.18,L,.27,.25,'ede2c9')
        for j in range(12):bar((j+.5)*L/12,.15,h-.37,.28,.31,.14,'e8d8ba')

def upper(key,t,street,j):
    if key=='edgeDiamond' and street:
        if j==0:
            for z in (1.69,4.59):
                bar(t,.076,z,1.84,.182,1.94,dark)
                pane(t,z,1.35,pale,1.58,2)
                for k in range(8):bar(t+(k-3.5)*.177,.235,z,.017,.024,1.63,'aca695')
    else:pane(t,4.54,1.25,pale,1.48)

def screen(L,rails):
    # Keep a pedestrian opening at three quarters of the facade.
    for x in (-1.68,.17,2.10,L+.38):
        bar(x,3.04,.89,.41,.42,1.9,'cdb668')
        bar(x,3.04,1.88,.5,.5,.09,'a58a51')
        rails.append([x,3.04,.43,.43])
    for a,b in [(-1.68,.17),(.17,2.10)]:
        for j in range(15):bar(a+(j+.5)*(b-a)/15,3.05,.81,.031,.045,1.67,dark)
        for z in (.16,.82,1.61):bar((a+b)/2,3.05,z,b-a,.055,.048,dark)
        rails.append([(a+b)/2,3.05,b-a,.09])
