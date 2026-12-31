"""Estimated entry and window details for Bandery. Dimensions in metres."""
import csv,json,sys
from pathlib import Path
from math import cos,sin,pi
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'tools'))
from mesh_kit import bpy,bm,kit,bar,rod,save,iron,brass

cream='efe6d2'
glass='426076'
# Window units share the normalized shader opening used by casing.
for name,paint in [('stepTrim',cream),('blueTrim','88a9ad'),('oakTrim','87644c')]:
    for s in (-1,1):
        bar(s*.322,.02,.53,.038,.15,.588,paint)
    bar(0,.05,.235,.73,.265,.042,'b1a99a')
    bar(0,.02,.84,.72,.18,.048,paint)
    if name=='stepTrim':
        for s in (-1,1):
            for j in range(3):
                bar(s*(.339+.013*j),.045,.744+.029*j,.036+.026*j,.12,.028,paint)
        for t in (-.26,0,.26):
            for j in range(3):
                bar(t,.025,.201-j*.024,.094-j*.023,.114,.023,paint)
    elif name=='blueTrim':
        for s in (-1,1):
            bar(s*.383,.019,.53,.075,.131,.61,paint)
            for k in range(4):
                bar(s*.383,.094,.307+.145*k,.064,.03,.021,'58787d')
        bar(0,.06,.881,.85,.21,.036,cream)
    else:
        bar(0,.07,.87,.8,.24,.026,'5e4739')
        for s in (-1,1):
            bar(s*.313,.062,.194,.04,.16,.062,paint)
    save(name)

for j,(wood,trim,roof) in enumerate([('694836',cream,'526260'),('42565b','e9e3ce','994e3a'),
                                     ('844f32','b69470','5a5147'),('584434','bfd0cc','566975')]):
    # Recessed opening, threshold and two levels of moulded panels.
    bar(0,.112,1.29,1.76,.25,2.58,trim)
    bar(0,.25,1.26,1.54,.063,2.37,iron)
    bar(0,.301,1.24,1.08,.089,2.28,wood)
    for s in (-1,1):
        bar(s*.657,.29,1.36,.157,.052,1.97,glass if j%2 else wood)
        for y in (.78,1.43,2.02):
            bar(s*.657,.332,y,.182,.04,.036,trim)
        for y in (.51,1.09):
            bar(s*.245,.358,y,.398,.047,.45,'43362e')
            bar(s*.245,.386,y,.337,.036,.37,wood)
    bar(0,.362,1.847,.88,.055,.836,glass)
    for i in range(1,j%3+2):
        bar(-.44+.88*i/(j%3+2),.405,1.847,.035,.038,.839,trim)
    bar(0,.405,1.83,.88,.04,.039,trim)
    bar(.416,.444,1.15,.048,.109,.215,brass)
    bar(0,.61,.038,2.17,1.32,.128,'8b847b')
    bar(0,.51,.133,1.94,.97,.077,'b6aa95')
    if j in (0,2):
        for s in (-1,1):
            bar(s*.608,.66,2.806,1.35,1.62,.105,roof,s*.33)
            bar(s*.608,1.47,2.81,1.35,.072,.126,trim,s*.33)
            bar(s*.996,1.09,1.37,.095,.102,2.59,trim)
            bar(s*.996,1.09,.34,.184,.198,.57,'9b9288')
            rod((s*.996,1.09,2.08),(s*.996,.41,2.66),.038,iron,n=5)
        bar(0,1.12,2.61,2.23,.107,.099,trim)
    elif j==1:
        bar(0,.626,2.71,2.37,1.45,.12,roof)
        for s in (-1,1):
            rod((s*.94,.08,2.03),(s*.94,1.16,2.66),.035,iron,n=5)
        bar(0,1.34,2.65,2.43,.063,.149,trim)
    else:
        for i in range(10):
            a=pi*(i+.5)/10
            bar(1.09*cos(a),.58,2.55+.47*sin(a),.36,1.28,.074,roof,.45*cos(a))
        for s in (-1,1):
            rod((s*1.07,.08,2.08),(s*1.07,1.11,2.56),.031,iron,n=5)
    save('sbDoor'+str(j))
bm.free()
bpy.ops.wm.save_as_mainfile(filepath=str(root/'models/bandery-kit.blend'),compress=True)
plans=json.loads((root/'maps/neighbourhood-data.js').read_text().split('const neighbourhoods=')[1])
styles={}
with (root/'survey/buildings.csv').open() as f:
    for r in csv.DictReader(f):
        i=r['osm']
        if r['street']!='вулиця Степана Бандери' or r['status']!='game' or i=='281028373':
            continue
        if i not in plans or plans[i][2]!='home' or r['type'] not in ('detached','house'):
            continue
        seed=(int(i)*2654435761)&0xffffffff
        styles[i]=[seed>>30,(seed>>17)%3]
styles.update({'281028375':[1,1],'281028371':[2,0],'281028372':[3,2]})
def compact(v):
    return json.dumps(v,separators=(',',':'))
(root/'maps/assets/banderyKit.js').write_text('const banderyStyles='+compact(styles)+'\nObject.assign(districtKit,'+compact(kit)+')\n')
print(len(styles),'sites')
