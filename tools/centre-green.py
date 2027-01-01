"""Resample surveyed hedges and rows, keeping the original OSM ID per sample."""
import csv,json,sys
from pathlib import Path
import xml.etree.ElementTree as ET
from shapely import LineString
root=Path(__file__).resolve().parents[1]
types={'natural=tree':'tree','natural=tree_row':'row','barrier=hedge':'hedge'}
with (root/'survey/centre-surroundings.csv').open() as f:
    ids={r['osm']:types[r['feature']] for r in csv.DictReader(f) if r['feature'] in types}
nodes,ways={},{}
for f in sorted(Path(sys.argv[1]).glob('*.osm')):
    for e in ET.parse(f).getroot():
        i=e.get('id')
        if e.tag=='node':
            nodes[i]=(500+(float(e.get('lon'))-30.112)*72003,500+(49.793-float(e.get('lat')))*111225)
        elif e.tag=='way' and 'way/'+i in ids:
            ways[i]=[n.get('ref') for n in e.findall('nd')]
sites=[]
for ref,kind in sorted(ids.items()):
    i=ref.split('/')[1]
    if kind=='tree':
        points=[nodes[i]]
    else:
        line=LineString([nodes[k] for k in ways[i]])
        spacing=6.4 if kind=='row' else .68
        n=max(1,round(line.length/spacing))
        points=[line.interpolate(j/n,normalized=True).coords[0] for j in range(n+int(not line.is_ring))]
    for x,z in points:
        if 0<=x<1000 and 0<=z<1000:
            sites.append([ref,kind,round(x,2),round(z,2)])
assert {s[0] for s in sites}==set(ids)
(root/'maps/assets/centreGreen.js').write_text('// © OpenStreetMap contributors, ODbL. Spacing estimated by tools/centre-green.py\nconst centreGreen='+json.dumps(sites,separators=(',',':'))+'\n')
