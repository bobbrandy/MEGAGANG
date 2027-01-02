"""Generate each mapped garage row separately. Bay widths and finishes are estimates."""
import sys
from math import hypot
from mesh_kit import bar,rod
from site_export import scene,finish,export

osm=sys.argv[1]
scene['osm']=osm
name,dx,dz,depth,n,wall={
    '1058023685':('westBays',26.4,-18.51,8.04,9,'afa89a'),
    '1058023684':('eastBays',-37.71,29.5,9.41,13,'b49b81')
}[osm]
length=hypot(dx,dz)
pitch=length/n
iron,zinc='393b39','8a8982'
paints=['467571','924f42','57768b','5b6961','645959','736457','607a93']
sheets=['797976','91928f','696965','838682','acaeab','aaa9a1','7f807b','676861','898982']
def box(t,d,y,w,r,h,c):
    bar(t,-d,y,w,r,h,c)

box(length/2,-depth/2,1.31,length,depth,2.68,wall)
box(length/2,-depth/2,.12,length+.09,depth+.12,.29,'636360')
box(length/2,-depth/2,2.79,length+.23,depth+.24,.29,'494949')
for j in range(n):
    t=(j+.5)*pitch
    i=n-1-j
    key=((int(osm)^(i+1+(71 if dx>0 else 0)))*0x45d9f3b)&0xffffffff
    paint=paints[(key>>17)%len(paints)]
    hood=(key>>11)%3!=0
    wicket=(key>>21)%3==1
    w=min(pitch-.32,3.18)
    box(t,-depth/2,2.98,pitch-.025,depth+.36,.13+.045*(i%3),sheets[i%9] if dx>0 else '766f63')
    box(t,-depth/2-.06,3.09,.055,depth+.28,.08,'67655f')
    box(t,.09,1.25,w,.18,2.5,'352f2c')
    box(t,.16,2.53,w+.24,.35,.19,'9b9689')
    for s in (-1,1):
        u=t+s*w*.25
        box(u,.19,1.23,w/2-.065,.09,2.37,paint)
        for y in (.37,2.12):
            if not wicket and not hood:box(u,.25,y,w/2-.13,.041,.054,iron)
            box(t+s*(w/2-.08),.27,y,.087,.091,.21,iron)
    box(t,.25,1.21,.062,.057,2.32,paint)
    box(t,.31,1.12,.23,.08,.09,iron)
    box(t-.06,.37,1.06,.058,.053,.11,zinc)
    if wicket:
        u=t-w*.23
        for s in (-1,1):box(u+s*.48,.25,1.14,.033,.04,2.03,iron)
        for y in (.13,2.15):box(u,.25,y,.99,.04,.04,iron)
        box(u+.35,.31,1.08,.041,.12,.19,iron)
    if hood:
        box(t,.46,2.66,w+.23,.91,.065,zinc)
        box(t,.9,2.61,w+.23,.048,.095,iron)
        for s in (-1,1):
            u=t+s*w*.42
            rod((u,-.19,2.26),(u,-.79,2.65),.034,iron,n=5)
    if i and i%4==0:
        u=t+pitch/2
        rod((u,-.21,.19),(u,-.21,2.87),.067,zinc,n=7)
        rod((u,-.21,.2),(u,-.48,.085),.067,zinc,n=7)
        for y in (.34,2.25):box(u,.21,y,.16,.17,.064,iron)
    # Rear vents under the eave and a drip edge on each roof section.
    box(t,-depth-.13,2.87,pitch-.012,.085,.12,zinc)
    pos=t+(.8 if dx>0 else -.72)
    box(pos,-depth-.035,2.12,.53,.09,.38,iron)
    for k in range(4):box(pos,-depth-.097,2.01+.075*k,.46,.075,.035,zinc)
    if hood:
        box(t,.25,2.38,.49,.19,.09,iron)
        box(t,.29,2.33,.4,.14,.06,'d4c8aa')
finish(name,'building')
# Ground-conforming aprons with expansion joints and short grated drains.
for j in range(n):
    t=(j+.5)*pitch
    box(t,1.04,-.026,pitch-.023,2.08,.106,['99958c','a49f91','a49f97'][j%3])
    box(t,.34,.037,min(pitch-.24,3.18),.72,.066,'838078')
    if (n-1-j)%4==0 and j<n-1:
        u=t+pitch/2
        box(u,1.24,.032,.32,1.33,.034,'484948')
        for k in range(12):box(u,.64+.11*k,.053,.34,.045,.02,'787974')
finish(name+'Apron','site')
export('garage-'+osm+'.blend',name+'Site')
