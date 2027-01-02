"""Three arched entrances, OSM 108637775. 2011 panorama, estimated courtyard."""
import json
from math import hypot,atan2,pi,sin,cos
from mesh_kit import bar,bm,rod
from square_kit import face,rotate
from site_export import root,scene,finish,export

scene['osm']='108637775'
data=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
path=next(r[1] for r in data if len(r)>4 and r[4]==108637775)
p=[tuple(map(float,s.split(','))) for s in path[1:].split()]
X,Z=p[0]
wall,stone,trim,glass,iron='d6c6a5','83715d','efebe1','52667b','504737'
roof='615950'
h=7.2

def window(t,y,w,height):
    bar(t,.08,y,w+.31,.2,height+.25,'aa9474')
    bar(t,.19,y,w,.08,height,trim)
    for k in (-1,0,1):
        bar(t+k*w/3,.25,y,w/3-.08,.05,height-.15,glass if k else '617589')
    for s in (-1,1):bar(t,.29,y+s*height/6,w,.064,.071,trim)
    bar(t,.2,y-height/2,w+.19,.42,.09,stone)

def entry(t):
    bar(t,.07,1.24,2.77,.2,2.48,stone)
    bar(t,.204,1.23,2.12,.14,2.25,trim)
    for s in (-1,1):
        bar(t+s*.476,.3,1.47,.8,.059,1.41,glass)
        bar(t+s*.128,.38,1.19,.052,.09,.57,iron)
        bar(t+s*1.25,.25,1.18,.27,.54,2.36,'9b866a')
    def at(a,r,d):return t+r*cos(a),d,2.26+r*sin(a)
    for j in range(24):
        a,b=pi*j/24,pi*(j+1)/24
        face([(t,.27,2.26),at(b,1.03,.27),at(a,1.03,.27)],glass)
        for r,R,d,c in [(1,1.11,.34,trim),(1.11,1.42,.27,stone),(1.42,1.59,.48,'ac7c42')]:
            face([at(a,r,d),at(b,r,d),at(b,R,d),at(a,R,d)],c)
            face([at(a,R,d),at(b,R,d),at(b,R,0),at(a,R,0)],c)
        if 4<=j<20:
            a+=.008
            b-=.008
            face([at(a,1.59,.54),at(b,1.59,.54),at(b,2.02,.54),at(a,2.02,.54)],'af6643' if j%2 else 'b97450')
            face([at(a,2.02,.54),at(b,2.02,.54),at(b,2.02,0),at(a,2.02,0)],iron)
    # Five letter tiles over each arch in the 2011 street photograph.
    for j,glyph in enumerate(('0800 0448 0440','0008484000','0008244840','0008484000','00182840 0040 0001 4041')):
        a=pi/2+(j-2)*.223
        for line in glyph.split():
            points=[at(a+(int(u)-2)*.032,1.805+(int(v)-4)*.03,.557) for u,v in zip(line[::2],line[1::2])]
            for b,c in zip(points,points[1:]):rod(b,c,.015,trim,n=4)
    for k in (-1,0,1):bar(t+k*.51,.32,2.67,.065,.06,.82,trim)
    bar(t,.35,2.28,2.13,.08,.096,trim)

for i,((x,z),(u,v)) in enumerate(zip(p,p[1:])):
    L=hypot(u-x,v-z)
    m=L/2
    axis=atan2(z-v,u-x),x-X,Z-z
    prev=set(bm.verts)
    bar(m,-.13,h/2-.9,L,.28,h+1.8,wall)
    bar(m,.05,.06,L,.16,1.21,stone)
    bar(m,.048,3.98,L,.13,.17,'ad976e')
    bar(m,.12,h-.02,L+.48,.53,.18,roof)
    for t in (.37,L-.37):
        bar(t,.09,h/2,.72,.24,h,stone)
        for k in range(26):bar(t,.22,.15+k*.27,.71,.025,.02,'a49175')
    if not i:
        front=axis
        centre=m
        for j in range(-2,3):window(m+4.51*j,5.58,3.09,2.51)
        for j in (-1,0,1):entry(m+j*4.44)
    elif i==1:
        side=axis
        door=L-2
        for j in range(3):window((j+.5)*L/3,5.42,1.98,2.01)
        bar(door,.14,1.61,1.85,.29,2.42,iron)
        for k in (-1,1):
            bar(door+k*.45,.31,1.63,.8,.08,2.23,glass)
            bar(door+k*.11,.39,1.54,.052,.09,.48,trim)
        bar(door,.89,2.91,2.87,1.8,.18,'302d30')
        bar(door,.18,3.44,3.36,.25,.81,trim)
        for j,glyph in enumerate(('00084840','002840 1443','00284840','002840 1443','00024240 12083832','0800','0848 482000','0008244840')):
            for line in glyph.split():
                pts=[(door+1.46-j*.38-int(a)*.067,.33,3.44+(int(b)-4)*.06) for a,b in zip(line[::2],line[1::2])]
                for a,b in zip(pts,pts[1:]):rod(a,b,.026,iron,n=5)
    elif L>6:
        n=round(L/3.6)
        for j in range(n):
            t=(j+.5)*L/n
            window(t,5.42,1.98,2.01)
            if i==4 and j==n//2:
                bar(t,.12,1.27,1.63,.19,2.54,'60524b')
                bar(t,.56,2.73,2.28,1.34,.14,roof)
                bar(t+.48,.26,1.18,.055,.09,.42,trim)
            else:window(t,1.99,1.74,1.74)
    rotate(prev,*axis)
# Two interlocking pitched roofs.
for j,(width,depth,peak) in enumerate(((28.12,13.3,1.95),(19.35,11.44,1.5))):
    prev=set(bm.verts)
    t=centre
    near=-13.24 if j else .28
    far=near-depth-.42
    left,right=t-width/2-.27,t+width/2+.27
    a,b,c,d=[(x,y,h) for x,y in [(left,near),(right,near),(right,far),(left,far)]]
    e,f=[(x,(near+far)/2,h+peak) for x in (left+4.5,right-4.5)]
    for q in ([a,b,f,e],[b,c,f],[c,d,e,f],[d,a,e]):
        face(q[::-1],roof)
    for v,w in [(a,e),(b,f),(c,f),(d,e),(e,f)]:rod(v,w,.071,'4f4842')
    rotate(prev,*front)
finish('sotniArchesHouse','building')
prev=set(bm.verts)
bar(centre,1.14,-.17,15.2,2.28,.64,'928778')
bar(centre,2.18,.15,15.22,.19,.038,'b7aa98')
rotate(prev,*front)
prev=set(bm.verts)
for j in range(3):
    depth=1.95-.32*j
    bar(door,depth/2,.14*j+.07,2.8,depth,.14,'928778')
rotate(prev,*side)
finish('sotniArchesStep','site')
prev=set(bm.verts)
for j in range(6):bar(centre,2.85+j*1.13,.026,6.12,1.115,.049,'a39e93')
rails=[]
for s in (-1,1):
    t=centre+s*9.02
    bar(t,5.52,.028,11.15,2.75,.055,'706747')
    if s==1:
        for post in (t-1.08,t+1.08):bar(post,5.75,1.93,.074,.074,3.8,iron)
        bar(t,5.75,2.14,2.48,.13,2.64,trim)
        for k in (-1,1):
            bar(t+k*.6,5.84,2.21,1.12,.08,1.81,'71849a' if k<0 else '788e99')
            for j in range(6):bar(t+k*.6,5.91,1.65+j*.21,.98,.04,.055,trim)
        for k in range(12):
            def hoop(a):return t+1.21*cos(a),5.75,3.43+1.21*sin(a)
            rod(hoop(k*pi/12),hoop((k+1)*pi/12),.036,iron,n=5)
    for u,v,dx,dy in [(t,4.14,11.2,0),(t,6.9,11.2,0),(t-5.6,5.52,0,2.76),(t+5.6,5.52,0,2.76)]:
        rails.append([u,v,dx or .08,dy or .08])
        bar(u,v,.09,dx or .16,dy or .16,.17,'938b79')
        for z in (.23,.49):bar(u,v,z,dx or .04,dy or .04,.038,iron)
        n=round((dx+dy)/.22)
        for k in range(n+1):
            f=k/n-.5
            bar(u+dx*f,v+dy*f,.36,.032,.032,.44,'bbb6a9')
rotate(prev,*front)
finish('sotniArchesSite','site')
export('sotniArches-108637775.blend','sotniArchesKit',layout=True)
with (root/'maps/assets/sotniArchesKit.js').open('a') as f:
    dx,dz=(p[1][0]-X)/(centre*2),(p[1][1]-Z)/(centre*2)
    masks=[[X+t*dx+d*dz,Z+t*dz-d*dx,dx,dz,w,b] for t,d,w,b in
           [(centre,1.14,7.6,1.14),(centre,5.675,3.06,3.39)]]
    f.write('const sotniArchesPaths='+json.dumps(masks)+'\n')
    f.write('const sotniArchesRails='+json.dumps(rails)+'\n')
