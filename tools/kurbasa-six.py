"""Kurbasa 6. Local +Y faces the square, in metres."""
import json
from math import atan2, cos, sin, pi, hypot
from mesh_kit import bm,slot_for,bar,rod
from site_export import root,scene,finish,export

scene['osm']='223289438'
a=atan2(20.41,-21.30)
def local(x,z):
    return ((x-605.00)*cos(a)+(z-204.53)*sin(a),(x-605.00)*sin(a)-(z-204.53)*cos(a))
verts,faces,slope,tone=json.loads((root/'maps/roof-data.js').read_text().split('=',1)[1])[scene['osm']]
rows=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
path=next(r[1] for r in rows if len(r)>4 and r[4]==223289438)
plan=[local(*map(float,s.split(','))) for s in path[1:].split()[:-1]]
from square_kit import face,rotate
plan=plan[3:]+plan[:3]
cream='f2e7d2'
metal='48443e'
stone='736d65'
doors=[[6.3,23.96],[12.15,19.65]]
bays=[[1.99,4.12,8.52,10.64,13.13,15.46,18.05,21.14,26.99],
      [2.41,6.52,9.52,14.61,22.94,25.24]]
def window(t,grille):
    bar(t,.068,2.38,1.56,.14,2.47,cream)
    bar(t,.155,2.38,1.27,.063,2.17,'45535a')
    bar(t,.211,2.83,1.27,.064,.097,cream)
    bar(t,.214,2.05,.076,.067,1.55,cream)
    bar(t,.114,3.56,1.77,.27,.15,'d9c8a9')
    bar(t,.162,1.21,1.76,.36,.15,cream)
    if grille:
        for j in range(7):
            bar(t+.173*(j-3),.253,2.38,.026,.03,2.16,'928a76')
        for s in [-1,1]:
            rod((t-s*.61,.27,1.35),(t+s*.61,.27,3.41),.018,cream,n=4)
def door(t,small):
    bar(t,.09,2,2.31,.2,3.39,cream)
    bar(t,.21,1.91,1.79,.16,2.91,'806447')
    bar(t,.306,1.88,1.47,.1,2.69,'e4ded1' if small else '30463b')
    bar(t,.378,2.37,1.26,.05,1.39,'495652')
    bar(t-.52,.46,1.55,.064,.14,.42,'b59e72')
    for s in [-1,1]:bar(t+s*1.07,.23,1.98,.25,.5,3.28,cream)
    for k in range(12):
        def pt(j,z):return (t+1.23*(j-6)/6,.48,z+.33*sin(j*pi/12))
        face([pt(k,3.27),pt(k,3.58),pt(k+1,3.58),pt(k+1,3.27)],'dbb879')
for i,(x,y) in enumerate(plan):
    u,v=plan[(i+1)%len(plan)]
    l=hypot(u-x,v-y)
    prior=set(bm.verts)
    for low,high,c in [(-2,.89,stone),(.89,4.35,'dfae56' if i==0 else 'dfc084')]:
        face([(0,0,low),(0,0,high),(l,0,high),(l,0,low)],c)
    for z,b,h,c in [(.88,.16,.11,'9a917f'),(4.05,.24,.14,cream),(4.27,.47,.21,'f4e3c2'),(4.39,.51,.084,metal)]:
        bar(l/2,.016,z,l+.13,b,h,c)
    if i<2:
        for t in bays[i]:window(t,i==1 and t>20 or i==0 and t<12)
        for t in doors[i]:door(t,i==1)
        if i==0:
            # Solid green door and barred transom beside the shuttered shop windows.
            bar(6.3,.416,1.81,1.47,.038,1.86,'294b37')
            for j in range(10):bar(5.68+j*.136,.423,3.01,.021,.036,.51,metal)
            for t,n in ((8.52,4),(10.64,13),(13.13,8)):
                bar(t,.33,3.43,1.49,.18,.22,'d0cec2')
                for j in range(n):
                    bar(t,.321,3.271-.087*j,1.31,.064,.082,'c0bdb3' if j%2 else 'b5b4ac')
                bar(t,.342,3.31-.087*n,1.35,.067,.053,metal)
            for t in (3.15,20.8):
                bar(t,.17,.46,.24,.084,.2,'36322f')
                for j in range(4):bar(t,.22,.39+j*.045,.23,.028,.018,metal)
        else:
            rod((16.89,.29,.29),(16.89,.29,4.24),.072,'c5c6bf')
            rod((16.89,.29,.29),(16.89,.57,.14),.073,'c5c6bf')
            for z in (.48,2.24,3.82):bar(16.89,.232,z,.181,.22,.056,metal)
            for t in (9.52,14.61):
                bar(t,.26,3.43,1.46,.18,.24,'ded7ca')
                for u in (-.43,-.22,.22,.43):
                    bar(t+u,.256,2.06,.02,.018,1.44,'b5ada1')
        for t in [.36,l-.37]:
            bar(t,.09,2.49,.52,.21,3.22,cream)
            rod((t,.29,.62),(t,.29,4.36),.071,'8e8477',n=7)
            rod((t,.29,.62),(t,.53,.36),.071,'8e8477',n=7)
        for j in range(int(l/.36)):bar(.18+.36*j,.158,4.13,.14,.21,.17,'f0d7b4')
    elif l>5:
        for j in range(int(l/3.2)):window((j+.5)*l/int(l/3.2),False)
    if i==1:
        for k in range(12):
            def canopy(j,d):return (12.15+1.49*(j-6)/6,d,3.57+.56*sin(pi*j/12))
            face([canopy(k,0),canopy(k+1,0),canopy(k+1,1.85),canopy(k,1.85)],'806745')
            face([(x,y,z-.027) for x,y,z in [canopy(k,1.85),canopy(k+1,1.85),canopy(k+1,0),canopy(k,0)]],'a58a61')
            rod(canopy(k,1.85),canopy(k+1,1.85),.044,metal,n=5)
        for s in [-1,1]:
            rod((12.15+1.49*s,.16,2.94),(12.15+1.49*s,1.83,3.56),.038,metal,n=5)
    rotate(prior,atan2(v-y,u-x),x,y)
for indices in faces:
    f=bm.faces.new([bm.verts.new((*local(*verts[i][:2]),4.35+verts[i][2]*slope)) for i in indices])
    f.normal_update()
    if f.normal.z<0:f.normal_flip()
    f.material_index=slot_for('787975')
# Raised seams on the street slope follow the hipped roof.
for j in range(89):
    t=.22+.33*j
    d=min(5.43,t-.04,29.42-t)
    rod((t,0,4.373),(t,-d,4.373+d*slope),.026,'92938c',n=4)
finish('kurbasaSixShops','building')
for i in range(2):
    prior=set(bm.verts)
    x,y=plan[i]
    u,v=plan[i+1]
    for t in doors[i]:
        for k in range(4):
            d=2.19-.32*k
            bar(t,d/2,.121*(k+1)-.113,2.12,d,.226,'c7b9a2')
            for j in range(7):
                bar(t+(j-3)*.302,d+.006,.121*(k+1)-.058,.297,.018,.112,'e1dbce')
            bar(t,d-.03,.121*(k+1)+.002,2.12,.06,.008,'9f9686')
        for s in [-1,1]:
            bar(t+1.13*s,.54,.23,.14,1.08,.56,stone)
        for r in range(4):
            for j in range(6):
                bar(t+.43*(j-2.5),2.37+.34*r,-.026,.424,.331,.122,['948777','9e9482','81786d'][(j+r)%3])
    if i==1:
        rod((16.72,2.54,-.27),(16.72,2.54,4.51),.064,metal,n=8)
        for z,r,h in [(.17,.18,.46),(4.36,.18,.11),(4.67,.24,.52),(5,.33,.15),(5.16,.098,.19)]:
            rod((16.72,2.54,z-h/2),(16.72,2.54,z+h/2),r,'f0dba2' if z==4.67 else metal,n=6)
    rotate(prior,atan2(v-y,u-x),x,y)
finish('kurbasaSixSite','site')
export('kurbasa-six-223289438.blend','kurbasaSixKit')
