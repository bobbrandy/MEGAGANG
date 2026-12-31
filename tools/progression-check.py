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
 check(battle.hp===100 && battle.level===1 && battle.xp===0 && battle.elapsed===0,'restart')
 const m=streetCrew[0]
 m.body.position.copy(hero.position);m.body.position.x+=10;m.body.position.y+=.9
 battle.kill(m);battle.update(.05)
 check(battle.xp===1&&battle.kills===1,'automatic XP at distance')
 battle.elapsed=29.99
 for(let j=0;j<20;j++)battle.update(.05)
 check(battle.xp===1 && battle.wave===runRules.schedule[1],'no duplicate XP')
 for(let j=0;j<3;j++)battle.kill({xp:3})
 battle.update(.05)
 check(battle.paused && battle.level===2,'first offer')
 battle.key({key:'1'})
 check(battle.paused && battle.level===3 && battle.xp===2,'carry')
 battle.key({key:'2'})
 check(!battle.paused && battle.totalXp===10,'resume')
 battle.elapsed=runRules.final-.01;combat(.05);combat(.05)
 check(leader.body.visible && leader.hp===leader.maxHp,'boss spawn')
 leader.hp=.01
 for(const enemy of streetCrew){enemy.body.visible=false;enemy.delay=99}
 for(let j=0;j<120&&!battle.paused;j++){
  const q=leader.body.position,p=hero.position
  hero.rotation.y=Math.atan2(p.x-q.x,p.z-q.z)
  combat(.05)
 }
 check(battle.won && battle.paused && document.querySelector('#reward h2').textContent==='Перемога!','win '+i)
 reset();battle.contact(100);battle.update(.05)
 check(!battle.won && battle.paused && !battle.hp,'loss')
}
menu(false)
const clock=()=>document.querySelector('.runClock time').textContent
for(const [index,minutes] of [10,9,8].entries()){
 check(battle.stage===index+1 && runRules.final===minutes*60,'district')
 check(clock()===runRules.format(minutes*60),'starting clock '+clock())
 for(let n=0;n<minutes*60*20;n++)battle.update(.05)
 check(battle.wave===runRules.schedule.at(-1)&&clock()==='+00:00','expiry '+clock())
 combat(.05);combat(.05)
 check(leader.body.visible,'timed spawn')
 leader.collapse();battle.kill(leader);battle.update(.05)
 check(battle.won&&battle.paused,'cleared')
 battle.key({key:'1'})
}
check(battle.endless&&battle.stage===3&&!battle.paused&&Math.abs(battle.elapsed-1620)<1,'27 minute run')
for(let i=0;i<50;i++)combat(.05)
check(!leader.body.visible&&clock()==='+00:02'&&runRules.overtime>2,'endless')
reset()
check(!battle.endless&&battle.stage===1&&clock()==='10:00','fresh match')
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
