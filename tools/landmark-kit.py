"""Generate architectural groups in Blender. Dimensions in metres, upright Z."""
import json,sys
from math import sin,cos,pi
from pathlib import Path
from mathutils import Matrix
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'tools'))
from mesh_kit import bpy,bm,slot_for,kit,bar,rod,save,stone,lime,brass,zinc,iron

white='f5f2e7'
honey='eac579'
slate='466b62'
green='266249'
gold='e2ae42'
glass='3e515e'
oak='673c2e'

def drum(x,y,z,r,h,color,r2=None,n=24):
    rod((x,y,z),(x,y,z+h),r,color,r2,n)

def panel(x,y,z,w,d,h,color,az=0):
    before=set(bm.verts)
    bar(0,0,0,w,d,h,color)
    transform=Matrix.Translation((x,y,z)) @ Matrix.Rotation(az,4,'Z')
    for v in set(bm.verts)-before:
        v.co=transform@v.co

def triangle(points,c):
    bm.faces.new([bm.verts.new(p) for p in points]).material_index=slot_for(c)

def arch(x,y,z,w,h,az=0,frame=white,pane=glass):
    c,s=cos(az),sin(az)
    def p(a,b,d):
        return x+c*a-s*b,y+s*a+c*b,z+d
    top=h-w/2
    panel(*p(0,0,top/2),w,.12,top,pane,az)
    for side in (-1,1):
        panel(*p(side*w/2,.045,top/2),.12,.19,top,frame,az)
    panel(*p(0,.067,.005),w+.32,.31,.16,frame,az)
    panel(*p(0,.081,top),w,.09,.08,frame,az)
    panel(*p(0,.088,h/2),.069,.095,h,frame,az)
    for j in range(10):
        def edge(i,r):
            return p(r*cos(i*pi/10),.063,top+r*sin(i*pi/10))
        a,b=edge(j,w*.5),edge(j+1,w*.5)
        triangle([a,b,p(0,.063,top)],pane)
        triangle([a,b,edge(j+1,w*.5+.13),edge(j,w*.5+.13)],frame)

def cross(x,y,z,size):
    drum(x,y,z,.17*size,.29*size,gold,.12*size,10)
    bar(x,y,z+size,.079*size,.079*size,1.79*size,gold)
    bar(x,y,z+1.26*size,1.02*size,.081*size,.076*size,gold)
    bar(x,y,z+1.64*size,.46*size,.082*size,.061*size,gold)

def cupola(x,y,z,r,color,bulb=False):
    profile=[(0,.74),(.15,.95),(.41,1),(.67,.87),(1.05,.42),(1.36,.1),(1.48,.06)] if bulb else [(0,1),(.19,.98),(.4,.91),(.61,.79),(.78,.61),(.89,.46),(1,.19)]
    for (a,b),(u,v) in zip(profile,profile[1:]):
        drum(x,y,z+a*r,r*b,(u-a)*r,color,v*r,32)
    for j in range(12):
        c,s=cos(j*pi/6),sin(j*pi/6)
        for (a,b),(u,v) in zip(profile,profile[1:]):
            rod((x+c*b*r,y+s*b*r,z+a*r),(x+c*v*r,y+s*v*r,z+u*r),.029,brass if color==gold else '759080',n=4)
    tip=z+profile[-1][0]*r
    drum(x,y,tip,r*.19,.28,gold,r*.12)
    cross(x,y,tip+.28,max(.62,r*.29))

def belt(x,y,z,w,d,c):
    bar(x,y,z+.13,w+.22,d+.22,.26,c)
    bar(x,y,z+.37,w+.55,d+.55,.19,white)
    bar(x,y,z+.5,w+.67,d+.67,.08,stone)

def rotunda(x,y,z,r,height,n,color):
    drum(x,y,z,r,height,color,n=n*2)
    for h in (0,height-.15):
        drum(x,y,h+z,r+.24,.2,white,n=n*2)
    for j in range(n):
        a=j*2*pi/n
        arch(x-sin(a)*(r+.04),y+cos(a)*(r+.04),z+.53,min(1.34,r*.43),height-.94,a)

# Mary Magdalene. Cruciform nave and transept, east apse and attached belfry.
for x,y,w,d in [(0,1.2,14.4,25.9),(0,-.7,30.2,13.3)]:
    bar(x,y,4.87,w,d,9.74,honey)
    bar(x,y,.51,w+.21,d+.21,1.02,stone)
    belt(x,y,9.52,w,d,white)
    bar(x,y,10.22,w+.45,d+.45,.39,slate)
drum(0,-11.3,.04,6.69,9.78,honey)
drum(0,-11.3,9.67,6.89,.38,white)
drum(0,-11.3,10.05,6.95,2.4,slate,.24)
for j in range(-2,3):
    a=pi+j*.56
    arch(-6.72*sin(a),-11.3+6.72*cos(a),2.22,1.6,5.77,a)
for s in (-1,1):
    for j in (-1,0,1):
        arch(15.15*s,-.65+j*3.46,2.05,1.82,5.8,-s*pi/2)
        arch(s*(9.11+2.32*(j+1)),6,2.04,1.43,5.73)
    for j in (-1,1):
        bar(15.13*s,-.7+j*6.14,4.9,.37,.77,9.8,white)
    for t in (4.72,6.37):
        drum(t*s,16.91,.54,.51,8.48,white,.423,12)
        for h,r,H in [(.29,.72,.47),(.75,.64,.19),(8.64,.58,.23),(8.92,.74,.34)]:
            drum(t*s,16.91,h,r,H,white,n=12)
    bar(s*3.62,16.58,11.03,7.88,1.76,.32,white,s*.315)
    bar(s*3.71,12.25,11.18,7.92,10.43,.2,slate,s*.315)
    arch(s*4.86,14.19,2.15,1.42,5.43)
triangle([(-7.3,17.04,9.91),(7.3,17.04,9.91),(0,17.04,12.26)],honey)
bar(0,16.49,9.48,14.88,2.23,.84,white)
for i in range(3):
    bar(0,16.52,.083+i*.168,14.87-i*.46,5.76-i*.57,.168,'b9af9f')
arch(0,14.24,.54,3.8,6.73,pane=oak)
for x in (-.98,.98):
    bar(x,14.39,2.49,1.68,.081,3.46,'834e37')
    bar(.21*x,14.49,2.16,.075,.17,.67,brass)
rotunda(0,-1.67,10.28,6.32,5.92,12,honey)
cupola(0,-1.67,16.34,6.71,gold)
for z,w,h in [(10.27,8.36,5.4),(16.21,6.56,5.17)]:
    bar(0,11.6,z+h/2,w,w,h,honey)
    belt(0,11.6,z+h-.03,w,w,white)
    for j in range(4):
        a=j*pi/2
        arch(-sin(a)*(w*.5+.05),11.6+cos(a)*(w*.5+.05),z+.45,w*.39,h-.7,a,pane='383634')
        for s in (-1,1):
            t=w*.41*s
            panel(t*cos(a)-sin(a)*w*.51,11.6+t*sin(a)+cos(a)*w*.51,z+h/2,.49,.43,h,white,a)
drum(0,11.6,21.88,4.93,2.15,slate,2.13,8)
drum(0,11.6,24,1.96,2.45,honey,n=8)
cupola(0,11.6,26.43,2.12,gold)
save('magdalene')

# Panteleimon. Stepped nave and green domes.
for y,w,d,h in [(-.12,11.84,8.99,7.32),(6,7.61,8.86,5.07),(11.3,5.5,4.37,5.7)]:
    bar(0,y,h*.5,w,d,h,white)
    belt(0,y,h-.22,w,d,lime)
    bar(0,y,h+.56,w+.83,d+.85,.44,green)
    for side in (-1,1):
        for j in (-1,1):
            arch(side*(w*.5+.07),y+j*d*.22,1.24,1.1,h-2.02,-side*pi/2,stone)
drum(0,-6,0,3.72,5.37,white,n=12)
drum(0,-6,5.3,3.97,1.57,green,.07,12)
arch(0,13.58,.16,2.17,3.51,frame=stone,pane=oak)
for x in (-1.6,1.6):
    drum(x,14.51,.02,.145,3.8,white)
bar(0,14,3.89,3.88,2.28,.27,green)
for y,z,r,H in [(0,8.06,4.21,3.32),(10.88,6.11,2.69,4.33)]:
    drum(0,y,z-.13,r*1.6,1.63,green,r,8)
    rotunda(0,y,z+1.5,r,H,8,white)
    cupola(0,y,z+H+1.68,r*1.054,green,True)
save('panteleimon')

# Four-metre curtain wall sections. Individual blue and grey panes.
blue='236293'
silver='b7c1c4'
red='a8282a'
for kind,palette,trim in [('storefront',['32495a','475d6b','3e515b'],silver),('blueShop',['406778','415d6b','416478'],blue)]:
    bar(0,0,1.98,4,.2,3.96,'c9ccc9')
    for j in range(3):
        x=(j-1)*1.32
        bar(x,.13,1.579,1.29,.156,2.77,palette[j])
        bar(x,.218,2.17,1.29,.061,.071,trim)
        bar(x-.65,.221,1.57,.082,.09,2.827,trim)
        bar(x,.223,.48,1.31,.064,.043,trim)
    bar(0,.176,.136,4,.27,.24,zinc)
    bar(0,.193,3.47,4,.3,1.04,trim if kind=='blueShop' else '3f464a')
    bar(0,.31,3.02,4,.17,.078,white)
    bar(0,.21,4,4,.41,.13,iron)
    save(kind)
for kind,trim in [('sliding',iron),('velmart',blue)]:
    bar(0,.3,1.7,5.55,.61,3.4,trim)
    for x in (-1.92,-.65,.65,1.92):
        bar(x,.653,1.51,1.198,.134,2.85,'375363')
        bar(x,.735,1.004,1.195,.044,.11,white)
        bar(x,.719,2.4,1.21,.06,.062,silver)
        bar(x,.72,.24,1.21,.066,.19,zinc)
    bar(0,.78,3.19,7.77,2.92,.17,trim)
    bar(0,2.19,3.53,7.88,.18,.81,red if kind=='sliding' else blue)
    bar(0,2.31,3.94,7.92,.11,.08,white)
    for x in (-3.63,3.63):
        drum(x,1.94,.04,.113,3.11,silver,n=8)
        drum(x,1.94,.01,.215,.37,zinc,n=8)
        bar(x,1.94,1.11,.24,.24,.21,'dfc65a')
    bar(0,1.09,.072,7.56,2.55,.144,stone)
    save(kind)
# Industrial door with horizontal shutters and a clerestory.
bar(0,0,2.56,5.82,.33,5.12,'949999')
bar(0,.19,2.394,5.17,.145,4.77,'505c63')
for j in range(13):
    bar(0,.29,.26+j*.344,5.08,.111,.323,'718489' if j!=10 else glass)
for s in (-1,1):
    bar(s*2.68,.22,2.56,.127,.37,5.12,'485458')
    for j in range(4):
        bar(s*2.68,.43,.22+j*.38,.166,.05,.203,'e7b848',-.22)
bar(0,.33,5.02,5.92,1.33,.16,zinc)
bar(0,.98,5.02,5.99,.11,.28,'52656f')
save('shutter')
bar(0,0,.227,1.81,1.88,.46,zinc)
drum(0,0,.39,.724,1.68,'adb8b9',n=10)
for j in range(5):
    drum(0,0,1.5+j*.16,.84,.127,'63757b',.74,10)
drum(0,0,2.19,.92,.28,'768287',.22,10)
save('extractor')
# Office facade bay, scaled to one storey.
bar(0,.04,1.78,3.6,.24,3.56,'e2e4df')
bar(0,.223,1.83,3.27,.22,2.27,'526b7a')
for x in (-1.58,-.54,.54,1.58):
    bar(x,.36,1.835,.068,.084,2.25,'d7e1e4')
bar(0,.36,2.42,3.22,.08,.063,white)
bar(0,.31,.627,3.45,.49,.103,white)
bar(0,.17,3.52,3.6,.42,.12,'9eabae')
bar(-1.72,.24,1.79,.15,.4,3.58,'f2f1e7')
save('office')
# A blue fascia for the factory lettering.
bar(0,0,1.1,19,.49,2.22,white)
bar(0,0,.03,19.1,.58,.15,blue)
for x in (-8,-4,0,4,8):
    bar(x,-.1,-.38,.13,.19,.84,zinc)
save('board')
# Industrial sash in a precast panel.
bar(0,0,3.99,6,.25,7.98,'b3b1a6')
bar(0,.177,4.65,5.3,.166,3.47,'495d62')
for x in (-2.62,-1.34,0,1.34,2.62):
    bar(x,.295,4.65,.071,.12,3.48,silver)
for h in (2.96,4.1,5.24,6.35):
    bar(0,.301,h,5.29,.122,.057,silver)
bar(-2.87,.26,4,.22,.52,8,'d0cfc5')
bar(0,.21,1.44,6,.23,.106,'858783')
bar(0,.21,7.93,6,.45,.157,zinc)
save('industrial')
for j,name in enumerate(kit):
    bpy.data.objects[name].location=(54*(j%4),56*(j//4),0)
bm.free()
bpy.ops.wm.save_as_mainfile(filepath=str(root/'models/landmarks.blend'),compress=True)
(root/'maps/assets/landmarks.js').write_text('Object.assign(districtKit,'+json.dumps(kit,separators=(',',':'))+')\n')
