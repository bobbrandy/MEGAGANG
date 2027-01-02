"""Млиновая у проспекта. Локальная ось Y направлена от стены к улице."""
from math import cos,sin,pi
from mesh_kit import bar,rod
from flats_joinery import pane
from square_kit import face

white='e9e9df'
steel='56606b'
glass='425865'
signs={
 'mlSalon':('САЛОН','78604c'),
 'mlAuto':('АВТОМАГАЗИН','574373'),
 'mlTea':('ВЕЛИКО-БРИТАНІЯ','384971'),
 'mlSixteen':('ТВОЇ УЛЮБЛЕНІ','823d36'),
 'mlPawn':('ЛОМБАРД','a54237')
}

def sign(key,t,z,w):
    strokes={'А':'00284840 1434','В':'000838473404 34413000','Б':'480800404404',
             'С':'48080040','Л':'00284840','Т':'0848 2820','Р':'0008484404',
             'Г':'000848','О':'0008484000','К':'0800 480440','Е':'48080040 0444',
             'М':'0008244840','П':'00084840','Н':'0008 0444 4840','И':'08004840',
             'З':'08484404 444000','Д':'00024240 12383842','І':'2820','Я':'4048080444 2400',
             'Ю':'0008 0414 1018484010','У':'082448 2400','Ї':'2620 0818 3848','-':'0444',' ':''}
    word,c=signs[key]
    size=min(.47,w/(len(word)*.8))
    depth=1.27 if key=='mlSalon' else .43
    bar(t,depth,z,w+.14,.29,size+.22,c)
    for j,ch in enumerate(word):
        for line in strokes[ch].split():
            pts=[(t+size*((len(word)-1-2*j)*.395-(int(x)-2)*.13),depth+.18,z+size*(int(y)-4)/8)
                 for x,y in zip(line[::2],line[1::2])]
            for a,b in zip(pts,pts[1:]):rod(a,b,size*.058,white,n=5)

def bow(m):
    # Slightly projecting two-storey glazing, with a continuous sill and transom.
    def pt(i,z):
        a=(i-4)*.16
        return (m+5.25*sin(a),.13+5.25*(cos(a)-cos(.64)),z)
    for i in range(8):
        face([pt(i+1,5.84),pt(i,5.84),(m,0,5.84)],white)
        face([pt(i,5.84),pt(i+1,5.84),pt(i+1,.57),pt(i,.57)],glass if i%3 else '53677a')
        for z,r in ((.57,.108),(2.47,.038),(3.18,.096),(5.85,.13)):
            rod(pt(i,z),pt(i+1,z),r,white,n=6)
    for i in range(9):rod(pt(i,.57),pt(i,5.88),.071,white,n=6)

def wall(key,i,L,h,street):
    m=L/2
    if key=='mlChapel':
        for t in (.37,L-.37):bar(t,.13,h/2,.67,.29,h,white)
        for k in range(3):bar(m,.13+k*.065,h-.48+k*.15,L+.13,.34,.12,white)
        if street:
            # Small drum seen behind the southern eaves, its depth is estimated.
            gold='d0a13e'
            def ring(a,b,r,s,c):rod((m,-7,a),(m,-7,b),r,c,s,n=20)
            ring(h+.84,h+3.46,1.93,1.93,white)
            ring(h+3.39,h+3.61,2.1,2.1,'457863')
            ring(h+3.61,h+4.13,1.93,1.68,gold)
            ring(h+4.13,h+4.75,1.68,.64,gold)
            ring(h+4.75,h+5.25,.64,.08,gold)
            ring(h+5.18,h+6.34,.067,.067,gold)
            bar(m,-7,h+5.98,.83,.11,.105,gold)
            for k in range(10):
                a=k*pi/5
                x,y=m+1.91*cos(a),-7+1.91*sin(a)
                rod((x,y,h+2.32),(x,y,h+3.12),.135,'41544d')
    elif key=='mlAuto':
        for j in range(23):bar(m,.018,.5+j*.137,L,.029,.018,'bbbcb8')
    elif key=='mlSalon' and street:
        bow(m)
    elif key=='mlTea':
        bar(m,.12,.43,L,.27,.87,'516285')
        for x in (.12,L-.12):bar(x,.15,1.88,.23,.33,3.54,'4a5d7c')
    elif key=='mlPawn' and street:
        bar(m,.27,h-.26,L+.15,.88,.86,'797b83')
        for k in range(18):
            def arc(j):
                a=j*pi/18
                return m+1.66*cos(a),.14,h+.11+1.66*sin(a)
            rod(arc(k),arc(k+1),.23,'a3a4a8',n=6)
    if street and key in signs:
        sign(key,m if key!='mlPawn' else m+4.33,6.38 if key=='mlSalon' else 3.42,min(L-.48,6.43))

def bay(key,t,w,street,i,j):
    if key=='mlChapel':
        pane(t,1.95,1.24,white,1.94)
        for k in range(12):
            def arch(a):return t+.76*cos(a),.21,2.99+.76*sin(a)
            rod(arch(k*pi/12),arch((k+1)*pi/12),.097,white,n=6)
    elif key=='mlSalon' and street:
        if j==4:
            for z in (1.72,4.61):pane(t,z,2.03,white,1.86,2)
    elif key=='mlTea':
        width=min(1.46,w-.34)
        pane(t,1.81,width,white,1.94,3)
        for k in range(7):
            x=t+width*(k-3)/7
            rod((x,.28,.84),(x,.28,2.78),.018,'525c71',n=4)
    elif key in ('mlYard','mlBooth'):
        if street and j%2==0:pane(t,2.1,min(1.27,w-.42),steel,.71)
    elif w>1.45:
        shop=street and key!='mlAuto'
        pane(t,1.74,w-.38 if shop else min(w-.35,1.43),steel if shop else white,1.98 if shop else 1.48,3 if shop else 2)
        if shop:bar(t,.34,2.88,w,.12,.81,'767a74')
