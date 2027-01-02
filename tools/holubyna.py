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
