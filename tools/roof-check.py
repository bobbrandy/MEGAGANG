"""Verify chimney support in the exported city against the actual roof triangles."""
import json,math
from pathlib import Path
root=Path(__file__).resolve().parents[1]
kit=json.loads((root/'maps/assets/districtKit.js').read_text().split('const districtKit=')[1])
ys=kit['chimney'][0][1::3]
assert min(ys)<-1.1 and max(ys)>1
def height(q,x,z):
    for j,k in ((4,7),(7,10)):
        a,b,c=q[1:4]
        u,v,w=q[j:j+3]
        p,r,s=q[k:k+3]
        det=(u-a)*(s-c)-(w-c)*(p-a)
        if abs(det)<1e-8:continue
        m=((x-a)*(s-c)-(z-c)*(p-a))/det
        n=((z-c)*(u-a)-(x-a)*(w-c))/det
        if min(m,n,1-m-n)>=-1e-5:
            yield b+m*(v-b)+n*(r-b)
count=0
for line in (root/'build/survey/shells.jsonl').open():
    for osm,faces,objects in json.loads(line):
        for name,*args in objects:
            if name!='chimney':continue
            x,y,z,t=args[:4]
            c,s=math.cos(t)*.23,math.sin(t)*.23
            levels=[]
            for i,j in [(0,0),(-1,-1),(-1,1),(1,-1),(1,1)]:
                hits=[h for q in faces for h in height(q,x+i*c+j*s,z-i*s+j*c)]
                assert hits,osm
                levels.append(max(hits))
            assert abs(y-max(levels))<.002 and y+min(ys)<min(levels), (osm,y,levels)
            count+=1
assert count>0
print(count,'supported stacks')
