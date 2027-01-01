"""Rebuild the central district kit in Blender."""
import json, sys
from pathlib import Path
from math import sin,cos,pi,atan2
from mathutils import Vector
root = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'tools'))
from mesh_kit import bpy,bm,slot_for,kit,bar,rod,save,stone,lime,brass,zinc,iron

# Main market portico. Raking cornice, fascia, tapered capital and archivolt.
for s in (-1,1):
    for y,z,h,d,c in [(0,1.58,.115,.22,lime),(-.012,1.42,.09,.19,stone),(.018,1.34,.045,.18,lime)]:
        bar(s*2.31,y,z,5.67,d,h,c,s*.615)
    for z,r,R,h,c in [(-.98,.31,.36,.15,lime),(-1.06,.32,.32,.07,stone),(-1.16,.286,.32,.05,lime)]:
        rod((s*2.58,.06,z),(s*2.58,.06,z+h),r,c,R,20)
for z,w,h,d,c in [(-.07,9.52,.11,.44,lime),(-.21,9.34,.08,.32,stone),(-.29,9.25,.04,.32,lime)]:
    bar(0,0,z,w,d,h,c)
save('pediment',.009)
for i in range(29):
    a=pi*(i+.5)/29
    bar(2.493*cos(a),0,2.303*sin(a),.208,.14 if i!=14 else .23,.25 if i==14 else .2,
        [lime,'eddfc7','f5ead6'][i%3],-a)
save('arch',.007)
for s in (-1,1):
    bar(s*.42,0,1.14,.065,.09,2.27,'254534')
for y in (.16,1.18,2.05):
    bar(0,.034,y,.8,.036,.087,iron)
    for x in (-.34,.34):
        rod((x,.045,y),(x,.069,y),.024,brass)
rod((.27,.1,.97),(.27,.1,1.27),.02,brass)
for y in (.97,1.27):
    rod((.27,0,y),(.27,.1,y),.023,brass)
save('shutter')
# Theatre canopy underside with recessed brass downlights.
bar(0,0,0,6.18,1.79,.084,'58413a')
for i in range(-7,8):
    bar(.4*i,0,-.055,.046,1.78,.036,'a57655')
for i in range(-3,4):
    x=.8*i
    rod((x,0,-.09),(x,0,-.043),.115,brass,n=12)
    rod((x,0,-.093),(x,0,-.09),.085,'ffe1a1',n=12)
bar(0,.901,.03,6.24,.078,.16,'fff4dc')
bar(0,.95,.012,6.24,.021,.036,brass)
save('marquee')
# Saxahansky theatre. Pilasters against the wall keep the ramp and stair clear.
for x in (-2.85,-.95,.95,2.85):
    bar(x,0,2.51,.324,.22,4.32,lime)
    for dx in (-.105,-.035,.035,.105):
        rod((x+dx,.111,.96),(x+dx,.111,4.41),.027,'e1d7bc',n=6)
    for z,w,h,d,c in [(.74,.49,.21,.38,stone),(.91,.42,.13,.32,lime),
                       (4.38,.38,.09,.26,stone),(4.5,.44,.17,.33,lime),(4.63,.52,.11,.38,stone)]:
        bar(x,0,z,w,d,h,c)
for x in (-1.9,0,1.9):
    for i in range(17):
        a=(i+.5)*pi/17
        bar(x+.698*cos(a),0,3.795+.615*sin(a),.128,.175,.136,lime,-a)
    for i in range(1,8):
        a=i*pi/8
        rod((x,0,3.795),(x+.645*cos(a),0,3.795+.547*sin(a)),.015,brass,n=5)
for z,w,h,d,c in [(4.73,6.31,.13,.43,lime),(4.89,6.2,.19,.3,'d9b685'),
                  (5.045,6.48,.105,.56,lime),(5.16,6.56,.127,.61,stone)]:
    bar(0,0,z,w,d,h,c)
for i in range(-16,17):
    bar(i*.185,.19,4.955,.099,.108,.103,lime)
save('portico')
# Council tower spandrels, bronze mullions and recessed caps.
for i in range(6):
    bar((i-2.5)*1.09,0,0,.068,.126,10.64,'392d29')
    bar((i-2.5)*1.09,.064,0,.032,.018,10.62,'826553')
for i in (-1,0,1):
    bar(0,0,2.66*i,5.51,.115,.15,'352e2d')
    bar(0,.064,2.66*i+.05,5.53,.036,.036,'9e8266')
save('tower')
# Half-round downpipe with socket collars.
rod((0,0,.18),(0,0,.968),.059,zinc,n=10)
rod((0,0,.968),(0,.105,1),.061,zinc)
rod((0,0,.18),(0,.13,.12),.061,zinc)
for z in (.23,.54,.91):
    rod((0,0,z),(0,0,z+.009),.077,iron)
save('pipe')
# Projecting drip moulding above sash windows.
for y,z,d,h,c in [(.02,.012,.17,.083,'b8ab94'),(.048,.084,.23,.062,lime),(.09,.13,.26,.034,'dfd6c3')]:
    bar(0,y,z,1,d,h,c)
save('hood')
# Cast iron street drain with rim and two rows of slots.
bar(0,0,.004,.71,.43,.018,'242729')
for s in (-1,1):
    bar(s*.346,0,.016,.03,.44,.024,zinc)
for y in (-.202,0,.202):
    bar(0,y,.017,.687,.025,.02,'585957')
for i in range(-6,7):
    bar(.051*i,0,.015,.022,.39,.02,'4b4b46')
save('grate')
# Galvanised kerb reflectors for the existing signposts.
for z,h,r,c in [(0,.124,.127,iron),(.122,.07,.111,zinc),(.19,.035,.086,brass),(.225,.21,.066,iron)]:
    rod((0,0,z),(0,0,z+h),r,c,n=10)
save('base')
# Flared tree roots, trunk and secondary scaffold limbs for three species.
for species in range(3):
    pine=species==2
    for lod in range(2):
        bark_uv=[]
        def limb(path,n):
            rings=[]
            for j,(x,y,z,r) in enumerate(path):
                start=Vector(path[max(0,j-1)][:3])
                end=Vector(path[min(len(path)-1,j+1)][:3])
                direction=(end-start).normalized()
                side=direction.cross(Vector((1,0,0))).normalized()
                across=direction.cross(side)
                ring=[]
                for i in range(n+1):
                    bark_uv.extend([round(i/n,4),round(z*.72+species*.26,4)])
                    a=i*2*pi/n
                    radius=r*(1+.082*cos(3*a+species+.42*j))
                    ring.append(bm.verts.new(Vector((x,y,z))+radius*(side*cos(a)+across*sin(a))))
                if rings:
                    for i in range(1,n+1):
                        f=bm.faces.new((rings[-1][i-1],rings[-1][i],ring[i],ring[i-1]))
                        f.material_index=slot_for(zinc)
                rings.append(ring)
        r=.185 if pine else .255
        limb([(0,0,-.2,1.8*r),(0,0,.24,r*1.12),(.04,0,1.9,r*.82),(0,.04,3.8,r*.59),
              (.13,0,5.4,r*.39),(0,.05,8.35,.03)],12 if lod else 5)
        for i in range(13 if lod else 3):
            a=2.4*i+species
            x,y=cos(a),sin(a)
            h=(1.87 if pine else 2.26)+i*(.35 if lod else .78)
            w=(1.52 if pine else 2.35)*(1-.038*i)
            b=.65 if pine else 1.86
            limb([(0,0,h,.11),(.37*w*x,.37*w*y,h+.33*b,.081),
                  (.69*w*x,.69*w*y,h+.76*b,.045),(w*x,w*y,h+b,.009)],6 if lod else 3)
            if lod:
                limb([(.37*w*x,.37*w*y,h+.33*b,.067),(.63*w*x-.44*y,.63*w*y+.44*x,h+.74*b,.039),
                      (.88*w*x-.85*y,.88*w*y+.85*x,h+b+.27,.008)],5)
        if lod:
            for i in range(8):
                a=i*.7854
                x,y=cos(a),sin(a)
                limb([(.1*x,.1*y,.54,.12),(.26*x,.26*y,.13,.138),(.55*x,.55*y,.025,.069),
                      ((.85+.11*sin(i))*x,.89*y,-.08,.025)],6)
        save(f'tree{species}_{lod}')
        kit[f'tree{species}_{lod}'].append(bark_uv)
# Daffodil tuft with folded leaves and nodding trumpets.
for i in range(15):
    a=i*2.4
    x,y=cos(a),sin(a)
    h=.24+.084*cos(7*i)
    rod((.07*x,.07*y,0),(.22*x,.22*y,h),.024,'668331',.002,3)
    if i%3==0:
        tip=(x*.126,y*.126,h+.16)
        rod((.04*x,.04*y,0),tip,.006,'567332',n=4)
        rod(tip,(tip[0]+x*.03,tip[1]+y*.03,h+.17),.014,'fff4bf',.065,6)
        rod((tip[0]+x*.03,tip[1]+y*.03,h+.17),(tip[0]+x*.065,tip[1]+y*.065,h+.18),.018,'ffae22',.026,6)
save('flowers')
# Road edge and chamfered granite coping, with the bottom hidden by the road.
profile=[(-.113,-.03),(-.113,.065),(-.099,.088),(-.078,.097),(.071,.097),(.103,.061),(.103,-.03)]
ends=[[bm.verts.new((x,-d,h)) for d,h in profile] for x in (-.5,.5)]
for i in range(1,len(profile)):
    bm.faces.new([ends[0][i-1],ends[0][i],ends[1][i],ends[1][i-1]])
bm.faces.new(ends[0][::-1])
bm.faces.new(ends[1])
save('kerb')
# Bedding plants. Five overlapping lobes, one funnel and a yellow throat per flower.
for j in range(6):
    a=j*2.4
    x,y=cos(a)*.143,sin(a)*.143
    h=.176+.071*sin(14*j)
    rod((0,0,0),(x,y,h),.019,'486527',.012,3)
    for k in range(5):
        t=a+k*2*pi/5
        points=[(x,y,h),(x+.078*cos(t-.69),y+.078*sin(t-.69),h+.057),
                (x+.112*cos(t-.2),y+.112*sin(t-.2),h+.065),
                (x+.102*cos(t+.43),y+.102*sin(t+.43),h+.051)]
        f=bm.faces.new([bm.verts.new(p) for p in points])
        f.material_index=slot_for('822936' if j%2 else 'fff4dc')
    rod((x,y,h),(x,y,h+.044),.012,'ffae22',.019,4)
save('petunia')
# Tapered lighting standard and bus stop plates for streamed road sections.
rod((0,0,-.17),(0,0,.32),.157,iron,.128)
rod((0,0,.32),(0,0,6.54),.094,zinc,.061)
rod((0,0,6.39),(0,1.63,7.14),.054,iron,.041,6)
rod((0,0,5.86),(0,1.14,6.91),.026,zinc,n=5)
bar(0,1.97,7.14,.36,1.1,.139,iron)
bar(0,1.97,7.057,.288,.93,.036,'fff4dc')
save('lamp')
bar(0,0,1.43,.074,.074,3.15,zinc)
bar(0,0,2.63,.61,.077,.79,'19599a')
for s in (-1,1):
    bar(0,s*.044,2.691,.526,.014,.528,lime)
    bar(0,s*.056,2.69,.303,.016,.335,'21313b')
    bar(0,s*.071,2.727,.256,.016,.152,lime)
    for k in (-1,1):
        bar(k*.099,s*.071,2.568,.052,.016,.041,lime)
        bar(k*.111,s*.059,2.507,.057,.024,.062,iron)
bar(0,0,1.49,.348,.112,.51,iron)
bar(0,.068,1.49,.312,.034,.46,lime)
for j in range(6):
    bar(0,.088,1.62-j*.048,.253,.009,.012,zinc)
save('bus')
# Compact signal head carried on the existing zebra sign post.
bar(0,0,1.83,.303,.176,.706,'232625')
for z,c in [(2.055,'762927'),(1.83,'785633'),(1.605,'40c883')]:
    rod((0,.086,z),(0,.121,z),.106,iron,n=10)
    rod((0,.121,z),(0,.13,z),.083,c,n=10)
    bar(0,.158,z+.101,.224,.164,.019,iron)
save('signal')
# Covered market galleries. Local -Y is the open side of the arcade.
dark='303935'
bronze='9f835b'
navy='283653'
rod((0,0,0),(0,0,-.071),.086,dark,.061,8)
rod((0,0,-.05),(0,0,-.315),.016,dark,n=5)
rod((0,0,-.31),(0,0,-.401),.038,dark,.158,8)
rod((0,0,-.402),(0,0,-.637),.124,'dfd6b7',.085,8)
for i in range(4):
    a=pi*.5*i
    rod((.126*cos(a),.126*sin(a),-.395),(.09*cos(a),.09*sin(a),-.64),.013,dark,n=4)
rod((0,0,-.642),(0,0,-.704),.114,dark,.027,8)
save('brLamp')

# Rectangular tabletop, paired pedestal feet and four upholstered seats.
bar(0,0,.758,1.31,.731,.058,'4d3932')
bar(0,0,.794,1.296,.725,.018,'735044')
for s in (-1,1):
    rod((.45*s,0,.03),(.45*s,0,.74),.047,dark,n=6)
    bar(.45*s,0,.039,.096,.61,.077,dark)
    for t in (-1,1):
        x,y=s*.86,t*.244
        bar(x,y,.467,.431,.423,.075,navy)
        bar(x,y,.417,.44,.429,.026,bronze)
        for k in (-1,1):
            v=y+.184*k
            rod((x-.205*s,v,0),(x-.158*s,v,.429),.016,bronze,n=4)
            rod((x+.227*s,v,0),(x+.194*s,v,.451),.016,bronze,n=4)
            rod((x+.194*s,v,.451),(x+.239*s,v,.888),.016,bronze,n=4)
        bar(x+.225*s,y,.792,.064,.39,.255,navy)
        rod((x+.196*s,y,.902),(x+.258*s,y,.902),.195,bronze,n=12)
        rod((x+.187*s,y,.902),(x+.268*s,y,.902),.175,navy,n=12)
save('brCafe')

# BRUM gallery, Visem, Wikimedia Commons, BRUM inside 5 and 6.
# Local -Y faces the arcade. Open leaves fold back against the plaster.
bar(0,0,1.26,1.54,.08,2.52,'ede9db')
# Recess, top reveal and painted sash. Approximate sky tint under the vault.
bar(0,-.061,1.62,1.27,.05,1.44,'84938e')
bar(0,-.097,2.34,1.36,.091,.077,'eee4cf')
bar(0,-.094,2.284,1.27,.02,.034,'726c61')
bar(0,-.087,.95,1.27,.046,.048,'e1d8c8')
bar(0,-.094,1.61,.043,.053,1.34,'e1d8c8')
for j in range(12):
    a=pi*(j+.5)/12
    bar(.715*cos(a),-.094,2.344+.267*sin(a),
        .266*((.715*sin(a))**2+(.267*cos(a))**2)**.5,.105,.069,
        'f6f1e5',atan2(.267*cos(a),.715*sin(a)))
bar(0,-.11,.89,1.54,.29,.066,'ded3bf')
for t in (-1,1):
    bar(t*.66,-.099,1.62,.052,.054,1.48,'fff9eb')
    for k in range(6):
        # Trim the top of each board to the arch instead of stepping the heights.
        first=len(bm.verts)
        bar(t*(.858+k*.121),-.121,1.2,.119,.084,2.4,['32644e','38694f','34604c'][k%3])
        bm.verts.ensure_lookup_table()
        for idx in range(first,len(bm.verts)):
            v=bm.verts[idx]
            if v.co.z>2:
                u=max(0,min(1,(abs(v.co.x)-.798)/.726))
                v.co.z=2.345+.265*(1-(1-u)**2)**.5
    for h in (.38,2.12):
        bar(t*1.16,-.173,h,.733,.028,.052,'192d25')
        for d in (.91,1.37):
            rod((t*d,-.18,h),(t*d,-.207,h),.018,iron,n=6)
    rod((t*1.41,-.169,.21),(t*1.41,-.352,.012),.018,iron,n=6)
save('brOpen')

# Yaroslava Mudroho 15, 2011. Central entrance and moulded roof fascia.
for z,h,d,color in [(8.36,.18,.57,'164f86'),(8.86,.87,.48,'2483c9'),(9.34,.14,.62,'155a9c')]:
    bar(0,0,z,30.68,d,h,color)
    for side in (-1,1):
        bar(side*15.05,7,z,d,14.18,h,color)
for t in range(-14,15,2):
    bar(t,-.25,8.86,.034,.035,.83,'3175ac')
bar(0,-.22,4.27,19.86,.54,8.52,'c6a58b')
for i in range(-4,5):
    x=i*1.94
    bar(x,-.515,4.02,1.67,.105,6.82,'493e40')
    for j in range(5):
        bar(x,-.58,1.36+j*1.32,1.42,.09,1.23,'514b50' if j%2 else '62575b')
    bar(x,-.64,4,.044,.052,6.53,'ad9989')
for i in range(-5,5):
    bar((i+.5)*1.94,-.735,4.02,.37,.66,6.93,'e9d8bd')
bar(0,-.54,8.42,3.54,.6,2.38,'c5a58e')
bar(0,-.87,8.6,1.19,.12,1.43,'a03423')
for t in (-1,1):
    bar(t*.57,-.95,8.6,.07,.07,1.44,'d4ab59')
    bar(t*.29,-.95,7.79,.67,.07,.085,'d4ab59',-t*.38)
bar(0,-.95,9.3,1.19,.07,.08,'d4ab59')
bar(0,-.96,8.58,.44,.07,.6,'dfaa48')
save('hallFront11')

# No.18/1. Rendered pediment, sloping cover and modillions above the bays.
for side in (-1,1):
    for j in range(12):
        h=.13+1.48*(1-(j+.5)/12)
        bar(side*(j+.5)*.32,0,h/2,.32,.49,h,'e6c57f')
    for z,d,h,c in [(1.02,.92,.16,'605853'),(.87,.86,.16,'f6e5c4'),(.73,.67,.085,'b99864')]:
        bar(1.95*side,0,z,4.34,d,h,c,side*.368)
bar(0,-.08,.04,8.35,.86,.21,'f8ebd1')
bar(0,-.11,-.13,8.12,.73,.12,'b68e59')
for j in range(-9,10):
    bar(j*.42,-.22,-.28,.157,.43,.21,'f4dfbb')
# Semicircular attic light and limestone surround.
for i in range(14):
    a=pi*(i+.5)/14
    x=.548*cos(a)
    h=.56*sin(a)
    bar(x,-.29,.17+h/2,.132*sin(a)+.002,.066,h,'978565')
    bar(.601*cos(a),-.35,.17+.601*sin(a),.144,.16,.098,'f7e7c6',-a)
bar(0,-.34,.426,.048,.077,.53,'f2dcc2')
save('mudryiPediment')

# Recessed shop door. Coordinates relative to the arcade threshold.
bar(0,-.175,1.08,1.91,.163,2.16,'39444a')
for s in (-1,1):
    bar(s*.943,-.217,1.074,.159,.35,2.148,'fff4dc')
    bar(s*.95,-.23,2.122,.245,.377,.11,'e0d1b3')
    bar(s*.418,-.277,1.28,.766,.061,1.57,'536169')
    bar(s*.071,-.352,1.03,.026,.067,.31,'baa373')
for i in range(16):
    a=pi*(i+.5)/16
    h=.9*sin(a)
    bar(.9*cos(a),-.17,2.13+h/2,.18*sin(a)+.002,.165,h,'445258')
    bar(.957*cos(a),-.22,2.13+.957*sin(a),.202,.37,.169,'fff4dc',-a)
bar(0,-.297,2.144,1.77,.066,.094,'c0b59b')
bar(0,-.28,2.586,.043,.061,.888,'aba693')
bar(0,-.36,.068,2.19,.74,.136,'958a7a')
save('mudryiArch')

# Dovzhenko cinema. White aluminium frames and blue kick plates.
for sign in (-1,1):
    x=sign*.527
    bar(x,0,1.255,1.045,.121,2.51,'e6e9e9')
    bar(x,-.071,1.52,.88,.037,1.741,'354b5a')
    bar(x,-.072,.355,.88,.041,.48,'324586')
    bar(x,-.103,1.905,.879,.032,.045,'96aab7')
    bar(sign*.154,-.148,1.238,.034,.107,.416,'d4cbbc')
bar(0,0,2.82,2.13,.124,.63,'f7f5eb')
bar(0,-.077,2.82,1.95,.039,.505,'34404a')
save('cinemaDoors')
# Five sunshades project beyond a recessed clerestory.
bar(0,0,1.17,3.55,.14,2.34,'3e3938')
for i in (-1,0,1):
    bar(i*.66,-.095,1.17,.586,.076,2.14,'67777c')
for j in range(5):
    bar(0,-.58,.15+.51*j,3.56,1.22,.084,'584941')
    bar(0,-1.19,.15+.51*j,3.56,.039,.06,'96816c')
for x in (-1.36,1.36):
    bar(x,-.36,1.17,.065,.63,2.29,'4a4140')
save('cinemaLouvers')
# Ring railing at the pavement edge. Each module spans two uprights.
for t in (-1.24,1.24):
    bar(t,0,.427,.054,.062,.854,'60524c')
for z in (.176,.542,.823):
    bar(0,0,z,2.48,.044,.042,'786052')
for x in (-.99,-.495,0,.495,.99):
    def ring(a):return (x+.238*cos(a),0,.626+.191*sin(a))
    for j in range(10):
        rod(ring(j*pi/5),ring((j+1)*pi/5),.016,'928276',n=4)
save('cinemaRail')
bm.free()
bpy.ops.wm.save_as_mainfile(filepath=str(root/'models/city-kit.blend'),compress=True)
(root/'maps/assets/cityKit.js').write_text('const cityKit='+json.dumps(kit,separators=(',',':'))+'\n')
