"""Котляревского. Уличные детали по панорамам, расположение во дворах оценочное."""
from math import cos,sin,pi
from mesh_kit import bar,rod
from square_kit import face
from flats_joinery import pane

def walls(key,L,street,i):
    m=L/2
    if key=='kot42':
        bar(m,.05,.13,L,.15,.65,'524e4b')
        if street:
            bar(L*.75,.04,2.0,L*.5,.08,3.14,'e4e0d5')
            bar(L*.59,.78,3.02,3.6,1.58,.15,'475b7a')
            bar(L*.59,.18,3.29,2.8,.12,.33,'355483')
        if i==1:
            bar(m,.16,4.29,.83,.68,2.68,'af6b45')
            bar(m,.16,5.63,1.07,.84,.13,'474343')
    if key in ('kot31','kot54'):
        for j in range(38):
            bar(m,.014,.39+.154*j,L,.019,.011,'b9b9b4' if key=='kot31' else 'cd855d')
        for t in (L*.24,L*.75):
            pane(t,4.83,1.37 if key=='kot54' else .96,'504f4c',1.51)
        if key=='kot31':
            bar(m,.082,.39,L,.17,.48,'99928c')
            for t in (L*.16,L*.46,L*.8):bar(t,.21,.38,.72,.07,.29,'393b3e')
    if key=='kotFriend':
        for k in range(int(L/.15)):
            bar(.06+.15*k,.021,1.78,.054,.047,2.91,'879199')
        bar(m,.15,3.14,L+.32,.37,.22,'952e38')
    if key=='kot50' and street:
        arch(m)
    if key in ('kot29','kot33','kot52') and street:
        pane(m,4.09,.75,'544c44',.98)
        bar(m,.12,3.13,L+.06,.21,.12,'907965' if key=='kot29' else 'ddd6c9')
    if key=='kot56':
        rod((.61,.12,2.78),(.61,.12,5.11),.108,'999688',n=8)
        bar(.61,.12,5.17,.29,.29,.13,'424340')
    if key=='kot58' and i==3:
        bar(m,.4,2.88,L+.19,.95,.16,'605d59')
    if key in ('kot44','kot46','kot48','kot52a'):
        for t in (.16,L-.16):
            bar(t,.08,1.67,.31,.16,2.96,'ece5d7' if key!='kot52a' else '955f46')
    if key=='kot17':
        for t in (L*.27,L*.73):pane(t,4.62,1.36,'51565a',1.78)
        bar(m,.12,3.17,L,.23,.14,'b9b8b2')
    if key in ('kot23','kot17a','kot23a'):
        for j in range(19):bar(m,.013,.44+.155*j,L,.019,.012,'db9d7c')
        for j in range(int(L/.32)):bar(.15+j*.32,.09,3.21,.15,.18,.19,'9e523d')
    if key=='kot24':
        for t in (.23,L-.23):bar(t,.07,1.64,.46,.17,3.24,'416ac5')
        bar(m,.08,3.04,L,.19,.16,'305ab6')
    if key=='kot25lane' and street:
        for j in range(int(L/.16)):bar(.08+j*.16,.024,1.51,.035,.06,2.89,'75999a')
    if key=='kot17a' and street:landing(m)
    if key=='kot23' and street:
        pane(m,5.05,1.3,'4c4542',1.82)
        for t in (m-.9,m+.9):bar(t,.11,4.34,.19,.21,2.39,'6e6564')
    if key=='kot21' and street:bar(m,.12,4.12,.54,.27,.87,'494749')
    if key=='kot19' and street:
        bar(m,.09,2.93,L,.22,.11,'b7b7ae')
        for j in range(int(L/.28)):bar(.14+j*.28,.08,2.8,.14,.17,.14,'cccac4')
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
    if key in ('kot50','kot31'):
        for t in (.19,L-.19,door-1.42,door+1.42):
            bar(t,3.1,1.04,.47,.45,2.13,'b85b38' if key=='kot50' else 'dadbd6')
            bar(t,3.1,2.15,.59,.56,.14,'3e504d')
            if key=='kot50':
                for j in range(7):
                    z=(j-3)*.06
                    rod((t,3.1,2.39+z),(t,3.1,2.45+z),(.046-z*z)**.5,'f4f3e7',n=10)
    if key=='kot17a':
        rails.append([L/2-2.67,1.14,3.68,1.26])
    if key=='kot19':
        for a,b in [(0,door-1.42),(door+1.42,L)]:
            n=max(1,round((b-a)/1.94))
            w=(b-a)/n
            rails.append([(a+b)/2,3.1,b-a,.16])
            for j in range(n):
                t=a+w*(j+.5)
                bar(t,3.1,.72,w,.15,1.62,'adb3b6')
                for k in range(11):
                    bar(t+(k-5)*w/11,3.1,1.48+.2*sin(pi*k/10),w/11,.18,.36,'c1c7ce')
                for z in (.38,.77,1.15):bar(t,3.2,z,w,.06,.052,'929999')
                bar(t-w/2,3.1,.86,.17,.26,1.91,'d3d5d4')
    end={'kot30':10.35,'kot32':9.95,'kot34':7.95,'kot36':4.68,'kot40':4.68,'kot50':9.65,'kot48':6.35,'kot52':13.75,'kot33':12.05,'kot29':7.35,'kotFriend':7.05,'kot24':7.4,'kot23':5.07,'kot17a':5.3}.get(key,4.68)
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
    if key in ('kot30','kot23','kot23a'):
        for t in (.18,L-.18,door-1.55,door+1.55):
            bar(t,3.1,1.03,.39,.39,2.19,'b39682')
            bar(t,3.1,2.17,.48,.48,.14,'786357')

def double_gate(L):
    t=L/3
    bar(t,.1,1.32,L*.57,.21,2.76,'544c44')
    for s in (-1,1):
        x=t+s*L*.136
        bar(x,.22,1.27,L*.266,.08,2.57,'959a99')
        bar(x,.28,1.28,L*.26,.03,.046,'717272')
        bar(t+s*.15,.31,1.17,.064,.08,.28,'343937')

def landing(m):
    # Exterior metal stair to the attic. The lower flight is a solid obstacle.
    c='405b47'
    bar(m,.81,3.33,3.14,1.62,.16,c)
    bar(m,.79,5.77,3.37,1.77,.12,'444844')
    bar(m,.12,4.44,1.55,.25,2.21,'e1dfd4')
    for x in (m-.44,m+.44):bar(x,.26,4.65,.68,.052,1.46,'475b65')
    for x in (m-1.49,m+1.49):bar(x,1.53,4.54,.069,.069,2.44,c)
    for k in range(15):bar(m-1.47+k*.21,1.58,3.91,.039,.038,1.02,c)
    bar(m,1.58,4.41,3.09,.064,.068,c)
    for j in range(15):
        x=m-4.39+j*.196
        z=.22+j*.218
        bar(x,1.14,z,.23,1.03,.06,c)
        if j%3==0:bar(x,1.64,z+.48,.039,.04,1,c)
    for y in (.63,1.64):rod((m-4.49,y,.08),(m-1.46,y,3.31),.074,c,n=5)
    rod((m-4.46,1.64,1.14),(m-1.48,1.64,4.35),.036,c,n=5)

def long_window(t,grille):
    pane(t,1.76,1.38,'e8e4de',2.12)
    bar(t,.24,2.24,1.44,.064,.071,'eeece2')
    if grille:
        for j in range(8):bar(t-.65+j*.185,.31,1.77,.028,.029,2.19,'606468')
        for z in (.87,1.73,2.58):bar(t,.31,z,1.44,.036,.032,'595d60')

def arch(m):
    bar(m,.09,4.75,2.16,.19,2.69,'384252')
    bar(m,.21,3.91,2.13,.14,1.02,'857164')
    for j in range(18):
        def pt(k):return m+1.08*cos(pi*k/18),.18,6.07+1.08*sin(pi*k/18)
        face([(m,.18,6.05),pt(j+1),pt(j)],'617787')
        rod(pt(j),pt(j+1),.072,'edece8',n=5)
    for dx in (-1.08,0,1.08):
        bar(m+dx,.23,5.23+(.51 if dx==0 else 0),.086,.092,2.77 if dx==0 else 1.77,'f6eee6')
    bar(m,.24,4.42,2.35,.17,.13,'4d4843')
