"""One completion rule shared by city and centre reports."""
from pathlib import Path
import csv
from math import isfinite
from urllib.parse import parse_qs, urlsplit
root=Path(__file__).resolve().parents[1]
def read(name):
    with (root/'survey'/name).open() as stream:
        return list(csv.DictReader(stream))

photos={r['osm'] for r in read('photo-references.csv') if r['kind']=='photo' and r['image']}
records=read('building-review.csv')
reviews={r['osm']:r for r in records}
assert len(reviews)==len(records)
def validate_panorama(record):
    query=parse_qs(urlsplit(record['panorama']).query,keep_blank_values=True)
    for field in ('panorama[point]','panorama[direction]'):
        if field not in query:
            continue
        try:
            value,=query[field]
            first,second=map(float,value.split(','))
            if not (isfinite(first) and isfinite(second)):
                raise ValueError
            if field=='panorama[point]' and not (-180<=first<=180 and -90<=second<=90):
                raise ValueError
        except ValueError as exc:
            raise ValueError(f"OSM {record['osm']}: неверная пара {field}") from exc

for record in records:
    validate_panorama(record)

def ready(row):
    i=row['osm']
    if row['status']!='game' or i not in photos or row['photo_check']!='complete' or row['performance']!='tested':
        return False
    r=reviews.get(i)
    if not r or not r['panorama'] or not r['building_collection'] or not r['site_collection']:
        return False
    path=root/r['blend']
    return (path.suffix=='.blend' and path.is_file() and path.stat().st_size>0
            and r['building_collection']!=r['site_collection']
            and all(r[k]=='verified' for k in ('all_sides','surroundings','export_checked')))
