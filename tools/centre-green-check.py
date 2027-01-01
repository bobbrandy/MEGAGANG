"""Measure the centre greenery in the actual game and record placements for Blender."""
import json,sys,csv,math
from pathlib import Path
from collections import Counter
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
with sync_playwright() as pw:
    browser=pw.chromium.launch(channel='chrome',args=['--enable-gpu'])
    page=browser.new_page(viewport={'width':1152,'height':720})
    errors=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.goto(sys.argv[1],timeout=90000)
    page.wait_for_selector('#waitWeb',state='detached',timeout=90000)
    plan,rows,totals,moves=page.evaluate("""()=>{
     const rows=centrePlantings.map(([id,k,x,z,...v])=>{
      const list=k==='hedge'?bushSites:treeSites
      const found=list.find(([a,b])=>(x-a)**2+(z-b)**2<(k==='hedge'?.09:.00001))
      if(!found)throw Error(id)
      const [u,w,h,angle,type]=found
      return [id,k,u,w,elevation(u,w),h,angle||0,type||0]
     })
     for(const [x,z] of campusHedge)rows.push(['way/1075662272','existing',x,z,elevation(x,z),1.07,0,0])
     const moves=walkTreeMoves.flatMap(([x,z,u,v])=>{
       const tree=treeSites.find(([a,b])=>a===u&&b===v)
       if(!tree)return []
       if(centrePlantings.some(([,k,a,b])=>(x-a)**2+(z-b)**2<.001))throw Error('mapped tree moved')
       return [[x,z,u,v,elevation(u,v),...tree.slice(2)]]
     })
     return [centreGreen,rows,[shrubs.count,...extraShrubs.map(m=>m.userData.total)],moves]
    }""")
    assert not errors,errors
    browser.close()
counts=Counter(r[0] for r in rows)
expected=Counter(r[0] for r in plan)
assert counts.keys()==expected.keys()
for i,k,x,z in plan:
    if k=='hedge':continue
    assert counts[i]==expected[i],i
    assert min(math.hypot(u-x,v-z) for j,_,u,v,*_ in rows if i==j)<1.81,i
assert all(math.isfinite(v) for r in rows for v in r[2:])
if '--walks-only' not in sys.argv:
    path=root/'survey/centre-plantings.csv'
    with path.open('w') as stream:
        writer=csv.writer(stream,lineterminator='\n')
        writer.writerow(['osm','kind','x','z','elevation','height','turn','type'])
        writer.writerows([i,k,*[round(x,4) for x in values]] for i,k,*values in rows)
print(len(counts),'features',Counter(r[1] for r in rows),'shrub cards',totals)

# Only record placements present in this run. Scattered park trees can vary.
with (root/'survey/walk-trees.csv').open('w') as stream:
    writer=csv.writer(stream,lineterminator='\n')
    writer.writerow(['old_x','old_z','x','z','elevation','height','turn','type'])
    writer.writerows([round(v,4) for v in move] for move in moves)
print(len(moves),'estimated trees shifted away from footways')
