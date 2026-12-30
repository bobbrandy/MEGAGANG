"""Build the browser edition with Python 3.12 and Pillow."""
from pathlib import Path
from menu_fonts import embed_menu_fonts
import base64, gzip, hashlib, io, re
from PIL import Image
from web_performance import optimize
root=Path(__file__).resolve().parents[1]
src=root/'maps'
out=root/'build'/'web'
out.mkdir(parents=True,exist_ok=True)
def asset(data,ext):
    name=hashlib.sha256(data).hexdigest()[:24]+'.'+ext
    (out/name).write_bytes(data)
    if ext=='js':
        (out/(name+'.gz')).write_bytes(gzip.compress(data,mtime=0))
    return name

images=[]
def texture(m):
    im=Image.open(io.BytesIO(base64.b64decode(m[1])))
    limit=2048 if path.endswith('skyPhoto.js') else 768 if 'Diffuse' in path or 'nor_gl' in path or 'masonry' in path else 1024
    im.thumbnail((limit,limit),Image.Resampling.LANCZOS)
    buf=io.BytesIO()
    im.save(buf,'WEBP',quality=76,method=4)
    name=asset(buf.getvalue(),'webp')
    images.append(name)
    return name

# Freeze dependencies before encoding images while other editors update the map.
page=(src/'center.html').read_text()
sources={f:(src/f).read_bytes() for f in re.findall(r'(?:src|href)="([^"]+\.(?:js|css))"',page)}
if page!=(src/'center.html').read_text() or any((src/f).read_bytes()!=data for f,data in sources.items()):
    raise RuntimeError('Source changed during snapshot. Rebuild.')
scripts=[]
for path,inline in re.findall(r'<script(?: src="([^"]+)")?>(.*?)</script>',page,re.S):
    if path=='three.min.js':
        three=asset(sources[path],'js')
        continue
    js=sources[path].decode() if path else inline
    if path.startswith('assets/'):
        js=re.sub(r'data:image/\w+;base64,([A-Za-z0-9+/=]+)',texture,js)
    if path=='atmosphere.js':
        js=js.replace('samples:2','samples:0').replace('(float(i)+.72)/12.', '(float(i)+.72)/6.').replace('.136*ao', '.272*ao')
        js=js.replace('i<12;i++','i<6;i++').replace('/12.,0.', '/6.,0.').replace('lit/12.', 'lit/6.')
    if path=='arsenal.js':
        js=js.replace('const ui=selector=>hud.querySelector(selector)', 'const nodes=Object.create(null),ui=selector=>nodes[selector]??=hud.querySelector(selector)')
    scripts.append(js)
code='\n;\n'.join(scripts)
code=code.replace('antialias:true','antialias:false,powerPreference:"high-performance"').replace('mapSize.set(2048,2048)','mapSize.set(1024,1024)').replace('T.PCFSoftShadowMap','T.PCFShadowMap')
code=re.sub(r'^onresize=.*$',lambda m:(root/'tools/web-runtime.js').read_text()+'\nonresize=webResize',code,flags=re.M)
code=code.replace('function loop(t){','function loop(t){\n webFrame(t-pausedDuration-last)').replace('combat(dt);renderNav();','combat(dt);webRadar(t);')
code=code.replace('loop(0)',"""THREE.DefaultLoadingManager.onLoad=()=>{
 THREE.DefaultLoadingManager.onLoad=undefined
 requestAnimationFrame(t=>{
  last=t
  loop(t)
  document.getElementById('waitWeb').remove()
 })
}""")
code=code.replace('if(selecting){preview(t);','if(selecting){webPreview(t);')
for hook in ['webPreview(t);','webFrame(t-pausedDuration-last)','onresize=webResize','combat(dt);webRadar(t)','waitWeb']:
    if hook not in code: raise RuntimeError('Missing browser adaptation: '+hook)
game=asset(optimize(code).encode(),'js')
page=page.split('<script')[0].replace('<title>', '<link rel="icon" href="data:,"><title>')
page=re.sub(r'<link rel="stylesheet" href="([^"]+)">',lambda m:'<style>'+sources[m[1]].decode()+'</style>',page)
preloads=''.join(f'<link rel="preload" as="script" href="{script}">' for script in [three,game])
page=page.replace('<body', preloads+''.join(f'<link rel="preload" as="image" crossorigin="anonymous" href="{img}">' for img in images)+'<body')
page+='<div id="waitWeb" style="position:fixed;inset:0;display:grid;place-items:center;background:#171428;color:#ffdc43;font:bold 22px system-ui;z-index:9999">MEGAGANG · Загрузка города…</div>'
loading=asset((root/'tools/web-loading.js').read_bytes(),'js')
page+=f'<script src="{loading}"></script><script defer src="{three}"></script><script defer src="{game}"></script>'
page=embed_menu_fonts(page,src)
page+='<!--\n'+(src/'LICENSE-three.txt').read_text()+'\n-->'
(out/'index.html').write_text(page)
print(len(images),'textures',game)
