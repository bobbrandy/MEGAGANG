"""Cafe Dacha, Torhova Square. Local +Y faces the square, in metres."""
import json
from math import atan2, cos, sin, pi, hypot
from mesh_kit import bm,slot_for,bar,rod
from site_export import root,scene,finish,export

scene['osm']='1058002879'
a=atan2(10.81,10.4)
def local(x,z):
    return ((x-647.21)*cos(a)+(z-82.705)*sin(a),(x-647.21)*sin(a)-(z-82.705)*cos(a))
rows=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
path=next(r[1] for r in rows if len(r)>4 and r[4]==1058002879)
plan=[local(*map(float,s.split(','))) for s in path[1:].split()[:-1]]
from square_kit import face,rotate,window,iron
cream='e6dfc9'
wood='684a36'
dark='49362e'
paint='ceb68d'
slate='485765'
white='eee9de'
m=hypot(10.4,10.81)/2

# Surveyed footprint. Rear service door and windows are inferred.
for i,(x,y) in enumerate(plan):
    u,v=plan[(i+1)%4]
    l=hypot(u-x,v-y)
    prior=set(bm.verts)
    for lower,upper,c in ((-1.6,.47,'735e52'),(.47,3.8,paint)):
        face([(0,0,lower),(0,0,upper),(l,0,upper),(l,0,lower)],c)
    bar(l/2,.016,3.57,l+.09,.19,.16,cream)
    if i==2:
        for j in (2,4.6,10.3,12.9):window(j,1.93,1.52,1.42)
        bar(l/2,.1,1.28,1.68,.22,2.58,wood)
        bar(l/2,.22,1.19,1.46,.1,2.4,'524b45')
        bar(l/2,.54,2.63,2.3,1.16,.11,iron)
    if i==3:
        for j in (3,6,9,12):
            bar(j,.08,2.57,1.35,.17,.62,cream)
            for k in range(5):bar(j,.19,2.34+k*.11,1.24,.08,.063,slate)
    rotate(prior,atan2(v-y,u-x),x,y)
bar(0,-10.73,3.83,2*m+.12,21.64,.18,'b7bbb7')
for j in range(24):bar((j-11.5)*.636,-10.72,3.95,.052,21.6,.085,'838e89')
bar(0,.14,3.81,2*m+.21,.25,.25,'426350')
bar(0,.19,1.51,2.37,.34,2.94,cream)
for s in (-1,1):
    bar(s*.538,.41,1.48,1.02,.16,2.69,wood)
    bar(s*.538,.508,1.68,.88,.064,2.05,'3c4956')
    bar(s*.14,.595,1.33,.047,.09,.49,'ba9753')
    for j in (2.65,5.86):
        x=j*s
        bar(x,.099,1.81,2.71,.21,1.96,white)
        bar(x,.221,1.81,2.54,.067,1.79,slate)
        for k in (-1,1):bar(x+.51*k,.282,1.81,.062,.063,1.83,white)
        bar(x,.285,2.19,2.58,.075,.069,white)
        bar(x,.214,.79,2.85,.49,.108,cream)
    for t in (1.21,4.21,7.29):
        bar(s*t,.14,1.83,.078,.16,2.83,cream)
    bar(s*.538,.56,2.28,.92,.05,.077,white)
    bar(s*.538,.568,.54,.91,.056,.055,wood)
    bar(s*.538,.553,.28,.96,.052,.25,'77624e')
finish('dachaHouse','building')

# Open aisle and two sheltered dining bays. All dimensions in metres.
bar(0,1.22,-.278,14.98,2.45,.65,'72665b')
bar(0,1.22,.058,14.98,2.45,.038,'8b8178')
for j in range(8):bar(0,.15+j*.302,.078,14.96,.014,.006,'645f5a')
for j in range(12):
    bar(0,.14+j*.229,3.635-j*.035,15.08,.233,.083,('825e42','926d50','79583f')[j%3])
for j in range(-6,7):
    rod((j*1.21,.03,3.52),(j*1.21,2.71,3.11),.076,dark,n=4)
bar(0,2.53,3.11,15.09,.21,.23,wood)
bar(0,2.68,3.21,15.19,.13,.16,'405b47')
bar(0,2.77,3.21,3.08,.12,.58,'395336')
for s in (-1,1):
    for t in (1.29,4.72,7.36):
        x=t*s
        bar(x,2.30,1.64,.146,.15,3.16,wood)
        for a in (-1,1):
            if t==7.36 and a*s==1:continue
            rod((x,2.3,2.54),(x+.54*a,2.3,3.07),.063,wood,n=4)
    for j in range(38):
        x=s*(1.31+.161*j)
        h=.96
        bar(x,2.33,.076+h/2,.136,.078,h,white)
        rod((x,2.33,h+.073),(x,2.33,h+.163),.088,white,r2=.005,n=4)
    for h in (.28,.84):
        bar(s*4.29,2.26,h,6.17,.094,.084,white)
        bar(s*7.36,1.14,h,.11,2.29,.081,white)
    for j in range(14):bar(s*7.36,.1+.157*j,.61,.082,.131,1.09,white)
    for t in (3.39,6.05):
        x=t*s
        bar(x,1.76,.86,.92,.61,.069,'ac8966')
        rod((x,1.76,.08),(x,1.76,.83),.071,iron)
        rod((x,1.76,.08),(x,1.76,.135),.285,iron,n=10)
        for a in (-1,1):
            cx=x+.767*a
            bar(cx,1.76,.545,.497,.49,.089,'51493f')
            for k in (-1,1):
                for b in (-1,1):bar(cx+k*.208,1.76+b*.204,.302,.044,.044,.47,iron)
            for j in range(4):bar(cx+a*.224,1.76,.64+.097*j,.059,.492,.075,wood)
        rod((x,1.72,2.81),(x,1.72,3.37),.021,dark)
        rod((x,1.72,2.63),(x,1.72,2.85),.236,'d6b788',r2=.112,n=10)
        rod((x,1.72,2.6),(x,1.72,2.64),.198,'fff1cb',n=10)
        bar(x,2.46,.69,1.22,.21,.27,wood)
        for y in (.607,.786):bar(x,2.579,y,1.26,.045,.041,'a47a54')
        for side in (-1,1):
            bar(x+.46*side,2.578,.696,.05,.068,.276,iron)
        for j in range(8):
            plant=x-.51+j*.145
            rod((plant,2.46,.77),(plant+.045*cos(j),2.48,.96+.081*sin(j)),.115,
                ('4c6a37','587341','637b3e')[j%3],r2=.064,n=5)
            if j in (1,4,6):
                rod((plant,2.51,.95),(plant+.045,2.53,1.05),.049,'c25a54' if j==4 else 'efe4d6',.062,6)
    for t in (2.08,5.38):
        x=s*t
        rod((x,2.31,2.11),(x,2.31,2.37),.172,'825b42',r2=.261)
        for j in range(7):
            a=2*pi*j/7
            rod((x,2.31,3.04),(x+.239*cos(a),2.31+.239*sin(a),2.37),.009,dark,n=4)
            u,v=x+.32*cos(a),2.31+.32*sin(a)
            tip=2.1+.2*sin(a*3)
            rod((x,2.31,2.38),(u,v,2.49),.058,'527040',r2=.023,n=5)
            rod((u,v,2.49),(u,v,tip),.016,'365740',n=4)
            for k in range(5):
                z=tip+(2.49-tip)*k/5
                d=.085*(-1)**k
                rod((u,v,z),(u+d,v+d*cos(a),z-.06),.063,('476d3b','64884a','3a6037')[k%3],r2=.009,n=4)
finish('dachaPatio','site')
export('dacha-1058002879.blend','dachaKit')
