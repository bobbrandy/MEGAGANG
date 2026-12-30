"""Generate the review queue. Preserve recorded findings on regeneration."""
from pathlib import Path
import json,csv,re
from collections import Counter
root=Path(__file__).resolve().parents[1]
src=(root/'maps/center.html').read_text()
data=json.loads(src.split('const data=\n')[1].splitlines()[0])
district=(root/'maps/district.js').read_text()
numbers=json.loads(district.split('const houseNumbers=')[1].splitlines()[0])
dest=root/'review/buildings.csv'
prior={}
if dest.exists():
 with dest.open() as f:
  prior={r['osm']:r for r in csv.DictReader(f)}
queue=[]
for row in data:
 if row[0]<6:continue
 _,d,levels,_,key,kind=row
 q=[tuple(map(float,p.split(','))) for p in d.split(' M')[0][1:].split()]
 x,z=[round((max(a)+min(a))/2,1) for a in zip(*q)]
 zone='ABCDE'[max(0,min(4,int(x//200)))]+str(max(1,min(5,1+int(z//200))))
 prev=prior.get(str(key),{})
 queue.append([zone,key,x,z,kind,numbers.get(str(key),''),levels or '',prev.get('status','ожидает сверки'),prev.get('evidence',''),prev.get('notes','')])
assert len(queue)==len({r[1] for r in queue})==508
with dest.open('w') as f:
 w=csv.writer(f);w.writerow(['zone','osm','x','z','type','number','levels','status','evidence','notes']);w.writerows(sorted(queue))
print(sorted(Counter(r[0] for r in queue).items()))
