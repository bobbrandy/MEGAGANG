// Four wings around the existing market courtyard, in metres.
const marketWalls=[]
let marketBase
function marketFloor(x,z){
 const t=(x-776+z-56)*Math.SQRT1_2,d=(776-x+z-56)*Math.SQRT1_2
 if(t>=5.875&&t<=14.355&&d>=5.68&&d<=13.6)return marketBase+.076
 // The four corners and the covered walks share a continuous slab.
 const outside=Math.max(Math.abs(t),Math.abs(d)),along=Math.min(Math.abs(t),Math.abs(d))
 if(outside>=30.85&&outside<=34.27&&along>=2.45)return marketBase+2.22
 if(d<16||d>42.1||Math.abs(t)>(d>37?2.15:2.45))return null
 return marketBase+(d<=36?2.21*Math.min(1,(d-16)/15.12):Math.min(13,1+Math.floor((42.1-d)/.34))*.17)
}
// These linked objects are grounded after the surrounding terrain loads.
const marketGardenParts=new Set(['brumHedge0','brumHedge1','brumThuja'])
function marketHall(outline){
 // Circular stone basin and turned pedestal visible in BRUM_inside_3.
 marketBase=pad
 const pool=new Path2D()
 pool.arc(776,56,2.18,0,Math.PI*2)
 indexWall(pool,[[776,56]],2.2);marketWalls.push(pool)
 Object.assign(cityKit,brumGallerySite)
 for(const [name,x,y,z,a] of brumGallerySiteLayout){
  if(marketGardenParts.has(name))continue
  facadePart(name,776+x,y,56+z,a)
  if(name.startsWith('brumBoard')){
   const store=businesses.find(b=>b[0]===95850098&&'brumBoard'+b[4].slice(1)===name)
   if(store)letters(store[1],6.15,.8,store[4],776+x-.1*Math.sin(a),y,56+z-.1*Math.cos(a),a+Math.PI)
  }
 }
 const W=34.1,finish=limePlinth()
 for(let side=0;side<4;side++){
  const a=Math.PI/4+side*Math.PI/2,c=Math.cos(a),s=Math.sin(a)
  const stair=side===3
  const gap=2.45
  // The same oriented rectangles define masonry, projectile occlusion and navigation.
  function barrier(left,right,near,far){
   const path=new Path2D(),corners=[]
   for(const [u,v] of [[left,near],[right,near],[right,far],[left,far]]){
    const corner=[776+u*c+v*s,56-u*s+v*c]
    corners.push(corner);path.lineTo(...corner)
   }
   path.closePath();indexWall(path,corners);marketWalls.push(path)
  }
  // Split the rear shop wall from the outer piers. The upper gallery
  // is accessible where the pavement reaches its floor.
  for(const dir of [-1,1])barrier(dir*gap,dir*30.88,16,31.12)
  for(const d of [-1,1])barrier(d*2.45,d*5.4,13.89,16.1)
  for(const sign of [-1,1]){
   const widths=[5.36,5.36,5.36,5.36,5.36,2.8]
   const panel=new T.PlaneGeometry(W-4.5,2.54)
   const uv=panel.attributes.uv
   for(let i=0;i<uv.count;i++){
    const u=uv.getX(i)
    uv.setX(i,.293*side+(sign>0?.47:0)+.86*u)
   }
   const skin=new T.Mesh(panel,finish),mid=sign*(W+4.5)/2
   skin.rotation.y=a
   skin.position.set(776+mid*c+34.116*s,pad+.78,56-mid*s+34.116*c)
   skin.receiveShadow=true;world.add(skin)
   let start=4.5
   for(const [j,w] of widths.entries()){
    const x=sign*(start+w/2),r=(w-.88)/2
    const downhill=side===3||side===0&&sign<0&&j>=1||side===2&&sign>0&&j>=1
    // Chair backs and tables on the railed side, clear of the gallery axis.
    if(side===3&&sign<0&&j<4)barrier(x-1.13,x+1.13,32.98,33.9)
    if(downhill)barrier(x-w/2,x+w/2,33.34,34.2)
    else{
     for(const dir of [-1,1]){
      const pillar=x+dir*(r+.22)
      barrier(pillar-.22,pillar+.22,33.34,34.14)
     }
    }
    start+=w
   }
  }
  // The Blender portal piers flank a transverse walk at depth 32.31.
  for(const dir of [-1,1])barrier(dir*gap,dir*4.55,33.5,37)
  if(stair){
   // Southwest projection of way 95850098. Keep its slight skew on the map.
   const wing=outline.filter(([x,z])=>x<755&&z>75&&z<89)
   const local=wing.map(([x,z])=>[(x-776)*c-(z-56)*s,(x-776)*s+(z-56)*c])
   const [u,v]=local[2],[U,V]=local[3]
   const slope=(V-v)/(U-u),edge=t=>v+(t-u)*slope
   for(const dir of [-1,1]){
    const inner=dir*2.15
    const points=dir<0?[...local.slice(0,3),[inner,edge(inner)],[inner,34.2]]:
                       [[inner,34.2],[inner,edge(inner)],...local.slice(3)]
    const path=new Path2D(),corners=[]
    for(const [t,d] of points){
     const q=[776+t*c+d*s,56-t*s+d*c];corners.push(q);path.lineTo(...q)
    }
    path.closePath();indexWall(path,corners);marketWalls.push(path)
   }
  }
  // The larger terrace occupies the corner shared by wings 3 and 0.
  const deck=side===3
  for(const z of deck?[7.64,11.64]:[11.64])for(const x of [7.95,12.28]){
   barrier(x-1.32,x+1.32,z-.67,z+.67)
  }

 }
}

// Exposed undercoat and rain marks below the gallery. Use one shared strip,
// sampling different sections on each wing. No external texture requests.
function limePlinth(){
 const w=2048,h=192,data=new Uint8Array(w*h*4)
 let seed=7834
 const grid=Float32Array.from({length:65536},()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296))
 const at=(x,y)=>grid[(x&255)+256*(y&255)]
 function noise(x,y){
  const i=Math.floor(x),j=Math.floor(y),u=x-i,v=y-j
  return (at(i,j)*(1-u)+at(i+1,j)*u)*(1-v)+(at(i,j+1)*(1-u)+at(i+1,j+1)*u)*v
 }
 for(let y=0;y<h;y++)for(let x=0;x<w;x++){
  const i=(y*w+x)*4,v=y/h
  const grain=noise(x,y),patch=.39*noise(x/80,y/62)+.26*noise(x/23,y/20)+.2*noise(x/9,y/8)+.1*noise(x/3,y/3)+.05*grain
  const wet=Math.max(0,1-v*6+patch-.5),run=Math.max(0,noise(x/8,y/112)-.52)*v**4
  // Salt damage concentrates at the foot and beneath the coping.
  const wear=patch+.08*(noise(x/2,y/2)-.5)+run*.28+wet*.14+.06*v**6
  const chip=T.MathUtils.smoothstep(wear,.608,.654)
  const lip=T.MathUtils.smoothstep(wear,.563,.611)-chip
  const exposed=chip*(.8+grain*.38)

  const light=1.04+.17*(grain-.5)-.38*wet-.4*run-.23*v**12-.13*patch
  for(let k=0;k<3;k++)data[i+k]=Math.min(255,([246,239,218][k]-exposed*[73,85,96][k]-lip*[18,23,30][k])*light)
  data[i+3]=255
 }
 const map=new T.DataTexture(data,w,h)
 map.wrapS=T.MirroredRepeatWrapping
 map.colorSpace=T.SRGBColorSpace;map.generateMipmaps=true
 map.minFilter=T.LinearMipmapLinearFilter;map.magFilter=T.LinearFilter;map.anisotropy=4;map.needsUpdate=true
 return new T.MeshStandardMaterial({map,roughness:.97,bumpMap:map,bumpScale:.018})
}

// Low planting beds along the southwest approach. The coping follows the
// ground in short sections so it stays walkable even on the sloping path.
function marketWalk(){
 const {at,box}=parkFrame(776,56,-Math.PI/4)
 // Two groups beside the central promenade. Keep the angled desire line
 // across the western lawn and the approach to the steps unobstructed.
 for(const [t,d,h,type] of [
  [-20.4,53.8,5.9,1],[-19.6,59.1,7.4,1],[-19.2,64.5,6.6,1],[-18.4,69.9,6.2,1],
  [-9.7,56.5,4.7,0],[-10.6,66.1,5.4,0],[8.6,53.8,7.2,0],[13.2,55.6,8.4,1],
  [19.9,55.3,9.3,0],[26.8,56.8,10.8,1],[32.5,55.3,9.1,0],[11.3,62.6,7.6,0],
  [18.7,64.7,10.1,1],[28.5,63.4,8.7,0],[8.7,70.2,8.2,1],[24,71.8,9.8,0]
 ]){
  const [x,z]=at(t,d)
  if(!free(x,z)||treeSites.some(([u,v])=>Math.hypot(u-x,v-z)<4))continue
  plantTree(x,z,type,h,t*.71)
  for(const s of [-1,1]){
   const [u,v]=at(t+s*1.17,d+.93*Math.sin(t*s))
   bush(u,v,.58+.21*Math.cos(d+s),1.43)
  }
 }
 for(const d of [56.4,64.1,71.8]){
  const t=-1.45
  for(let j=-3;j<=3;j++){
   const v=d+j*.88
   box(t,.015,v,3.98,.14,.898,'#655038')
   for(const s of [-1,1])box(t+s*2,.055,v,.19,.22,.883,'#b7ad9e')
   for(let k=-2;k<=2;k++){
    const [x,z]=at(t+k*.72+.1*Math.sin(j+k),v)
    bush(x,z,.31+.12*Math.sin(v+2*k),1.09)
   }
  }
  for(const s of [-1,1])for(let k=-2;k<=2;k++)
   box(t+k*.83,.055,d+s*3.16,.825,.22,.18,'#b7ad9e')
 }
}
