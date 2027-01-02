"""Render only the local game from survey panorama positions, for manual comparison.

Usage: CITY_CHECK_URL=http://127.0.0.1:18791/ python tools/centre-photo-views.py 279382371
No external images are requested or saved. Original view and bearing to the
OSM centre may differ when the camera was snapped or the marker lies off axis.
The optional wall fallback uses a separate game camera from facade-views.csv.
These renderings do not prove that the correct building is visible.
"""
import argparse
import base64
import csv
from collections import defaultdict
import math
import os
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]


def records(name):
    with (root / 'survey' / name).open() as stream:
        return {r['osm']: r for r in csv.DictReader(stream)}


def cameras(ids):
    reviews = records('building-review.csv')
    buildings = records('buildings.csv')
    facades = defaultdict(list)
    with (root / 'survey/facade-views.csv').open() as stream:
        for row in csv.DictReader(stream):
            facades[row['osm']].append(tuple(float(row[k]) for k in ('x','z','target_x','target_z')))
    for osm in ids:
        building = buildings[osm]
        query = parse_qs(urlsplit(reviews[osm]['panorama']).query)
        if 'panorama[point]' not in query or 'panorama[direction]' not in query:
            raise ValueError(f'{osm} requires an explicit panorama point and direction')
        lon, lat = map(float, query['panorama[point]'][0].split(','))
        yaw, tilt = map(float, query['panorama[direction]'][0].split(','))
        x = 500 + (lon - 30.112) * 72003
        z = 500 + (49.793 - lat) * 111225
        bearing = math.degrees(math.atan2(float(building['x'])-x, z-float(building['z']))) % 360
        yield osm, 'source', x, z, yaw, tilt
        yield osm, 'target', x, z, bearing, tilt
        # The map may snap the requested location to another point on the street.
        # Keep a close view of the nearest matching wall as a separate fallback.
        options = []
        for u,v,tx,tz in facades[osm]:
            angle = math.degrees(math.atan2(tx-u, v-tz)) % 360
            delta = abs((angle-yaw+180) % 360 - 180)
            # A very close camera often sees just a window. Prefer enough
            # distance to see the frontage if a similar bearing is available.
            distance = math.hypot(tx-u, tz-v)
            if distance > 0:
                penalty = max(0, 7-distance)*8
                options.append((delta+penalty, u, v, angle))
        if options:
            _,u,v,angle = min(options)
            yield osm, 'wall', u, v, angle, tilt


setup = """async () => {
    scene.requestPointerLock = () => {}
    document.querySelector('#enterGuest').click()
    document.querySelector('#spawnSite').value = 'market'
    menu(false,false)
    await new Promise(requestAnimationFrame)
    window.requestAnimationFrame = () => 0
    hero.visible = false
    mobs.forEach(m => m.body.visible = false)
    renderer.setPixelRatio(1)
    renderer.setSize(1152,720)
    camera.aspect = 1.6
    camera.fov = 60
    camera.updateProjectionMatrix()
}"""

render = """([x,z,yaw,tilt,height]) => {
    const a = yaw*Math.PI/180
    const y = footHeight(x,z)+height
    hero.position.set(x,elevation(x,z),z)
    camera.position.set(x,y,z)
    camera.lookAt(x+Math.sin(a),y+Math.tan(tilt*Math.PI/180),z-Math.cos(a))
    avenue.update(x,z)
    updateGrass(hero.position)
    sky.position.copy(camera.position)
    followSun(camera.position)
    renderView()
    return [free(x,z),scene.toDataURL('image/jpeg',.94).split(',')[1]]
}"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('osm', nargs='+')
    parser.add_argument('--height', type=float, default=2.5)
    parser.add_argument('--output', type=Path, default=root / 'review/city/photo-views')
    args = parser.parse_args()
    if not math.isfinite(args.height) or args.height <= 0:
        parser.error('Camera height must be positive and finite')
    views = list(cameras(dict.fromkeys(args.osm)))
    args.output.mkdir(exist_ok=True, parents=True)
    with sync_playwright() as pw:
        browser = pw.chromium.launch(channel='chrome', args=['--enable-gpu'])
        page = browser.new_page(viewport={'width':1152, 'height':720})
        errors = []
        page.on('pageerror', lambda err: errors.append(str(err)))
        page.goto(os.getenv('CITY_CHECK_URL', 'http://127.0.0.1:18791/'), timeout=120000)
        page.wait_for_selector('#waitWeb', state='detached', timeout=90000)
        page.evaluate(setup)
        with (args.output / 'cameras.csv').open('w', newline='') as stream:
            log = csv.writer(stream)
            log.writerow(['osm','view','x','z','yaw','tilt','height','walkable'])
            for osm,label,x,z,angle,tilt in views:
                walkable,encoded = page.evaluate(render, [x,z,angle,tilt,args.height])
                (args.output / f'{osm}-{label}.jpg').write_bytes(base64.b64decode(encoded))
                log.writerow([osm,label,round(x,3),round(z,3),round(angle,2),tilt,args.height,walkable])
        browser.close()
        if errors:
            raise RuntimeError(errors)


if __name__ == '__main__':
    main()
