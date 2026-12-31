"""Capture matching camera views for the provisional outer facades in Chrome."""
import argparse
import base64
import csv
from pathlib import Path
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('url', help='Local game build to inspect')
parser.add_argument('out', type=Path, help='Destination directory for JPEG files')
args = parser.parse_args()
args.out.mkdir(parents=True, exist_ok=True)
with (root/'survey/outer-levels.csv').open() as f:
    views = list(csv.DictReader(f))
assert views and len({r['osm'] for r in views}) == len(views)

with sync_playwright() as pw:
    browser = pw.chromium.launch(channel='chrome', args=['--enable-gpu'])
    page = browser.new_page(viewport={'width':1152, 'height':720})
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.on('console', lambda m: errors.append(m.text) if m.type == 'error' else None)
    page.goto(args.url, timeout=120000)
    page.wait_for_selector('#waitWeb', state='detached', timeout=90000)
    page.evaluate("""()=>{
        scene.requestPointerLock=()=>{}
        document.querySelector('#enterGuest').click()
        document.querySelector('#spawnSite').value='market'
        menu(false,false)
        renderer.info.autoReset=false
        keys.KeyW=true
    }""")
    page.wait_for_timeout(650)
    page.evaluate("""async()=>{
        keys.KeyW=false
        for(let i=0;i<100;i++){
            battle.hp=100
            renderer.info.reset()
            await new Promise(requestAnimationFrame)
        }
        // Freeze the test tab so the game camera cannot replace a survey pose.
        window.requestAnimationFrame=()=>0
        hero.visible=false
        mobs.forEach(m=>m.body.visible=false)
        camera.aspect=1.6
        camera.fov=55
        camera.updateProjectionMatrix()
        renderer.setPixelRatio(1)
        renderer.setSize(1152,720)
    }""")
    page.wait_for_timeout(200)
    for row in views:
        coords = [float(row[k]) for k in ('x','z','height','target_x','target_z','target_height')]
        image = page.evaluate("""([x,z,h,u,v,y])=>{
            hero.visible=false
            camera.position.set(x,elevation(x,z)+h,z)
            camera.lookAt(u,elevation(u,v)+y,v)
            hero.position.set(x,elevation(x,z),z)
            avenue.update(x,z)
            updateGrass(hero.position)
            sky.position.copy(camera.position)
            followSun(camera.position)
            renderView()
            return scene.toDataURL('image/jpeg',.94).split(',')[1]
        }""", coords)
        (args.out/(str(int(row['osm']))+'.jpg')).write_bytes(base64.b64decode(image))
    browser.close()
    assert not errors, errors
    print(len(views), 'views captured')
