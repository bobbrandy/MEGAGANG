"""Generate offline city geometry. Pass a directory of OSM XML extracts and the N49 E030 GLO-30 raster, then the full OSM XML for relation 2069683."""
import sys,json,base64,csv,math,re,xml.etree.ElementTree as ET
from pathlib import Path
import numpy as np,rasterio
from scipy.ndimage import map_coordinates,gaussian_filter,minimum_filter
root=Path(__file__).resolve().parents[1]
src=root/'maps'
center=json.loads((src/'center.html').read_text().split('const data=\n')[1].splitlines()[0])
known={row[4] for row in center if row[0]>=6}
def tags(e):return {a.get('k'):a.get('v') for a in e.findall('tag')}
p={};ways={};stops=[]
for f in sorted(Path(sys.argv[1]).glob('*.osm')):
 r=ET.parse(f)
 for n in r.findall('node'):
  x=round((float(n.get('lon'))-30.112)*72003+500,1)
  z=round((49.793-float(n.get('lat')))*111225+500,1)
  p[n.get('id')]=x,z
  if tags(n).get('highway')=='bus_stop':stops.append((x,z))
 for a in r.findall('way'):ways[int(a.get('id'))]=tags(a),[v.get('ref') for v in a.findall('nd')]
# Contiguous 200m tiles, with buffer for landmarks at both ends.
zones=[[-1600,-2000,1600,-400],[-800,-400,0,200],[0,-400,1000,0],[1000,-400,1600,1000],
       [1600,-1000,4400,2000],[4400,0,6400,2000]]
# Include every 200 m cell touched by the city and a one-cell scenery buffer.
# Keep the original corridors, including their outer transit stops.
from rasterio.features import rasterize
from rasterio.transform import from_origin
from scipy.ndimage import binary_dilation
boundary=ET.parse(sys.argv[3])
nodes={n.get('id'):((float(n.get('lon'))-30.112)*72003+500,(49.793-float(n.get('lat')))*111225+500) for n in boundary.findall('node')}
links={w.get('id'):[n.get('ref') for n in w.findall('nd')] for w in boundary.findall('way')}
rel=boundary.find('relation[@id="2069683"]')
parts=[links[n.get('ref')] for n in rel.findall('member') if n.get('role')=='outer']
rings=[]
while parts:
 chain=parts.pop()[:]
 while chain[-1]!=chain[0]:
  j=next(i for i,v in enumerate(parts) if chain[-1] in (v[0],v[-1]))
  seg=parts.pop(j)
  chain.extend((seg if chain[-1]==seg[0] else seg[::-1])[1:])
 rings.append([nodes[k] for k in chain])
xmin,zmin,xmax,zmax=-6400,-6600,8800,4800
nx,nz=(xmax-xmin)//200,(zmax-zmin)//200
mask=rasterize([({'type':'Polygon','coordinates':[ring]},1) for ring in rings],out_shape=(nz,nx),transform=from_origin(xmin,zmax,200,200),all_touched=True)[::-1]
mask=binary_dilation(mask,np.ones((3,3)))
for a,b,c,d in zones:mask[(b-zmin)//200:(d-zmin)//200,(a-xmin)//200:(c-xmin)//200]=True
mask[-zmin//200:(1000-zmin)//200,-xmin//200:(1000-xmin)//200]=False
zones=[]
for j,row in enumerate(mask):
 for a,b in np.flatnonzero(np.diff(np.r_[0,row,0])).reshape(-1,2):
  zones.append([xmin+int(a)*200,zmin+j*200,xmin+int(b)*200,zmin+(j+1)*200])
print('Cells',mask.sum(),flush=True)
def intersects(a,b,c,d):
 return any(a<x2 and c>x1 and b<z2 and d>z1 for x1,z1,x2,z2 in zones)
with (root/'survey/haiok-levels.csv').open() as f:
 haiok={int(r['osm']):int(r['model_levels']) for r in csv.DictReader(f)}
roads=[];areas=[];homes=[];audit=[];rail=[]
widths={'trunk':10,'primary':10,'secondary':8,'tertiary':7,'residential':6,'unclassified':5,'service':3.7,'living_street':4.4,'pedestrian':4,'footway':1.9,'cycleway':2,'path':1.1,'track':2.8,'steps':1.8}
for i,(t,l) in sorted(ways.items()):
 if i in known or len(l)<2:continue
 pts=[p[k] for k in l];xs,zs=zip(*pts)
 if not intersects(min(xs)-15,min(zs)-15,max(xs)+15,max(zs)+15):continue
 q=[c for point in pts for c in point]
 k=t.get('highway','').replace('_link','')
 if k in widths:
  width=widths[k]
  if t.get('oneway')=='yes':width=min(6,width)
  if t.get('width','').replace('.','',1).isdigit():width=max(1,min(16,float(t['width'])))
  roads.append([width,int(k in ('path','pedestrian','steps','footway','cycleway')),int(t.get('bridge','no')!='no'),q])
 if t.get('railway')=='rail':rail.append(q)
 if l[0]!=l[-1] or len(l)<4:continue
 b=t.get('building')
 if b and b not in ('no','roof','ruins'):
  a=abs(sum(x*v-u*z for (x,z),(u,v) in zip(pts,pts[1:])))/2
  if a<5:continue
  kind=1 if b in ('apartments','dormitory','residential') else 2 if b in ('retail','commercial','public','school','hospital','university','office','kindergarten') else 3 if b in ('industrial','warehouse','factory','hangar') or a>1800 else 4 if b in ('garages','garage','shed','service') or a<46 else 0
  levels=t.get('building:levels',{91230497:'9',98644326:'9',192912485:'4',258199368:'10',98468963:'8',91230530:'9',108635147:'5'}.get(i,''))
  n=min(26,max(1,int(float(levels)))) if re.fullmatch(r'\d+(\.\d+)?',levels) else (1,9 if a>650 else 5,2,1,1)[kind]
  if i in haiok and (not levels or i==283851621):
   kind,n=1,haiok[i]
  if i in [98661541,95842995,257353551,97245076]:kind=2
  height={283851621:13.95,98661541:9,95842995:13,257353551:11,97245076:6}.get(i,n*(3.08 if kind==1 else 3.65)+.35 if kind!=3 else 8)
  if re.fullmatch(r'\d+(\.\d+)?',t.get('height','')):height=min(105,max(2,float(t['height'])))
  homes.append([i,kind,n,round(height,2),q[:-2]])
  audit.append([i,b,t.get('addr:street',''),t.get('addr:housenumber',''),levels,n,round(height,2),t.get('name','')])
 elif t.get('natural')=='water' or t.get('waterway')=='riverbank':areas.append([0,q])
 elif t.get('landuse') in ('forest','grass','meadow','recreation_ground') or t.get('natural') in ('wood','scrub') or t.get('leisure') in ('park','garden'):areas.append([1,q])
 elif t.get('amenity') in ('marketplace','parking') or t.get('landuse') in ('commercial','industrial','retail'):areas.append([2,q])
 elif t.get('leisure') in ('pitch','playground'):areas.append([3,q])
z,x=np.mgrid[zmin:zmax+1:10,xmin:xmax+1:10]
with rasterio.open(sys.argv[2]) as ds:
 u,v=(~ds.transform)*(30.112+(x-500)/72003,49.793-(z-500)/111225)
 raw=ds.read(1)
 dem=gaussian_filter(.48*minimum_filter(raw,size=3)+.52*raw,.97)
 h=map_coordinates(dem,[v-.5,u-.5])
height=base64.b64encode(np.rint((h-155)*100).astype('<i2')).decode()
stops=[s for s in sorted(set(stops)) if intersects(*s,*s)]
with (src/'avenue-data.js').open('w') as f:
 f.write('// © OpenStreetMap contributors (ODbL), Copernicus DEM GLO-30. See README.\nconst avenueData=')
 json.dump(dict(bounds=[xmin,zmin,xmax,zmax],zones=zones,homes=homes,roads=sorted(roads,key=lambda a:a[0]),areas=areas,rail=rail,stops=stops,dem=height),f,separators=(',',':'),ensure_ascii=False)
 f.write('\n')
with (root/'review/avenue-buildings.csv').open('w') as f:
 out=csv.writer(f);out.writerow(['osm','type','street','number','mapped_levels','model_levels','model_height','name']);out.writerows(audit)
print(len(homes),len(roads),len(areas),len(stops),h.min(),h.max())
