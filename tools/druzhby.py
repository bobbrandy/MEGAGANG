"""Дружбы. Профиль арочного покрытия и решётки по уличной панораме."""
from math import sin,cos,pi
from mesh_kit import bar,rod
from square_kit import face

blue='234eb1'
white='edeee9'

def sign(word,t,y,size,c):
    strokes={'П':'00084840','Р':'0008484404','О':'0008484000','Д':'00024240 12384842',
             'У':'082448 242000','К':'0008 0448 0440','Т':'0848 2820','И':'08004840','С':'48080040'}
    for j,ch in enumerate(word):
        for stroke in strokes[ch].split():
            pts=[(t+((len(word)-1)*3-6*j-int(x)+2)*size/8,1.51,y+(int(z)-4)*size/8)
                 for x,z in zip(stroke[::2],stroke[1::2])]
            for a,b in zip(pts,pts[1:]):rod(a,b,size*.086,c,n=5)

def shop(L,h):
    door=L*.76
    bar(L/2,.67,h-.21,L+.6,1.48,.67,blue)
    for j in range(84):bar((j+.5)*L/84,1.427,h-.21,.042,.044,.65,'4573c6')
    sign('ПРОДУКТИ',L*.32,h-.21,.44,'ffd04c')
    sign('СТОП',door,h-.21,.43,'f75b47')
    for t in (1.19,3.04,4.89,6.12,9.42):
        w=1.69 if t<5 else .65
        bar(t,.08,1.65,w+.14,.19,2.26,white)
        bar(t,.2,1.65,w,.13,2.12,'34455a')
        for s in (-.48,0,.48):bar(t+w*s,.3,1.66,.044,.052,2.16,white)
        for z in (.65,1.67,2.66):bar(t,.3,z,w,.06,.053,white)
        if w>1:
            for j in range(7):
                a=j*pi/6
                rod((t,.34,1.66),(t+.81*cos(a),.34,1.66+.98*sin(a)),.024,white,n=5)
    bar(door,.09,1.46,1.59,.23,2.63,white)
    bar(door,.24,1.49,1.34,.14,2.39,'65483a')
    bar(door,.34,1.73,1.12,.06,1.47,'405669')
    for j in range(18):
        x=door-1.11+j*.13
        rod((x,1.35,2.98),(x,2.29,2.69),.087,blue,n=6)
    return door

def barrel(L,depth,h):
    bar(L/2,.63-depth/2,h+.04,L+.64,depth+1.6,.18,blue)
    def pt(t,j):
        a=j*pi/18
        return t,1.43-(depth+1.6)*(1-cos(a))/2,h+.12+1.55*sin(a)
    for j in range(18):
        a,b=-.32,L+.32
        face([pt(a,j),pt(b,j),pt(b,j+1),pt(a,j+1)][::-1],blue)
        for t in (a,b):
            rod(pt(t,j),pt(t,j+1),.072,'5283cf',n=5)
            face([(t,-depth/2,h),pt(t,j),pt(t,j+1)][::-1 if t==a else 1],'465578')
    for j in range(1,18):rod(pt(-.32,j),pt(L+.32,j),.029,'345eb5',n=4)
