"""Check that the web build accepts every central Blender shading fingerprint."""
import os
from playwright.sync_api import sync_playwright

url = os.environ.get('CITY_CHECK_URL', 'http://127.0.0.1:18791/')
marker = 'geo.userData.ao=bakedSky(color,geo.attributes.position.array)'
with sync_playwright() as pw:
    browser = pw.chromium.launch(channel='chrome', args=['--enable-gpu'])
    page = browser.new_page()
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))

    def observe(route):
        response = route.fetch()
        source = response.text()
        if marker not in source:
            route.fulfill(response=response)
            return
        # Inspect actual results before partitionCity releases the source meshes.
        instrumented = source.replace(marker, marker + """
        if(cityShade[color]) (window.shadeAudit??={})[color]=!!geo.userData.ao
        """, 1)
        route.fulfill(response=response, body=instrumented)

    page.route('**/*.js', observe)
    page.goto(url, timeout=120000)
    page.wait_for_selector('#waitWeb', state='detached', timeout=90000)
    total, failed = page.evaluate("""()=>{
        const keys=Object.keys(cityShade)
        return [keys.length,keys.filter(key=>!window.shadeAudit?.[key])]
    }""")
    # Three stairwell axes along each long facade at the east seam.
    differences = page.evaluate('''()=>data.filter(r=>r[0]>=6).flatMap((r,i)=>{
        if(![98662985,98663061].includes(r[4]))return []
        const points=r[1].slice(1).split(' ').map(s=>s.split(',').map(Number))
        const offsets=[]
        for(let j=1;j<points.length;j++){
            const [x,z]=points[j-1],[u,v]=points[j],l=Math.hypot(u-x,v-z)
            if(l<40)continue
            for(const f of [1/6,.5,5/6])for(const d of [1,3]){
                const a=x+(u-x)*f+(v-z)*d/l,b=z+(v-z)*f-(u-x)*d/l
                offsets.push(elevation(a,b)-padHeights[i])
            }
        }
        return offsets
    })''')
    browser.close()
    assert len(differences)==24 and max(map(abs,differences))<.2, differences
    print(len(differences), 'points at the east seam, max delta', max(map(abs,differences)))
    assert not errors, errors
    assert total and not failed, (total, failed[:20])
    print(total, 'shading groups matched')
