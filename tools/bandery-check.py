"""Check the gate, approach, entrance and solid walls in a browser build."""
import os
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    browser=pw.chromium.launch(channel='chrome',args=['--enable-gpu'])
    page=browser.new_page()
    page.goto(os.environ['CITY_CHECK_URL'],timeout=120000)
    page.wait_for_selector('#waitWeb',state='detached',timeout=90000)
    result=page.evaluate("""()=>{
      const walk=[bandery207Point(3.66,2.1),bandery207Point(3.66,5.3),[-1482.62,-47.41],[-1482.06,-48.07]]
      const blocked=[]
      for(let j=1;j<walk.length;j++)for(let k=0;k<=40;k++){
        const [x,z]=walk[j-1].map((v,i)=>v+(walk[j][i]-v)*k/40)
        if(!free(x,z))blocked.push([j,k])
      }
      const walls=[[3.66,1],[2,2],[0,3.5],[-4.85,0],[4.79,-2],[0,-3.55]]
      return {blocked,leaks:walls.filter(p=>free(...bandery207Point(...p)))}
    }""")
    print(result)
    assert not result['blocked'] and not result['leaks']
    browser.close()
