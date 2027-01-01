"""Extract the existing central district in metres for Blender. Requires Playwright + Chrome."""
import argparse
import base64
import json
import tempfile
from pathlib import Path
from playwright.sync_api import sync_playwright

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--refresh-fences', action='store_true',
                    help='Recompute all estimated garden fences after land cover edits.')
args = parser.parse_args()

root = Path(__file__).resolve().parents[1]
src = root / 'maps'
out = root / 'build' / 'city'
out.mkdir(parents=True, exist_ok=True)
page = (src / 'center.html').read_text()
page = page.replace('const shadowBlocks=[]', '''
globalThis.collectEastFences={}
const models=[], starts=new Map()
function commitBuilding(){
 if(!models.length)return
 const parts=[]
 for(const [color,arr] of batches){
  const first=starts.get(color)||0
  if(first<arr.length)parts.push([color,arr.array.slice(first,arr.length)])
  starts.set(color,arr.length)
 }
 models.at(-1).parts=parts
}
const shadowBlocks=[]''').replace('shadowBlocks.push([rings,h])', '''
commitBuilding()
models.push({id,h,pad,parts:[]})
shadowBlocks.push([rings,h])''').replace('pad=null\nconst turnWheel', 'commitBuilding();pad=null\nconst turnWheel')
page = page.split('const turnWheel=')[0]+page[page.index('function free(x,z)'):].split('</script>')[0] + '''
function pack(i){
 const {id,h,pad,parts}=models[i]
 const result=parts.map(([color,values])=>{
  const bytes=new Uint8Array(new Float32Array(values).buffer)
  let encoded=''
  for(let j=0;j<bytes.length;j+=8192)encoded+=String.fromCharCode(...bytes.subarray(j,j+8192))
  return [color,btoa(encoded)]
 })
 return {id,h,pad,parts:result}
}
</script>'''
with tempfile.NamedTemporaryFile('w', dir=src, prefix='tmp', suffix='.html') as f, sync_playwright() as pw:
    f.write(page)
    f.flush()
    browser = pw.chromium.launch(channel='chrome', args=['--enable-gpu'])
    tab = browser.new_page()
    if args.refresh_fences:
        tab.add_init_script('globalThis.refreshEastFences=true')
    errors = []
    tab.on('pageerror', lambda e: errors.append(str(e)))
    tab.goto(Path(f.name).as_uri(), timeout=90000)
    if errors:
        raise RuntimeError(errors)
    count = tab.evaluate('models.length')
    (out/'east-fences.json').write_text(json.dumps(tab.evaluate('globalThis.collectEastFences')))
    (out/'parts.json').write_text(json.dumps(tab.evaluate('cityAdditions')))
    print(count, tab.evaluate('models.reduce((n,m)=>n+m.parts.reduce((v,p)=>v+p[1].length/9,0),0)'))
    for i in range(count):
        obj = tab.evaluate('i=>pack(i)', i)
        with (out / f"{obj['id']}.bin").open('wb') as stream:
            for color, data in obj['parts']:
                raw = base64.b64decode(data)
                stream.write(f"{color} {len(raw)}\n".encode())
                stream.write(raw)
    browser.close()
