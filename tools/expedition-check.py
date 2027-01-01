"""Use an isolated Chrome profile to check the persistent shop and two districts."""
from pathlib import Path
import tempfile, subprocess, shutil, os
root=Path(__file__).resolve().parents[1]
chrome=os.environ.get('CHROME') or shutil.which('chromium') or '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
tests="""
scene.requestPointerLock=()=>{}
career.load(JSON.parse(localStorage.getItem('test.career')),data=>localStorage.setItem('test.career',JSON.stringify(data)))
picker.selectedIndex=heroIds.indexOf('nikita');selectHero()
function check(value,msg){if(!value)throw Error(msg)}
if(location.hash==='#reload'){
 check(career.has(0),'permanent upgrade')
 menu(false);check(battle.rerolls===3,'permanent effect')
}else{
 menu(false)
 const D=districtRun
 D.input('Space');D.motion(.05);D.input('Space')
 check(battle.air>0&&battle.jumps===2,'jump')
 D.input('KeyQ');check(battle.dash>0&&battle.immune>0,'dash')
 reset()
 battle.elapsed=battle.nextBoss/2;D.input('KeyE');combat(.05)
 check(!leader.body.visible&&!D.mark&&!D.skills.reach,'no street events')
 reset()
 battle.xp=battle.need;battle.update(.05)
 const control=i=>document.querySelector('#reward nav').children[i].click()
 control(0);control(1);battle.key({key:'2'})
 check(battle.rerolls===1&&battle.banished.length===1&&battle.paused,'banish')
 battle.key({key:'2'});check(Object.keys(battle.traits).length===1,'skill')
 battle.xp=battle.need;battle.update(.05);control(2)
 check(!battle.skips&&!battle.paused&&battle.hp===battle.maxHp,'skip')
 reset()
 const {pool,drops}=streetBins
 const visible=b=>b.root.visible&&b.mark.visible
 keys.KeyW=1
 for(let i=1;i<=5;i++)simulateRun(i*50,.05,false,true)
 keys={}
 check(hero.position.z<106&&!pool.some(visible),'move before first spawn')
 function waitForBin(large){
  const random=Math.random
  Math.random=()=>large?.1:.8
  for(let i=0;i<241;i++)streetBins.step(battle,.05)
  Math.random=random
  check(pool.filter(visible).length===1,'one timed spawn')
  const b=pool.find(visible)
  renderNav()
  const k=radar.width/205
  const pixel=radar.getContext('2d').getImageData(radar.width/2+(b.x-hero.position.x)*k,radar.height/2+(b.z-hero.position.z)*k,1,1).data
  check(pixel[0]>180&&pixel[1]>140&&pixel[2]<155,'gold radar icon')
  hero.position.set(b.x,b.y,b.z+2.25)
  battle.update(.05)
  check(!pool.some(visible)&&b.large===large&&drops.length===(large?3:2)&&!battle.trash,'spill before pickup')
  return b
 }
 waitForBin(false)
 for(let i=0;i<1300;i++)streetBins.step(battle,.05)
 check(pool.some(visible)&&pool.filter(visible).length<=3,'later spawn')
 reset()
 check(!pool.some(visible)&&!drops.length,'reset clears drops')
 const bin=waitForBin(true)
 hero.position.z+=3
 for(let i=0;i<15;i++)battle.update(.05)
 check(!battle.trash&&drops.length===3,'leave litter on ground')
 hero.position.z=bin.z+1
 for(let i=0;i<20;i++)battle.update(.05)
 check(battle.trash===3&&battle.binLuck===.75&&!drops.length&&!bin.mark.visible,'collect only once')
 check(runRules.waveAt(8).surge&&runRules.waveAt(26).surge,'surge times')
 const random=Math.random
 Math.random=()=>.03
 check(D.rarity()===2,'base epic roll')
 D.addSkill('luck',5)
 check(D.rarity()===3,'luck improves roll')
 Math.random=random
 D.onKill({elite:true})
 const firstLoot=JSON.stringify(battle.loot)
 D.onKill({elite:true})
 check(firstLoot!=='{}'&&JSON.stringify(battle.loot)===firstLoot,'first elite and cooldown')
 battle.kills=712;battle.kill(leader);battle.update(.05)
 check(battle.payout===23&&battle.previousKills===713,'trash and combat rewards')
 check(battle.stage===2&&battle.binLuck===.75&&!battle.trash&&!battle.paused&&leader.maxHp===280,'advance')
 autoChoice.checked=true
 const lvl=battle.level
 battle.xp=battle.need;combat(.05)
 check(!battle.paused&&battle.level===lvl+1,'automatic level')
 autoChoice.checked=false
 reset()
 for(let n=0;n<45;n++){combat(.05);battle.render(.05)}
 check(battle.damageByWeapon.voice>0&&districtRun.damageReport().includes('Крик'),'attribution')
 check(districtRun.limit('armor')===7&&battle.power(1,16)===4.42,'balance limits')
 menu(true)
 document.querySelector('#career button').click()
 check(career.has(0),'buy')
}
document.body.setAttribute('data-expedition','passed')
"""
page=(root/'maps/center.html').read_text()
with tempfile.TemporaryDirectory() as profile,tempfile.NamedTemporaryFile(mode='w',suffix='.html',dir=root/'maps') as f:
    f.write(page.replace('loop(0)',tests))
    f.flush()
    for part in ['', '#reload']:
        dom=subprocess.check_output([chrome,'--headless','--enable-unsafe-swiftshader',
           '--user-data-dir='+profile,'--dump-dom',Path(f.name).as_uri()+part],timeout=90)
        assert b'data-expedition="passed"' in dom,part
print('Litter, timed encounters, cards, boss rewards and permanent unlock passed.')
