"""Export the game's outer shells, roofs and module transforms for Blender."""
import json
from tempfile import NamedTemporaryFile
from pathlib import Path
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
src = root / 'maps'
out = root / 'build' / 'survey'
out.mkdir(parents=True, exist_ok=True)
code = (src / 'avenue.js').read_text()
# Reuse the game's actual building loop without constructing the terrain, GPU
# buffers, small box trim or shader windows. Record each building separately.
setup = code[code.index('const lobby='):code.index('for(const house of homes)')]
loop = code[code.index('for(const [id,kind,n,originalHeight,q] of cell.houses)'):code.index('gardenWalls(cell,district)')]
loop = loop.replace('const plan=neighbourhoods[id]', 'current=[id,[],[]];result.push(current);const plan=neighbourhoods[id]')
kit = (src / 'district-models.js').read_text()
landmarks = kit[kit.index('function landmark('):kit.index('function finish()')]
capture = '''start=>{
 const cell={houses:avenueData.homes.slice(start,start+350)}
 const result=[],bayData=[],openings=[]
 let current
 function quad(a,b,c,d,hex){current[1].push([hex,...a,...b,...c,...d])}
 function put(...args){current[2].push(args)}
 function sign(){}
 function box(){}
 const district={put,landmark,frontage}
 ''' + setup + landmarks + loop + '''
 return JSON.stringify(result,(k,v)=>typeof v==='number'?Math.round(v*10000)/10000:v)
}'''
with sync_playwright() as pw:
    browser = pw.chromium.launch(channel='chrome',args=['--enable-gpu'])
    page = browser.new_page()
    page.goto((src/'center.html').as_uri(),timeout=120000)
    page.wait_for_selector('#waitWeb',state='detached',timeout=90000)
    total = page.evaluate('avenueData.homes.length')
    # Publish a complete snapshot. A running Blender import can finish reading its old file.
    with NamedTemporaryFile(mode='w',dir=out,delete=False) as stream:
        for i in range(0,total,350):
            print(page.evaluate(capture,i),file=stream)
    Path(stream.name).replace(out/'shells.jsonl')
    survey = page.evaluate('''()=>({
      fences:districtSurvey.lines.map(([id,name,h,parts])=>[id,name,h,parts.map(p=>{
       const points=[]
       for(let j=0;j<p.length;j+=2)points.push([p[j],-p[j+1],terrainHeight(p[j],p[j+1])])
       return points
      })]),
      markers:[
        ...[...streetDetails,...canopySites].map(([id,name,x,z,a])=>[id,name,x,terrainHeight(x,z),z,a]),
        ...streetSurvey.stops.flatMap(([x,z,a,id,label])=>(label?['bus','stopPlate']:['bus']).map(name=>[id,name,x,terrainHeight(x,z),z,a])),
        ...streetSurvey.fixtures.filter(r=>r[1]==='shelter').map(([id,name,x,z,a])=>[id,name,x,terrainHeight(x,z),z,a]),
        ...districtSurvey.markers.map(([id,x,z,name,a])=>[id,name,x,terrainHeight(x,z),z,a]),
        ...[...playSites,...pitchSites,...parkingMarkers()].map(([id,name,x,z,a,d=1])=>[id,name,x,terrainHeight(x,z),z,a,1,1,d])
      ]
    })''')
    (out/'layout.json').write_text(json.dumps(survey,allow_nan=False))
    browser.close()
    print(total,'shells and landmark sites')
