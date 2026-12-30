"""Rebuild from the Copernicus GLO-30 N49 E030 GeoTIFF using numpy, scipy, rasterio."""
import json,sys,base64
import numpy as np
from scipy.ndimage import gaussian_filter,minimum_filter,map_coordinates,distance_transform_edt
from rasterio.features import rasterize
from affine import Affine
import rasterio
rows=json.loads(open('maps/center.html').read().split('const data=\n')[1].splitlines()[0])
z,x=np.mgrid[:1001:2,:1001:2]
with rasterio.open(sys.argv[1]) as ds:
 u,v=(~ds.transform)*(30.112+(x-500)/72003,49.793-(z-500)/111225)
 raw=ds.read(1,window=((720,771),(370,436)))
 filtered=gaussian_filter(.48*minimum_filter(raw,size=3)+.52*raw,.87)
 h=map_coordinates(filtered,[v-720.5,u-370.5])
def rings(d):return [[list(map(float,p.split(','))) for p in ring.split()] for ring in d[1:].split(' M')]
def mask(kinds):
 return rasterize([({'type':'Polygon','coordinates':rings(d)},1) for k,d,*_ in rows if k in kinds],out_shape=x.shape,transform=Affine(2,0,-1,0,2,-1)).astype(bool)
river=mask([0])
bank=distance_transform_edt(~river)*2
h=143.1+np.maximum(0,h-143.1)*np.minimum(1,bank/29)
# Raise the bridge and ease the approaches.
t=((x-171)*96-(z-816)*84)/16272
r=np.hypot(x-171-96*t.clip(0,1),z-816+84*t.clip(0,1))
blend=((21-r)/13).clip(0,1)
h=h*(1-blend)+(149.7+t.clip(0,1)*2.1)*blend
h=gaussian_filter(h,1.3)
pads=[];target=h.copy();weight=np.zeros_like(h)
for k,d,levels,bridge,*extra in rows:
 if k<6:continue
 poly=rings(d);q=np.array(poly[0])
 a,b=np.maximum(0,np.floor(q.min(axis=0)/2-8).astype(int))
 c,e=np.minimum(501,np.ceil(q.max(axis=0)/2+9).astype(int))
 if a>=c or b>=e: pads.append(0);continue
 patch=h[b:e,a:c]
 m=rasterize([({'type':'Polygon','coordinates':poly},1)],out_shape=patch.shape,transform=Affine(2,0,2*a-1,0,2,2*b-1),all_touched=True).astype(bool)
 pad=np.median(patch[m]) if m.any() else np.mean(patch)
 # Two contiguous wings meet at 984.02,685.14. Their separate medians
 # introduce a 1.89 m step. Use a common estimated grade on this frontage.
 if extra[0] in (132197979,132197980):pad=155.43
 # Keep the shared service lane and restaurant landing at the registry office grade.
 if extra[0]==287358269:pad=164.71
 # The DEM cells straddle both sides of this narrow lane. Interpolate
 # between the lower restaurant entrance and the residential court.
 if extra[0] in (98662985,98663061):pad=165.55
 # Joined south workshop wings share the west slab. Keep the opposite
 # loading row level with its eastern approach to the campus.
 # The short link sits midway between the adjacent campus slabs.
 if extra[0]==1075662273:pad=161.32
 if extra[0]==131542633:pad=156.05
 if extra[0]==1075662276:pad=157.07
 pads.append(round(float(pad-155),2))
 w=((7-distance_transform_edt(~m))/6).clip(0,1)
 better=w>weight[b:e,a:c]
 weight[b:e,a:c][better]=w[better];target[b:e,a:c][better]=pad
h=gaussian_filter(h*(1-weight)+target*weight,.75)
# The southwest stairs expose the plinth. The opposite arcade sits
# one kerb above grade. Centre the two levels around the DEM estimate.
market=next(i for i,row in enumerate(r for r in rows if r[0]>=6) if row[4]==95850098)
pads[market]=round(pads[market]-1.12,2)
sw=(776-x+z-56)*.70710678
radius=(np.abs(x-776)+np.abs(z-56))*.70710678
def ease(t):
 t=t.clip(0,1)
 return t*t*(3-2*t)
# Keep the courtyard level. Join the surrounding paths without a berm.
apron=ease((radius-17)/15)*ease((30-sw)/20)
blend=1-ease((radius-43)/24)
h=h*(1-blend)+(pads[market]+155+2.12*apron)*blend
# Local frame along the common end walls of 26 and 28.
along=(x-977.62)*.68+(z-133.32)*.7332
depth=(x-977.62)*.7332-(z-133.32)*.68
edge=1-ease((-along-14)/9)
edge*=1-ease((along-37)/6)
edge*=1-ease((depth-10)/13)
edge*=1-ease((-depth-8)/4)
grade=164.71+.84*((depth+8)/8).clip(0,1)
h=h*(1-edge)+grade*edge
# The circular basin on the paved apron has a level rim.
r=np.hypot(x-950.93,z-194.55)
flat=1-ease((r-5.3)/6.7)
h=h*(1-flat)+163.65*flat
print(h.min(),h.max(),len(pads))
with open('maps/elevation.js','w') as f:
 f.write('const padHeights='+json.dumps(pads)+'\n')
 f.write("const relief=new Int16Array(Uint8Array.from(atob('"+base64.b64encode(np.rint((h-155)*100).astype('<i2')).decode()+"'),c=>c.charCodeAt(0)).buffer)\n")
