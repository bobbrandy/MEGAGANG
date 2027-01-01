"""Export paved passenger platforms from local OSM XML tiles."""
import sys,json
from pathlib import Path
import xml.etree.ElementTree as ET
root=Path(__file__).resolve().parents[1]
nodes,ways={},{}
for f in sorted(Path(sys.argv[1]).glob('*.osm')):
    for e in ET.parse(f).getroot():
        if e.tag=='node':
            nodes[e.get('id')]=(round(500+(float(e.get('lon'))-30.112)*72003,2),round(500+(49.793-float(e.get('lat')))*111225,2))
        elif e.tag=='way':
            tags={a.get('k'):a.get('v') for a in e.findall('tag')}
            if tags.get('railway')=='platform' and tags.get('surface')=='paved':
                ways[int(e.get('id'))]=[n.get('ref') for n in e.findall('nd')]
sites=[]
for i,refs in sorted(ways.items()):
    if len(refs)<2 or not all(n in nodes for n in refs):continue
    q=[v for n in refs for v in nodes[n]]
    if any(abs(x-331)<400 and abs(z+1598)<260 for x,z in zip(q[::2],q[1::2])):
        sites.append([i,refs[0]==refs[-1],q])
assert {498242923,711495271}<=set(r[0] for r in sites)
(root/'maps/assets/platforms.js').write_text('// © OpenStreetMap contributors, ODbL. tools/platforms.py\nconst platformSites='+json.dumps(sites,separators=(',',':'))+'\n')
print([(i,closed) for i,closed,q in sites])
