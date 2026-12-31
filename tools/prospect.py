"""Linked façade modules for the nine-storey apartment blocks on Nezalezhnosti.
The scene contains cladding only. Existing game shells and roofs stay in place.
"""
import csv,json,math,random,sys
from pathlib import Path
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'tools'))
from mesh_kit import bpy,bm,slot_for,kit,bar,save


def plane(x,y,z,w,h,color):
    points=[(x+i*w,y,z+j*h) for i,j in [(-.5,0),(-.5,1),(.5,1),(.5,0)]]
    bm.faces.new([bm.verts.new(p) for p in points]).material_index=slot_for(color)

def window(y,z,w,h,n,k):
    plane(0,y,z,w,h,'f0eee6' if k!=2 else '625548')
    for j in range(n):
        x=w*((j+.5)/n-.5)
        plane(x,y+.014,z+.073,w/n-.068,h-.146,['475d6b','698796','526b7a','3e515e'][(k+j)%4])
        if k==2 or j==0 and k==1:
            plane(x,y+.029,z+h*.71,w/n-.06,.05,'c9c5be')
    bar(0,y,z,w+.11,.23,.06,'a4998a')

colors=['c6b8a7','baaf98','d0c3ad','dfdacf','d3ac95','b5b8af']
for k,color in enumerate(colors):
    plane(0,.028,.017,3.37,2.966,color)
    window(.064,.8,[1.55,1.94,1.52,1.82,1.31,1.77][k],1.56,2+k%2,k)
    save('pr'+str(k))
for k,color in enumerate(['c6b8a7','ebe7dd','aba394','c3b9ab','9ca698','decbb4']):
    plane(0,.035,0,3.4,3,'756f68')
    bar(0,.54,.093,3.38,1.1,.186,'8b847a')
    for sign in (-1,1):
        bar(sign*1.638,.54,1.58,.116,1.09,2.84,color)
    bar(0,1.01,.653,3.18,.13,.98,color)
    bar(0,1.049,1.157,3.21,.16,.063,'605c55')
    if k==5:
        window(.094,.76,2.37,1.71,3,2)
    else:
        window(.952,1.19,3.17,1.69,[4,3,5,4,3][k],k)
    bar(0,.53,2.952,3.24,1.09,.096,'76746f')
    save('pr'+chr(97+k))
plane(0,.036,0,3.4,3,'a29787')
for sign in (-1,1):
    plane(.83*sign,.054,.03,1.62,2.94,'d0c3ad')
    plane(.83*sign,.084,1.15+.68*sign,1.23,.61,'343636')
    plane(.83*sign,.105,1.22+.68*sign,1.08,.46,'354c55')
save('prS')
plane(0,.035,0,3.4,3,'928876')
bar(0,.26,1.25,2.56,.54,2.5,'524e4b')
for sign in (-1,1):
    plane(sign*.526,.548,.02,1.01,2.29,'34464d')
    plane(sign*.148,.59,.9,.056,.38,'d6c9ac')
    bar(sign*1.34,.69,1.23,.18,1.43,2.46,'b3ab9d')
bar(0,.84,2.53,3.32,1.87,.2,'797d7d')
bar(0,1.78,2.53,3.32,.08,.23,'526b79')
for k in range(4):
    bar(0,.72+.33*k,-.8-.09*k,2.79,.65,1.68-.18*k,'999184')
save('prE')
for code in 'PV':
    plane(0,.05,0,3.37,1.14,'baaf98')
    bar(0,.09,1.13,3.4,.28,.085,'666362')
    if code=='V':
        plane(0,.092,.38,.42,.41,'454448')
        for z in (.46,.56,.66):
            plane(0,.11,z,.41,.035,'93877a')
    save('pr'+code)

city=json.loads((root/'maps/avenue-data.js').read_text().split('const avenueData=')[1].strip().rstrip(';'))
with (root/'survey/buildings.csv').open() as f:
    ids={int(r['osm']):r['number'] for r in csv.DictReader(f) if r['street']=='проспект Незалежності'
         and r['levels']=='9' and r['type']=='apartments' and r['status']=='game' and r['number']!='64'}
layout={}
for i,kind,n,h,q in city['homes']:
    if i not in ids:continue
    assert n==9
    pts=list(zip(q[::2],q[1::2]))
    edges=list(zip(pts,pts[1:]+pts[:1]))
    sign=1 if sum(x*v-z*u for (x,z),(u,v) in edges)>0 else -1
    lengths=[math.dist(*e) for e in edges]
    longest=lengths.index(max(lengths))
    rng=random.Random(i)
    wall=rng.choice('0011235')
    collection=bpy.data.collections.new(f'{ids[i]} · {i}')
    bpy.context.scene.collection.children.link(collection)
    layout[i]={}
    for j,((x,z),(u,v)) in enumerate(edges):
        length=lengths[j]
        if length<18:continue
        count=round(length/3.38)
        section=max(1,round(count/11))
        stairs={int((t+.5)*count/section) for t in range(section)}
        if i==141835185 and j==0:stairs={5,15}
        angle=-math.atan2(v-z,u-x)+(math.pi if sign<0 else 0)
        entrance=j==longest or (length>35 and lengths[longest]>length*1.6)
        grouping=rng.choice([(2,4,5),(1,3,4),(2,3),(1,4,5)])
        if i==141835185:grouping=(2,4,5)
        cols=[]
        for col in range(count):
            dist=min(abs(col-s) for s in stairs)
            balcony=dist in grouping and col not in (0,count-1)
            pattern=''
            for level in range(10):
                if level==9:
                    code='V' if col%3==0 else 'P'
                elif not dist and entrance:
                    code='S' if level else 'E'
                elif balcony and (level or i%2):
                    code=rng.choice('aaaabbbccdeff')
                else:
                    code=wall if rng.random()<.67 else rng.choice('0123345')
                pattern+=code
                obj=bpy.data.objects.new('pr'+code,bpy.data.meshes['pr'+code])
                collection.objects.link(obj)
                t=(col+.5)/count
                obj.location=(x+(u-x)*t,-z-(v-z)*t,.54+level*(h-1.36)/9)
                obj.rotation_euler.z=angle
                obj.scale=(length/count/3.4,1,1 if level==9 else (h-1.36)/27)
            cols.append(pattern)
        layout[i][j]=cols
    assert layout[i]
assert set(layout)==set(ids)
for name in kit:
    bpy.data.objects.remove(bpy.data.objects[name],do_unlink=True)
bpy.context.view_layer.update()
for area in bpy.context.screen.areas:
    if area.type=='VIEW_3D':
        space=area.spaces.active
        space.shading.color_type='MATERIAL'
        space.clip_end=5000
        space.region_3d.view_distance=103
        space.region_3d.view_location=(4540,-1690,14)
bpy.ops.wm.save_as_mainfile(filepath=str(root/'models/prospect.blend'),compress=True)
def dump(data):
    return json.dumps(data,separators=(',',':'))
(root/'maps/assets/prospect.js').write_text('// Generated by tools/prospect.py\nObject.assign(districtKit,'+dump(kit)+')\nconst prospect='+dump(layout)+'\n')
print(len(layout),len(bpy.context.scene.objects))
