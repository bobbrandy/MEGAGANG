"""Street joinery, garden structures and fences near the south edge of sector 0/0."""
from math import sin,cos,pi
from mesh_kit import bar,rod
from square_kit import face
from flats_joinery import pane

def walls(key,i,L,h,street):
    m=L/2
    if key in ('nadr50','nadr52'):
        for t in (.23,L-.23):
            for row in range(10):
                bar(t,.08,.19+row*.31,.58 if row%2 else .46,.17,.29,'f6eee1')
        bar(m,.11,h-.23,L,.22,.16,'ede4d9')
        for j in range(int(L/.29)):
            bar(.15+j*.29,.12,h-.39,.14,.18,.17,'f0d7c0')
        if not street and key=='nadr52' and i==0:
            rod((L*.63,.24,2.4),(L*.63,.24,h+1.16),.097,'9e9a93')
            bar(L*.63,.24,h+1.18,.32,.32,.08,'555354')
    if key=='nadr38':
        for t in (.26,L-.26):
            for j in range(8):
                bar(t,.07,.39+j*.34,.53,.15,.29,'d3dfeb' if j%2 else 'f1f0eb')
        bar(m,.09,h-.14,L,.19,.12,'4a7fa2')
    if key=='nadr48':
        for row in range(16):
            bar(m,.06,.37+row*.185,L,.065,.016,'c3c4b8')
    if key=='frank37':
        bar(m,.12,h-.23,L+.24,.32,.19,'f7f3e7')
        if street:
            # Glazed upper bay above the recessed entrance.
            bar(m,.7,3.24,3.62,1.52,.23,'c9c6bb')
            bar(m,.69,4.52,3.45,1.34,2.38,'51616d')
            for j in range(6):bar(m-1.72+j*.688,1.38,4.52,.074,.1,2.4,'e7e8e4')
            for z in (3.4,4.61,5.63):bar(m,1.38,z,3.54,.12,.08,'ededeb')
            for t in (m-1.74,m+1.74):
                for b in (.1,.69,1.35):bar(t,b,4.51,.08,.08,2.34,'ecece4')
                bar(t,.7,4.61,.08,1.37,.08,'ecece4')
            bar(m,.71,5.97,3.89,1.71,.56,'903933')
            bar(m,.72,5.7,3.98,1.78,.09,'faf7ec')
        else:
            for t in (m-1.31,m+1.31):pane(t,4.61,1.1,'f6f5eb',1.72)
    if key=='nadr39':
        for j in range(21):bar(m,.013,.46+j*.14,L,.014,.013,'dfbc9e')
        if street:pane(m,4.58,1.22,'e9e3da',1.37)
    if key=='nadr41' and street:
        bar(m,.35,2.91,L+.22,.86,.12,'435461')
        for t in (.26,L-.26):bar(t,.72,1.43,.09,.09,2.97,'eee5db')
    if key=='frank6':
        bar(m,.04,4.33,L,.09,2.38,'dedbd4')
        if not street or i==3:
            for t in (L*.23,L*.74):pane(t,4.34,1.22,'e4e6e5',1.31)
    if key=='nadr46':
        bar(m,.16,3.44,L+.12,.29,.21,'f1ebdc')
        for k in range(3):pane(L*(k+.5)/3,4.85,1.25,'e8e5dd',1.47)
    if key=='frank19':
        for k in range(round(L/.39)):
            bar(.2+.39*k,.13,h-.32,.17,.22,.21,'a16c51')
        if i==0:
            rod((1.41,.2,.1),(1.41,.2,h+1.6),.102,'866d5e')
            bar(1.41,.2,h+1.6,.33,.31,.095,'524e46')
    if key=='frank19' and i==1:
        apex=(m,.21,h+2.42)
        for side in (-1,1):
            a=(m+.51*L*side,.21,h-.03)
            face([a,apex,(m,-4.8,h+2.42),(a[0],-4.8,h-.03)][::side],'54524e')
            rod(a,apex,.074,'4b443d')
        face([(0,.17,h-.19),(m,.17,h+2.42),(L,.17,h-.19)],'bb886a')
        bar(m,.22,h+.86,1.08,.16,1.27,'806450')
        for side in (-1,1):bar(m+.24*side,.33,h+.86,.41,.08,1.14,'4a5b67')
    if not street:return
    if key in ('nadr44','frank1'):
        for j in range(19):
            bar(m,.024,.48+j*.147,L,.038,.018,'bdaf96')
        bar(m,.16,h-.18,L+.2,.36,.15,'f6efdb')
        for t in (.19,L-.19):rod((t,.29,.12),(t,.29,h-.21),.056,'ebe6d9')
    if key=='frank4':
        bar(L*.81,.017,h/2,.38*L,.042,h,'bf8579')
        rod((L*.41,.26,.23),(L*.41,.26,h-.27),.036,'caa343')
    if key in ('nadr42','nadr40','frank2','frank8'):
        color={'nadr42':'e8e5dd','nadr40':'b2533d','frank2':'eee9df','frank8':'b3c5d6'}[key]
        for x in (.29,L-.29):
            for j in range(10):bar(x,.118,.24+j*.32,.56,.196,.294,color)
        for k in range(round(L/.21)):bar(.1+.21*k,.13,h-.23,.124,.22,.154,color)
    if key=='frank19':
        for j in range(20):bar(m,.026,.55+j*.14,L,.038,.015,'956755')
    if key=='lane1':
        bar(m,.13,h-.14,L,.28,.14,'b09e8a')
        for x in (.26,L-.26):bar(x,.11,h/2,.3,.22,h,'c8b9ac')

def window(key,t,j):
    colors={'nadr38':'5083a6','frank8':'8baacf','frank4':'4680ab' if j==3 else '655745',
            'frank19':'6291a4','nadr42':'e0d9ce','frank2':'55473b','lane3':'7d695b'}
    color=colors.get(key,'e9e9df')
    if key=='frank8' and j==0:
        bar(t,.13,1.18,2.42,.24,2.47,'375142')
        bar(t,.28,1.12,.038,.06,2.26,'252f2c')
        for z in (.3,2):bar(t,.28,z,2.28,.05,.058,'293a33')
        return
    w=2.06 if key in ('nadr44','nadr48') and j==0 else 1.08 if key in ('frank8','frank2','nadr42') else 1.37
    pane(t,1.69,w,color,1.55,3 if w>1.5 else 2)
    if key in ('frank8','frank19','nadr42'):
        bar(t,.2,2.56,w+.41,.16,.18,color)
        for s in (-1,1):
            bar(t+s*(w/2+.11),.19,2.44,.152,.153,.37,color)
        if key=='frank8':
            for dx in (-.43,0,.43):
                face([(t+dx-.16,.11,.73),(t+dx+.16,.11,.73),(t+dx,.11,.43)],color)
        if key=='nadr42':
            for k in range(6):bar(t-.45+.18*k,.31,1.69,.024,.037,1.51,'4f5553')

def site(key,L,door,rails,areas):
    if key=='nadr46':
        # The listing confirms ancillary buildings but gives no footprint.
        t=L+2.35
        rails.append([t,-1.7,3.36,3.7])
        bar(t,-1.7,1.05,3.36,3.7,2.48,'978066')
        bar(t,-1.7,2.37,3.74,4.01,.19,'516351')
        bar(t,.21,1.03,1.14,.18,2.14,'5d5344')
        bar(t+1.01,.21,1.49,.62,.18,.61,'43515a')
        bar(t,.85,-.06,1.44,1.52,.13,'afa797')
        areas.append([t,.85,1.44,1.52])
    if key in ('nadr44','nadr48'):
        for a,b in ((L/3+.16 if key=='frank8' else 0,door-1.42),(door+1.42,L)):
            if b-a<.4:continue
            for x in (a,b):
                bar(x,3.1,.94,.39,.39,2.15,'b46e49')
                bar(x,3.1,2.05,.51,.5,.13,'756655')
            n=round((b-a)/.33)
            for k in range(n):
                t=a+(k+.5)*(b-a)/n
                for j in range(8):
                    def pt(i):return t+.128*cos(i*pi/4),3.12,1.71+.21*sin(i*pi/4)
                    rod(pt(j),pt(j+1),.018,'573930',n=4)
    if key=='frank8':
        areas.append([L/6,2.1,L/3,4.2])
        bar(L/6,2.1,-.051,L/3,4.2,.119,'938d85')
    if key in ('frank8','frank4','nadr38'):
        for a,b in ((L/3+.16 if key=='frank8' else 0,door-1.42),(door+1.42,L)):
            if b-a<.36:continue
            width=b-a
            bar((a+b)/2,3.1,.29,width,.17,.82,'aaa59d')
            for z in (.69,1.39):bar((a+b)/2,3.1,z,width,.24,.14,'c0bdb4')
            n=round(width/.29)
            for j in range(n):
                x=a+(j+.5)*width/n
                bar(x,3.1,1.02,.108,.13,.61,'b9b8ad')
                bar(x,3.1,.94,.151,.17,.19,'c6c1b6')
            rails.append([(a+b)/2,3.1,width,.22])
