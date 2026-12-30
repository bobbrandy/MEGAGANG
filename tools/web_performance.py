"""Web-specific changes shared by full builds and the deployed release."""
def optimize(code):
    def edit(old,new):
        nonlocal code
        if code.count(old)!=1:
            raise ValueError('Check browser patch: '+old)
        code=code.replace(old,new)
    # NPCs can fill a crowd. Keep full tessellation for playable heroes.
    edit('function hooligan(i,boss=false,kind){','''var webNPC=false
function hooligan(i,boss=false,kind){
 webNPC=true
 try{return makeOpponent(i,boss,kind)}finally{webNPC=false}
}
function makeOpponent(i,boss,kind){''')
    edit('idx=[],N=72','idx=[],N=webNPC?24:72')
    edit('indices=[],cols=32\n const steps=3','indices=[],cols=webNPC?16:32\n const steps=webNPC?2:3')
    edit('new T.SphereGeometry(1,28,18)','new T.SphereGeometry(1,webNPC?12:28,webNPC?8:18)')
    edit('THREE.DefaultLoadingManager.onLoad=()=>{','THREE.DefaultLoadingManager.onLoad=async()=>{')
    edit(' THREE.DefaultLoadingManager.onLoad=undefined',' THREE.DefaultLoadingManager.onLoad=undefined\n await warmWebScene()')
    # Keep light counts stable. Toggling a spotlight recompiles all lit materials.
    edit('for(const o of [shot,word,spark])o.visible=false','for(const o of [shot,word])o.visible=false; spark.intensity=0')
    edit('spark.visible=exposure>0','// Only the intensity changes during a flash.')
    edit('renderer.setRenderTarget(buffer);renderer.render(world,camera)', 'webShadowUpdate();renderer.setRenderTarget(buffer);renderer.render(world,camera)')
    edit('size=mat.map?144:82','size=mat.map?88:52')
    edit('const near=dist<22','const near=dist<15')
    edit('mesh.visible=dist<254','mesh.visible=dist<210')
    edit('for(let b=0;b<240;b++)','for(let b=0;b<155;b++)')
    edit('for(let k=0;k<145;k++)','for(let k=0;k<85;k++)')
    edit('if(slot===4){','if(slot===4&&a){')
    edit('autoLabel.hidden=!!action','webSetting.style.display=action?"none":"flex";autoLabel.hidden=!!action')
    return code
