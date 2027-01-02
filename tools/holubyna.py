"""Street elevations at the south end of Holubyna. Rear volumes are estimates."""
from mesh_kit import bar,rod
from square_kit import face
from flats_joinery import pane

def meeting_house(length,depth,wall,cap):
    # Local x runs from the south end of the plot towards the low wing.
    blue='315a8b'
    trim='e1e3df'
    w=10.4
    bar(w/2,-depth/2,5.21,w,depth,3.54,wall)
    for x in (2,5.2,8.4):
        pane(x,5.12,1.51,trim,2.77,2)
        pane(x,1.82,1.48,trim,2.15,2)
        bar(x,.06,3.36,1.72,.13,.48,'bbc2cb')
    for x in (.35,3.71,6.69,10.05):
        bar(x,.22,3.42,.39,.45,6.94,trim)
        bar(x,.25,6.71,.66,.54,.24,trim)
        bar(x,.25,.38,.68,.52,.78,'adafaf')
    for x in (13.7,17.4,21.5):
        pane(x,1.78,3.2,blue,1.67,4)
    for x in (1,3,5,7,9):
        bar(x,-depth-.04,5,1.17,.12,1.86,'51697a')
    for x in (0,w):
        for j in range(4):
            bar(x,-1.7-j*3.2,5.05,.14,1.47,2.05,'546479')
    for a,b,h,rise in ((0,w,6.92,2.24),(w,length,3.41,1.76)):
        for y in (.22,-depth-.22):
            points=[(a,y,h),(b,y,h),(b,-depth/2,h+rise),(a,-depth/2,h+rise)]
            face(points if y<0 else points[::-1],cap)
            bar((a+b)/2,y,h,b-a,.24,.22,cap)
        for x in (a,b):
            face([(x,0,h),(x,-depth/2,h+rise),(x,-depth,h)][::-1 if x==a else 1],wall)
        bar((a+b)/2,-depth/2,h+rise,b-a+.18,.26,.18,cap)
        for x in (a,b):
            for y in (.22,-depth-.22):
                rod((x,y,h),(x,-depth/2,h+rise),.093,cap,n=6)
    for x in (1.42,8.98):
        bar(x,-depth*.55,9.23,.56,.64,1.26,'aba9a4')
        bar(x,-depth*.55,9.89,.71,.83,.13,cap)
    apex=(5.2,.56,9.28)
    face([(2.17,.56,6.83),apex,(8.23,.56,6.83)],trim)
    for x in (2.17,8.23):
        a=(x,.56,6.83)
        face([a,apex,(5.2,-6.8,9.28),(x,-6.8,6.83)][::-1 if x<5 else 1],cap)
        rod(a,apex,.11,cap,n=6)
    face([(4.54,.59,7.92),(5.2,.59,8.58),(5.86,.59,7.92),(5.2,.59,7.26)],'324858')
    bar(5.2,.64,7.92,.055,.06,1.32,trim)
    bar(5.2,.64,7.92,1.32,.06,.055,trim)

def balustrade(span,door,rails,areas):
    for a,b in ((0,door-1.8),(door+1.8,span)):
        n=round((b-a)/2.53)
        w=(b-a)/n
        rails.append([(a+b)/2,8,b-a,.24])
        bar((a+b)/2,8,.33,b-a,.19,.81,'aaa59c')
        for z in (.77,1.46):bar((a+b)/2,8,z,b-a,.27,.12,'c5beb1')
        for k in range(n+1):
            bar(a+k*w,8,.74,.19,.32,1.73,'a8a397')
            if k==n:continue
            for j in range(7):
                t=a+k*w+(j+.5)*w/7
                bar(t,8,1.1,.11,.14,.67,'c7c1b6')
                bar(t,8,1.02,.18,.19,.29,'bfb9ae')
    bar(door,6.53,-.035,2.27,3.8,.09,'a09a90')
    areas.append([door,6.53,2.27,3.8])

def works_wall(i,L,h):
    """Three storeys facing Holubyna. Inner yard openings are provisional."""
    trim='b9bec2'
    frame='72645a'
    bar(L/2,.095,.34,L,.23,1.58,'ab9789')
    bar(L/2,.09,h-.46,L,.26,.12,trim)
    if i!=11:
        n=max(1,round(L/4.55))
        for j in range(n):
            t=L*(j+.5)/n
            for z in (2.54,6.52,10.48):
                if i==10 and z<3:
                    for k in range(3):
                        x=t+(k-1)*1.13
                        bar(x,.13,z,1.12,.19,1.57,'ded9ca')
                        for a,c in ((-.26,'305988'),(0,'bb7542'),(.26,'4f83b6')):
                            bar(x+a,.24,z,.19,.05,.79,c,a*1.6)
                        rod((x,.26,z+.14),(x,.3,z+.14),.125,'cb9036',n=9)
                        for side in (-1,1):
                            rod((x,.27,z-.42),(x+side*.41,.27,z-.15),.049,'3c6b99',n=5)
                        bar(x,.24,z-.55,1.04,.06,.18,'366c99')
                else:pane(t,z,min(2.16,L/n-.35),frame,1.92,3)
        return
    for j in range(6):
        t=15.45+4.05*j
        for z in (2.64,6.56,10.51):
            pane(t,z,2.32,frame,2.22,3)
            bar(t,.25,z-.47,2.25,.04,.05,frame)
    for t in (.46,5.1,10.33,13.43):
        bar(t,.95,6.08,.72,2,12.44,trim)
        bar(t,1,.46,.78,2.06,1.18,'968478')
    for t,w in ((2.78,3.98),(7.7,4.54),(11.87,2.45)):
        bar(t,.87,8.48,w,1.76,8.24,trim)
        for z in (6.2,10.06):
            bar(t,1.78,z,w-.25,.12,2.19,frame)
            n=round(w/.93)
            for k in range(n):
                bar(t+(k+.5-n/2)*(w-.31)/n,1.86,z,(w-.31)/n-.08,.07,2.01,'526675')
        bar(t,1.79,4.52,w,.15,.13,'988171')
    bar(2.78,.11,2.21,4.04,.17,4.42,'2e3437')
    for k in range(19):
        bar(.86+k*.214,.39,2.14,.033,.08,4.24,'7b8083')
    for z in (.25,1.21,3.23,4.21):bar(2.78,.4,z,4.02,.08,.08,'818386')
    for k in range(9):
        x=1.07+k*.425
        for sign in (-1,1):
            rod((x,.45,.43),(x+.19*sign,.45,.91),.018,'899195',n=4)
    bar(7.7,.14,2.49,2.86,.31,2.79,'806f54')
    for x in (7.07,8.33):
        bar(x,.34,2.56,1.17,.12,2.56,'b1a383')
        bar(x,.44,2.97,1.01,.07,1.27,'364851')
        bar(x+(.46 if x<7.7 else -.46),.52,2.19,.049,.12,.21,'544c41')
    for t in (5.66,9.74):
        rod((t,1,2.07),(t,3.49,.95),.051,'403d3a')
        for d,z in ((1,2.07),(3.49,.95)):rod((t,d,z-.95),(t,d,z),.044,'403d3a')

def north_wall(key,i,L,h):
    m=L/2
    if key=='holubCorner':
        bar(m,.12,3.45,L,.27,.15,'d9d3c8')
        for z in (5.02,8.38):
            n=max(1,round(L/3.5))
            for j in range(n):
                pane(L*(j+.5)/n,z,2.04,'6b3b28',2.03,2)
        if i in (2,3):
            bar(m,.41,5.12,L,.85,3.37,'a15d40')
            for j in range(6):
                bar(L*(j+.5)/6,.88,5.16,L/6-.089,.12,2.29,'414d59')
            bar(m,.49,3.39,L+.16,1.11,.2,'e6ddd1')
            for t in (.35,L-.35):
                bar(t,.71,1.57,.29,.29,3.53,'ded7cb')
                bar(t,.71,3.15,.54,.54,.29,'e3dbcd')
    if key=='holub16' and i in (1,3):
        pane(m,h+1.53,1.02,'e8e4d8',1.47,2)
    if key=='holub18':
        if i==3:bar(m,.035,h/2,L,.08,h,'d6b49a')
        for j in range(round(L/.25)):
            bar(.13+.25*j,.12,h-.29,.14,.19,.17,'eaded1')
    if key=='holub22' and i==2:
        for j in range(16):
            z=.51+j*.17
            bar(m,.026,z,L,.028,.019,'938774')
            for k in range(15):
                bar(.11+.51*k+.25*(j%2),.027,z+.08,.024,.029,.15,'a3967e')
        rod((.03,.22,h-.34),(L-.03,.22,h-.34),.043,'c69f53',n=6)
        rod((L-.22,.22,h-.34),(L-.22,.22,.35),.043,'c69f53',n=6)
