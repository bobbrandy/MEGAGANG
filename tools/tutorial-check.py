"""Play the training level with each hero in headless Chrome."""
from pathlib import Path
import tempfile,subprocess,os,shutil,re,json
root=Path(__file__).resolve().parents[1]
chrome=os.environ.get('CHROME') or shutil.which('chromium') or '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
code="""
scene.requestPointerLock=()=>{}
window.requestAnimationFrame=()=>0
const audit=[]
const advance=n=>{for(let i=0;i<n&&!runMenu.open;i++)simulateRun(i*50,.05,false,false)}
const startLesson=()=>document.querySelector('#trainingStart').click()
const check=ok=>audit.push(!!ok)
const expected=['desk','voice','camera','voice','crypto','beer','guitar','guitar']
check(picker.length===expected.length)
for(const [index,weapon] of expected.entries()){
 picker.selectedIndex=index;picker.onchange()
 check(!document.querySelector('#choices'))
 const title=document.querySelector('#starter').textContent
 check(title===(heroIds[index]==='evgeniy'?'':roles.list[heroIds[index]]?.[1]||''))
 startLesson()
 check(tutorial.active&&!mobs.some(m=>m.body.visible))
 check(battle.items[0].id===weapon&&runRules.boost()===0)
 if(heroIds[index]==='yarik')check(heroName==='Бидло'&&battle.heroId==='yarik')
 if(heroIds[index]==='yoda')check(battle.items.map(w=>w.id).join(',')==='crypto,camera,spit')
 if(index===0){pauseRun('restart');confirmButton.click();check(tutorial.active)}
 keys.KeyW=1;advance(40)
 keys.ShiftLeft=1;advance(40)
 keys={};districtRun.input('Space');advance(5)
 toggleMap(true);toggleMap(false)
 check(battle.wave.count===2)
 for(let frame=0;frame<1000&&!runMenu.open;frame++){
  const target=mobs.find(m=>m.body.visible)
  if(target){
   const q=target.body.position,p=hero.position
   yaw=Math.atan2(q.x-p.x,p.z-q.z)
  }
  advance(1)
 }
 check(tutorial.complete&&runMenu.open&&battle.kills===2&&battle.hp===battle.maxHp)
 resumeButton.click()
 check(selecting&&!tutorial.active)
}
document.querySelector('#start').click();check(selecting&&weaponPicker.open)
weaponPicker.querySelector(':scope > button').click()
check(selecting&&!weaponPicker.open)
document.querySelector('#start').click()
weaponPicker.querySelector('[data-weapon="paint"]').click()
check(battle.items.length===1&&battle.items[0].id==='paint'&&!weaponPicker.open)
check(!tutorial.active&&battle.wave.count===4&&mobs.some(m=>m.body.visible)&&battle.immune===0)
document.body.setAttribute('data-audit',JSON.stringify(audit))
"""
source=(root/'maps/center.html').read_text()
with tempfile.TemporaryDirectory() as prof,tempfile.NamedTemporaryFile(mode='w',suffix='.html',dir=root/'maps') as f:
 f.write(source.replace('loop(0)',code));f.flush()
 dom=subprocess.check_output([chrome,'--headless','--enable-unsafe-swiftshader','--user-data-dir='+prof,'--virtual-time-budget=1000','--dump-dom',Path(f.name).as_uri()],stderr=subprocess.DEVNULL,timeout=100)
 results=json.loads(re.search(b'data-audit="([^"]+)"',dom)[1].replace(b'&quot;',b'"'))
 print(results)


 assert all(results)
