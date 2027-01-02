"""Hotel Sobornyi. Local east, north and height at (439.75,527.45)."""
from math import sin,cos,pi,hypot
from mesh_kit import bm,bar,rod,slot_for,Matrix
from site_export import scene,finish,export

scene['osm']='284503441'
cream,gold,stone,iron,glass='f4ece2','e7ac7d','a69c90','49494a','566878'
panes=[]
def drum(y,r,h,c,top=None):
    rod((0,0,y-h/2),(0,0,y+h/2),r,c,top,96)
def radial(a,r,y,w,d,h,c):
    prior=set(bm.verts)
    bar(0,-r,y,w,d,h,c)
    rot=Matrix.Rotation(a,4,'Z')
    for v in set(bm.verts)-prior:v.co=rot @ v.co

drum(1.86,11.23,3.72,stone)
drum(7.7,11.15,8,gold)
drum(3.77,11.32,.19,cream)
drum(11.62,11.4,.28,cream)
drum(12.58,11.18,1.73,'647582')
drum(13.54,11.65,.23,cream)
drum(13.83,11.57,.4,iron,5)
drum(15.85,3.8,3.92,'923d32',.03)
for i in range(20):
    a=i*pi/10
    rod((3.81*sin(a),3.81*cos(a),13.9),(0,0,17.82),.035,'71392f',n=5)
for y in (11.77,13.43):drum(y,11.51,.094,cream)
for z in (11.43,11.52):drum(z,11.31,.046,cream)
for i in range(52):radial(i*pi/26,11.2,12.6,.074,.11,1.79,cream)
for i in range(26):
    a=i*pi/13
    if i in (12,13,14):continue
    for y in (2,5.63,9.24):
        if y==2 and i in (5,6,7,8):continue
        w=.97 if i%2 else 2.47
        panes.append((a,11.26,y,w,2.88))
        for s in (-1,1):
            radial(a,11.31,y+s*1.44,w+.14,.14,.088,cream)
            radial(a+s*w/22.6,11.3,y,.061,.14,2.88,cream)
        if w<1:
            radial(a,11.32,y-.34,w,.081,.055,iron)
        radial(a,11.32,y+.66,w,.08,.07,cream)
        if w>1.65:radial(a,11.32,y,.065,.09,2.88,cream)
        radial(a,11.34,y-1.48,w+.21,.37,.09,cream)

# North entrance block and its recessed vertical glazing.
bar(1,12.22,6.42,9.5,6.8,12.84,gold)
for h,c in [(3.72,cream),(10.7,cream),(12.64,cream),(12.93,iron)]:
    bar(1,12.22,h,9.79,7.11,.16,c)
for side in (-1,1):
    bar(5.79,12.22+side*2.91,6.35,.24,.31,12.68,cream)
    bar(5.91,12.22+side*1.25,6.81,.22,.21,6.73,cream)
bar(5.84,12.22,6.81,.15,2.46,6.61,glass)
bar(5.98,12.22,6.81,.13,.073,6.57,cream)
for h in (4.39,6.42,8.48):bar(6,12.22,h,.15,2.49,.085,cream)
for j in range(14):
    a=j*pi/14
    rod((5.94,12.22+1.54*cos(a),10.75+1.36*sin(a)),
        (5.94,12.22+1.54*cos(a+pi/14),10.75+1.36*sin(a+pi/14)),.081,cream)
for x,y,width in [(11.24,-.55,7.85),(5.87,12.22,2.7)]:
    bar(x,y,2.04,.36,width,2.74,cream)
    n=6 if width>3 else 2
    for j in range(n):
        bar(x+.2,y+((j+.5)/n-.5)*width,2.11,.13,width/n-.09,2.29,glass)
    for s in (-1,1):bar(x+.32,y+s*.17,1.99,.09,.062,.64,cream)
    bar(x+.65,y,3.54,1.69,width+.52,.16,iron)
for s in (-1,1):
    rod((11.37,-.55+s*3.93,0),(11.37,-.55+s*3.93,3.55),.26,cream,n=12)
    rod((6.24,12.22+s*1.65,3.5),(8.64,12.22+s*1.65,3.5),.05,iron)
bar(7.23,12.22,3.54,2.91,3.46,.096,'9aadb2')
bar(12.37,-.55,3.98,.24,8.28,.92,'182539')
finish('sobornyiHouse','building')

# Keep panes separate so the browser can use one reflective draw call.
for a,r,y,w,h in panes:
    quad=[bm.verts.new((r*sin(a)+u*cos(a),-r*cos(a)+u*sin(a),y+z))
          for u,z in [(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)]]
    bm.faces.new(quad).material_index=slot_for(glass)
finish('sobornyiWindows','buildingGlass')

for start,end,y,half in [(9.62,14.51,-.55,4.48),(5.73,10.03,12.22,1.93)]:
    for j in range(6):
        outer=end-j*.46
        bar((outer+start)/2,y,.155*(j+.5),outer-start,2*half,.155,stone)
        bar(outer,y,.155*(j+1)-.027,.049,2*half,.055,cream)
    for s in (-1,1):
        d=y+s*(half-.19)
        for j in range(6):
            x=end-.23-j*.46
            rod((x,d,(j+1)*.155),(x,d,(j+1)*.155+.91),.034,iron)
        for h in (.48,1.065):
            rod((end-.23,d,h),(end-2.53,d,h+.775),.036,iron)
            rod((end-2.53,d,h+.775),(start+.38,d,h+.775),.036,iron)
finish('sobornyiStairs','site')

# Wrought iron sections flank the east approach, with an opening to the north.
for lo,hi in [(-12,-5.7),(4.65,9.75),(14.64,18.64)]:
    n=round((hi-lo)/1.8)
    pitch=(hi-lo)/n
    for j in range(n+1):
        d=lo+j*pitch
        bar(16,d,.57,.076,.076,1.14,iron)
        bar(16,d,1.15,.115,.115,.066,iron)
        rod((16,d,1.18),(16,d,1.27),.062,iron,.012,n=6)
        if j==n:continue
        for h in (.16,.81,1):bar(16,d+pitch/2,h,.049,pitch,.051,iron)
        for k in range(1,9):
            bar(16,d+k*pitch/9,.55,.027,.029,.86,iron)
        for k in range(12):
            a=k*pi/6
            rod((16.04,d+pitch/2+.27*cos(a),.52+.27*sin(a)),
                (16.04,d+pitch/2+.27*cos(a+pi/6),.52+.27*sin(a+pi/6)),.022,iron,n=5)
for j in range(8):
    d=-6.32-j*.81
    rod((14.61,d,0),(14.61,d,1.31),.44,'354c32',.51)
    rod((14.61,d,1.31),(14.61,d,3.66+.25*sin(j)),.51,'465f3d',.059)
for j in range(10):
    for k in range(3):
        bar(10.49+j*.91,12.22+(k-1)*.92,.013,.909,.918,.064,'bbb5a8' if (j+k)%2 else 'b1ab9f')
finish('sobornyiGarden','grounds')
export('sobornyi-284503441.blend','sobornyiSite')
