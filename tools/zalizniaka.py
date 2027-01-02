"""Максима Залізняка. Размеры в метрах вдоль фасада, от фасада и вверх."""
from mesh_kit import bar,rod
from square_kit import face
from flats_joinery import pane

def walls(k,L,h,i,street):
    m=L/2
    if k in ('zalLane10','zalLane8','zalLane13','zal64','zal83','zal66'):
        tint='b6b7b0' if k in ('zalLane10','zalLane13','zal64') else 'c48b68'
        for j in range(int((h-.58)/.155)):
            bar(m,.013,.44+.155*j,L,.019,.011,tint)
    if k=='zalLane8':
        for t in (L*.26,L*.74):pane(t,4.52,1.36,'dedcd5',1.64)
        bar(m,.12,3.16,L,.2,.17,'8e5840')
    if k=='zalLane10' and i in (0,2):
        pane(m,4.43,1.63,'eae8db',1.33,3)
    if street and k in ('zalLane9','zalLane13','zal79','zal83','zal87'):
        pane(m,h+.77,.91,'5e4d3e',1.02)
        bar(m,.13,h-.24,L,.18,.12,'ece7d9')
    if k=='zalLane11' and street:
        rod((.49,.46,1.74),(.49,.46,4.83),.105,'9b9990',n=8)
        bar(.49,.46,4.85,.29,.29,.083,'474643')
        bar(L*.25,.65,2.85,L*.5,1.34,.12,'777961')
    if k in ('zal81','zal85','zal62','zal64','zalLane9'):
        for t in (.22,L-.22):
            bar(t,.08,h/2,.35,.17,h,'ebe7d8' if k!='zal64' else 'bcbebf')
    if k=='zal85' and street:
        bar(m,.52,2.9,L+.14,1.07,.15,'605047')
        for t in (.22,L-.22):bar(t,.94,1.44,.095,.095,2.94,'68604d')
    if k=='zal66':
        for j in range(round(L/.42)):bar(.2+.42*j,.14,h-.31,.18,.21,.21,'dfbb8a')
    if k=='zalLane13' and street:
        # Glazed entrance veranda occupying two window bays.
        t=L*.25
        bar(t,.81,1.29,L*.47,1.62,2.63,'d6d5ca')
        bar(t,.85,2.68,L*.49,1.93,.16,'774f41')
        bar(t,1.64,1.85,L*.44,.083,1.05,'536266')
        for j in range(8):bar(t+L*.44*(j/7-.5),1.71,1.85,.06,.062,1.13,'edece5')
        bar(t,1.71,2.03,L*.44,.06,.05,'ebe9da')

def mansard(corners,h,wall,cap):
    # Break each slope above the attic wall. Keep the four corners of the OSM ring.
    a,b,c,d=corners
    def point(p,q,f,rise):
        return (p[0]+f*(q[0]-p[0]),p[1]+f*(q[1]-p[1]),h+rise)
    def end(p,q):
        s,t=point(p,q,.17,1.98),point(p,q,.83,1.98)
        r=point(p,q,.5,3.08)
        face([p,q,t,s],wall)
        face([s,t,r],wall)
        return s,r,t
    u,v,w=end(a,b)
    z,y,x=end(c,d)
    near,far=(a,u,v,w,b),(d,x,y,z,c)
    for left,right,p,q in zip(near,near[1:],far,far[1:]):
        face([left,right,q,p],cap)
        rod(left,p,.067,'464648',n=6)
        for j in range(1,34):
            def mix(l,r):return tuple(t+(s-t)*j/34 for t,s in zip(l,r))
            rod(mix(left,p),mix(right,q),.028,'73736e',n=4)
    rod(b,c,.067,'464648',n=6)
    return v

def site(k,L,door,rails,areas):
    if k=='zalLane13':
        rails.append([L*.25,.81,L*.47,1.62])
    end={'zalLane10':10.25,'zalLane8':10.85,'zalLane11':5.55,'zalLane13':5.35,'zal85':9.2,'zal64':5.45}.get(k,4.68)
    if end>4.68:
        centre=(end+4.68)/2
        bar(door,centre,-.03,2.27,end-4.68,.083,'a09a90')
        areas.append([door,centre,2.27,end-4.68])
    if k in ('zalLane10','zalLane8','zalLane11','zal62'):
        depth=min(end-.6,6.1)
        for a,b in ((0,door-1.42),(door+1.42,L)):
            if b-a<.3:continue
            rails.append([(a+b)/2,depth,b-a,.19])
            if k=='zal62':
                for z in (.32,1.27):bar((a+b)/2,depth,z,b-a,.13,.09,'346348')
                for j in range(int((b-a)/.17)):
                    bar(a+.08+j*.17,depth+.07,.75,.115,.08,1.56,'398760')
            else:
                bar((a+b)/2,depth,.81,b-a,.19,1.77,'c7c9c5' if k!='zalLane8' else '4e6458')
                for j in range(10):bar((a+b)/2,depth+.11,.12+j*.16,b-a,.028,.016,'92948d')
                n=max(1,round((b-a)/2.35))
                for j in range(n+1):
                    t=a+j*(b-a)/n
                    bar(t,depth,.95,.37,.38,2.08,'ae5c3b' if k=='zalLane10' else '878781')
                    bar(t,depth,2.01,.44,.45,.12,'444848')
    if k=='zalLane10':
        bar(L-.66,1.33,2.27,.63,.61,4.73,'af5835')
        bar(L-.66,1.33,4.71,.78,.77,.13,'414345')
        rails.append([L-.66,1.33,.63,.61])
