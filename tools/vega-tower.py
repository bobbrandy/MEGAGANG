"""Tower, 2. Survey origin (860,-302), local +Y faces north."""
import json
from math import hypot,atan2,pi,sin,cos
from mesh_kit import bm,bar
from site_export import root,scene,finish,export
from square_kit import face,rotate

scene['osm']='223584623'
data=json.loads((root/'maps/avenue-data.js').read_text().split('const avenueData=')[1].splitlines()[0].rstrip(';'))
q=next(row[-1] for row in data['homes'] if row[0]==223584623)
plan=[(x-860,-302-z) for x,z in zip(q[::2],q[1::2])]
assert len(plan)==13
ivory,grey,navy,gold,steel='dddcd7','a9adb1','343840','d38e45','bbc5ca'
glass='354c55'
def wall(l,z,h,col):
    face([(0,0,z),(0,0,z+h),(l,0,z+h),(l,0,z)],col)
def grid(l,z,h,n,rows):
    wall(l,z,h,glass)
    for k in range(n+1):
        bar(k*l/n,.046,z+h/2,.083,.12,h,steel)
    for j in range(rows+1):
        bar(l/2,.053,z+h*j/rows,l,.13,.083,steel)
red='c23c2e'
def window(t,h,w,d,color=glass):
    bar(t,.064,h,w,.14,d,steel)
    for left,right in ((t-w/2+.08,t-.033),(t+.033,t+w/2-.08)):
        lo,hi=h-d/2+.08,h+d/2-.08
        face([(left,.145,lo),(left,.145,hi),(right,.145,hi),(right,.145,lo)],color)

def edge(i,j):
    x,y=plan[i]
    u,v=plan[j]
    return x,y,atan2(v-y,u-x),hypot(u-x,v-y)

for outline,height in [([0,1,2,3,4,5,6,11,12],39),([6,7,8,11],27),([8,9,10,11],8.4)]:
    face([(*plan[k],height) for k in reversed(outline)],grey)
    for i,j in zip(outline,outline[1:]+outline[:1]):
        if (i,j) in [(11,6),(11,8)]:continue
        x,y,a,l=edge(i,j)
        before=set(bm.verts)
        if i==5:
            grid(l,-3,42,5,12)
            face([(0,0,39),(l,0,40.5),(l,0,39)],glass)
            bar(l/2,0,39.75,hypot(l,1.5),.34,.23,steel,-atan2(1.5,l))
            bar(l-.15,.05,20,.32,.38,41,red)
        elif i in (3,4,6,7) and j!=11:
            top=31.5 if height==39 else 20.5
            grid(l,-3,9.5,3,3)
            wall(l,6.5,top-6.5,red)
            grid(l,top,height-top,3,2)
            for k in range(7 if height==39 else 4):
                for f in (.28,.72):window(l*f,8.35+k*3.55,1.72,1.93)
            bar(.22,.15,20 if height==39 else 14,.44,.38,height,red)
        elif i==8 and j==9:
            wall(l,-3,11.4,ivory)
            bar(l/2,.045,.36,l,.12,1.38,'747575')
            for k in range(9):
                t=l*(k+.5)/9
                window(t,6.13,2.77,2.5,['b69754','984344',glass][k%3])
                window(t,2.44,3.05,2.74)
        elif i==8:
            wall(l,8.4,18.6,'596553')
            bar(l/2,.32,20.9,13,.85,12,red)
            for k in range(4):
                t=l/2+(k-1.5)*3.05
                for h in (17.2,20.8,24.4):
                    bar(t,.8,h,2,.14,2.15,steel)
                    bar(t,.9,h,1.78,.09,1.94,glass)
                for angle in (-1.13,1.13):bar(t,.33,11.65,.17,.24,7.15,ivory,angle+pi/2)
        elif i==6 and j==11:
            wall(l,27,12,ivory)
            bar(l/2,.04,33,l*.24,.12,12,glass)
            for f in (.12,.22,.78,.88):
                for h in (28.8,32.4,36):window(l*f,h,1.44,2.64)
        else:
            wall(l,-3,height+3,red if i==2 else ivory)
            n=max(1,round(l/3.6))
            for k in range(n):
                for r in range(10 if height==39 else 2):
                    window((k+.5)*l/n,2.5+3.68*r,1.65,2.26)
        bar(l/2,0,height,l,.34,.25,steel)
        rotate(before,a,x,y)
finish('vegaTowerHouse','building')
x,y,a,l=edge(8,9)
before=set(bm.verts)
# Slopes sampled from the game terrain at both doors and the pavement.
for t,levels in [(l/6,[14.60,14.51,14.44,14.37,14.31]),(5*l/6,[14.51,14.45,14.40,14.34,14.26])]:
    for j in range(4):
        for left,right,color in [(-1.68,-1.53,steel),(-1.53,1.53,'9e9790'),(1.53,1.68,steel)]:
            face([(t+u,4.25*k,levels[k]-14.636+.054)
                  for k,u in [(j,left),(j,right),(j+1,right),(j+1,left)]],color)
    bar(t,1.24,4.14,5.22,2.54,.29,grey)
    bar(t,2.5,4.14,5.24,.095,.34,steel)
    for d in (-.69,.69):
        bar(t+d,.23,1.76,1.38,.14,3.55,steel)
        bar(t+d,.32,1.81,1.22,.07,3.32,glass)
        bar(t+d*.18,.41,1.34,.06,.12,.58,steel)
rotate(before,a,x,y)
finish('vegaTowerSite','site')
export('vegaTower-223584623.blend','vegaTowerKit')
