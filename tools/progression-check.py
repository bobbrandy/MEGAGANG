"""Run progression checks in the actual game with the animation loop stopped."""
from pathlib import Path
import os, shutil, subprocess, tempfile
root = Path(__file__).resolve().parents[1]
chrome = os.environ.get('CHROME') or shutil.which('chromium') or '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
tests = """
scene.requestPointerLock=()=>{}
function check(ok,label){if(!ok)throw Error(label)}
menu(false)
const seen=new Set()
for(let round=0;round<12;round++){
 const live=streetCrew.filter(m=>m.body.visible)
 check(live.length===battle.wave.count,'wave population')
 live.forEach(m=>seen.add(m.kind))
 const m=live[0]
 m.collapse();rotateEnemy(m)
 const incoming=streetCrew.find(n=>n.slot<battle.wave.count&&!n.body.visible)
 check(!!incoming,'vacant slot')
 spawn(incoming)
 check(new Set(streetCrew.map(n=>n.slot)).size===streetCrew.length,'unique slots')
}
check(seen.size===streetCrew.length,'all street types')
for(let i=0;i<6;i++){
 picker.selectedIndex=heroIds.indexOf(i<3?'nikita':'bogdan');selectHero();choose(i%3);menu(false)
 check(battle.hp===battle.maxHp && battle.level===1 && battle.xp===0 && battle.elapsed===0,'restart')
 const m=streetCrew[0]
 m.body.position.copy(hero.position);m.body.position.x+=10;m.body.position.y+=.9
 battle.kill(m);battle.update(.05)
 check(battle.xp===1&&battle.kills===1,'automatic XP at distance')
 battle.elapsed=29.99
 for(let j=0;j<20;j++)battle.update(.05)
 check(battle.xp===1 && battle.wave.index===1,'no duplicate XP')
 for(let j=0;j<3;j++)battle.kill({xp:3})
 battle.update(.05)
 check(battle.paused && battle.level===2,'first offer')
 battle.key({key:'1'})
 check(battle.paused && battle.level===3 && battle.xp===2,'carry')
 battle.key({key:'2'})
 check(!battle.paused && battle.totalXp===10,'resume')
 battle.elapsed=battle.nextBoss-.01;combat(.05);combat(.05)
 check(leader.body.visible && leader.hp===leader.maxHp,'boss spawn')
 leader.hp=.01
 for(const enemy of streetCrew){enemy.body.visible=false;enemy.delay=99}
 for(let j=0;j<120&&!battle.bosses;j++){
  const q=leader.body.position,p=hero.position
  hero.rotation.y=Math.atan2(p.x-q.x,p.z-q.z)
  combat(.05)
 }
 check(battle.bosses===1&&!battle.paused,'continuous battle '+i)
 reset();battle.contact(battle.maxHp);battle.update(.05)
 check(battle.paused && !battle.hp,'loss')
}
menu(false)
check(!document.querySelector('.runClock time'),'no countdown')
const before=career.data.bosses,kills=career.data.kills
let previous=battle.wave
for(let i=1;i<=5;i++){
 battle.elapsed=battle.nextBoss
 battle.update(.05);combat(.05)
 check(leader.body.visible,'recurring boss')
 const w=battle.wave
 check(w.hp>previous.hp&&w.damage>previous.damage&&w.speed>previous.speed,'stronger wave')
 previous=w
 leader.collapse();battle.kill(leader);battle.update(.05)
 check(!battle.paused&&battle.bosses===i,'continue')
}
battle.elapsed=7200;battle.update(.05)
const attacker=streetCrew[0]
spawn(attacker)
attacker.body.position.copy(hero.position)
battle.immune=0;combat(.05)
check(!battle.hp&&battle.paused,'late enemy lethal')
check(career.data.bosses===before+5&&career.data.kills===kills+5,'checkpoint rewards counted once')
reset()
check(!battle.bosses&&battle.wave.index===0,'fresh match')
document.body.setAttribute('data-progression','passed')
"""
page = (root/'maps/center.html').read_text()
with tempfile.TemporaryDirectory() as profile, tempfile.NamedTemporaryFile(mode='w', suffix='.html', dir=root/'maps') as f:
    f.write(page.replace('loop(0)', 'try{'+tests+'}catch(e){document.title=e.stack}'))
    f.flush()
    dom = subprocess.check_output([chrome, '--headless', '--enable-unsafe-swiftshader',
        '--user-data-dir='+profile, '--dump-dom', Path(f.name).as_uri()], timeout=90)
    assert b'data-progression="passed"' in dom, dom.split(b'<title>')[1].split(b'</title>')[0][:400]
print('Progression checks passed for all six subclasses.')
