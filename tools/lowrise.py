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

def pattern(i,n,j,col,dist,entrance,rng,series):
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
