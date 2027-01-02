"""Run with Playwright and local Chrome."""
from pathlib import Path
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    browser=pw.chromium.launch(channel='chrome',args=['--allow-file-access-from-files'])
    page=browser.new_page(viewport={'width':1280,'height':750})
    errors=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.goto((Path(__file__).resolve().parents[1]/'maps/center.html').as_uri())
    page.click('#enterGuest')
    for name in ['Бидло','Дрищ','Пухляш','Спортсмен','Малий','Мамка']:
        assert page.input_value('#character')==name
        page.click('.heroes button:last-child')
    page.evaluate("""()=>{
      scene.requestPointerLock=()=>{}
      const check=(v,msg)=>{if(!v)throw Error(heroName+' '+msg)}
      const start=name=>{
       menu(true);picker.value=name;selectHero();menu(false,false)
       for(const m of mobs){m.body.visible=false;m.delay=999}
       battle.immune=0
      }
      const peer=hooligan(0)
      for(const id of Object.keys(roles.list)){
       start(roles.list[id][0])
       keys.KeyW=1
       for(let n=0;n<12;n++)simulateRun(n*50,.05,false,false)
       if(rolePhotos[id]){
        const face=talents.base(id,heroStyle(),[],false,false)[0]
        check(face.visible&&face.material.map.image.src.endsWith(rolePhotos[id].face),'class portrait')
        check(talents.base(id,heroStyle(),[],true,false).length===1,'covered hair')
       }
       if(rolePhotos[id+'Hit']){
        const face=talents.base(id,heroStyle(),[],false,false)[0]
        battle.immune=0;battle.contact(5)
        check(face.material.map.image.src.endsWith(rolePhotos[id+'Hit'].face),'reaction')
        battle.update(.35)
        check(face.material.map.image.src.endsWith(rolePhotos[id].face),'recovery')
       }
       const panels=[]
       hero.traverseVisible(o=>{if(o.material?.name?.startsWith('suit/'))panels.push(o.material)})
       check(panels.length===2&&panels.every(mat=>mat.name.startsWith('suit/'+id+'/')),'torso')
       for(const limb of [...limbs,...sleeves]){
        const part=sleeves.includes(limb)?'arm':'leg'
        check(limb.material.every(mat=>mat.name==='suit/'+id+'/'+part),'limbs')
       }
       runnerFaces.dressSuit(peer,id)
       check(peer.skin.material.map===panels.find(mat=>mat.name.endsWith('/front')).map,'peer')
       runnerFaces.dressSuit(peer,'yoda')
       check(peer.skin.material===peer.jacket,'archived outfit')
      }
      peer.body.removeFromParent()
      const m=mobs[0],p=hero.position
      function near(){m.body.visible=true;m.hp=100;m.body.position.copy(p);m.body.position.z-=.8}
      start('Бидло');near();check(runRules.boost()===10,'crowd')
      start('Дрищ');battle.hp=battle.maxHp/2;check(runRules.boost()===50,'missing HP')
      start('Пухляш');const hp=battle.maxHp
      battle.hp-=10;roles.step(1,[]);check(battle.hp===hp-8,'regen')
      battle.pendingXp=battle.need;battle.update(.05);check(battle.maxHp===hp+8,'growth')
      battle.key({key:'1'})
      start('Спортсмен');near()
      const random=Math.random
      try{Math.random=()=>.01;battle.kill({xp:1})}finally{Math.random=random}
      combat(.05);check(battle.damageByWeapon.bro===5,'brother hit')
      const squad=()=>world.children.filter(o=>o.visible&&o.children.some(c=>c.punch))
      check(squad().length===1&&squad()[0].children.find(c=>c.punch).position.z<-.15,'punch pose')
      try{Math.random=()=>.01;for(let i=0;i<3;i++)roles.summon()}finally{Math.random=random}
      check(squad().length===3&&squad().every(o=>o.children.filter(c=>c.frames).length===4),'squad')
      check(squad().every(o=>o.children.some(c=>c.geometry.attributes.uv&&c.material.map?.image.src.endsWith(rolePhotos.bogdanchik.face))),'bro portrait')
      start('Малий');check(squad().length===0,'squad reset');check(battle.capacity===2&&battle.cooldown('voice')===1.1/1.3,'attack speed')
      const parts=talents.base('bogdanchik',0,[],false,false)
      check(parts[0].material.map.image.src===rolePhotos.bogdanchik.face&&parts[1].visible,'schoolboy')
      check(!talents.base('bogdanchik',0,[],true,false).includes(parts[1]),'hair under cap')
      career.data.home='center'
      onlineCity.peers.push({hero:0,home:'center',life:1,x:p.x,z:p.z})
      battle.hp-=5;roles.leech(20);check(roles.supported()&&battle.hp===battle.maxHp-3,'support')
      onlineCity.peers[0].x+=11;check(!roles.supported(),'range')
      start('Мамка');near();combat(.05)
      check(roles.bow.visible&&talents.base('evgeniy',0,[],false,false)[0].material.map.image.src.endsWith(rolePhotos.evgeniyHit.face),'portrait')
      check(!talents.base('evgeniy',0,[],true,false).includes(roles.bow),'hat')
      check(Math.abs(battle.damageByWeapon.thorns-(battle.maxHp-battle.hp)*.3)<1e-5,'thorns')
    }""")
    assert not errors,errors
    browser.close()
    print('Six roles passed')
