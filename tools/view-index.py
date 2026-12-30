"""Combine review attempts without claiming a photographic match."""
import csv,json,collections
from pathlib import Path
root=Path(__file__).resolve().parents[1]/'review'
inventory={int(a['osm']):a for a in csv.DictReader(open(root/'buildings.csv'))}
rows=[]
for path in sorted(root.glob('street-??.json')):
 assert path.with_suffix('.jpg').exists()
 for j,(zone,key,x,z,yaw,kind) in enumerate(json.load(open(path))):
  b=inventory[key]
  assert zone==b['zone']
  beyond=any(not 0<=float(b[k])<=1000 for k in ('x','z'))
  rows.append([zone,key,path.with_suffix('.jpg').name,j//3+1,j%3+1,kind,x,z,yaw,beyond])
assert len(rows)==len(inventory)==len(set(r[1] for r in rows))==508
with open(root/'camera-index.csv','w') as stream:
 w=csv.writer(stream)
 w.writerow(['zone','osm','sheet','row','column','camera','x','z','yaw','bbox_center_outside'])
 w.writerows(rows)
print(collections.Counter(r[5] for r in rows))
