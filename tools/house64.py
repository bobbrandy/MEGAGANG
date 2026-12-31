"""Blender 5.3. Prospect Nezalezhnosti 64, OSM 128911417.
West elevation reference https://setam.net.ua/auction/444414
Other elevations, yard orientation and roof equipment are inferred.
"""
import json
import sys
from pathlib import Path
from math import sin, cos, pi, atan2
root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root/'tools'))
from mesh_kit import bpy, bar, rod, kit, save

# X north along front, Y toward courtyard. Metres.
angle = atan2(46.4, 2.75)
width, depth, step = 46.48, 15.48, 2.92
bay = width/14
joint, frame, dark = '746960', 'eeeae2', '383636'
tiles = ['c6b8a7','baaf98','89705e','d0c3ad']
panels = tiles + ['ebc8ba','e2dfd9','c2a18c']
glass = ['475d6b','698796','3e515e','526b7a']
blue = '1886ae'
layout = []

def place(name, x=0, y=0, z=0, a=0):
    mesh = bpy.data.meshes['bc64_'+name]
    obj = bpy.data.objects.new(mesh.name, mesh)
    bpy.context.collection.objects.link(obj)
    obj.location = x, y, z
    obj.rotation_euler.z = a
    layout.append([mesh.name, round(4439.125+x*cos(angle)-y*sin(angle),4),
                   round(1582.15-x*sin(angle)-y*cos(angle),4), round(z,4), round(a+angle,7)])

def finish(name):
    save('bc64_'+name)

def glazing(x,y,z,w,h,n,k):
    trim = [frame, 'dad9d1','554a40',frame][k]
    bar(x,y,z,w,.075,h,trim)
    for i in range(n):
        u = x+w*((i+.5)/n-.5)
        bar(u,y+.041,z,w/n-.065,.024,h-.13,glass[(i+k)%4])
        if (i+k)%4==1 and h>1.3:
            for j in range(5):
                bar(u,y+.058,z+h*.38-j*.053,w/n-.075,.012,.038,'a5aaa8')
        if k==2 or (k==1 and i==0):
            bar(u,y+.062,z+h*.26,w/n,.034,.045,trim)
    bar(x,y+.059,z-h/2,w+.08,.18,.046,'bdb9ac')

# Core, bituminous roof, coping, ventilation outlets.
bar(0,0,13.3,width-.25,depth-.3,29.4,joint)
bar(0,0,-.32,width,depth,2.38,'948276')
bar(0,0,28.015,width-.24,depth-.29,.06,'575656')
for s in (-1,1):
    for i in range(6):
        for j in range(10):
            bar(s*(width/2-.078),(i-2.5)*depth/6,.87+(j+.5)*step if j<9 else 27.72,
                .156,depth/6-.03,step-.04 if j<9 else 1.68,tiles[(i+j//4)%2])
    bar(s*(width/2-.05),0,28.61,.26,depth+.2,.1,dark)
    bar(0,s*(depth/2-.06),28.61,width,.29,.1,dark)
    for i in range(14):
        x=(i-6.5)*bay
        bar(x,s*(depth/2-.09),27.84,bay-.032,.18,1.39,tiles[0])
        if i%3==0:
            bar(x,s*depth/2,27.87,.39,.09,.43,dark)
        if i%2==0:
            bar(x,s*depth/2,.54,.49,.08,.28,dark)
            for k in range(3):
                bar(x,s*(depth/2+.05),.47+k*.07,.46,.026,.023,joint)
    for x in (-19,-9,9,19):
        bar(x,3*s,28.57,1.4,.74,1.1,'9a9084')
        bar(x,3*s,29.14,1.42,.78,.2,dark)
        bar(x,3*s,29.32,1.64,.94,.16,'b2aba2')
bar(0,0,29,5.6,4.2,2,'a89d8e')
bar(0,0,30,5.86,4.5,.19,'565659')
for x in (-19.92,-9.96,-6.64,6.64,9.96,19.92):
    bar(x,depth/2+.24,27.92,.17,1.34,1.96,'ab9e8d')
    bar(x,depth/2+.24,28.92,.2,1.41,.07,dark)
for x in (-18.26,-14.94,-8.3,8.3,14.94,18.26):
    bar(x,depth/2+.47,27.16,bay-.02,1.15,.18,'989083')
finish('shell')
place('shell')

# Recesses with four reveals. Each precast panel is instanced.
for i, color in enumerate(panels):
    w = 1.2 if i in (2,4,5,6) else 1.68
    d = .19 if i<4 else .285
    for s in (-1,1):
        bar(s*(bay+w-.035)/4,d/2-.16,step/2,(bay-w-.035)/2,d,step-.04,color)
    bar(0,d/2-.16,.39,w,d,.74,color)
    bar(0,d/2-.16,2.61,w,d,.58,color)
    glazing(0,-.062,1.54,w,1.56,2 if w<1.5 else 3,i%4)
    finish('window'+str(i))

for k, color in enumerate(['b9b09d','ded9cb','978977','bb8873','d8c6b9','a8a195']):
    bar(0,.41,.068,bay-.015,1.16,.14,'827d73')
    for s in (-1,1):
        bar(s*(bay/2-.055),.415,1.52,.1,1.14,2.8,color)
    bar(0,.89,.64,bay-.16,.14,1.02,color)
    bar(0,.965,1.155,bay-.12,.105,.068,dark)
    if k==5:
        bar(0,-.036,1.5,bay-.17,.13,2.7,'665d53')
        glazing(.44,.07,1.57,1.52,1.45,2,2)
        glazing(-.77,.07,1.24,.81,2.13,1,1)
    else:
        glazing(0,.86,1.985,bay-.18,1.67,[4,3,5,3,4][k],k%4)
        if k==3:
            bar(.95,.922,1.92,.81,.032,1.42,'799e96')
    bar(0,.975,2.84,bay-.06,.16,.1,joint)
    finish('loggia'+str(k))

for s in (-1,1):
    x=s*2.39
    z=1.97 if s>0 else .69
    bar(x,-.045,1.46,1.67,.24,2.88,tiles[1])
    bar(x,.091,z,1.37,.05,.67,dark)
    bar(x,.123,z,1.28,.022,.54,'354c55')
    bar(x,.149,z,.04,.045,.58,joint)
    bar(x,.144,z-.33,1.4,.13,.06,'aea797')
    bar(s*.771,-.036,1.46,1.52,.28,2.88,tiles[3])
    bar(s*3.35,.067,1.46,.23,.33,2.92,'987e66')
finish('stair')

# Individual retrofits and glazing read from the visible half, bottom to top.
front = ['220130031','102200010','342021050','221013100','432201034','422101044',
         '225200101','025142003','311100130','400213010','030051214','220311001']
for side in (1,-1):
    a=0 if side==1 else pi
    y=side*depth/2
    for floor in range(9):
        z=.87+floor*step
        if side==1 and floor:
            place('stair',0,y,z)
        for i in range(14):
            if side==1 and i in (6,7):
                continue
            j=i if i<6 else i-2
            if side==1:
                style=int(front[j][floor])
                balcony=i in (1,2,4,9,11,12)
            else:
                style=(floor+3*i)%5
                balcony=i in (1,3,6,7,10,12)
            place(('loggia' if balcony else 'window')+str(style),side*(6.5-i)*bay,y,z,a)

bar(0,.06,1.8,bay*2,.58,3.98,'667476')
bar(0,.61,1.63,6.52,.72,3.2,blue)
for x in (-1.71,1.98):
    bar(x,.99,1.52,1.65,.25,3.04,'28343a')
    bar(x,1.13,1.46,1.34,.1,2.78,'263038')
    bar(x+.46,1.21,1.17,.055,.11,.44,'c0b9a2')
    bar(x+.8,1.16,1.38,.14,.08,.31,'96928d')
    for i in range(4):
        bar(x,1.32+.315*i,-.37-.081*i,2,.57,1.16-.162*i,'968e82')
bar(.53,1.02,1.45,.95,.1,1.8,'706355')
for i,c in enumerate(('c9bd85','b5b4ac','dad2cd','ddd6cb','7f9db0')):
    bar(.47+.06*(i%2),1.08,.93+i*.27,.66,.025,.225,c)
bar(0,1.06,3.27,7.23,2.41,.26,'43545c')
bar(0,2.29,3.27,7.26,.12,.34,blue)
bar(-2.01,2.38,3.29,2.57,.1,.42,'194f89')
for i in range(-9,10):
    bar(.38*i,2.36,3.27,.022,.02,.32,'185676')
finish('entry')
place('entry',0,depth/2)

bar(0,.24,0,.78,.42,.55,'dedbd1')
rod((.11,.45,0),(.11,.47,0),.21,'555655',n=16)
for k in range(-2,3):
    bar(.11+k*.067,.48,0,.017,.024,.33,'a19d97')
finish('ac')
for x,f in [(12.13,5),(12.13,7),(-5.96,8),(-15.53,3)]:
    place('ac',x,depth/2,1.43+step*f)

for s in (-1,1):
    bar(.83*s,0,.19,.085,.47,.62,dark)
    bar(.83*s,-.22,.71,.075,.075,.73,dark)
for z in (.79,1.01):
    bar(0,-.18,z,2.22,.09,.18,blue)
for y in (-.136,.055,.246):
    bar(0,y,.51,2.22,.18,.084,blue)
finish('bench')
place('bench',13.8,depth/2+4.4)

for name in kit:
    bpy.data.objects.remove(bpy.data.objects[name],do_unlink=True)
bpy.context.scene['OSM'] = '128911417'
bpy.context.scene['reference'] = 'https://setam.net.ua/auction/444414'
bpy.context.view_layer.update()
for area in bpy.context.screen.areas:
    if area.type=='VIEW_3D':
        area.spaces.active.shading.color_type='MATERIAL'
        area.spaces.active.region_3d.view_distance=64
        area.spaces.active.region_3d.view_location=(0,0,14)
bpy.ops.wm.save_as_mainfile(filepath=str(root/'models/house64.blend'),compress=True)
def dump(data):
    return json.dumps(data,separators=(',',':'))
(root/'maps/assets/house64.js').write_text('// Generated by tools/house64.py\nObject.assign(districtKit,'+
    dump(kit)+')\nconst house64='+dump(layout)+'\n')
print(len(layout), 'placements',len(kit),'meshes')
