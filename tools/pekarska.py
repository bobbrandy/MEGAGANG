"""Pekarska street. Facade details and estimated yard structures."""
from math import sin,cos,pi
from mesh_kit import bar,rod
from square_kit import face
from flats_joinery import pane

def walls(key,L,h,street):
    m=L/2
    if key=='pek7':
        bar(m,.025,4.96,L,.07,3.18,'918b81')
        bar(m,.085,3.26,L,.19,.19,'325992')
        for s in (-1,1):
            bar(m+s*(m-.25),.11,1.58,.5,.21,3.23,'305586')
        if street:
            bar(m,.12,.23,L,.14,.41,'333a40')
            for j in range(int(L/.38)):
                bar(.16+j*.38,.19,3.26,.19,.04,.11,'8aafcc')
            for j in range(10):
                z=3.55+j*.295
                bar(m,.075,z,L,.034,.023,'696962')
                for k in range(12):
                    t=(k+.25+.5*(j%2))*L/12
                    bar(t,.076,z+.14,.023,.032,.27,'696962')
            for t in (L*.26,L*.74):
                pane(t,4.85,1.33,'e4dfd5',1.14,2)
                for k in range(14):
                    def top(j):return (t+.68*cos(j*pi/14),.205,5.43+.68*sin(j*pi/14))
                    face([(t,.205,5.43),top(k+1),top(k)],'384957')
                    rod(top(k),top(k+1),.072,'c49873',n=5)
        else:
            for t in (m*.53,m*1.47):pane(t,4.95,1.13,'d5d0ca',1.31)
    if not street:return
    if key in ('pek4','pek9','pek10','pek11'):
        for j in range(int((h-.58)/.146)):
            z=.51+j*.146
            bar(m,.028,z,L,.033,.014,'876758' if key=='pek4' else 'b2aa9e')
            if key=='pek4' and j%2==0:
                for k in range(12):
                    t=(k+.5)*L/12+.21*sin(k*j)
                    bar(t,.047,z+.071,.34,.02,.116,'a76045' if k%3 else '9c7055')
    if key=='pek3':
        bar(L-.08,.066,h/2,.16,.12,h,'eeeae0')
        bar(L-.37,.12,1.61,.23,.17,.34,'8d887c')
        bar(L-.37,.216,1.66,.15,.035,.105,'404849')
        rod((L-.37,.16,1.77),(L-.37,.16,h-.18),.018,'504941')
        for k in range(22):bar(m,.022,.49+k*.132,L,.036,.015,'b59778')
        bar(m,.21,h-.09,L+.36,.45,.17,'f5efe0')
        rod((.29,.35,.17),(.29,.35,h),.075,'ece7d9')
    if key in ('pek4','pek5','pek11'):
        rod((0,.24,h-.47),(L,.24,h-.47),.038,'c59b47')
        rod((L-.39,.24,h-.47),(L-.39,.24,1.48),.038,'c59b47')
    if key=='pek13':
        for k in range(42):
            bar(.2+k*(L-.4)/42,.118,h-.24,.19,.17,.23,'c9c4b8')
    if key=='pek15':
        bar(m,.22,h-.13,L+.32,.37,.16,'e3d9c9')

def window(key,t,j):
    if key=='pek10' and j==1:
        for s in (-1,1):
            bar(t+s*.81,.095,1.31,1.6,.18,2.77,'83463b')
            bar(t+s*.14,.25,1.33,.071,.11,.32,'443b38')
        bar(t,.17,2.76,3.47,.26,.18,'cec7bd')
        return
    if key=='pek11' and j==2:
        pane(t,2.17,1.16,'5b5048',.52,1)
        return
    c={'pek4':'31609c','pek7':'6293a5','pek13':'766b58','pek8':'818585','pek6':'5d6e80'}.get(key,'e9e7da')
    w={'pek3':.94,'pek4':1.08,'pek9':1.77,'pek13':1.13}.get(key,1.26)
    pane(t,1.71,w,c,1.54,1 if key=='pek3' else 2)
    if key in ('pek4','pek7'):
        for s in (-1,1):bar(t+s*(w/2+.065),.203,1.71,.13,.076,1.78,c)
        bar(t,.217,2.56,w+.32,.085,.16,c)
    if key=='pek13' and j%2==1:
        for k in range(7):
            a=t-.48+k*.16
            rod((a,.28,1.02),(t+(a-t)*.55,.28,2.43),.018,'b9b6aa',n=5)

def porch(key,t):
    ink={'pek13':'65839d','pek7':'315c80','pek3':'eee7d8','pek10':'e2e2dc','pek4':'426fa1'}.get(key,'65554a')
    bar(t,.38,1.41,1.17,.09,2.13,ink)
    bar(t,.44,1.88,.84,.05,.79,'435360')
    bar(t-.44,.49,1.22,.065,.09,.28,'dbc693')
    width=2.75 if key=='pek13' else 2.12
    bar(t,.75,2.7,width,1.61,.14,'606369')
    for s in (-1,1):
        a=t+s*(width/2-.09)
        rod((a,.11,1.99),(a,1.43,2.65),.044,ink,n=6)
        if key in ('pek10','pek13','pek3'):bar(a,1.37,1.35,.098,.098,2.7,ink)
        if key=='pek3':
            rod((a,.44,1.26),(a,1.36,1.26),.035,ink)
            for k in range(5):
                y=.55+.16*k
                rod((a,y,.34),(a,y,1.26),.017,ink,n=5)
                for side in (-1,1):
                    rod((a,y,.86),(a,y,.86+side*.085),.045,ink,.017,n=4)
    if key=='pek13':
        for s in (-1,1):
            bar(t+s*.94,.34,1.28,.6,.51,2.62,ink)
            bar(t+s*.94,.63,1.71,.46,.08,.91,'485662')

def garage(rails,areas):
    # Position inferred from available space on the southern side of no. 11.
    t=-2.47
    rails.append([t,-2.14,3.98,5.56])
    areas.append([t,2.44,4.03,3.66])
    bar(t,2.44,-.05,4.03,3.66,.14,'938c80')
    bar(t,-2.14,1.19,3.98,5.56,2.99,'d0cbbb')
    for s in (-1,1):
        bar(t+s*.79,.72,1.19,1.56,.16,2.46,'475d5b')
        for j in range(8):bar(t+s*(.1+.19*j),.82,1.19,.04,.06,2.42,'354e50')
        bar(t+s*.12,.91,1.13,.061,.14,.27,'c2ac82')
        x=t+s*2.15
        face([(x,.91,2.65),(x,-5.17,2.65),(t,-5.17,3.45),(t,.91,3.45)][::-s],'666662')
    for y in (.7,-4.88):
        face([(t-2,y,2.65),(t,y,3.45),(t+2,y,2.65)][::1 if y>0 else -1],'c0beb4')

def dormer(m,h):
    # White attic on the Holubyna end, visible over the garden fence.
    profile=[(-3.2,0),(-2.16,2.52),(0,3.8),(2.16,2.52),(3.2,0)]
    front=[(m+x,.22,h+z) for x,z in profile]
    face(front,'e1dfd7')
    for a,b in zip(front,front[1:]):
        face([a,b,(b[0],-4,b[2]),(a[0],-4,a[2])][::-1],'735241')
        rod(a,b,.071,'e7e0d9',n=5)
    bar(m+.99,.28,h+1.41,.96,.13,1.31,'eee9da')
    for s in (-1,1):
        bar(m+.99+s*.22,.36,h+1.41,.37,.056,1.15,'455560')
    bar(m-.52,.29,h+1.02,1.04,.17,2.17,'807e73')
    bar(m-.52,.83,h+.05,1.98,1.45,.16,'797870')
    for x in (m-1.42,m+.38):
        rod((x,.26,h-1.04),(x,1.47,h),.045,'343635')
        rod((x,1.48,h),(x,1.48,h+.86),.036,'343635')
    bar(m-.52,1.48,h+.86,1.84,.06,.058,'343635')
