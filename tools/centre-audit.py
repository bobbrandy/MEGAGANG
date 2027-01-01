"""Reconcile centre progress against the building register and local OSM XML."""
import csv,sys,re
from building_review import ready as accepted
from pathlib import Path
from collections import Counter
import xml.etree.ElementTree as ET
from shapely import box,LineString,Polygon
root=Path(__file__).resolve().parents[1]
src=root/'survey'
def read(file):
    with file.open() as stream:return list(csv.DictReader(stream))
buildings=[r for r in read(src/'buildings.csv') if r['sector']=='0/0' and r['status']=='game']
assert buildings and len({r['osm'] for r in buildings})==len(buildings)
photos={r['osm'] for r in read(src/'photo-references.csv') if r['kind']=='photo' and r['image']}
nodes,ways,items={},{},{}
bounds=box(0,0,1000,1000)
# One primary category per object, with separate namespaces for ways and nodes.
def kind(t):
    if t.get('building','no')!='no' and t['building']!='roof':return
    for k in ('highway','barrier','historic','leisure','natural','waterway','public_transport','man_made','building','amenity','landuse'):
        v=t.get(k)
        if not v or v=='no':continue
        if k=='amenity' and v not in ('bench','waste_basket','waste_disposal','drinking_water','fountain','parking','bicycle_parking','shelter','clock','post_box'):continue
        if k=='man_made' and v not in ('street_cabinet','flagpole','fountain','tower','bridge','pier'):continue
        return k+'='+v
files=sorted(Path(sys.argv[1]).glob('*.osm'))
assert files
for f in files:
    for e in ET.parse(f).getroot():
        i=e.get('id')
        if e.tag=='node':
            x,z=500+(float(e.get('lon'))-30.112)*72003,500+(49.793-float(e.get('lat')))*111225
            nodes[i]=(x,z)
            if not (0<=x<1000 and 0<=z<1000 and len(e)):continue
        elif e.tag!='way':continue
        k=kind({t.get('k'):t.get('v') for t in e.findall('tag')})
        if not k:continue
        if e.tag=='node':items['node/'+i]=(k,x,z)
        else:ways[i]=(k,[n.get('ref') for n in e.findall('nd')])
for i,(k,refs) in ways.items():
    if len(refs)<2 or not all(n in nodes for n in refs):continue
    q=[nodes[n] for n in refs]
    if len(q)>3 and q[0]==q[-1] and not k.startswith(('barrier=','highway=')):
        geom=Polygon(q).buffer(0)
    else:geom=LineString(q)
    if not geom.intersects(bounds):continue
    hit=geom.intersection(bounds)
    if hit.is_empty:continue
    p=hit.representative_point()
    items['way/'+i]=(k,p.x,p.y)
target=src/'centre-surroundings.csv'
prior={r['osm']:r for r in read(target)} if target.exists() else {}
assert items and not (prior.keys()-items.keys()),'Check incomplete tiles before removing reviewed objects'
done=placed=0
with target.open('w') as stream:
    writer=csv.writer(stream,lineterminator='\n')
    writer.writerow(['osm','feature','x','z','review','evidence'])
    for i,(k,x,z) in sorted(items.items()):
        row=prior.get(i,{})
        state=row.get('review','pending')
        evidence=row.get('evidence','')
        placed+=state in ('mapped','offset','estimated')
        if state=='complete':
            assert evidence and row['feature']==k
            done+=1
        writer.writerow([i,k,round(x,2),round(z,2),state,evidence])
ready=sum(map(accepted,buildings))
counts=Counter(r['photo_check'] for r in buildings)
text=f"""## Центр · текущий район

**Здания полностью проверены — {ready} из {len(buildings)}. Осталось {len(buildings)-ready}.** Частично сверено по фото — {counts['partial']}. Расхождения — {counts['disputed']}.

**Окружение проверено — {done} из {len(items)}. Осталось {len(items)-done}.** Отдельно проверено размещение {placed} объектов без полной сверки по фото. [Реестр окружения](survey/centre-surroundings.csv) охватывает выбранные типы объектов OSM. Статус pending означает, что соответствие с игрой ещё предстоит проверить. Некоторые из них уже отрисованы. Для итоговой приёмки нужны также обход улиц и поиск пропусков вне карты.

Граница района — квадрат 1 × 1 км с индексом 0/0. Здания отнесены по центроиду, улицы и участки по пересечению. В зачёт здания входят проверка здания и окружения в Blender, всех сторон по панораме и фото, экспорта и теста в Chrome. Обновление после пересчёта общего реестра — `python3 tools/centre-audit.py ПАПКА_OSM`. Следующий район начинается после полной проверки центра."""
p=root/'CITY_PROGRESS.md'
doc=p.read_text()
if '## Центр · текущий район' in doc:
    doc=re.sub(r'## Центр · текущий район.*?(?=\n## )',lambda _:text+'\n',doc,flags=re.S)
else:doc=doc.replace('\n## ', '\n'+text+'\n\n## ',1)
p.write_text(doc)
print(len(buildings),counts,len(items),Counter(k.split('=')[0] for k,_,_ in items.values()))
