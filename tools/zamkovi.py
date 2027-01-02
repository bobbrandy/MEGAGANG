"""Замковые переулки. Детали фасадов и участков в локальных координатах."""
from math import pi,cos,sin
from mesh_kit import bar,rod

def walls(key,L,h,i,street):
    pale='ebe3d5'
    m=L/2
    if key in ('zcRed','zcWest'):
        for z,w in ((.56,.16),(h-.34,.11),(h-.15,.19)):
            bar(m,.12,z,L,.29,w,pale if key=='zcRed' else '994e35')
        for x in (.21,L-.21):
            bar(x,.13,h/2,.45,.29,h,'9e462b')
            for j in range(4):bar(x,.19,h-.24-j*.18,.56-j*.06,.38,.12,pale)
        if key=='zcRed' and street:
            for x in (m-.85,m+.85):
                bar(x,.23,1.43,.24,.46,2.38,pale)
                bar(x,.28,2.61,.39,.57,.17,pale)
            for j in range(12):
                def pt(k):
                    a=pi*k/12
                    return (m+.86*cos(a),.28,2.59+1.12*sin(a))
                rod(pt(j),pt(j+1),.15,pale,n=8)
            for j in (-1,0,1):bar(m+j*.38,.08,4.36,.19,.19,.64,'6c3427')
            for x in (L/6,5*L/6):
                for j in range(6):
                    for sign in (-1,1):
                        rod((x-.59,.29,1.25+j*.19-sign*.26),(x+.59,.29,1.25+j*.19+sign*.26),.018,pale,n=5)
    if key=='zcM24':
        bar(m,.082,.28,L,.18,1.14,'827d73')
        bar(m,.105,h-.11,L+.12,.27,.68,'d4d7d4')
        for j in range(int(L*5)):bar(.1+j*.2,.26,h-.11,.037,.046,.68,'abaea9')
    if key in ('zcM26','zcM32'):
        for x in (.31,L-.31):
            for j in range(10):
                bar(x,.098,.63+j*.33,.59,.22,.306,'eee9dd')
        for j in range(3):bar(m,.07+j*.06,h-.43+.15*j,L+.1,.22+j*.073,.14,'e9e3d6')
    if key=='zcM16':
        for j in range(18):bar(m,.017,.56+j*.147,L,.026,.015,'a39e95')
        bar(m,.16,h-.18,L+.2,.26,.15,'f1f0eb')
    if key=='zcM36':bar(m,.1,3.12,L,.23,.17,'dbc9b1')
    if not street:return
    if key=='zcFirst2':heritage(L,h)
    if key=='zcM24':
        # The 2012 photo shows a folded blue entrance canopy under the white fascia.
        t=L*5.5/7
        blue='305f89'
        bar(t,.73,3.71,7.36,1.56,.94,blue)
        for j in range(49):bar(t+(j-24)*.15,1.54,3.71,.045,.072,.91,'41739a')
        for side in (-1,1):
            rod((t+side*2.08,1.85,3.24),(t,1.85,4.68),.077,'d2c8be',n=6)
            rod((t+side*1.93,.19,2.14),(t+side*1.93,1.83,3.24),.049,'9c968a',n=6)
            for j in range(23):
                z=1.44*(1-(j+.5)/23)
                bar(t+side*(j+.5)*2.08/23,1.61,3.24+z/2,.095,.34,z,'353953')
        bar(t,.38,1.43,1.35,.14,2.11,'ad8548')
        bar(t,.48,1.49,1.09,.12,1.83,'35404a')
        for j in range(29):bar(m,.026,.87+j*.106,L,.041,.013,'ce8262')
    if key=='zcBlue':
        for j in range(12):bar(m*1.5,.15+j*.12,2.92-j*.034,2.39,.14,.08,'315c91')
    if key in ('zcMain6','zcThird8','zcFirst10','zcFirst4'):
        for j in range(18):
            bar(.36+.09*(j%2),.045,.58+.128*j,.68+.16*(j%2),.12,.105,'ce9272' if j%3 else '9f6448')
    if key in ('zcSecond4','zcThird10','zcFirst2','zcMain12'):
        bar(m,.16,h-.18,L,.33,.16,pale)
        rod((.27,.25,h-.22),(.27,.25,.35),.069,'817b71',n=8)
        rod((.27,.25,.35),(.27,.62,.18),.069,'817b71',n=8)

def site(key,L,t,areas):
    x=.72 if t>L/2 else L-.72
    length=1.36 if L<9 else 2.12
    areas.append((x,1.61,1.16,length))
    bar(x,1.61,.046,1.16,length,.12,'705943')
    for s in (-1,1):bar(x+.55*s,1.61,.11,.08,length,.22,'aba296')
    for j in range(5):
        bar(x+.13*(-1)**j,1.61+length*(j-2)/5,.24,.61,length*.23,.26+.085*((j+len(key))%4),'566938' if j%2 else '677743')

def heritage(L,h):
    """1-й Замковый, 2/2. Кирпичный пояс и деревянный навес, фото 2015 года."""
    trim='e7e1d3'
    t=L*.9
    for z,b in ((h-.12,.17),(h-.49,.11),(h-.7,.08),(.54,.13)):
        bar(L/2,.095,z,L,.22,b,trim)
    for j in range(105):
        bar((j+.5)*L/105,.16,h-.31,.13,.19,.28,'f1ebde')
    for j in range(6):
        x=.26+(L-.52)*j/5
        bar(x,.13,h*.47,.49,.28,h*.94,trim)
        bar(x,.17,h-.59,.72,.36,.19,'f3eee1')
    for x in (L*.29,L*.61):
        bar(x,-1.62,h+1.08,.64,.64,2.38,'826151')
        bar(x,-1.62,h+2.25,.78,.78,.18,'6f5143')
    for s in (-1,1):
        a,b=t+s*2.39,t+s*1.72
        bar(b,1.67,1.54,.14,.16,3.08,'5a513d')
        rod((a,1.95,2.93),(t,1.95,3.79),.092,'827553',n=6)
        rod((b,1.67,2.41),(t,1.67,3.65),.058,'6c6045',n=6)
        for j in range(22):
            bar(t+s*(j+.5)*2.39/22,.96,3.8-.86*(j+.5)/22,.126,2.08,.09,'575350')
    bar(t,1.91,3.32,.095,.1,.84,'837c68')
