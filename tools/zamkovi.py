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
    if key in lane_details:lane_front(key,L,h)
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
    if key in lane_details:lane_site(key,L,t)
    if key in ('zcHall','zcWing'):
        # Weathered grass verge stops short of the entrance.
        for j in range(1,int(L)):
            if abs(j-t)<1.9:continue
            for k in range(3):
                x=j+.23*k
                d=.49+.23*((j+k)%4)
                y=.13+.05*((2*j+k)%4)
                rod((x,d,-.08),(x+.07,d+.03,y),.116,('807342','8d844e','64673b')[(j+k)%3],.014,4)
        return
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

def workshop_bay(key,t,j,w,street):
    from flats_joinery import pane
    if key in ('zcHall','zcWing'):
        # The long south wall alternates blind bays and multi-light sashes.
        stone='e5dfce'
        x=t-w/2+.11
        bar(x,.13,2.1,.28,.32,4.2,stone)
        bar(t,.11,.84,w,.29,.135,'cfc7b7')
        for k in range(3):bar(t,.12+k*.044,3.54+k*.13,w,.29,.102,stone)
        if street:
            # Thin exposed courses and chips in the whitewashed plinth.
            for row in range(6):
                for part in range(3):
                    a=((j*19+row*13+part*7)%29)/29
                    if a>.56:continue
                    u=t-w*.38+(part+.45*a)*w*.29
                    bar(u,.172,.07+row*.126,.235+.065*(row%2),.045,.102,
                        ('b08363','a96c49','c4b099','bba28a')[(row+part+j)%4])
            if key=='zcHall':
                bar(t,.146,.74,w,.21,.084,'986749')
                bar(t,.15,.66,w,.17,.053,'b98e64')
            if j%5==1:
                rod((x,.36,.25),(x,.36,4.27),.066,'6e4536')
                rod((x,.36,.25),(x,.59,.14),.067,'6e4536')
                for level in (.51,2.52,3.8):bar(x,.34,level,.194,.151,.05,'594f46')
        if key=='zcWing' and street and j in (2,3,4,6,7,10,11,13,14,15):
            bar(t,.04,2.2,w-.54,.08,2.42,'e2dece')
        else:
            pane(t,2.19,1.56,'8a8275',2.22,2 if key=='zcHall' else 3)
            if key=='zcHall':
                for offset in (-.39,.39):
                    bar(t+offset,.223,2.19,.018,.036,2.2,'ada598')
                bar(t,.231,2.19,.064,.057,2.28,'ded7c7')
            for k in range(1,5):bar(t,.22,1.08+k*.44,1.56,.04,.038,'cdc4b1')
    elif key in ('zcGarage','zcStore'):
        if not street:
            if key=='zcStore' and j%2==0:pane(t,4.13,2.34,'72706a',.76,4)
            return
        tall=key=='zcStore'
        height=3.78 if tall else 2.49
        width=min(w-.48,4.67 if tall else 3.17)
        bar(t,.12,height/2,width+.22,.26,height+.19,'383b39')
        bar(t,.28,height/2,width,.12,height,'6b7976' if tall else ('76534a','654643','666e64')[j%3])
        if tall:
            for n in range(1,12):bar(t,.36,n*height/12,width,.055,.042,'424945')
        else:
            bar(t,.36,1.26,.068,.07,2.49,'3f3836')
            for side in (-1,1):
                for z in (.48,2.04):bar(t+side*(width/2-.16),.36,z,.33,.06,.098,'41403e')
        bar(t,.41,height+.23,width+.26,.91,.12,'646660')
    elif key=='zcBrick':
        pane(t,1.74,1.42,'ebe4d4',1.72,2)
        for side in (-1,1):
            for k in range(-4,5):
                c=.26*k
                a=max(-.68,(-.84-c)/.99)
                b=min(.68,(.84-c)/.99)
                rod((t+side*a,.26,1.74+c+a*.99),(t+side*b,.26,1.74+c+b*.99),.019,'b5b4aa',n=5)

def court_bay(key,t,j,w,i,street):
    from flats_joinery import pane
    if key in ('zcY130','zcY133','zcY134','zcY136','zcY143','zcY146','zcY148','zcY151'):
        if not street:return
        if key=='zcY136':
            bar(t,.08,2.21,.82,.16,.56,'443e37')
            for n in range(5):bar(t,.185,2.01+n*.096,.83,.08,.048,'868178')
        elif key in ('zcY133','zcY143','zcY146','zcY148') and w>3:
            bar(t,.12,1.24,w-.36,.23,2.57,'4c4540')
            for s in (-1,1):
                bar(t+s*(w-.61)/4,.26,1.23,(w-.66)/2,.12,2.41,'775343' if key=='zcY143' else '5d6963')
                bar(t+s*.145,.37,1.22,.06,.12,.26,'c1bbb0')
        elif key=='zcY134':
            pane(t,1.52,1.05,'dedad2',1.22,2)
        else:
            pane(t,2.11,min(w-.38,1.27),'675f54',.55,2)
        return
    if key=='zcY131' and i==0:
        for n in range(16):bar(t,.016,.54+n*.146,w,.029,.016,'784b39')
        return
    frame={'zcY127':'567eae','zcY128':'e3e1d7','zcY150':'784a30','zcY149':'654338'}.get(key,'ddd6c9')
    pane(t,1.66,min(1.46,w-.32),frame,1.56,3 if key=='zcY127' else 2)
    if street:
        bar(t,.15,.82,1.64,.35,.095,'d0c8b7')
        if key in ('zcY127','zcY150'):
            bar(t,.12,2.57,1.72,.23,.145,'ebe1ca')

def boulevard(key,L,h,i):
    from flats_joinery import pane
    m=L/2
    if key=='zcCurve':
        metal='8e979e'
        for z in (3.32,6.44,9.58):
            bar(m,.12,z,L,.29,.26,metal)
        n=max(1,round(L/1.53))
        for j in range(n):
            t=(j+.5)*L/n
            bar(t,.05,h/2,.045,.12,h,'747e85')
            if i in (0,1,2,3,4,5):
                bar(t,.115,7.99,L/n-.065,.19,2.84,'39545d')
                bar(t,.22,8.69,L/n,.09,.063,'c1cbca')
            if i==7 and j%4==1:
                for k in range(10):bar(t,.13,4.18+k*.085,1.23,.17,.061,'485053')
        if i!=7:
            for j in range(max(1,round(L/3.5))):
                pane((j+.5)*L/max(1,round(L/3.5)),4.97,1.48,'707a80',1.88)
        bar(m,.08,h-.11,L,.25,.58,'cdd1ce')
    if key=='zcWall':
        for j in range(22):bar(m,.022,.47+.113*j,L,.04,.013,'c6a18b')
        for x in (.18,L-.18):bar(x,.09,1.48,.33,.2,3.05,'a46d4a')
        bar(m,.04,h,L+.06,.34,.19,'695f55')
    if key=='zcCorner':
        bar(m,.1,h-.24,L,.32,.23,'cec6b6')
        bar(m,.06,3.12,L,.18,.11,'b3a38d')
        if i==0:
            for t in (L*.17,L*.69):
                bar(t,-1.47,h+1.28,.56,.59,2.63,'ad9173')
                bar(t,-1.47,h+2.55,.68,.71,.12,'746250')
    if key=='zcShop' and i in (2,3):
        bar(m,.18,3.24,L,.42,.46,'934937')
        bar(m,.24,3.55,L,.59,.11,'ece0c8')
    if key=='zcBack':
        for j in range(14):bar(m,.019,.55+j*.18,L,.037,.018,'ba9d7e')

# Street observations by lot. Depths, materials and back yards are estimates.
lane_details={
    'zcY134':('496742','d4d7cf'),'zcSecond2':('814933','d9d4c7'),
    'zcSecond4':('436960','f1eee5'),'zcRed':('984f3c','ece6d8'),
    'zcWest':('815943','e3dac7'),'zcBlue':('335887','e3ded3'),
    'zcMain4':('737568','efe4c8'),'zcMain6':('99715b','b68869'),
    'zcThird8':('56715a','bc8665'),'zcThird10':('69717a','e7e4dc'),
    'zcMain12':('939592','e3dfd1'),'zcGarage':('61534c','bfaa8e'),
    'zcBrick':('784c38','be896f'),'zcAnnex':('536653','eae5da'),
    'zcM24':('416996','dbd9cd')
}

def lane_front(key,L,h):
    trim,light=lane_details[key]
    if key in ('zcSecond2','zcY134','zcBlue','zcBrick'):
        # Raised service pipe and brackets.
        rod((.14,.36,h-.47),(L-.15,.36,h-.47),.043,'b69042' if key!='zcBrick' else '825440')
        rod((.19,.36,h-.47),(.19,.36,.48),.045,'a78945')
        for j in range(int(L/2)):
            bar(.4+2*j,.22,h-.47,.055,.34,.15,'665f59')
    if key in ('zcWest','zcMain4','zcMain6','zcThird8','zcThird10'):
        for t in ((L*.24,L*.71) if key=='zcWest' else (L*.34,)):
            bar(t,-1.37,h+.51,.68,.77,2.4,light)
            for k in range(3):bar(t,-1.37,h+1.54+k*.115,.73+.05*k,.81+.05*k,.1,trim)
            rod((t,-1.37,h+1.83),(t,-1.37,h+2.35),.12,'64605d')
            rod((t,-1.37,h+2.35),(t,-1.37,h+2.51),.26,'464442',.02,6)
    if key=='zcRed':
        m=L/2
        for sign in (-1,1):
            bar(m+sign*1.04,.28,1.31,.27,.39,2.56,'ac4b31')
            for k in range(5):
                bar(m+sign*(.82+.125*k),.26,3.55-.115*k,.15,.29,.21,light)
        for k in range(3):
            bar(m+(k-1)*.39,.244,4.36,.129,.19,.53,'69362b')
            bar(m+(k-1)*.39,.267,4.02,.198,.22,.11,light)
        bar(m,.39,1.56,1.44,.095,2.33,'443930')
        bar(m,.46,2.79,1.37,.094,.72,'3c4748')
        for s in (-1,1):
            rod((m,.54,2.45),(m+s*.61,.54,3.1),.029,light)
            for k in range(3):
                bar(m+s*(.64+.24*k),.24,4.52,.144,.24,.46,'f0d7b6')
            for k in range(4):bar(m+s*L/3+(k-1.5)*.32,.19,.64,.18,.1,.19,'823721')
        bar(m,.52,1.76,.055,.08,2.71,trim)
        bar(m-1.46,.2,2.15,.62,.18,.51,'4c5354')
        rod((m,.23,3.92),(m,.49,3.92),.121,'f1eee0')
    if key=='zcWest':
        for t in (.53,L-.52):
            rod((t,.35,.29),(t,.35,h),.063,'665747')
            for z in (.6,2.3,4):bar(t,.24,z,.19,.27,.046,'594d45')
    if key=='zcBlue':
        for s in (-1,1):
            rod((L*.75+s*1.13,.14,2.07),(L*.75+s*1.13,1.5,2.53),.046,trim)
        bar(L*.75,1.53,2.48,2.44,.12,.19,'25477a')
    if key in ('zcY134','zcSecond2'):
        # Short staggered courses of pale facing brick. Keep the door and sashes clear.
        for k in range(17):
            z=.18+k*.159
            for j in range(3):
                x=(j+.5)*L/3
                gap=.86 if j==1 else (.68 if key=='zcY134' else .85)
                for side in (-1,1):
                    w=L/6-gap
                    u=x+side*(gap+w/2)
                    bar(u,.028,z,w,.049,.014,'999a95')
                    for n in range(2):
                        bar(u+(.32*n-.22+.12*(k%2)),.029,z+.078,.012,.048,.144,'a7a7a1')
    if key in ('zcMain4','zcMain6','zcThird8','zcBrick'):
        for j in range(int(L*2)):
            for k in range(3):
                bar(.16+j*.49+.11*(k%2),.063,.31+.112*k,.43,.112,.094,light if j%3 else trim)
    if key=='zcThird10':
        for j in range(12):
            rod((L*.64,-.91,h+.19*j),(L*.64,-.91,h+.19*j+.18),.18,'b8bdbe',n=10)
        rod((L*.64,-.91,h+2.26),(L*.64,-.91,h+2.37),.28,'585852',.04)
    if key in ('zcMain12','zcAnnex','zcSecond4'):
        bar(L/2,.165,.29,L,.21,.56,'9a958a' if key!='zcSecond4' else 'd8d6ca')
        for j in range(int(L/.72)):bar(.35+j*.72,.278,.27,.018,.024,.52,'786f64')
    if key=='zcGarage':
        for j in range(12):
            bar((j+.5)*L/12,.23,2.81,.38,.16,.13,'e0d9c8')
            bar((j+.5)*L/12,.32,2.88,.45,.25,.053,'544c47')
    if key=='zcM24':
        t=L*.54
        bar(t,.43,2.67,.97,.62,.64,'d5d4cb')
        rod((t-.18,.75,2.67),(t-.18,.79,2.67),.237,'716f66',n=12)
        for k in range(6):bar(t+.27,.76,2.49+.071*k,.25,.043,.018,'87847e')
        for j in range(int(L/.52)):bar(.19+j*.52,.184,.29,.024,.036,.51,'625e58')

def lane_site(key,L,t):
    trim,light=lane_details[key]
    # A strip drain at the threshold. Keep the existing walk and gate widths.
    for k in range(12):
        bar(t+(k-5.5)*.105,2.04,.057,.079,.263,.03,'645e55')
    for s in (-1,1):
        bar(t,2.04+s*.142,.056,1.34,.036,.046,trim)
    if key in ('zcMain4','zcMain6','zcThird8','zcMain12','zcAnnex'):
        for a,b in ((0,t-1.42),(t+1.42,L)):
            if b-a<.3:continue
            for j in range(5):bar((a+b)/2,3.203,.35+j*.27,b-a,.074,.223,'aaa69f' if key!='zcAnnex' else trim)
            for u in (a,b):
                bar(u,3.1,1.86,.26,.29,.13,light)
                rod((u,3.1,1.93),(u,3.1,2.07),.215,trim,.03,4)
    if key in ('zcSecond4','zcSecond2','zcY134','zcBlue'):
        x=.72 if t>L/2 else L-.72
        for j in range(4):
            u=x-.45+j*.3
            bar(u,2.61,.48,.28,.072,.91,trim)
            if key in ('zcSecond4','zcSecond2'):
                for k in range(12):
                    def pt(i):return (u+.144*cos(i*pi/6),2.61,1.08+.132*sin(i*pi/6))
                    rod(pt(k),pt(k+1),.015,light,n=4)
        for y in (.12,.93,1.22):bar(x,2.61,y,1.21,.081,.05,trim)
        for u in (x-.59,x+.59):bar(u,2.61,.61,.062,.086,1.29,trim)


def steel_gate(m):
    frame='464c50'
    bar(m,.09,1.38,3.56,.19,2.76,frame)
    for s in (-1,1):
        x=m+s*.86
        bar(x,.21,1.35,1.69,.105,2.63,'84888a')
        for z in (.38,2.29):
            bar(m+s*1.52,.29,z,.45,.06,.092,frame)
            rod((m+s*1.71,.32,z-.11),(m+s*1.71,.32,z+.11),.04,frame)
        bar(m+s*.06,.28,1.35,.052,.054,2.61,frame)
    bar(m,.345,1.19,.79,.07,.07,'35393b')
    for x in (m-.22,m+.22):
        bar(x,.36,1.19,.065,.09,.19,'656362')
