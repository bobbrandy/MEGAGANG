"""Ros weir. Rebuild one mapped lot at a time in Blender."""
import json,sys
from math import hypot,atan2,ceil,sin,cos,pi
from mesh_kit import bm,bar,rod
from square_kit import face,rotate
from flats_joinery import pane
from site_export import root,scene,finish,export

osm=scene['osm']=sys.argv[1]
key,h={'284906178':('weirRuins',.48),'284909389':('weir28',6.73),
       '284909394':('weirShop',3.56),'284909396':('weirMill',8.04),
       '284913878':('weirFrame',7.05)}[osm]
rows=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
p=[tuple(map(float,v.split(','))) for v in next(r[1] for r in rows if len(r)>4 and r[4]==int(osm))[1:].split()]
X,Z=p[0]
stone,brick,cap,iron='796d63','885848','514843','373838'
white='efe7db'
axes=[]

def mill(L,i):
    short=i%2==1
    n=3 if short else 6
    w=L/n
    bar(L/2,.095,.46,L+.2,.33,.94,'544e49')
    for y,H,d,c in [(4.13,.14,.26,brick),(h-.53,.28,.32,brick),(h-.3,.14,.49,cap),(h-.12,.2,.6,brick),(h+.11,.13,.83,cap)]:
        bar(L/2,.12,y,L+.3,d,H,c)
    for t in (.39,L-.39):
        bar(t,.08,h/2,.77,.23,h,brick)
        for j in range(24):bar(t,.21,.56+j*.29,.73,.027,.02,'64443a')
    for j in range(n):
        t=w*(j+.5)
        for k,y in enumerate((2.41,6.24)):
            blind=not k and (i!=0 or j%3==0)
            bar(t,.08,y,1.96,.16,2.1,brick)
            bar(t,.18,y,1.58,.08,1.83,stone if blind else '262424')
            bar(t,.18,y-1.01,2.08,.41,.16,cap)
            for a in range(-5,6):
                bar(t+.19*a,.15,y+1.15-.005*a*a,.184,.25,.36,'965e45' if a%2 else brick)
            if blind:continue
            for col in range(-2,3):
                if (i+j)%3 and col%2==0:bar(t+col*.29,.26,y,.048,.057,1.83,iron)
                for row in range(-1,2):
                    if (col+row+j*7)%7<3:
                        bar(t+col*.29,.228,y+.59*row,.267,.018,.558,'394144')
            bar(t,.26,y+.59,1.55,.064,.072,'675847')
            if (j+i)%4==2:
                for s in (-1,1):rod((t-.86,.32,y+s*.12),(t+.86,.32,y+s*.52),.088,'584538',n=4)
        if j and not short:
            u=j*w
            bar(u,.38,3.54,.87,.94,7.08,stone)
            bar(u,.55,.69,1.13,1.31,1.4,stone)
            bar(u,.47,1.57,1.01,1.13,.36,'6d6053')
            bar(u,.38,7.13,.98,1.09,.18,cap)
    if i==3:
        for j in range(-6,7):bar(L/2+j*.203,.53,1.49,.192,.14,2.98,'504239' if j%3 else '594b3d')
        for y in (.55,2.41):bar(L/2,.62,y,2.74,.061,.083,iron)
    if short:
        face([(0,.03,h),(L,.03,h),(L/2,.03,h+2.91)][::-1],brick)
        bar(L/2,.16,h+1.19,.7,.19,1.06,iron)
        for t in (0,L):rod((t,.11,h+.14),(L/2,.11,h+2.94),.137,cap,n=6)

def yardwall(L,i):
    if key=='weirRuins':
        n=ceil(L/1.76)
        for j in range(n):
            t=L*(j+.5)/n
            height=max(.54,1.87+1.02*sin(i*3+t*.49)+.44*sin(j*23))
            bar(t,-.27,height/2-.49,L/n+.012,.53,height+1.08,stone if j%4 else brick)
            for b in range(4):bar(t+(b-1.5)*L/n/4,-.23,height+.07+.09*sin(b+j),L/n/4-.02,.47,.21,brick)
            if j%5==0:bar(t,-.52,1.77,.67,.99,3.54,brick)
    else:
        n=ceil(L/4.7)
        for j in range(n):
            t=L*j/n
            bar(t,-.32,h*.5,.48,.54,h,'a8a095')
            if i not in (2,3):bar(t,-4.18,h*.5,.44,.44,h,'a8a095')
            for s in (-1,1):bar(t+.1*s,-.32,h+.51,.041,.04,1.31,'645548')
            if j%3==2:bar(t+L/n*.5,-.27,1.22,L/n-.48,.32,2.44,'c69879')
        for y in (3.53,h):bar(L/2,-.18,y,L,.58,.41,'a8a095')

for i,((u,v),(x,z)) in enumerate(zip(p,p[1:])):
    prev=set(bm.verts)
    L=hypot(u-x,v-z)
    m=L/2
    axis=(atan2(z-v,u-x),x-X,Z-z)
    axes.append((L,axis))
    if key in ('weirRuins','weirFrame'):yardwall(L,i)
    else:
        color={'weir28':'bc6b46','weirShop':'dac8be','weirMill':stone}[key]
        bar(m,-.16,h/2-1.5,L,.32,h+3,color)
        if key=='weirMill':mill(L,i)
        else:
            shop=key=='weirShop'
            bar(m,.12,.27,L,.32,.61,'7c7265')
            bar(m,.18,h-.23,L,.4,.21,'a8a095')
            if not shop:
                for j in range(33):bar(m,.022,.64+j*.172,L,.046,.012,'95583e')
                bar(m,.15,3.54,L,.34,.13,'e0cba6')
            if L>6:
                n=round(L/(4.4 if shop else 3.37))
                for j in range(n):
                    t=L*(j+.5)/n
                    door=i==2 and j==n//2
                    pane(t,1.4 if door else 1.82,2.45 if shop else 1.65,'645548' if shop else '793d2e',2.65 if door else 1.72,3)
                    if door:
                        bar(t,.71,2.89,3.15,1.61,.14,'645548')
                        bar(t,.67,.085,2.84,1.38,.17,'a8a095')
                        bar(t,.26,1.41,.08,.11,2.43,white)
                    if not shop:
                        pane(t,5.26,1.65,'8e4a31',1.81,3)
                        if not door:
                            for q in range(-4,5):bar(t+q*.18,.29,1.82,.024,.036,1.84,white)
                            for y in (1.07,2.53):bar(t,.29,y,1.69,.041,.031,white)
    rotate(prev,*axis)
if key in ('weirRuins','weirFrame'):
    for y in ([.48] if key=='weirRuins' else [.48,3.6,h]):
        face([(x-X,Z-z,y) for x,z in p[:-1]],'91897e')
elif key=='weirMill':
    a,b,c,d=[(x-X,Z-z,h) for x,z in p[:-1]]
    def mid(x,y):return ((x[0]+y[0])/2,(x[1]+y[1])/2,h+2.91)
    r,q=mid(b,c),mid(d,a)
    face([a,b,r,q],cap)
    face([r,c,d,q],cap)
    rod(r,q,.116,'684f42')
else:
    verts,faces,slope,_=json.loads((root/'maps/roof-data.js').read_text().split('=',1)[1])[osm]
    for tri in faces:
        face([(verts[j][0]-X,Z-verts[j][1],h+verts[j][2]*slope) for j in reversed(tri)],'615753' if key=='weir28' else '68716d')
finish(key+'House','building')
for i,(L,axis) in enumerate(axes):
    prev=set(bm.verts)
    if key=='weirRuins':
        for j in range(int(L/3)):
            bar(1.48+3*j,-1.47,.56,.64,.45,.36,brick,j*.79)
    elif key=='weirFrame':
        bar(L/2,.01,1.02,L,.12,2.04,'637979')
        for j in range(ceil(L/2.5)):bar(j*2.5,.11,1.12,.1,.13,2.22,'645548')
    elif key=='weirMill':
        if i==0:
            for j in range(8):
                t=1.5+3.46*j
                bar(t,1.44,.89,3.44,.16,2.21,'a09d94')
                bar(t,1.44,2.02,3.47,.24,.14,'827d76')
                bar(t-1.68,1.44,.86,.17,.27,2.38,'827d76')
        if i==1:
            for t in (1.42,L-1.42):
                bar(t,.6,.21,1.21,.77,.43,stone)
    elif i==2:
        bar(L/2,.88,-.038,L,1.76,.11,'999287')
        if key=='weir28':
            for j in range(4):
                t=1.65+j*3.47
                if abs(t-L/2)<2:continue
                for a in (-1,1):bar(t+a*1.63,2.8,.78,.062,.063,1.64,white)
                for z in (.19,1.53):bar(t,2.8,z,3.26,.06,.062,white)
                for k in range(15):bar(t+(k-7)*.208,2.8,.83,.021,.022,1.34,'7f7867')
    rotate(prev,*axis)
if key=='weirRuins':
    for x in (646,651,657,666,673):
        for z in range(862,927,8):
            if x>657 and 870<z<910:continue
            for sign in (-1,1):bar(x-X+sign*1.12,Z-z,1.03,.37,.37,1.23,'776e62')
finish(key+'Site','site')
export(key+'-'+osm+'.blend',key+'Kit')
