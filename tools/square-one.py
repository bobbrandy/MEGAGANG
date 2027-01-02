"""House 1/13, Torhova Square. Local +Y faces the square, in metres."""
import json
from math import atan2, cos, sin, pi, hypot
from mesh_kit import bm,slot_for,bar,rod
from site_export import root,scene,finish,export

scene['osm']='96713005'
a=atan2(37.71,35.5)
def local(x,z):
    return ((x-780.46)*cos(a)+(z-226.685)*sin(a),(x-780.46)*sin(a)-(z-226.685)*cos(a))
verts,faces,slope,tone=json.loads((root/'maps/roof-data.js').read_text().split('=',1)[1])[scene['osm']]
rows=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
path=next(r[1] for r in rows if len(r)>4 and r[4]==96713005)
plan=[local(*map(float,s.split(','))) for s in path[1:].split()[:-1]]
from square_kit import cream,base,blue,iron,stone,face,rotate,window,balcony
pitch=hypot(35.5,37.71)/13
for i,(x,y) in enumerate(plan):
    u,v=plan[(i+1)%len(plan)]
    length=hypot(u-x,v-y)
    before=set(bm.verts)
    for z,h,c in ((-.69,2.52,base),(7.32,13.54,'c69970')):
        face([(0,0,z-h/2),(0,0,z+h/2),(length,0,z+h/2),(length,0,z-h/2)],c)
    for z,w,h,c in ((.56,.19,.12,stone),(13.35,.35,.19,cream),(13.68,.56,.52,'d6c6ad'),(14,.86,.19,cream)):
        bar(length/2,.016,z,length+w*.65,w,h,c)
    # Five barred arches on the Mudroho end. The two shops face the square.
    n=13 if i==1 else 5 if i==2 else max(1,round(length/3.75))
    for j in range(n):
        t=length*(j+.5)/n
        bar(t,.22,13.21,.38,.38,.29,cream)
        for k,z in enumerate((2.12,5.38,8.61,11.79)):
            if not k and (i==2 or i==1 and j in (2,3,4,8,9,10)):
                shop=i==1 and j in (3,9)
                bar(t,.11,1.31,3.04,.23,2.63,cream)
                bar(t,.25,1.28,2.71,.12,2.56,'44515b')
                for r in range(16):
                    p,q=pi*r/16,pi*(r+1)/16
                    def arc(w,a):return (t+w*cos(a),.33,2.54+w*.81*sin(a))
                    face([(t,.33,2.54),arc(1.36,q),arc(1.36,p)],'495866')
                    face([arc(1.36,q),arc(1.52,q),arc(1.52,p),arc(1.36,p)],cream)
                bar(t,.38,2.54,2.76,.1,.09,cream)
                for d in (-.69,0,.69):bar(t+d,.39,1.65,.062,.1,3.23,cream)
                if shop:
                    for d in (-.13,.13):bar(t+d,.47,1.13,.042,.08,.51,'d4b77a')
                else:
                    bar(t,.39,.45,2.71,.24,.89,'955e4b')
                if i==2:
                    for m in range(-8,9):
                        h=1.6+1.06*(1-(m*.115)**2)**.5
                        bar(t+.15*m,.48,.92+h/2,.032,.04,h,iron)
                    for h in (1,1.85,2.57):bar(t,.49,h,2.65,.05,.04,iron)
                if i==1 and j in (2,4):
                    for row in (1.1,1.7):
                        bar(t,.5,row,2.6,.16,.07,stone)
                        for m in range(15):
                            h=.21+.05*((m+int(row*10))%4)
                            bar(t-1.16+.165*m,.49,row+.035+h/2,.14,.12,h,
                                ('915146','c49b62','537069','cfb78c','714449')[(j+m)%5])
                continue
            if i==1 and j==6 and not k:
                bar(t,.13,1.53,2.14,.28,3.06,cream)
                bar(t,.3,1.42,1.87,.13,2.84,'533b31')
                bar(t,.41,1.41,.054,.1,2.8,stone)
                for d in (-.21,.21):bar(t+d,.47,1.15,.048,.12,.52,'c6a571')
                continue
            deck=k and ((i==1 and j in (1,3,5,7,9,11)) or
                        (i==2 and j in (1,4) and k>=2) or (i==0 and j==2) or (i==5 and j==3))
            window(t,z-.16 if deck else z,1.42,2.31 if deck else 1.86)
            if deck:balcony(t,z-1.42,i==1 and (j,k) in ((1,1),(3,2)))
            if k:bar(t,.11,z+1.09,1.71,.29,.12,'9f714f')
    if length>9:rod((.28,.17,.1),(.28,.17,13.4),.072,blue)
    if i==2:
        bar(length/2,.127,-.36,length,.29,2.46,'945845')
        rod((.5,.25,4.01),(length-.5,.25,4.01),.043,'bf9247')
        awning=set(bm.verts)
        bar(18.45,1.05,2.52,3.54,2.12,.13,'4d505c')
        for vertex in set(bm.verts)-awning:vertex.co.z-=.21*(vertex.co.y-1)
        for x0 in (16.71,17.58,18.45,19.32,20.19):
            rod((x0,.11,2.78),(x0,2.1,2.37),.026,iron,n=5)
        bar(18.45,2.12,2.27,3.61,.083,.15,iron)
        for t in (17.04,19.86):rod((t,.52,1.8),(t,1.97,2.22),.044,iron)
    rotate(before,atan2(v-y,u-x),x,y)
for indices in faces:
    f=bm.faces.new([bm.verts.new((*local(*verts[i][:2]),14.08+verts[i][2]*slope)) for i in indices])
    f.normal_update()
    if f.normal.z<0:f.normal_flip()
    f.material_index=slot_for('535256')
for t in (-16,-10,8,16):
    bar(t,-4,14.95,.86,1.08,2.17,'986e52')
    bar(t,-4,16.06,1.02,1.22,.14,stone)
for side,col in ((-1,'943431'),(1,'56483e')):
    bar(side*3*pitch,.54,3.71,5.77,.25,.64,col)
finish('squareOneHouse','building')

# Street bench and railing. Two gaps leave access to the side pavement.
x,y=plan[2]
before=set(bm.verts)
for j in range(3):
    bar(2.28,1.03+.16*j,.44,2.24,.146,.069,'88533a')
    bar(2.28,.92,.62+j*.148,2.24,.078,.115,'88533a')
for s in (-1,1):
    bar(2.28+s*.89,1.2,.19,.085,.47,.47,iron)
    bar(2.28+s*.89,.84,.59,.074,.08,.71,iron)
    rod((2.28+s*.89,1.39,.45),(2.28+s*.89,1.39,.69),.033,iron)
    rod((2.28+s*.89,1.39,.69),(2.28+s*.89,.84,.69),.035,iron)
# Keep the mapped footway 1.56 m from the wall clear.
for vertex in set(bm.verts)-before:
    vertex.co.y-=.59
    vertex.co.z-=.035
rail=set(bm.verts)
for j in (*range(8),*range(12,21)):
    t=.85+j*.9
    for z in (.12,.78):bar(t,4.52,z,.9,.047,.044,'d5c9ad')
    bar(t-.44,4.52,.34,.048,.055,.92,'944337')
    for k in range(12):
        def loop(q):return (t+.423*cos(q),4.52,.45+.316*sin(q))
        rod(loop(k*pi/6),loop((k+1)*pi/6),.022,cream,n=5)
# Follow the crossfall on Yaroslav Mudryi Street (samples in route-check).
for vertex in set(bm.verts)-rail:
    vertex.co.z+=-.404+.006*vertex.co.x
rotate(before,atan2(plan[3][1]-y,plan[3][0]-x),x,y)
finish('squareOneStreet','site')
export('square-one-96713005.blend','squareOneSite')
