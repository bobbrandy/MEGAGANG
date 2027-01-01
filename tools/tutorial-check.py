"""Play the training level with each subclass in headless Chrome."""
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
const expected=[['desk'],['voice','camera','paint'],['beer','camera','phone'],['voice','paint','mud'],['crypto'],['beer'],['guitar']]
check(picker.length===expected.length)
for(const [index,weapons] of expected.entries())for(const [slot,weapon] of weapons.entries()){
 picker.selectedIndex=index;picker.onchange()
 check(document.querySelectorAll('#choices button').length===weapons.length)
 check(!document.querySelector('#choices path[d="undefined"]'))
 choose(slot)
 startLesson()
 check(tutorial.active&&!mobs.some(m=>m.body.visible))
 check(battle.items[0].id===weapon)
 if(heroIds[index]==='yarik'){
  check(heroName==='Ярік'&&classes[slot]==='Стрімер'&&battle.heroId==='yarik')
  check(runRules.boost()===0)
  battle.abilityTime=2;check(runRules.boost()===5)
  battle.abilityTime=18;check(runRules.boost()===40)
  battle.immune=0;battle.shield=10;battle.contact(10);check(runRules.boost()===40)
  battle.immune=0;battle.contact(10);check(runRules.boost()===0)
  battle.hp=battle.maxHp;battle.immune=Infinity
 }
 if(heroIds[index]==='bogdanchik'){
  check(runRules.boost()===[30,5,0][slot])
  if(slot===0){battle.hp=.74*battle.maxHp;check(runRules.boost()===0);battle.hp=battle.maxHp}
  if(slot===1){battle.level=11;check(runRules.boost()===50);battle.level=1}
  if(slot===2){battle.kills=16;check(runRules.boost()===45);battle.kills=0}
 }
 if(heroIds[index]==='yoda'){
  check(battle.items.map(w=>w.id).join(',')==='crypto,camera,spit'&&runRules.boost()===10)
  battle.abilityTime=5;check(runRules.boost()===40);battle.abilityTime=0
 }
 if(index===0&&slot===0){pauseRun('restart');confirmButton.click();check(tutorial.active)}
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
document.querySelector('#start').click()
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
