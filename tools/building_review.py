"""One completion rule shared by city and centre reports."""
from pathlib import Path
import csv
root=Path(__file__).resolve().parents[1]
def read(name):
    with (root/'survey'/name).open() as stream:
        return list(csv.DictReader(stream))

photos={r['osm'] for r in read('photo-references.csv') if r['kind']=='photo' and r['image']}
records=read('building-review.csv')
reviews={r['osm']:r for r in records}
assert len(reviews)==len(records)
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
