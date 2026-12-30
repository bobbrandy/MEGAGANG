"""Offline pass after expand-city.py. Python 3.12 with py_straight_skeleton 0.1.0.
Pass the same OSM XML directory. No online resources are required in game.
"""
from pathlib import Path
import json,csv,sys,math,collections,xml.etree.ElementTree as ET
from py_straight_skeleton import compute_skeleton
root=Path(__file__).resolve().parents[1]
city=json.loads((root/'maps/avenue-data.js').read_text().split('const avenueData=')[1].strip().rstrip(';'))
tags={i:{} for i,*_ in city['homes']}
doors={}
for file in sorted(Path(sys.argv[1]).glob('*.osm')):
 tree=ET.parse(file)
 entrances={n.get('id') for n in tree.findall('node') if any(t.get('k')=='entrance' and t.get('v') not in ('no','emergency','exit') for t in n.findall('tag'))}
 for w in tree.findall('way'):
  i=int(w.get('id'))
  if i not in tags:continue
  tags[i]={t.get('k'):t.get('v') for t in w.findall('tag')}
  doors[i]=[j for j,n in enumerate(w.findall('nd')[:-1]) if n.get('ref') in entrances]
def area(p):
 return sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(p,p[1:]+p[:1]))/2
def slopes(p):
 if area(p)<0:p=p[::-1]
 s=compute_skeleton(exterior=p,holes=[])
 v=[[round(n.position.x,3),round(n.position.y,3),round(n.time,3)] for n in s.nodes]
 f=[a[:-1] for a in s.get_faces()]
 if not all(0<=a[2]<35 for a in v) or abs(sum(abs(area([v[i] for i in a])) for a in f)-area(p))>.25:raise ValueError()
 return [v,f]
# Nearby vehicle lanes for estimating which side faces the street.
grid=collections.defaultdict(list)
for width,foot,bridge,q in city['roads']:
 if foot or bridge:continue
 for j in range(2,len(q),2):
  x,z,u,v=q[j-2:j+2]
  n=math.ceil(math.hypot(u-x,v-z)/4)
  for m in range(n):
   a=x+(u-x)*m/n;b=z+(v-z)*m/n
   grid[math.floor(a/50),math.floor(b/50)].append((a,b))
def front(p):
 sign=1 if area(p)>0 else -1
 scores=[]
 for j,((x,z),(u,v)) in enumerate(zip(p,p[1:]+p[:1])):
  a=(x+u)/2;b=(z+v)/2;l=math.hypot(x-u,z-v)
  if l<2.9:continue
  best=50
  for i in range(math.floor(a/50)-1,math.floor(a/50)+2):
   for k in range(math.floor(b/50)-1,math.floor(b/50)+2):
    for X,Z in grid.get((i,k),()):
     dx=X-a;dz=Z-b
     if sign*(dx*(v-z)-dz*(u-x))<=0:continue
     best=min(best,math.hypot(dx,dz)+abs(dx*(u-x)+dz*(v-z))/l)
  scores.append((best-min(6,l*.4),-l,j))
 return min(scores)[2] if scores else -1
plans={};stats=collections.Counter()
with (root/'review/neighbourhoods.csv').open('w',newline='') as f:
 out=csv.writer(f);out.writerow(['osm','x','z','building','mapped_roof','model_roof','mapped_levels','mapped_height','entrance_nodes','estimated_front_edge','photo'])
 for i,k,n,h,q in city['homes']:
  tag=tags[i];b=tag['building'];p=list(zip(q[::2],q[1::2]))
  home=b in ('house','detached','terrace','bungalow')
  garage=b in ('garage','garages')
  shape=tag.get('roof:shape','')
  pitch=home or b=='yes' and k==0 and n<=2 and abs(area(p))<450
  model=shape or ('hipped' if pitch else 'flat')
  special=None
  if model!='flat' and len(p)!=4:
   try:special=slopes(p)
   except Exception:model='flat-fallback'
  edge=front(p) if home or garage or k in (0,2) else -1
  props=[model,edge,'home' if home else b,tag.get('building:material',''),tag.get('roof:colour',''),special,doors[i]]
  while props and not props[-1]:props.pop()
  plans[i]=props
  stats[model]+=1
  out.writerow([i,*[round(sum(c)/len(c),1) for c in zip(*p)],b,shape,model,tag.get('building:levels',''),tag.get('height',''),len(doors[i]),edge,'pending'])
(root/'maps/neighbourhood-data.js').write_text('// OSM contributors, ODbL. Estimated roofs and frontages. See review/neighbourhoods.csv.\nconst neighbourhoods='+json.dumps(plans,separators=(',',':'))+'\n')
print(stats,sum(map(len,doors.values())))
