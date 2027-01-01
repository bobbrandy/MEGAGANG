"""Align mapped public furniture and crossings to the game's road edges. Shapely 2."""
import xml.etree.ElementTree as ET
import sys,json,math,csv
from pathlib import Path
from shapely import LineString,Polygon,Point,STRtree,box,union_all
from collections import Counter

root=Path(__file__).resolve().parents[1]
src=root/'maps'
city=json.loads((src/'avenue-data.js').read_text().split('const avenueData=')[1].strip().rstrip(';'))
district=union_all([box(*p) for p in city['zones']]).difference(box(0,0,1000,1000))
nodes={}
for file in sorted(Path(sys.argv[1]).glob('*.osm')):
    for e in ET.parse(file).getroot().findall('node'):
        if not len(e):
            continue
        t={a.get('k'):a.get('v') for a in e.findall('tag')}
        if not (t.get('highway') in ('bus_stop','crossing','traffic_signals','street_lamp') or
                t.get('amenity') in ('bench','waste_basket') or t.get('natural')=='tree'):
            continue
        x=round(500+(float(e.get('lon'))-30.112)*72003,2)
        z=round(500+(49.793-float(e.get('lat')))*111225,2)
        if district.covers(Point(x,z)):
            nodes[int(e.get('id'))]=(x,z,t)
lanes=[]
walks=[]
widths=[]
for w,foot,bridge,q in city['roads']:
    if bridge:
        continue
    for j in range(2,len(q),2):
        x,z,u,v=q[j-2:j+2]
        if math.hypot(u-x,v-z)<.1:
            continue
        line=LineString([(x,z),(u,v)])
        if foot:
            walks.append(line)
        else:
            lanes.append(line)
            widths.append(w)
roads=STRtree(lanes)
paths=STRtree(walks)
obstacles=[Polygon(list(zip(q[::2],q[1::2]))).buffer(.24) for _,_,_,_,q in city['homes']]
obstacles+=[line.buffer(w/2+.24,quad_segs=3) for w,line in zip(widths,lanes)]
survey=json.loads((src/'assets/districtSurvey.js').read_text().split('const districtSurvey=')[1])
obstacles.extend(LineString(list(zip(q[::2],q[1::2]))).buffer(.19) for _,_,_,parts in survey['lines'] for q in parts)
blocks=STRtree(obstacles)

def clear(x,z,r):
    return not len(blocks.query(Point(x,z),predicate='dwithin',distance=r))

def facing(line,p):
    (x,z),(u,v)=line.coords
    c,s=(u-x)/line.length,(v-z)/line.length
    if (p.x-x)*s-(p.y-z)*c>0:
        c,s=-c,-s
    return -math.atan2(s,c)

fixtures=[]
stripes=[]
trees=[]
stops=[]
stopRows=[]
def add(i,model,x,z,a):
    fixtures.append([i,model,round(x,2),round(z,2),round(a,4)])

for i,(x,z,t) in sorted(nodes.items()):
    p=Point(x,z)
    highway=t.get('highway')
    if t.get('natural')=='tree':
        if clear(x,z,.22):
            trees.append([i,x,z])
        continue
    if t.get('amenity') in ('bench','waste_basket'):
        path=walks[paths.nearest(p)]
        if p.distance(path)>6:
            path=lanes[roads.nearest(p)]
        if clear(x,z,.17):
            model='litter' if t['amenity']=='waste_basket' else 'seat' if t.get('backrest')=='no' else 'parkBench'
            add(i,model,x,z,facing(path,p))
        continue
    near=roads.query(p,predicate='dwithin',distance=18)
    if not len(near):
        if highway!='bus_stop':
            continue
        near=[roads.nearest(p)]
    k=min(near,key=lambda j:lanes[j].distance(p)-.08*widths[j])
    road,w=lanes[k],widths[k]
    a=facing(road,p)
    c,s=math.cos(a),-math.sin(a)
    if highway=='bus_stop':
        name=t.get('name:uk') or t.get('name','')
        X0,Z0=min(city['stops'],key=lambda xy:math.hypot(xy[0]-x,xy[1]-z))
        assert math.hypot(X0-x,Z0-z)<.08
        # Keep the OSM anchor in the register. Shift the visual pole only where
        # the plate would intersect a wall. Leave the station passage open.
        shifts=[(0,0),(.5,0),(-.5,0),(1,0),(-1,0),(1.4,0),(-1.4,0)]
        if i==1556197425:shifts=[(-1.4,-5.55)]
        for along,off in shifts:
            X,Z=round(X0+c*along-s*off,2),round(Z0+s*along+c*off,2)
            line=LineString([(X+c*t,Z+s*t) for t in (-1.28,1.28)])
            if not name or not any(k<len(city['homes']) for k in blocks.query(line,predicate='intersects')):break
        else:raise ValueError(('No clear name plate',i))
        stops.append([X,Z,round(a,4),i,name])
        stopRows.append([i,X0,Z0,name,t.get('shelter',''),t.get('bench',''),t.get('bin',''),X,Z])
        if t.get('shelter')=='yes':
            options=((offset,along) for along in (0,-2.62,2.62,-4,4) for offset in (1.14,1.67,2.18,2.8))
            if i==1556197425:options=[(-5.3,-4.2)]
            for offset,along in options:
                X,Z=x-s*offset+c*along,z+c*offset+s*along
                floor=Polygon([(X+c*t-s*r,Z+s*t+c*r) for t,r in ((-2.16,-.81),(2.16,-.81),(2.16,.81),(-2.16,.81))])
                if not len(blocks.query(floor,predicate='intersects')):
                    add(i,'shelter',X,Z,a)
                    break
        if t.get('bin')=='yes' and clear(x+2.55*c,z+2.55*s,.28):
            add(i,'litter',x+2.55*c,z+2.55*s,a)
    elif highway=='street_lamp':
        if clear(x,z,.15):
            add(i,'streetLight',x,z,a)
    elif highway in ('crossing','traffic_signals') and w>=3.2 and p.distance(road)<1.25:
        at=road.interpolate(road.project(p))
        if highway=='crossing' and t.get('crossing')!='unmarked' and t.get('crossing:markings')!='no':
            stripes.append([i,round(at.x,2),round(at.y,2),round(a,4),w])
        signal=highway=='traffic_signals' or t.get('crossing')=='traffic_signals'
        if not signal and t.get('crossing')=='unmarked':
            continue
        for sign in (-1,1):
            for shift in (2.43,3.33,4.23,5.1):
                X=at.x+sign*(-s*(w*.5+.67)+c*shift)
                Z=at.y+sign*(c*(w*.5+.67)+s*shift)
                if clear(X,Z,.14):
                    add(i,'traffic' if signal else 'crosswalk',X,Z,a-sign*math.pi/2)
                    break
assert sorted(r[1:3] for r in stopRows)==sorted(city['stops'])
shelters={i for i,name,*_ in fixtures if name=='shelter'}
with (root/'survey/stops.csv').open('w',newline='') as stream:
    writer=csv.writer(stream,lineterminator='\n')
    writer.writerow(['osm','x','z','name','shelter','bench','bin','sign_x','sign_z','shelter_model'])
    for row in stopRows:writer.writerow(row+[int(row[0] in shelters)])
print('Zebras',len(stripes),'trees',len(trees),'stops',len(stops),Counter(v[1] for v in fixtures))
out=dict(fixtures=fixtures,stripes=stripes,trees=trees,stops=stops)
(src/'assets/streetSurvey.js').write_text('// © OpenStreetMap contributors, ODbL. Street furniture positions and road offsets.\nconst streetSurvey='+json.dumps(out,separators=(',',':'))+'\n')
