"""Audit decoded parking stripes at the precision shipped to the browser."""
import json,math,csv
from pathlib import Path
from shapely import Polygon,STRtree,LineString
root=Path(__file__).resolve().parents[1]
lots=json.loads((root/'maps/assets/parkingSites.js').read_text().split('const parkingLots=')[1])
city=json.loads((root/'maps/avenue-data.js').read_text().split('const avenueData=')[1].strip().rstrip(';'))
def coords(q):return list(zip(q[::2],q[1::2]))
blocks=STRtree([Polygon(coords(q)).buffer(.9) for *_,q in city['homes']]+[LineString(coords(q)).buffer(w/2+.45) for w,_,_,q in city['roads']])
with (root/'survey/parking.csv').open() as stream:
    counts={int(r['osm']):int(r['estimated_spaces']) for r in csv.DictReader(stream) if r['status']!='survey'}
spaces=[]
assert len(lots)==len(counts)>0
for i,q,bays,_ in lots:
    assert counts.pop(i)==len(bays)
    lot=Polygon(coords(q)).buffer(.02)
    for x,z,a in bays:
        c,s=math.cos(a),math.sin(a)
        bay=Polygon([(x+c*u+s*v,z-s*u+c*v) for u,v in [(-1.28,4.41),(-1.28,-.62),(1.28,-.62),(1.28,4.41)]])
        assert lot.contains(bay) and not blocks.query(bay,predicate='intersects').size,(i,x,z)
        spaces.append(bay)
tree=STRtree(spaces)
for j,bay in enumerate(spaces):
    assert all(j==k or bay.intersection(spaces[k]).area<.001 for k in tree.query(bay)),j
print(len(spaces),'spaces checked')
