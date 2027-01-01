"""Check weapon-only runs and persistent character progression in isolated Chrome."""
from pathlib import Path
import tempfile, subprocess, shutil, os
root=Path(__file__).resolve().parents[1]
chrome=os.environ.get('CHROME') or shutil.which('chromium') or '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
tests="""
scene.requestPointerLock=()=>{}
career.load(JSON.parse(localStorage.getItem('test.hero')),data=>localStorage.setItem('test.hero',JSON.stringify(data)))
function check(value,msg){if(!value)throw Error(msg)}
check(!document.querySelector('#marketOpen,#market,#careerOpen'),'no item shops')
check(arsenal.weapons.coffee&&arsenal.weapons.phone&&arsenal.weapons.revo,'weapon effects retained')
if(location.hash==='#reload'){
 menu(false)
 check(battle.heroLevel===156&&battle.maxHp===255&&battle.level===1,'permanent stats')
 check(career.data.heroes.yarik.talents.join()==='0,5','saved talents')
 check(battle.items.length===1&&battle.items[0].id==='beer'&&battle.items[0].rank===1,'fresh bottle')
}else{
 const hero=career.data.heroes.yarik
 for(let n=0;n<155;n++)hero.kills+=10+2*n*n
 hero.talents=[0,5]
 hero.weapons.beer=999
 career.data.upgrades.beer=5
 career.data.bought=[0,1,2,3,4]
 menu(false)
 check(battle.heroLevel===156&&battle.maxHp===255&&battle.cooldown('beer')===1.35,'no shop or mastery')
 districtRun.input('Space');districtRun.motion(.05);districtRun.input('Space')
 check(battle.air>0&&battle.jumps===2,'jump')
 districtRun.input('KeyQ');check(battle.dash>0&&battle.immune>0,'dash')
 reset()
 battle.elapsed=battle.nextBoss/2;combat(.05)
 check(!leader.body.visible,'no street events')
 reset()
 battle.kill({elite:true,xp:3});battle.update(.05)
 check(!battle.loot&&!battle.traits&&!battle.bonuses,'no elite loot')
 const cards=()=>[...document.querySelectorAll('#reward section div button')]
 const control=i=>document.querySelector('#reward nav').children[i].click()
 control(0);control(1);battle.key({key:'2'})
 check(battle.rerolls===1&&battle.banished.length===1&&battle.paused,'banish')
 check(cards().length===3&&cards().every(b=>arsenal.weapons[b.dataset.weapon]),'only weapons')
 battle.key({key:'2'})
 battle.xp=battle.need;battle.update(.05);control(2)
 check(!battle.skips&&!battle.paused,'skip')
 reset()
 autoChoice.checked=true
 for(let i=0;i<60;i++){
  battle.xp=battle.need;battle.update(.05)
  check(!battle.paused,'no pause when capped')
 }
 check(battle.items.length===3&&battle.items.every(w=>w.rank===(['coffee','phone'].includes(w.id)?9:16)),'rank limits')
 autoChoice.checked=false
 battle.kill(leader);battle.update(.05)
 check(battle.stage===2&&battle.items[0].rank===16&&leader.maxHp===280,'boss keeps weapons')
 battle.xp=battle.need;battle.update(.05)
 check(cards().length>=1&&cards().every(b=>arsenal.weapons[b.dataset.weapon]),'higher cap')
 battle.key({key:'1'})
 battle.hp=0;battle.update(.05)
 check(battle.paused&&!battle.hp,'death')
 battle.key({code:'KeyR'})
 check(battle.items.length===1&&battle.items[0].rank===1&&battle.level===1&&!battle.xp,'restart')
 check(battle.heroLevel===156&&hero.talents.length===2,'progress survived')
 check(runRules.waveAt(8).surge&&runRules.waveAt(26).surge,'surge times')
 check(battle.power(1,16)===4.42,'damage scaling')
}
document.body.setAttribute('data-expedition','passed')
"""
page=(root/'maps/center.html').read_text()
with tempfile.TemporaryDirectory() as profile,tempfile.NamedTemporaryFile(mode='w',suffix='.html',dir=root/'maps') as f:
    f.write(page.replace('loop(0)','try{'+tests+'}catch(e){document.title=e.stack}'))
    f.flush()
    for part in ['', '#reload']:
        dom=subprocess.check_output([chrome,'--headless','--enable-unsafe-swiftshader',
           '--user-data-dir='+profile,'--dump-dom',Path(f.name).as_uri()+part],timeout=90)
        assert b'data-expedition="passed"' in dom,dom[:500]
print('Weapon cards, boss, restart and permanent character level passed.')
