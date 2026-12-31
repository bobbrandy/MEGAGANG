"""Small projecting balconies for five-floor blocks and the brick house on Oleksandriiskyi 64.
Reference https://domik.ua/images/orig/full/000061388d7d5da5c29a
"""
from mesh_kit import bar,save,rod

def modules(plane,window):
    for series,wall in enumerate(['a45740','cebf9e','c6bdb0','d9cebb']):
        for k in range(6):
            plane(0,.034,0,3.4,3,wall)
            if series==0:
                bar(0,.096,.3,3.4,.07,.055,'a7824f')
            if k==5:
                plane(0,.07,0,3.28,2.78,'cebc96' if series==0 else '908779')
                bar(0,.12,1.22,1.41,.2,2.44,'493329' if series==0 else '38474b')
                plane(0,.239,.14,1.16,2.15,'604237' if series==0 else '46565f')
                bar(.48,.28,1.09,.054,.06,.37,'c1a380')
                plane(1.09,.12,1.87,.53,.34,'205443')
                bar(0,.73,2.58,2.91,1.74,.13,'575953')
                for s in (-1,1):
                    bar(s*1.28,1.44,1.26,.072,.077,2.55,'524339')
                    bar(s*1.22,1.86,.71,.043,1.31,.048,'594d44')
                    bar(s*1.22,2.48,.06,.048,.048,1.34,'594d44')
                for t in range(4):
                    bar(0,1.04+t*.39,-.84-t*.082,2.54,.64,1.78-t*.164,'989080')
            elif k==4:
                window(.115,.28,1.33,1.9,2,2)
            else:
                window(.109,.79,1.62 if k!=1 else 1.94,1.62,3 if k==1 else 2,2 if k==0 else 0)
                if k in (2,3):
                    bar(0,.68,.095,2.94,1.42,.19,'877b71')
                    for s in (-1,1):
                        bar(1.4*s,.73,.66,.06,1.27,.95,'6c5447' if k==2 else 'bcb4a7')
                    if k==2:
                        for t in range(-7,8):
                            bar(.194*t,1.342,.68,.038,.051,.99,'59463d')
                        for z in (.25,1.12):
                            bar(0,1.35,z,2.89,.083,.073,'493a34')
                    else:
                        bar(0,1.29,.65,2.86,.1,.97,'ebe6dd' if series!=1 else 'a7b3b0')
                        window(1.25,1.12,2.85,1.79,4,0)
                        for s in (-1,1):
                            bar(1.4*s,.73,2.02,.06,1.18,1.79,'698796')
                        bar(0,.66,2.949,2.98,1.45,.094,'67635c')
            save('lr'+str(series)+str(k))
    # Narrow returns and continuous vertical strips on taller blocks.
    for k,finish in enumerate(('cdbb9e','c6bdb0','d9cebb')):
        for style in ('W','B'):
            plane(0,.04,0,3.4,3,finish)
            if style=='W':
                window(.115,.79,1.97,1.59,3,k)
                bar(-1.53,.1,1.5,.23,.17,3,'b59480' if k!=1 else 'a0aaa7')
            else:
                bar(0,.48,.08,3.36,1.02,.16,'777371')
                bar(0,.93,.62,3.25,.13,.98,('b98b78','8da5a9','b6aba0')[k])
                for sign in (-1,1):
                    bar(sign*1.59,.48,1.56,.16,1.01,2.88,finish)
                window(.878,1.13,3.01,1.76,4,k)
                bar(0,.46,2.945,3.37,1.05,.11,'8a847a')
            save('lr'+style+str(k))
    for k in range(2):
        plane(0,.045,0,3.4,.52,'a45740' if not k else 'beb6a8')
        bar(0,.13,.48,3.4,.36,.13,'554e45')
        if not k:
            for j in range(10):
                bar(-1.53+.34*j,.095,.25,.17,.14,.19,'c78862')
        save('lrP'+str(k))

    # Haiok 219. Light brick, blue base, open rails and metal balcony skirts.
    # SETAM lot 543114, images 6708, 2917 and 4100.
    for k in range(8):
        plane(0,.035,0,3.4,3,'cebf9e')
        if k==5:
            bar(0,.65,2.52,3.2,1.52,.17,'a09c91')
            for side in (-1,1):
                bar(1.46*side,.61,1.21,.23,1.18,2.47,'cebf9e')
                bar(1.46*side,.61,.41,.25,1.22,.84,'708897')
            bar(0,.16,1.11,1.85,.22,2.24,'284d44')
            bar(.42,.28,1.09,.025,.02,2.15,'1d302d')
            bar(.28,.31,1.1,.04,.05,.33,'a2aaa0')
            plane(1.1,.12,1.77,.34,.25,'31587a')
            for t in range(3):
                bar(0,1.05+t*.36,-.61-t*.08,2.72,.69,1.23-t*.16,'908d87')
        elif k==4:
            window(.095,.23,1.26,1.58,2,2)
            bar(-1.06,.14,1.5,.095,.1,3,'8c8881')
        else:
            window(.1,.77,1.65 if k!=1 else 2.08,1.58,2 if k!=1 else 3,k%3)
            if k in (2,3,6,7):
                bar(0,.58,.06,2.87,1.2,.15,'847c70')
                for side in (-1,1):
                    bar(side*1.39,.6,.62,.055,1.1,1.02,'74685b')
                if k==2:
                    for side in (-1,1):
                        bar(side*1.39,.6,1.16,.045,1.12,.06,'4d4a47')
                    for j in range(-8,9):
                        bar(j*.169,1.145,.64,.025,.04,1.06,'4d4a47')
                    bar(0,1.15,1.16,2.85,.065,.064,'4d4a47')
                else:
                    skirt={3:'e9e9e0',6:'987e65',7:'8d969b'}[k]
                    bar(0,1.135,.66,2.85,.09,1.12,skirt)
                    window(1.14,1.2,2.84,1.71,4,2 if k==6 else 0)
                    for side in (-1,1):
                        bar(side*1.39,.61,2.03,.055,1.03,1.66,'526b7a')
                    bar(0,.62,2.94,2.93,1.29,.115,'726e68')
            if k==7:
                bar(0,.89,-.21,.78,.37,.45,'d7d3c9')
                rod((0,1.08,-.21),(0,1.12,-.21),.166,'666768',n=10)
        save('lrH'+str(k))
    for k in range(2):
        bar(0,.09,.26,3.4,.28,.52,'cebf9e')
        bar(0,.09,.55,3.4,.43,.09,'5f6364')
        if k:
            bar(0,-1.92,.83,2.72,1.16,1.72,'cebf9e')
            bar(0,-1.92,1.72,2.89,1.32,.12,'66594b')
            for j in range(-2,3):
                plane(j*.48,-1.325,1.09,.31,.32,'424445')
        save('lrV'+str(k))

    # Pavlichenko 8. Dark brick base, pale repaired bays, blue balcony cladding.
    for k in range(7):
        plane(0,.034,0,3.4,3,'d5cdba' if k==1 else 'a45740')
        if k==5:
            bar(0,.13,1.14,1.76,.25,2.29,'422d23')
            bar(.28,.29,1.14,.043,.05,.35,'c8c0aa')
            bar(0,.78,2.51,2.96,1.62,.145,'827867')
            for side in (-1,1):
                bar(1.34*side,.59,1.22,.19,1.19,2.43,'a45740')
            for j in range(3):
                bar(0,.71+j*.36,-.68-j*.086,2.47,.76,1.42-j*.172,'978a7f')
        elif k==4:window(.094,.38,1.23,1.64,2,2)
        else:
            window(.095,.79,1.65 if k!=1 else 2.03,1.58,2 if k!=1 else 3,1)
            if k in (2,3,6):
                bar(0,.61,.09,2.88,1.29,.17,'918675')
                bar(0,1.18,.66,2.83,.11,1.05,{2:'7c5c46',3:'678494',6:'e5ded2'}[k])
                for side in (-1,1):
                    bar(side*1.38,.63,1.49,.065,1.18,2.84,'6b7678')
                window(1.11,1.19,2.77,1.71,4,2 if k==2 else 1)
                bar(0,.6,2.94,2.91,1.35,.105,'686360')
        save('lrD'+str(k))

    # Zelena 30, SETAM 285697. Split metal door, low rail and projecting loggias.
    for k in range(7):
        plane(0,.044,0,3.4,3,'999790')
        plane(0,.062,.025,3.36,2.95,'e8e4d8' if k==1 else 'c5c3ba')
        if k==5:
            bar(0,.17,1.16,1.69,.29,2.32,'4b3b38')
            bar(.26,.33,1.16,.045,.04,2.32,'302724')
            bar(.09,.36,1.15,.048,.066,.36,'9b9285')
            bar(0,.88,2.53,3.38,1.88,.22,'aba69b')
            for side in (-1,1):
                bar(1.47*side,.61,1.23,.22,1.21,2.46,'bebbb1')
                for depth in (1.14,2.2):
                    bar(side*1.35,depth,.36,.065,.065,1.12,'504f49')
                bar(side*1.35,1.67,.9,.07,1.15,.07,'504f49')
            for j in range(3):
                bar(0,.79+j*.45,-.66-j*.09,2.67,1.1,1.39-j*.18,'99968e')
        elif k==4:window(.108,.34,1.42,1.68,2,1)
        elif k in (2,3,6):
            bar(0,.57,.08,3.4,1.19,.16,'827e77')
            bar(0,1.07,.65,3.39,.14,1.04,{2:'dad9cf',3:'a09d8e',6:'b5bbb9'}[k])
            for side in (-1,1):
                bar(side*1.61,.54,1.49,.17,1.12,2.84,'aaa89e')
            window(.99,1.16,3.07,1.74,4 if k!=3 else 5,2 if k==3 else 1)
            bar(0,.56,2.94,3.4,1.2,.12,'8d8a81')
        else:window(.109,.79,1.56 if k==0 else 2.12,1.58,2 if k==0 else 3,1)
        save('lrG'+str(k))

def pattern(i,n,j,col,dist,entrance,rng,series):
    # Short wings along Shevchenka, and paired houses on Sichnevoho Proryvu.
    if i in (122454842,122455154,122455161,122455158,293231113,293231114):
        if entrance and not dist:return 'G5'+'G4'*(n-1)+'P1'
        if dist==2 and (j+i)%3:
            return 'G0'+''.join(('G2','G3','G6')[(level+i+col)%3] for level in range(1,n))+'V0'
        return ''.join('G1' if (level+col+i)%7==0 else 'G0' for level in range(n))+'P1'
    if i==98468963:
        # Eight floors in both Meget listings. Approximate panel layout.
        if entrance and not dist:return 'G5'+'G4'*(n-1)+'V0'
        if dist in (2,3) and j in (1,3):
            return 'G0'+''.join(('G2','G6','G3','G2')[(level+col+j)%4] for level in range(1,n))+'V0'
        return ('G1' if col%4==1 else 'G0')*n+'P0'
    if i==108644888:
        if entrance and not dist:return 'G5'+'G4'*(n-1)+'V0'
        if j in (0,2) and dist in (2,3,5):
            return ''.join(('G2','G2','G3','G2','G6')[(level+3*col+j)%5] for level in range(n))+'V0'
        return ''.join('G1' if (level+4*col+j)%8==2 else 'G0' for level in range(n))+'P0'
    if i==287092378:
        if entrance and not dist:return 'D5D4D4D4D4P0'
        if dist==2:return ('D0D3D6D6D2' if col%2 else 'D0D2D3D6D6')+'P0'
        return ''.join('D1' if (level+col*3+j)%7==1 else 'D0' for level in range(n))+'P0'
    if i==258199368:
        series=2
    if i==283851620:
        if entrance and not dist:return 'H5H4H4H4H4V1'
        if dist==2:
            stacks=['H0H3H2H3H6','H0H6H7H2H3','H0H3H3H6H2','H0H2H6H3H3']
            return stacks[(col+j)%4]+'V0'
        return ('H1' if dist==1 else 'H0')*5+('V1' if not dist else 'V0')
    if i==98869835:
        if j in (0,2):return '000000P0'
        if entrance and not dist:return '050100P0'
        if dist==1:return '000303P0'
        if dist==2:return '000202P0'
    if n>=6:
        parts=[]
        for level in range(n):
            if entrance and not dist:
                code=str(series)+('4' if level else '5')
            elif level and dist in ((1,3) if i%2 else (1,2)):
                code='B'+str((series-1+(level%7==0))%3)
            else:
                code='W'+str(series-1)
            parts.append(code)
        return ''.join(parts)+'P1'
    parts=[]
    balcony=dist in ((1,2) if i%2 else (2,3))
    for floor in range(n):
        if entrance and not dist:k=4 if floor else 5
        elif floor and balcony and (n>2 or (i+col)%3==0):k=rng.choice([2,3,3])
        else:k=rng.choice([0,1,1])
        parts.append(str(series)+str(k))
    return ''.join(parts)+('P0' if not series else 'P1')
