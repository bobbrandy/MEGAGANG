"""Centre yards. Estimated infill behind the street frontage."""
from mesh_kit import bar,rod
from flats_joinery import pane

garages=('cyEast','cyWest','cyNorth')
homes=('cy26','cyLane1','cy30a','cy22','cy24','cy23','cy80')

def wall(key,L,h,i,street,count,entrance,metal):
    m=L/2
    bar(m,.04,.22,L,.13,.51,'776e63')
    bar(m,.07,h-.12,L,.23,.21,'655e56')
    if key=='cyLink' and i in (1,3):return
    if key in garages and not street:
        for j in range(round(L/4)+1):
            bar(j*L/round(L/4),.065,h/2,.22,.21,h,'af8266' if key!='cyWest' else 'd8d1c5')
        return
    if key=='cyDepot':
        bar(m,.095,3.34,L,.25,.19,'9e9584')
        for j in range(round(L/.55)):
            bar((j+.5)*L/round(L/.55),.04,4.84,.045,.095,2.77,'948d80')
    if key=='cy26' and street:
        pane(m,h+.81,.72,'e8e4de',.88,2)
        bar(m,.13,h-.24,L,.28,.13,'807b73')
    if key=='cy30a':
        bar(m,.11,3.27,L,.23,.15,'915741')
        for x in (.22,L-.22):
            for j in range(13):bar(x,.13,.61+.41*j,.42,.19,.16,'e4c097')
    if key=='cyLane1':
        for x in (.13,L-.13):
            rod((x,.27,.39),(x,.27,h),.063,'787b75')
            rod((x,.27,.39),(x,.55,.18),.064,'787b75')
        if street:
            for j in range(36):bar((j+.5)*L/36,.16,h-.31,.21,.31,.16,'ece3cd')
    if key=='cy23':
        for j in range(13):bar(m,.022,.7+j*.19,L,.05,.024,'a77f59')
    if key=='cyLong':
        for j in range(round(L/.28)):
            bar((j+.5)*L/round(L/.28),.04,2.06,.042,.11,2.71,'625345')
    for t in (.19,L-.19):
        bar(t,.08,h/2,.27,.22,h,'efdfbf' if key in homes else '958571')
    n=count if street else max(1,round(L/3.76))
    for j in range(n):
        w=L/n
        t=(j+.5)*w
        if key in garages or (key=='cyLong' and street and j%3!=1):
            k=garages.index(key) if key in garages else 3
            col=('525f58','746555','6e493b','596572','61595a')[(k+j*3)%5]
            bar(t,.09,1.3,w-.34,.17,2.62,metal)
            for a in (-1,1):
                bar(t+a*(w-.47)/4,.2,1.3,(w-.51)/2,.095,2.49,col)
                for z in (.39,2.18):bar(t+a*(w/2-.34),.27,z,.27,.07,.092,metal)
                bar(t+a*.12,.28,1.24,.043,.1,.26,'afa694')
            if j==entrance:
                bar(t,.28,1.13,1.05,.05,2.16,metal)
                bar(t,.32,1.12,.93,.055,2.03,col)
                bar(t+.35,.38,1.13,.14,.08,.063,'ddd1b9')
            continue
        if street and j==entrance:
            bar(t,.11,1.33,1.46,.24,2.36,metal)
            bar(t,.27,1.34,1.24,.1,2.2,'625040' if key in homes else '536163')
            bar(t,.34,1.93,1,.05,.77,'4a5662')
            bar(t-.43,.39,1.28,.045,.1,.29,'e1cfa1')
            bar(t,.48,2.68,2.05,1.19,.12,'646363')
            for a in (-1,1):rod((t+a*.87,.12,2.21),(t+a*.87,.92,2.62),.041,metal)
        elif key in ('cyShed','cyLong','cyLink'):
            pane(t,2.19,1.56,'817667',.71,3)
        else:
            retail=street and key in ('cyKiosk','cyHall')
            pane(t,1.65,min(w-.49,2.48 if retail else 1.43),'73907c' if key=='cyHall' else 'eee5d7',2.24 if retail else 1.57,3 if retail else 2)
        if key=='cy30a':pane(t,4.61,1.31,'e6dfd1',1.45,2)
        if key=='cyDepot':pane(t,4.87,1.68,'dcd5c7',1.57,3)

def site(key,L,t,areas):
    if key in garages or key=='cyLong':
        depth=3.45 if key in garages else 4.23
        for j in range(8):bar((j+.5)*L/8,depth/2,-.028,L/8-.02,depth,.08,'958e84' if j%3 else '908b81')
        areas.append([L/2,depth/2,L,depth])
    else:
        bar(L/2,.63,-.044,L,1.26,.094,'ada698')
        areas.append([L/2,.63,L,1.26])
        for a in (-1,1):
            bar(t+a*1.14,2.8,.045,.087,3.6,.105,'bcb4a7')
        for j in range(5):bar(t,1.4+j*.68,.014,2.17,.65,.025,'a8a398')
