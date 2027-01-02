"""Trade Square 18, street elevation from the 2011 panoramas. Metres."""
import math
from mesh_kit import bar as b, rod
from site_export import scene, finish, export
scene['osm']='129649728'
L=math.hypot(27.5,28.81)
m=L/2
brick='b26b4a'
cream='e6d3ac'
white='e7e4dc'
iron='514944'
# Local X starts at the end closest to the cinema. Local Y points to the street.
b(m,-5.975,6.83,L,11.95,13.7,brick)
b(m,-5.975,.39,L+.18,12.13,.8,'805846')
b(m,-5.975,13.52,L+.36,12.31,.27,'8f5036')
b(m,-5.975,13.76,L+.71,12.66,.22,'584744')
# Fine parapet rail above the corbelled brick band.
b(m,.13,14.48,L,.044,.044,iron)
for i in range(90):b(.17+i*(L-.34)/89,.13,14.17,.025,.025,.62,iron)
for x in (8,29.3):
    b(x,-5,14.31,1.58,1.05,1.26,'98573b')
    b(x,-5,14.98,1.78,1.24,.15,'695047')
# Two pale dishes, one on the blue balcony and one on the masonry.
for x,d,h in [(25.85,1.66,12.37),(16.16,.52,11.38)]:
    rod((x-.22,d-.58,h-.33),(x,d,h),.037,iron)
    rod((x,d,h),(x,d+.14,h+.045),.13,white,.43,n=16)
    rod((x,d+.14,h-.31),(x,d+.51,h+.06),.018,iron)
    rod((x,d+.51,h+.06),(x,d+.59,h+.08),.049,'a39e92')
for j in range(60):
    b(m,.008,4.23+j*.15,L,.02,.013,'c88560')
for i in range(92):
    b(.3+.43*i,.12,13.29,.21,.23,.24,'9c593c')
for x in (.25,19.65,L-.25):
    rod((x,.22,.21),(x,.22,13.6),.084,'854937')
    for j in range(6):b(x,.22,.47+j*2.35,.2,.22,.056,iron)
def pane(x,d,z,w,h,color,glass,cols=2,side=1):
    b(x,d,z,w,.16,h,color)
    b(x,d+.095*side,z,w-.14,.052,h-.15,glass)
    for k in range(1,cols):
        b(x-w/2+w*k/cols,d+.13*side,z,.057,.063,h-.1,color)
    b(x,d+.13*side,z+.26*h,w,.065,.057,color)
    b(x,d+.11*side,z-h/2,w+.18,.23,.085,'b7aa99')
for j in range(4):
    z=2.49+j*3.13
    for i in range(13):
        if not j and i==6:continue
        pane(2.1+i*2.97,-12.04,z,1.54,1.89,white,'514f4f',side=-1)
    if not j:continue
    for i,x in enumerate((6.3,8.85,15.1,17.74,21.65,24.31,30.68,33.15)):
        pane(x,.12,z,1.36,1.91,(white,'5e4739','d7cdbf')[(i+2*j)%3],
             ('414c57','5f5750','354a4c')[(i+j)%3])
    for n,x in enumerate((3.36,12.05,27.54,36.44)):
        base=z-1.42
        b(x,.78,base,3.8,1.59,.16,'b4a79a')
        if (n,j) in ((0,3),(2,2),(2,3),(3,1)):
            pane(x,.14,z-.19,2.52,2.37,'4d644e' if j!=3 else iron,'3b5155',3)
            for k in range(16):
                b(x-1.72+k*.23,1.5,base+.58,.038,.047,1.1,iron)
            for h in (.28,1.1):b(x,1.5,base+h,3.63,.068,.07,iron)
            for s in (-1,1):
                b(x+s*1.78,.79,base+1.1,.07,1.52,.07,iron)
            if j==3:
                color='42644c' if n==0 else '375278'
                for s in (-1,1):
                    b(x+s*1.78,1.5,base+1.97,.047,.05,1.89,color)
                    rod((x+s*1.78,.09,base+2.35),(x+s*1.78,1.5,base+2.89),.027,color)
                b(x,1.5,base+1.12,3.67,.092,.063,color)
            if j==3:b(x,.84,base+2.94,3.96,1.87,.14,'5c4337')
        else:
            c=white if n==1 or j==1 else ('80604c' if j==3 else 'aaa69b')
            b(x,.81,base+.56,3.6,1.52,1.08,c)
            b(x,.81,base+2,3.48,1.46,1.91,'55616a')
            pane(x,1.57,base+2,3.64,1.96,c,'445261',5)
            for s in (-1,1):
                for h in (1.1,2.51,2.94):b(x+s*1.78,.8,base+h,.09,1.52,.09,c)
            b(x,.82,base+3.03,3.85,1.74,.12,'61554e')
# Cream rustication stops at the exposed brick stairwell.
b(16,.19,2.45,31.98,.49,3.43,cream)
for j in range(7):b(16,.447,.94+j*.48,31.99,.04,.045,'b69b76')
for x in (3.4,12,16,19.7,23.6,27.65):
    pane(x,.62,2.53,3.26,2.48,white,'3a4651',3)
for x in (6.56,14.3,21.75,31.54):
    b(x,.82,2.41,1.89,.2,2.96,white)
    b(x,.94,2.42,1.63,.076,2.74,'41515a')
    b(x,1.02,2.41,.066,.08,2.87,white)
    b(x,1.02,3.35,1.73,.08,.08,white)
    b(x+.21,1.12,2.16,.038,.08,.54,'cba770')
for x,w,c in [(4.8,6.75,'81414b'),(14.55,5.2,'355271'),(19.2,4.1,'945727'),(23.12,3.65,'ab3256'),(31.52,3.1,'415674')]:
    b(x,1.44,4,w,2.21,.16,iron)
    b(x,2.52,4.08,w,.16,.78,c)
for x in (6.1,9.12,14.4,20.9,24.8,31.1):
    rod((x,2.24,1),(x,2.24,3.98),.06,white)
for x in (34.55,37.25):pane(x,.15,2.48,1.53,1.96,'6f4a38','4d5053')
b(m,-12.12,1.54,2.12,.33,3.1,'534b43')
b(m,-12.74,3.12,3.01,1.75,.17,'655351')
finish('trade18Brick','building')
for x,w in ((5.1,8.2),(18.3,13.7),(31.54,3.08)):
    for i in range(7):
        b(x,3.17-i*.18,.075+i*.15,w,5.23-i*.36,.15,'b38460')
        b(x,5.78-i*.36,.14+i*.15,w,.064,.034,'dfb88c')
    for t in (x-w/2+.1,x+w/2-.1):
        for j in range(7):
            rod((t,5.59-j*.36,.14+j*.15),(t,5.59-j*.36,1.13+j*.15),.026,iron,n=6)
        for z in (.47,.74):
            rod((t,5.59,z),(t,3.43,z+.9),.022,iron,n=5)
        rod((t,5.59,1.13),(t,3.43,2.03),.045,iron)
        rod((t,3.43,2.03),(t,1,2.03),.045,iron)
for x,w in ((10.35,2.23),(27.7,5.1)):
    # Low beds under the raised terrace, clear of the stair nosings.
    b(x,4.52,.085,w-.13,1.31,.17,'514136')
    b(x,5.19,.12,w-.07,.11,.24,'b4a296')
    for s in (-1,1):
        b(x+s*(w/2-.07),4.52,.12,.1,1.39,.24,'aa978b')
        rod((x+s*(w/2-.13),3.7,1.34),(x+s*(w/2-.13),3.7,1.97),.028,iron)
    for j in range(1,round(w/.31)):
        b(x-w/2+.13+j*(w-.26)/round(w/.31),3.7,1.64,.025,.025,.64,iron)
    for h in (1.63,1.96):
        rod((x-w/2+.13,3.7,h),(x+w/2-.13,3.7,h),.034,iron)
    b(x,2.01,.5,w,3.28,1,'c29265')
    b(x,3.68,.64,w,.23,1.31,'d6b187')
    b(x,3.68,1.33,w+.06,.29,.075,'e5cbaa')
for j in range(3):b(m,-12.94+j*.15,.065+.13*j,2.75,1.94-.3*j,.13,'998a7d')
finish('trade18Terrace','site')
export('trade-129649728.blend','tradeEighteen')
