"""Reconcile OSM XML from expand-city.py with every game footprint. Requires Shapely 2."""
import csv
import json
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path
from shapely import LineString, Point, Polygon, STRtree, box, get_parts, union_all

root = Path(__file__).resolve().parents[1]
src = root / 'maps'
out = root / 'build' / 'survey'
out.mkdir(parents=True, exist_ok=True)
nodes, ways, gates, monuments = {}, {}, {}, {}
for file in sorted(Path(sys.argv[1]).glob('*.osm')):
    for e in ET.parse(file).getroot():
        tags = {t.get('k'): t.get('v') for t in e.findall('tag')}
        if e.tag == 'node':
            i = int(e.get('id'))
            nodes[i] = (round(500+(float(e.get('lon'))-30.112)*72003,2),
                        round(500+(49.793-float(e.get('lat')))*111225,2))
            if tags.get('barrier') in ('gate','entrance','lift_gate','kissing_gate'):
                gates[i] = tags.get('barrier')
            if tags.get('historic') in ('memorial','monument'):
                monuments[i] = tags
        elif e.tag == 'way':
            ways[int(e.get('id'))] = (tags,[int(a.get('ref')) for a in e.findall('nd')])
city = json.loads((src/'avenue-data.js').read_text().split('const avenueData=')[1].strip().rstrip(';'))
central = json.loads((src/'center.html').read_text().split('const data=\n')[1].splitlines()[0])
district = union_all([box(*z) for z in city['zones']]+[box(0,0,1000,1000)])
footprints = {i:list(zip(q[::2],q[1::2])) for i,_,_,_,q in city['homes']}
for row in central:
    if row[0]>=6:
        footprints[row[4]] = [tuple(map(float,p.split(','))) for p in row[1].split(' M')[0][1:].split()]
sources = json.loads((root/'tools/district-sources.json').read_text())
with (out/'addresses.csv').open('w',encoding='utf-8-sig') as file:
    writer = csv.writer(file)
    writer.writerow(['OSM','Улица','Номер','Тип','Этажи OSM','Крыша OSM','Материал OSM','Отклонение контура, м','Фото в этом проходе','Карта',
                     'Фото из OSM (требует сверки)','Wikidata','Wikipedia'])
    deviation = []
    for i,pts in footprints.items():
        t,refs = ways[i]
        dev = Polygon(pts).hausdorff_distance(Polygon([nodes[k] for k in refs]))
        deviation.append(dev)
        writer.writerow([i,*[t.get(k,'') for k in ('addr:street','addr:housenumber','building','building:levels',
                        'roof:shape','building:material')],round(dev,2),sources.get(str(i),{}).get('url',''),
                        f'https://www.openstreetmap.org/way/{i}',t.get('image',''),t.get('wikidata',''),t.get('wikipedia','')])
print('Buildings',len(footprints),'within 0.1 m',sum(d<=.1 for d in deviation),'max',max(deviation))
# Keep the visual fence off driveways, pedestrian paths, mapped gates and buildings.
avoid = [Polygon(pts).buffer(.15) for pts in footprints.values()]
for w,foot,bridge,q in city['roads']:
    if not bridge:
        avoid.append(LineString(list(zip(q[::2],q[1::2]))).buffer(w*.5+.44,quad_segs=3))
for row in central:
    if row[0] in (3,4,5):
        for part in row[1][1:].split(' M'):
            points = [tuple(map(float,p.split(','))) for p in part.split()]
            if len(points)>1:
                avoid.append(LineString(points).buffer({3:1.55,4:2.86,5:4.05}[row[0]],quad_segs=3))
avoid.extend(Point(nodes[k]).buffer(2.15,quad_segs=4) for k in gates)
tree = STRtree(avoid)
lines = []
counts = Counter()
for i,(t,refs) in sorted(ways.items()):
    kind = t.get('barrier')
    if kind not in ('wall','fence','hedge','retaining_wall'):
        continue
    line = LineString([nodes[k] for k in refs]).intersection(district)
    if line.is_empty:
        continue
    style = t.get('fence_type',t.get('material',''))
    model = 'hedge' if kind=='hedge' else 'masonry' if kind!='fence' or style in ('concrete','wall','stone','brick') else 'picket' if style=='wood' else 'wire' if style=='chain_link' else 'rail'
    default = {'rail':1.48,'hedge':1.18,'masonry':1.85,'wire':1.86,'picket':1.5}[model]
    try:
        height = min(3,max(.45,float(t.get('height',default))))
    except ValueError:
        height = default
    cut = line.difference(union_all([avoid[j] for j in tree.query(line,predicate='intersects')]))
    parts = []
    for part in get_parts(cut):
        if part.geom_type!='LineString' or part.length<.45:
            continue
        coords = list(part.simplify(.06).coords)
        parts.append([round(v,2) for pt in coords for v in pt])
    if parts:
        counts[model]+=1
        lines.append([i,model,height,parts])
# Preserve entrances as paired posts, leaving the full opening clear.
posts = []
seen = set()
for i,(t,refs) in sorted(ways.items()):
    if t.get('barrier') not in ('wall','fence','hedge','gate'):
        continue
    for j,k in enumerate(refs):
        if k not in gates or k in seen or not district.contains(Point(nodes[k])):
            continue
        a,b = nodes[refs[max(0,j-1)]], nodes[refs[min(len(refs)-1,j+1)]]
        dx,dz=b[0]-a[0],b[1]-a[1]
        length=(dx*dx+dz*dz)**.5
        if length<.1:
            continue
        x,z=nodes[k]
        seen.add(k)
        for side in (-1,1):
            for d in (2.24,2.64,3.05,3.55):
                u,v=x+dx/length*side*d,z+dz/length*side*d
                if not len(tree.query(Point(u,v).buffer(.15),predicate='intersects')):
                    posts.append([k,round(u,2),round(v,2)])
                    break
markers = [[int(i),*nodes[int(i)],item['mesh'],item.get('angle',0)] for i,item in sources.items() if int(i) in monuments and item.get('mesh')]
print(counts,'gate posts',len(posts),'landmarks',len(markers))
record = dict(lines=lines,posts=posts,markers=markers)
(src/'assets/districtSurvey.js').write_text('// © OpenStreetMap contributors, ODbL 1.0. tools/district-survey.py\nconst districtSurvey='+json.dumps(record,separators=(',',':'))+'\n')
