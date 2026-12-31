"""Run in Blender with districts.blend open after district-source and district-layout."""
import json
from math import sin,cos
from pathlib import Path
from collections import Counter
import bpy

src=Path(__file__).resolve().parents[1]/'build/survey'
objects={}
ids=set()
for obj in bpy.context.scene.objects:
    if 'module' not in obj:
        ids.add(int(obj['osm']))
        continue
    mesh=obj.data
    source=next(n for n in obj.modifiers[0].node_group.nodes if n.type=='OBJECT_INFO')
    name=source.inputs['Object'].default_value.data.name
    assert name==obj['module']
    rows=[]
    high=mesh.attributes.get("osmHigh")
    for vertex,osm,rotation,scale in zip(mesh.vertices,*(mesh.attributes[k].data for k in ('osm','cityRotation','cityScale'))):
        identifier=osm.value+((high.data[vertex.index].value<<31) if high else 0)
        ids.add(identifier)
        rows.append((identifier,(*vertex.co,*rotation.vector,*scale.vector)))
    objects[name,*map(int,obj.name.split()[-2:])]=iter(rows)
paints=Counter()
transforms={}

def check(index,i,name,x,y,z,a,w=1,h=1,d=1,tint=None,slope=0,tilt=0):
    assert not slope, "Unsupported shear in district placement"
    key=(name+(tint or ''),int(x//500),int(z//500))
    osm,actual=next(objects[key])
    expected=(x,-z,y,0,-tilt,a,w,d,h)
    assert osm==i and max(abs(b-c) for b,c in zip(actual,expected))<.001,(i,actual,expected)
    transforms.setdefault((key,actual[:3]),[]).append((w*cos(a)*cos(tilt),-d*sin(a),-h*cos(a)*sin(tilt),x,
        w*sin(a)*cos(tilt),d*cos(a),-h*sin(a)*sin(tilt),-z,w*sin(tilt),0,h*cos(tilt),y))
    if tint:
        paints[tint]+=1

index=0
sites=set()
with (src/'shells.jsonl').open() as stream:
    for row in stream:
        for i,faces,parts in json.loads(row):
            assert i in ids and i not in sites,i
            sites.add(i)
            for args in parts:
                check(index,i,*args)
                index+=1
for marker in json.loads((src/'layout.json').read_text())['markers']:
    check(index,*marker)
    index+=1
assert all(next(rows,None) is None for rows in objects.values())
graph=bpy.context.evaluated_depsgraph_get()
visible=0
for instance in graph.object_instances:
    if not instance.is_instance:
        continue
    parent=instance.parent
    key=(parent['module'],*map(int,parent.name.split()[-2:]))

    actual=tuple(v for row in instance.matrix_world for v in row)
    options=transforms[key,actual[3:12:4]]
    for j,expected in enumerate(options):
        if max(abs(a-b) for a,b in zip(actual,expected))<.001:
            options.pop(j)
            break
    else:
        raise AssertionError((key,actual,options))
    visible+=1
assert visible==index,(visible,index)
print(len(sites),'sites',index,'instances',paints)
