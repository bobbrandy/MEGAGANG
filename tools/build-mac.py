"""Pack the offline web game and a macOS launcher using installed Chrome."""
from pathlib import Path
from menu_fonts import embed_menu_fonts
import re, subprocess, tempfile, shutil
root=Path(__file__).resolve().parents[1]
src=root/'maps'
dist=root/'build'
dist.mkdir(exist_ok=True)
page=(src/'center.html').read_text()
def script(m):
    code=(src/m[1]).read_text().replace('</script','<\\/script')
    return '<script>\n'+code+'\n</script>'
page=re.sub(r'<script src="([^"]+)"></script>',script,page)
page=re.sub(r'<link [^>]*href="([^"]+\.css)"[^>]*>',lambda m:'<style>\n'+(src/m[1]).read_text()+'\n</style>',page)
page=embed_menu_fonts(page,src)
assert '<script src=' not in page and '.css"' not in page
page+='\n<!--\n'+(src/'LICENSE-three.txt').read_text()+'\n-->\n'
(dist/'MEGAGANG.html').write_text(page)
with tempfile.TemporaryDirectory(dir=dist) as temp:
    app=Path(temp)/'MEGAGANG.app'
    subprocess.run(['osacompile','-o',app,'-e','''use framework "Foundation"
use scripting additions
set gameFile to POSIX path of (path to resource "MEGAGANG.html")
set chrome to "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
if (do shell script "if test -x " & quoted form of chrome & "; then echo yes; fi") is "yes" then
    set gameURL to ((current application's NSURL's fileURLWithPath:gameFile)'s absoluteString()) as text
    do shell script quoted form of chrome & " --app=" & quoted form of gameURL & " --window-size=1366,800 >/dev/null 2>&1 &"
else
    do shell script "open " & quoted form of gameFile
end if'''],check=True)
    shutil.copy(dist/'MEGAGANG.html',app/'Contents/Resources')
    subprocess.run(['codesign','--force','--sign','-',app],check=True)
    subprocess.run(['ditto','-c','-k','--keepParent',app,dist/'MEGAGANG-mac.zip'],check=True)
    subprocess.run(['ditto',app,dist/app.name],check=True)
