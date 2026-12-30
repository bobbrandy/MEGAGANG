// Coordinates use the same metre grid as the benches in roadside.js.
const streetBins=(()=>{
 const bin=new T.Group(),can=new T.Group()
 function cylinder(parent,r,R,h,y,color){
  return mesh(new T.CylinderGeometry(r,R,h,16),color,0,y,0,parent)
 }
 cylinder(bin,.24,.25,.12,.06,0x353c40)
 cylinder(bin,.225,.19,.61,.41,0x205651)
 cylinder(bin,.232,.229,.05,.62,0xebb43e)
 cylinder(bin,.25,.235,.06,.73,0x41494b)
 cylinder(bin,.207,.207,.01,.76,0x111618)
 for(const side of [-1,1])part(bin,side*.206,.82,0,.033,.21,.062,0x374043)
 cylinder(bin,.17,.266,.07,.94,0x39464b)
 cylinder(can,.081,.073,.25,0,0xc43821)
 cylinder(can,.083,.082,.08,0,0xf8e2b4).rotation.z=.22
 for(const y of [-.126,.126])cylinder(can,.076,.076,.014,y,0xb7c7cf)
 const gold=new T.MeshBasicMaterial({color:0xffd24b})
 const marker=new T.Mesh(new T.OctahedronGeometry(.115),gold)
 marker.scale.y=1.55
 const ring=new T.Mesh(new T.TorusGeometry(.24,.016,6,24),gold)
 ring.rotation.x=Math.PI/2
 const sites=[],drops=[]
 function add(x,z){
  if(!free(x,z)||sites.some(b=>(b.x-x)**2+(b.z-z)**2<16))return false
  sites.push({x,z})
  return true
 }
 for(const [x,z] of litterSites)add(x,z)
 // Approximate edges of the market walkway and Shevchenko park alleys.
 for(const [x,z] of [[794,100],[807,94],[777,116],[522,315],[520,339],[517,365],
  [504,324],[484,346],[465,370],[546,324],[564,342],[580,369]])add(x,z)
 // Use mapped stops only when a clear pavement strip lies beside the post.
 for(const [u,v] of avenueData.stops){
  for(let i=0;i<16;i++){
   const a=i*Math.PI/8,x=u+1.6*Math.cos(a),z=v+1.6*Math.sin(a)
   if(avenue.sidewalk(x,z)&&add(x,z))break
  }
 }
 // Keep only three models in the scene, even on the full city map.
 const pool=Array.from({length:3},()=>{
  const root=group(world,0,0,0),mark=marker.clone()
  root.add(bin.clone(),mark)
  root.visible=false
  return {root,mark}
 })
 const used=new Set()
 let delay
 function reset(){
  delay=6+Math.random()*6
  used.clear()
  for(const b of pool)b.root.visible=false
  for(const d of drops)world.remove(d.root)
  drops.length=0
 }
 function spawn(p){
  const slot=pool.find(b=>!b.root.visible)
  if(!slot)return
  const nearby=sites.filter(site=>{
   const r=(site.x-p.x)**2+(site.z-p.z)**2
   return r>10**2&&r<95**2&&!used.has(site)&&
    !pool.some(b=>b.root.visible&&(site.x-b.x)**2+(site.z-b.z)**2<18**2)
  })
  if(!nearby.length)return
  const site=nearby[Math.floor(Math.random()*nearby.length)]
  const {x,z}=site,y=footHeight(x,z)
  // Large bins use the 15:40 mix of large and small breakables.
  const large=Math.random()<15/55
  Object.assign(slot,{x,y,z,site,large})
  slot.root.scale.setScalar(large?1.25:1)
  slot.root.position.set(x,y,z)
  slot.root.visible=slot.mark.visible=true
  used.add(site)
 }
 function spill(b,p){
  b.mark.visible=false
  const angle=Math.atan2(p.z-b.z,p.x-b.x)
  for(const side of b.large?[-1,0,1]:[-1,1]){
   const a=angle+side*.56
   let dx=1.13*Math.cos(a),dz=1.13*Math.sin(a)
   if(!free(b.x+dx,b.z+dz)){dx*=.28;dz*=.28}
   const root=group(world,b.x,b.y+b.root.scale.y,b.z),item=can.clone(),halo=ring.clone()
   root.add(item,halo)
   halo.visible=false
   drops.push({root,item,halo,x:b.x,start:root.position.y,z:b.z,dx,dz,y:footHeight(b.x+dx,b.z+dz),age:0})
  }
  sfx.play('shield',.48,1.35)
 }
 function step(s,dt){
  const p=hero.position
  delay-=dt
  if(delay<=0){
   spawn(p)
   delay=18+Math.random()*14
  }
  for(const b of pool){
   if(!b.root.visible)continue
   const r=(p.x-b.x)**2+(p.z-b.z)**2
   if(r>140**2||!b.mark.visible&&r>12**2){
    if(b.mark.visible)used.delete(b.site)
    b.root.visible=false
    continue
   }
   if(!b.mark.visible)continue
   b.mark.position.y=1.36+.07*Math.sin(s.elapsed*3)
   b.mark.rotation.y=s.elapsed*2
   if(r<2.35**2&&Math.abs(p.y-b.y)<1&&free((p.x+b.x)/2,(p.z+b.z)/2))spill(b,p)
  }
  for(let i=drops.length-1;i>=0;i--){
   const d=drops[i],{root,item,halo,x,start,z,dx,dz,y}=d
   d.age+=dt
   const t=Math.min(1,d.age/.52)
   root.position.set(x+t*dx,start*(1-t)+y*t+2.9*t*(1-t),z+t*dz)
   item.rotation.z=t*7.85
   item.position.y=.17+.045*Math.sin(d.age*4)
   halo.visible=t===1
   halo.position.y=.04
   if(t===1&&root.position.distanceToSquared(p)<1.55**2){
    s.trash++
    // Each collected can grants 0.25/0.375/0.5 percentage points.
    s.binLuck+=(s.stage+1)/8
    world.remove(root)
    drops.splice(i,1)
    sfx.play('xp',.6)
   }
  }
 }
 return {reset,step,pool,drops}
})()
