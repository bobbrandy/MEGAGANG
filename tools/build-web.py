"""Build the browser edition with Python 3.12 and Pillow."""
from pathlib import Path
from menu_fonts import embed_menu_fonts, web_menu_fonts
import json, base64, gzip, hashlib, io, re
from PIL import Image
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

images={}
def texture(m):
    im=Image.open(io.BytesIO(base64.b64decode(m[1])))
    limit=2048 if path.endswith('skyPhoto.js') else 768 if 'Diffuse' in path or 'nor_gl' in path or 'masonry' in path else 1024
    im.thumbnail((limit,limit),Image.Resampling.LANCZOS)
    buf=io.BytesIO()
    im.save(buf,'WEBP',quality=76,method=4)
    name=asset(buf.getvalue(),'webp')
    if max(im.size)>512:
        im.thumbnail((512,512),Image.Resampling.LANCZOS)
        buf=io.BytesIO()
        im.save(buf,'WEBP',quality=76,method=4)
        images[name]=asset(buf.getvalue(),'webp')
    else:
        images[name]=name
    return name

# Freeze dependencies before encoding images while other editors update the map.
page=(src/'center.html').read_text()
sources={f:(src/f).read_bytes() for f in re.findall(r'(?:src|href)="([^"]+\.(?:js|css))"',page)}
if page!=(src/'center.html').read_text() or any((src/f).read_bytes()!=data for f,data in sources.items()):
    raise RuntimeError('Source changed during snapshot. Rebuild.')
def admin_art(css):
    return re.sub(r'assets/admin-[a-z]+.png',lambda m:'data:image/png;base64,'+base64.b64encode((src/m[0]).read_bytes()).decode(),css)
sources['support.css']=admin_art(sources['support.css'].decode()).encode()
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
    scripts.append(js)
# Parse large Blender exports as data. Keep only a few response buffers alive
# at once instead of compiling millions of numeric literals in one script.
packs=[]
chunk=[]
chunk_size=0
def flush_pack():
    global chunk_size
    if chunk:
        packs.append(asset(('{'+','.join(chunk)+'}').encode(),'js'))
        chunk.clear()
        chunk_size=0

def extract_data(line):
    global chunk_size
    if len(line)<50000 or not line.startswith('const '):
        return line
    name,sep,value=line[6:].partition('=')
    value=value.removesuffix(';')
    if not sep or not name.isidentifier() or not value.startswith(('[','{')):
        return line
    try:
        json.loads(value)
    except ValueError:
        return line
    if chunk_size+len(value)>4000000:
        flush_pack()
    chunk.append(json.dumps(name)+':'+value)
    chunk_size+=len(value)
    return f'const {name}=window.cityPayload.{name};'

code='\n;\n'.join('\n'.join(map(extract_data,js.split('\n'))) for js in scripts)
flush_pack()
code+='\n;delete window.cityPayload;'

# The offline and online editions share the same renderer. Wait for external
# textures before warming up the web build.
code=code.replace('loop(0)',"""THREE.DefaultLoadingManager.onLoad=()=>{
 THREE.DefaultLoadingManager.onLoad=undefined
 startScene()
}""")
for hook in ['webPreview(t);','webFrame(t-pausedDuration-last)','onresize=webResize','combat(dt);webRadar(t)','waitWeb']:
    if hook not in code: raise RuntimeError('Missing browser adaptation: '+hook)
adapter="""if(window.phoneTextures){
 THREE.DefaultLoadingManager.setURLModifier(url=>window.phoneTextures[url]||url)
}
"""
game=asset((adapter+web_menu_fonts(src)+code).encode(),'js')
sources["street.css"]=re.sub(rb"@font-face\{[^}]*\}",b"",sources["street.css"])
page=page.split('<script')[0].replace('<title>', '<link rel="icon" href="data:,"><title>')
page=re.sub(r'<link rel="stylesheet" href="([^"]+)">',lambda m:'<style>'+sources[m[1]].decode()+'</style>',page)
preloads=''.join(f'<link rel="preload" as="script" href="{script}">' for script in [three,game])
page=page.replace('<body', preloads+'<body')
page+='<div id="waitWeb" style="position:fixed;inset:0;display:grid;place-items:center;background:#171428;color:#ffdc43;font:bold 22px system-ui;z-index:9999">МІСТО ДОБРА · Загрузка города…</div>'
loading=asset(('const webTextures='+json.dumps(images)+';\n').encode()+(root/'tools/web-loading.js').read_bytes(),'js')
page+=''.join(f'<meta name="city-pack" content="{name}">' for name in packs)
page+=f'<script src="{loading}" data-game="{game}"></script><script defer src="{three}"></script>'
page=embed_menu_fonts(page,src)
page+='<!--\n'+(src/'LICENSE-three.txt').read_text()+'\n-->'
(out/'index.html').write_text(page)
print(len(images),'textures',game)
admin=admin_art((src/'admin.html').read_text()).replace('/*shared*/',sources['support.css'].decode())
admin_js=asset(b'\n;\n'.join((src/f).read_bytes() for f in ['support.js','profile-storage.js','admin.js']),'js')
admin=admin.replace('<script>/*code*/</script>',f'<script src="/{admin_js}"></script>')
(out/'admin.html').write_text(admin)
