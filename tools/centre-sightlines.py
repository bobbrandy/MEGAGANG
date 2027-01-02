"""Flag panorama references that need review. Usage: python tools/centre-sightlines.py review/osm-tiles

Plan view only. Buildings can have passages, differing heights or changed footprints.
A clear ray does not verify a photo. Never change acceptance flags from this report.
"""
import csv
import math
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

from shapely import LineString, Point, Polygon, STRtree

survey = Path(__file__).resolve().parents[1] / 'survey'


def coords(lon, lat):
    return 500 + (float(lon) - 30.112) * 72003, 500 + (49.793 - float(lat)) * 111225


def footprints(folder, ids):
    nodes, ways, holes = {}, {}, {}
    buildings = set(ids)
    for file in sorted(folder.glob('*.osm')):
        for item in ET.parse(file).getroot():
            key = item.get('id')
            if item.tag == 'node':
                nodes[key] = coords(item.get('lon'), item.get('lat'))
            elif item.tag == 'way':
                tags = {t.get('k'): t.get('v') for t in item.findall('tag')}
                ways[key] = [n.get('ref') for n in item.findall('nd')]
                if tags.get('building', 'no') not in ('no', 'roof'):
                    buildings.add(key)
            elif item.tag == 'relation':
                tags = {t.get('k'): t.get('v') for t in item.findall('tag')}
                if tags.get('type') != 'multipolygon' or tags.get('building', 'no') in ('no','roof'):
                    continue
                members = item.findall('member')
                outer = [m.get('ref') for m in members if m.get('role') == 'outer']
                if len(outer) == 1:
                    buildings.add(outer[0])
                    holes[outer[0]] = [m.get('ref') for m in members if m.get('role') == 'inner']
    result = {}
    for key, refs in ways.items():
        if key not in buildings or len(refs) < 4 or refs[0] != refs[-1] or not all(i in nodes for i in refs):
            continue
        rings = [ways.get(i, []) for i in holes.get(key, [])]
        valid = [[nodes[i] for i in ring] for ring in rings
                 if len(ring) >= 4 and ring[0] == ring[-1] and all(i in nodes for i in ring)]
        if key in ids:
            assert len(valid) == len(rings), key
        shape = Polygon([nodes[i] for i in refs], valid)
        if shape.bounds[0] > 1200 or shape.bounds[1] > 1200 or shape.bounds[2] < -200 or shape.bounds[3] < -200:
            continue
        if not shape.is_valid:
            shape = shape.buffer(0)
        if not shape.is_empty:
            result[key] = shape
    return result


def inspect(key, url, shapes, keys, tree):
    query = parse_qs(urlsplit(url).query)
    if not {"panorama[point]", "panorama[direction]"} <= query.keys():
        return [key, "missing", 0, 0, "", "", ""]
    eye = Point(coords(*query['panorama[point]'][0].split(',')))
    heading = float(query['panorama[direction]'][0].split(',')[0])
    target = shapes[key]
    if target.covers(eye):
        return [key, 'inside', 0, 0, '', '', '']
    clear, blocked = [], Counter()
    # Ignore the hidden back wall of the target itself. Sample each edge separately.
    for part in getattr(target, 'geoms', [target]):
        edge = list(part.exterior.coords)
        for start, end in zip(edge, edge[1:]):
            length = math.dist(start, end)
            count = math.ceil(length / 1.5)
            for i in range(count):
                x, z = (u + (v-u)*(i+.5)/count for u, v in zip(start, end))
                ray = LineString([eye, (x, z)])
                if ray.intersection(target).length > .02:
                    continue
                hits = []
                for idx in tree.query(ray, predicate='intersects'):
                    other = keys[idx]
                    if other == key:
                        continue
                    cut = ray.intersection(shapes[other])
                    if cut.length > .02:
                        hits.append((eye.distance(cut), other))
                if hits:
                    blocked[min(hits)[1]] += 1
                else:
                    bearing = math.degrees(math.atan2(x-eye.x, eye.y-z)) % 360
                    clear.append((abs((bearing-heading+180) % 360 - 180), bearing))
    total = sum(blocked.values()) + len(clear)
    nearest = blocked.most_common(1)[0][0] if blocked else ''
    delta, bearing = min(clear) if clear else (None, None)
    status = 'no_samples' if not total else 'obstructed' if not clear else 'offset' if delta > 45 else 'partial' if blocked else 'open'
    return [key, status, len(clear), total, nearest,
            round(bearing, 1) if clear else '', round(delta, 1) if clear else '']


def main(folder):
    with (survey/'buildings.csv').open() as f:
        ids = {r['osm'] for r in csv.DictReader(f) if r['sector'] == '0/0' and r['status'] == 'game'}
    with (survey/'building-review.csv').open() as f:
        urls = {r['osm']: r['panorama'] for r in csv.DictReader(f)}
    shapes = footprints(folder, ids)
    assert ids and ids <= shapes.keys() and ids <= urls.keys(), sorted(ids - (shapes.keys() & urls.keys()))
    keys = list(shapes)
    tree = STRtree(list(shapes.values()))
    rows = [inspect(i, urls[i], shapes, keys, tree) for i in sorted(ids, key=int)]
    print(Counter(r[1] for r in rows))
    with (survey/'centre-sightlines.csv').open('w', newline='') as f:
        writer = csv.writer(f, lineterminator='\n')
        writer.writerow(['osm','plan_view','clear_samples','facing_samples','common_blocker','closest_clear_bearing','heading_delta'])
        writer.writerows(rows)


if __name__ == '__main__':
    main(Path(sys.argv[1]))
