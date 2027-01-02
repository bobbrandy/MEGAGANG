// North-west to south-east, in the same metre grid as the historic centre.
// Spatial lookup is permanent. Only nearby 200 m tiles own GPU resources.
function createAvenue(){
 const {zones,homes,roads,areas,rail,stops}=avenueData
 const starts={churchBridge:[268,727,-2.29],vokzalna:[-172.4,-1025,.5],stationSquare:[283.4,-1587.2,-.6],dns:[-1042,-1550.8,.46],levan:[3453.2,1336.6,.24],rotok:[5935.2,1887,-1.56],terminal:[6370,1601.2,-1.28]}
 const labels=[[-1016,-1610,'Критий ринок'],[158,-1600,'Вокзальна'],[780,65,'БРУМ'],[1620,315,'Центральний ринок'],[3280,1110,'Леван'],[3490,1192,'БК «Росава»'],[4538,1330,'Льодова арена'],[5350,1480,'Завод ГТВ'],[5870,1889,'Станція Роток'],[6388,1608,'Шинний завод']]
 const [west,north,east,south]=avenueData.bounds
 const covered=(x,z)=>!!at(x,z)
 Object.assign(starts,{"alex": [-2405.25, -2347.55, 0.822], "selection": [-3395.55, -2369.8, 1.466], "sand": [-872.3, 1283.55, -0.886], "river": [-1376.4, 45.85, -0.54], "grove": [-4088.2, -1360.7, -2.306], "farm": [-5891.9, -1271.65, 1.74], "yarm": [3514.35, 1963.5, 0.02], "tar": [1675.8, 2629.6, -2.003], "letra": [2332.8, 3129.95, -2.403], "royal": [1121.75, 2819.9, -0.448], "train": [845.85, -1912.95, -1.06], "four": [3033.8, 617.9, 1.642], "fish": [3107.2, -555.15, 1.211]})
 const districts=[[-2464, -2430, "Олександрійський"], [-3385, -2407, "Селекція"], [-923, 1316, "Піщаний"], [-1425, 68, "Заріччя"], [-4083, -1343, "Гайок"], [-5907, -1244, "Хуторок"], [3550, 1959, "Ярмоли"], [1717, 2772, "Таращанський"], [2350, 3148, "Летра"], [1162, 2791, "Царське Село"], [823, -1877, "Залізничний"], [2942, 383, "4-й мікрорайон"], [3087, -632, "Рибгосп"]]
 const inside=(x,z)=>x>=0&&x<=1000&&z>=0&&z<=1000
 const height=avenueHeight
 const cells=new Map(),key=(i,j)=>i+j*256
 for(const [x0,z0,x1,z1] of zones)for(let x=x0;x<x1;x+=200)for(let z=z0;z<z1;z+=200){
  cells.set(key(x/200,z/200),{x,z,plots:[],roads:[],houses:[],rails:[],stops:[],lamps:[],water:[],bridges:[]})
 }
 function path(q,closed=false){
  const p=new Path2D()
  p.moveTo(q[0],q[1])
  for(let i=2;i<q.length;i+=2)p.lineTo(q[i],q[i+1])
  if(closed)p.closePath()
  return p
 }
 function each(q,fn,r=10){
  let x=Infinity,z=x,u=-x,v=-x
  for(let i=0;i<q.length;i+=2){
   x=Math.min(x,q[i]);u=Math.max(u,q[i]);z=Math.min(z,q[i+1]);v=Math.max(v,q[i+1])
  }
  for(let a=Math.max(west/200,Math.floor((x-r)/200));a<=Math.min(east/200-1,Math.floor((u+r)/200));a++)
   for(let b=Math.max(north/200,Math.floor((z-r)/200));b<=Math.min(south/200-1,Math.floor((v+r)/200));b++){
    const c=cells.get(key(a,b));if(c)fn(c)
   }
 }
 const at=(x,z)=>cells.get(key(Math.floor(x/200),Math.floor(z/200)))
 for(const [,name,x,z,a,d=1] of playSites){
  const cell=at(x,z)
  if(cell)(cell.play??=[]).push([name,x,z,a,d])
 }
 for(const [,closed,q] of platformSites){
  const strip=path(q,closed)
  each(q,cell=>(cell.platforms??=[]).push([strip,closed]),3)
 }
 indexParking(each,at,path)
 indexPitches(each,at)
 indexGardens(each,at,path)
 for(const q of [...prospectWalks,...playPaths]){
  const walk=path(q)
  each(q,cell=>(cell.courtWalks??=[]).push(walk),1)
 }
 indexStreets(each,at)
 const atlas=document.createElement('canvas'),p=atlas.getContext('2d')
 const pixelsPerMetre=atlasScale/4
 atlas.width=(east-west)*pixelsPerMetre;atlas.height=(south-north)*pixelsPerMetre
 p.scale(pixelsPerMetre,pixelsPerMetre);p.translate(-west,-north)
 p.fillStyle='#efece5'
 p.beginPath()
 for(const [x,z,u,v] of zones)p.rect(x,z,u-x,v-z)
 p.fill();p.clip()
 p.lineJoin=p.lineCap='round'
 for(const [k,q] of areas){
  const m=path(q,true)
  each(q,c=>{c.plots.push([k,m]);if(!k)c.water.push(m)})
  p.fillStyle=['#86cce9','#acdba8','#dededa','#bbd5a5'][k];p.fill(m)
 }
 for(const q of sandPlots){
  const m=path(q,true)
  each(q,c=>c.plots.push([5,m]))
 }
 for(const [w,foot,bridge,q] of roads){
  const m=path(q)
  each(q,c=>{c.roads.push([m,w,foot]);if(bridge)c.bridges.push([m,w])})
  if(w>=7&&!foot&&!bridge){
   // Continuous spacing across bends. Each lamp belongs to just one tile.
   let gap=17,side=1
   for(let j=2;j<q.length;j+=2){
    const x=q[j-2],z=q[j-1],dx=q[j]-x,dz=q[j+1]-z,len=Math.hypot(dx,dz)
    if(len<.1)continue
    for(;gap<len;gap+=34){
     const d=(w*.5+.97)*side
     const u=x+(dx*gap-dz*d)/len,v=z+(dz*gap+dx*d)/len
     at(u,v)?.lamps.push([u,v,Math.atan2(-dz*side,dx*side)])
     side*=-1
    }
    gap-=len
   }
  }
  p.strokeStyle=w>=7?'#f2bd61':'white';p.lineWidth=w+1.6;p.stroke(m)
 }
 for(const q of rail){
  const m=path(q);each(q,c=>c.rails.push(m));p.strokeStyle='#a89e91';p.lineWidth=2;p.stroke(m)
 }
 for(const [x,z,angle,,name] of streetSurvey.stops){
  at(x,z)?.stops.push([x,z,angle,name])
 }
 const lobby=(kind,plan)=>kind===2||plan?.[2]==='train_station'
 const supportOffset=1.4,supportDepth=1.64
 for(const house of homes){
  const q=house[4],m=path(q,true),points=[]
  let x=0,z=0
  for(let i=0;i<q.length;i+=2){points.push([q[i],q[i+1]]);x+=q[i];z+=q[i+1]}
  x/=points.length;z/=points.length
  const c=at(x,z)||points.map(a=>at(...a)).find(Boolean)
  if(!c)continue
  if(!borderCourts.has(house[0]))c.houses.push(house)
  if(house[0]===281028373){
   // The porch is recessed 2.51 metres behind the gable wall.
   const outline=[[-4.92,-3.63],[4.88,-3.63],[4.88,1.12],[2.44,1.12],[2.44,3.63],[-4.92,3.63]]
    .map(([u,v])=>bandery207Point(u,v))
   indexWall(path(outline.flat(),true),outline)
  }else indexWall(m,points)
  if(house[0]===223584625){
   // Vega: projecting stair towers and the two entrance posts.
   for(const [x,z,w,d] of [[875,-357,5.9,6.1],[873,-390,5.9,6.1],
                           [886.36,-363,.62,.62],[886.36,-373,.62,.62]]){
    const block=new Path2D()
    block.rect(x-w/2,z-d/2,w,d)
    indexWall(block,[[x-w/2,z-d/2],[x+w/2,z+d/2]])
   }
  }
  if(house[0]===91230519){
   for(const [x,z] of germesSupports){
    const post=new Path2D()
    post.rect(x-.19,z-.19,.38,.38)
    indexWall(post,[[x,z]],.2)
   }
   for(const [name,u,,v,a] of germesKitLayout){
    if(name!=='germesCycles'&&name!=='germesGate')continue
    const [w,lo,hi]=name==='germesGate'?[.325,-.58,.395]:[2.71,-.5,.5]
    const corners=[[-w,lo],[w,lo],[w,hi],[-w,hi]].map(([t,d])=>
     [1227+u+t*Math.cos(a)+d*Math.sin(a),-45+v-t*Math.sin(a)+d*Math.cos(a)])
    indexWall(path(corners.flat(),true),corners)
   }
  }
  // Register canopy supports once, independently of streaming mesh lifetime.
  const plan=neighbourhoods[house[0]]
  if(house[0]!==91230519&&plan?.[6]&&lobby(house[1],plan)){
   const sign=Math.sign(points.reduce((sum,[x,z],i)=>{
    const [u,v]=points[(i+1)%points.length]
    return sum+x*v-z*u
   },0))
   for(const j of plan[6]){
    const [a,b]=points[j],[u,v]=points[(j+1)%points.length],len=Math.hypot(u-a,v-b)
    if(len<.05)continue
    const c=(u-a)/len,s=(v-b)/len
    for(const d of [-supportOffset,supportOffset]){
     const X=a+c*d+s*sign*supportDepth,Z=b+s*d-c*sign*supportDepth
     const pole=new Path2D()
     pole.arc(X,Z,.078,0,Math.PI*2);indexWall(pole,[[X,Z]],.08)
    }
   }
  }
  each(q,t=>t.plots.push([4,m]))
  p.fillStyle='#c3beb7';p.fill(m)
 }
 function passable(x,z){
  if(inside(x,z))return true
  const cell=at(x,z)
  if(!cell)return false
  if(!cell.water.some(m=>g.isPointInPath(m,x,z)))return true
  return cell.bridges.some(([m,w])=>{g.lineWidth=w;return g.isPointInStroke(m,x,z)})
 }
 const facade=new T.MeshStandardMaterial({vertexColors:true,roughness:.79,side:T.DoubleSide})
 const brick=photo(painted_brickDiffuse)
 facade.onBeforeCompile=s=>{
  const vars='varying vec2 blockUV,windowSize; varying vec3 wallData,outerPos;\n'
  s.uniforms.plaster={value:stucco};s.uniforms.bond={value:brick};s.uniforms.skyGlass={value:sky.material.map}
  s.vertexShader=vars+'attribute vec3 bayData; attribute vec2 opening;\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\n blockUV=uv;windowSize=opening;wallData=bayData;outerPos=position;')
  s.fragmentShader=vars+'uniform sampler2D plaster,bond,skyGlass;\n'+s.fragmentShader.replace('#include <color_fragment>',`#include <color_fragment>
   vec2 cell=floor(blockUV),u=fract(blockUV);
   vec2 metres=blockUV*wallData.xy;
   float style=wallData.z;
   float variant=fract(sin(dot(cell+style,vec2(23.05,16.53)))*167.7);
   vec2 halfSpan=windowSize*.5;
   vec2 win=abs(u-vec2(.5,.53));
   vec3 N=normalize(cross(dFdx(outerPos),dFdy(outerPos)));
   vec3 eye=normalize(cameraPosition-outerPos);
   vec3 refl=reflect(-eye,N);
   vec2 skyUV=vec2(atan(refl.z,refl.x)/6.283185+.245,asin(clamp(refl.y,-1.,1.))/3.141593+.5);
   vec3 skyLight=texture2D(skyGlass,skyUV,1.2).rgb;
   float wear=texture2D(plaster,metres*.26).r;
   float grit=texture2D(plaster,metres*.74).r;
   float masonry=texture2D(bond,metres*.31).r;
   float wallTone=.59+.71*wear+.31*grit;
   if(style<.34||style>1.5)wallTone*=.4+1.16*masonry;
   else if(style<.75){
    vec2 joint=min(u,1.-u)*wallData.xy;
    wallTone*=.68+.32*smoothstep(.003,.038,min(joint.x,joint.y));
   }
   float runoff=(1.-smoothstep(.0,.23,u.y))*smoothstep(.19,.28,win.x)*(1.-smoothstep(.3,.38,win.x));
   diffuseColor.rgb*=wallTone*(1.-runoff*(.39-.3*grit))*(.68+.32*smoothstep(.0,1.4,metres.y));
   float pane=0.;
   vec3 reflectedSky=vec3(0.);
   if(style<0.){
    pane=1.;
    float screen=1.-smoothstep(.15,.23,abs(fract(u.x*4.)-.5));
    float linen=.67+.21*sin(u.x*123.);
    diffuseColor.rgb=mix(vec3(.037,.052,.059),vec3(.21,.19,.15)*linen,(1.-screen)*.7);
    reflectedSky=skyLight*(.17+.38*pow(1.-clamp(dot(eye,N),0.,1.),3.));
   }else if(style<=1.5&&win.x<halfSpan.x+.033&&win.y<halfSpan.y+.027){
    diffuseColor.rgb*=.39;
    if(win.x<halfSpan.x&&win.y<halfSpan.y){
     float across=dot(eye,vec3(N.z,0.,-N.x))/max(.24,dot(eye,N));
     float fabric=abs(u.x-.5-.044*across);
     vec3 glass=vec3(.023,.031,.034)*(.45+u.y);
     if(variant<.27){
      float shade=step(variant*1.9,u.y-.25);
      glass=mix(glass,vec3(.27,.26,.23)*(.79+.16*cos(u.y*141.)),shade);
     }else if(variant<.85){
      float fold=.69+.19*cos((u.x-.044*across)*114.+u.y*3.);
      glass=mix(glass,mix(vec3(.26,.205,.157),vec3(.28,.29,.26),style)*fold,smoothstep(.02,.04,fabric-.21*variant));
     }
     float bar=style<.5?abs(win.x-halfSpan.x*.32):win.x;
     float mullion=min(bar,variant>.53?abs(u.y-.67):1.);
     pane=smoothstep(.005,.014,min(mullion,min(halfSpan.x-.003-win.x,halfSpan.y-.003-win.y)));
     vec3 trim=variant<.12?vec3(.18,.13,.09):vec3(.59,.56,.49);
     diffuseColor.rgb=mix(trim,glass,pane)*(.49+.51*(1.-smoothstep(.65,.73,u.y)));
     reflectedSky=skyLight*(.12+.48*pow(1.-clamp(dot(eye,N),0.,1.),3.));
    }
   }
   if(style>=0.&&style<=1.5&&win.x<halfSpan.x+.04&&abs(u.y-(.493-halfSpan.y))<.019)diffuseColor.rgb=vec3(.55,.53,.49);
   `).replace('#include <opaque_fragment>',`
    outgoingLight+=pane*reflectedSky;
    #include <opaque_fragment>`)
 }
 const neutral=new T.MeshLambertMaterial({vertexColors:true,side:T.DoubleSide})
 // World-space grain and rain streaks on painted steel, eaves and stone.
 neutral.onBeforeCompile=s=>{
  s.uniforms.grain={value:stucco}
  s.uniforms.reflectionSky={value:sky.material.map}
  const vars='varying vec3 surfacePoint,paneDirection; varying float glazing;\n'
  s.vertexShader=vars+'attribute float paneMask;\n'+s.vertexShader.replace('#include <project_vertex>',`
   #include <project_vertex>
   #ifdef USE_INSTANCING
    glazing=paneMask;
    paneDirection=mat3(instanceMatrix)*normal;
    surfacePoint=(instanceMatrix*vec4(transformed,1.)).xyz;
   #else
    glazing=0.;
    paneDirection=normal;
    surfacePoint=transformed;
   #endif`)
  s.fragmentShader=vars+'uniform sampler2D grain,reflectionSky;\n'+s.fragmentShader.replace('#include <color_fragment>',`
   #include <color_fragment>
   vec2 wallUV=vec2(surfacePoint.x+.73*surfacePoint.z,surfacePoint.y+.1*surfacePoint.z);
   float fleck=texture2D(grain,wallUV*.55).r;
   float stain=texture2D(grain,wallUV*vec2(.31,.063)).r;
   diffuseColor.rgb*=clamp(.57+.65*fleck+.45*stain,.58,1.23);
   #ifndef USE_INSTANCING
    // Resolve the roof ridges along the eaves and fade them below a pixel.
    vec3 planeNormal=normalize(cross(dFdx(surfacePoint),dFdy(surfacePoint)));
    vec2 tangent=vec2(planeNormal.z,-planeNormal.x);
    float pitch=length(tangent);
    float stripe=dot(tangent/max(.001,pitch),surfacePoint.xz)*4.85;
    float course=surfacePoint.y*5.2;
    float closeUp=1.-smoothstep(.19,.62,max(fwidth(stripe),fwidth(course)));
    if(pitch>.09&&pitch<.75){
     float rib=sin(stripe*6.283185);
     float lap=smoothstep(.83,1.,fract(course));
     diffuseColor.rgb*=1.+closeUp*(.158*rib-.31*lap);
    }
   #endif`).replace('#include <opaque_fragment>',`
   if(glazing>2.5){
    vec2 along=normalize(vec2(paneDirection.z,-paneDirection.x));
    vec2 uv=vec2(dot(surfacePoint.xz,along)/.26,surfacePoint.y/.079);
    vec2 pixel=fwidth(uv);
    uv.x+=.5*mod(floor(uv.y),2.);
    vec2 edge=min(fract(uv),1.-fract(uv));
    vec2 mortar=1.-smoothstep(vec2(.012,.036),vec2(.03,.085)+pixel*.5,edge);
    float fade=1.-smoothstep(.2,1.1,max(pixel.x,pixel.y));
    float brickVariation=fract(sin(dot(mod(floor(uv),128.),vec2(12.13,78.56)))*4375.5);
    outgoingLight*=1.+fade*.24*(brickVariation-.5);
    outgoingLight=mix(outgoingLight,vec3(.24,.205,.17),fade*.46*max(mortar.x,mortar.y));
   }else if(glazing>1.5){
    // Ceramic panel cladding fades before mortar lines become subpixel.
    vec2 grid=vec2(dot(surfacePoint.xz,vec2(.05917,-.99825)),surfacePoint.y)*9.;
    if(abs(paneDirection.x)<.5)grid.x=dot(surfacePoint.xz,vec2(.99825,.05917))*9.;
    vec2 pixel=fwidth(grid);
    vec2 seam=1.-smoothstep(vec2(.018),.035+pixel,abs(fract(grid)-.5));
    outgoingLight*=1.-.24*max(seam.x,seam.y)*(1.-smoothstep(.2,.82,max(pixel.x,pixel.y)));
   }else if(glazing>.5){
    vec3 paneNormal=normalize(paneDirection);
    vec3 eyeRay=normalize(cameraPosition-surfacePoint);
    vec3 ray=reflect(-eyeRay,paneNormal);
    vec2 sampleUV=vec2(atan(ray.z,ray.x)/6.283185+.245,asin(clamp(ray.y,-1.,1.))/3.141593+.5);
    float fresnel=pow(1.-abs(dot(eyeRay,paneNormal)),3.);
    vec3 mirror=texture2D(reflectionSky,sampleUV,1.3).rgb;
    float horizon=smoothstep(-.09,.17,ray.y);
    outgoingLight=outgoingLight*.61+mix(vec3(.026,.037,.025),mirror,horizon)*(.27+.5*fresnel);
   }
   #include <opaque_fragment>`)
 }
 const streetTrees=[0,1,2].map(type=>[timberGeometry(type,false),crownGeometry(type,false)])
 const bark=new T.MeshLambertMaterial({map:photo(barkPhoto),vertexColors:true})
 const leaves=crownMaterials(canopy)
 function make(cell){
  const {x,z}=cell,group=new T.Group()
  const canvas=document.createElement('canvas'),ctx=canvas.getContext('2d',{willReadFrequently:true})
  canvas.width=canvas.height=512
  ctx.fillStyle='#889363';ctx.fillRect(0,0,512,512)
  ctx.setTransform(2.56,0,0,2.56,-x*2.56,-z*2.56)
  ctx.lineCap=ctx.lineJoin='round'
  for(const [k,m] of cell.plots){
   ctx.fillStyle=['#497e90','#687f47','#99958c','#a88361','#797460','#e3c697'][k]
   if(k===4){ctx.strokeStyle='#ada798';ctx.lineWidth=4;ctx.stroke(m)}
   ctx.fill(m)
  }
  drawPitches(ctx,cell)
  if(cell.platforms){
   ctx.save()
   ctx.strokeStyle=ctx.fillStyle='#bfb49e'
   ctx.lineWidth=4.2
   for(const [strip,closed] of cell.platforms)closed?ctx.fill(strip):ctx.stroke(strip)
   // Estimated paved apron between the six mapped benches and the hall.
   ctx.translate(330.9,-1598.35)
   ctx.rotate(Math.atan2(.468,.885))
   ctx.fillRect(-41,-25.1,81,14.4)
   ctx.restore()
  }
  if(x===1000&&z===0){
   // Paving along the commercial frontage and links to the parallel sidewalk.
   ctx.save()
   ctx.translate(998.52,155.82)
   ctx.rotate(Math.atan2(-47.21,49.6))
   ctx.fillStyle='#ada798'
   ctx.fillRect(0,-3.6,68.48,3.6)
   for(const t of [11.41,34.24,57.07])ctx.fillRect(t-1.7,-8.4,3.4,5)
   ctx.restore()
  }
  if(cell.courtWalks){
   ctx.lineWidth=1.86;ctx.strokeStyle='#bfb49e'
   for(const walk of cell.courtWalks)ctx.stroke(walk)
  }
  if(cell.gardenPaths){
   ctx.lineWidth=1.38;ctx.strokeStyle='#b8aa96'
   for(const walk of cell.gardenPaths)ctx.stroke(walk)
  }
  if(x>=800&&x<=1000&&z>=-200&&z<=0)theatreWalk(ctx)
  // Continue walks clipped by the 1 km canvas on adjoining terrain tiles.
  if(x>=-200&&x<=1000&&z>=-200&&z<=1000){
   ctx.lineWidth=1.48;ctx.lineCap='butt';ctx.strokeStyle='#b9ac99'
   ctx.beginPath()
   for(const {front,uDoor,setback,walk} of yardApproaches){
    if(walk<=.6||setback>=20)continue
    ctx.moveTo(...front.at(uDoor,.04));ctx.lineTo(...front.at(uDoor,walk))
   }
   ctx.stroke();ctx.lineCap="round"
  }
  for(const [m,w,foot] of cell.roads){
   ctx.strokeStyle=foot?'#bfb49e':'#b0a996';ctx.lineWidth=w+(foot?0:w>5?5:1.55);ctx.stroke(m)
  }
  if(cell.parking){
   drawParking(ctx,cell)
   // Keep the forecourt in front of the main doors clear of parking stripes.
   if(x<1206&&x+200>1192&&z<-71&&z+200>-86){
    ctx.save()
    ctx.translate(1199.2,-78.38)
    ctx.rotate(-Math.atan2(37.4,39.9))
    ctx.fillStyle='#bab4aa'
    ctx.fillRect(-4.3,-4.75,8.6,9.5)
    ctx.fillStyle='#8c837e'
    for(const t of [-4,3.7])ctx.fillRect(t,-4.75,.3,9.5)
    ctx.restore()
   }
   for(const [m,w,foot] of cell.roads)if(foot){
    ctx.strokeStyle='#bfb49e';ctx.lineWidth=w;ctx.stroke(m)
   }
  }
  // Paint a granite gutter and two tar seams before filling the carriageway.
  for(const [m,w,foot] of cell.roads)if(!foot&&w>=5){
   ctx.strokeStyle='#837c70';ctx.lineWidth=w+1.12;ctx.stroke(m)
   ctx.strokeStyle='#484644';ctx.lineWidth=w+.54;ctx.stroke(m)
  }
  for(const [m,w,foot] of cell.roads)if(!foot){
   ctx.strokeStyle='#595959';ctx.lineWidth=w;ctx.stroke(m)
  }
  ctx.setLineDash([3.5,5])
  for(const [m,w] of cell.roads)if(w>=7){
   ctx.strokeStyle='#ff5959';ctx.lineWidth=.27;ctx.stroke(m)
  }
  ctx.setLineDash([])
  for(const m of cell.rails){
   ctx.strokeStyle='#605b53';ctx.lineWidth=2.6;ctx.stroke(m)
   ctx.strokeStyle='#9e998f';ctx.lineWidth=1.5;ctx.stroke(m)
  }
  streetPaint(cell,ctx)
  const pixels=ctx.getImageData(0,0,512,512).data
  const tex=new T.CanvasTexture(canvas);tex.colorSpace=T.SRGBColorSpace;tex.anisotropy=4
  const material=new T.MeshLambertMaterial({map:tex})
  material.onBeforeCompile=s=>{
   s.uniforms.turf={value:surfaces.turf};s.uniforms.asphalt={value:surfaces.road};s.uniforms.pavers={value:surfaces.flags}
   // Same world-space texture scale and phase as surfaces.js.
   s.uniforms.tileOrigin={value:new T.Vector2(x,800-z)}
   s.fragmentShader='uniform vec2 tileOrigin; uniform sampler2D turf,asphalt,pavers;\n'+s.fragmentShader.replace('#include <color_fragment>',`#include <color_fragment>
    vec2 metres=tileOrigin+vMapUv*200.;
    vec2 repeatUV=metres*.24;
    vec3 col=diffuseColor.rgb;
    float grit=texture2D(asphalt,repeatUV*1.9).g;
    float patches=texture2D(asphalt,repeatUV*.113).r;
    vec3 bitumen=texture2D(asphalt,repeatUV*.68).rgb*vec3(.84,.91,1.)*(.74+.85*grit+1.13*patches);
    // Encode lane coverage in red only. Filtered dashes stay asphalt at the edges.
    if(col.r-col.g>.025 && abs(col.g-col.b)<.008){
     vec3 pavement=bitumen;
     float paint=smoothstep(.03,.54,col.r-col.g)*smoothstep(.015,.14,pavement.r);
     diffuseColor.rgb=mix(pavement,vec3(.69,.64,.49),paint*.83);
    }else if(col.b>col.g&&col.g>col.r){
     float ripple=texture2D(turf,repeatUV*vec2(.56,2.1)).g;
     diffuseColor.rgb=vec3(.054,.146,.169)*(.84+.86*ripple+.13*sin(metres.y*5.+ripple*8.));
    }else if(col.g>col.r&&col.b<col.g)diffuseColor.rgb=texture2D(turf,repeatUV).rgb*mix(.36,1.,smoothstep(.046,.18,col.g))*mix(vec3(.73,1.21,.97),vec3(1.16,1.41,.84),smoothstep(.06,.22,patches));
    else if(col.r<.18&&col.b<.19)diffuseColor.rgb=bitumen*mix(.48,1.,smoothstep(.068,.095,col.r));
    else if(col.r>.71&&col.g>.47&&col.b<.39)diffuseColor.rgb=vec3(.62,.46,.28)*(.78+.46*grit+.29*patches);
    else if(col.r>.27&&col.r<.67)diffuseColor.rgb=texture2D(pavers,metres*vec2(.4,.345)).rgb*vec3(1.28,1.21,1.12)*(.76+grit+patches);
    diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.86,.82,.69),clamp((1.-diffuseColor.a)*1.12,0.,1.));
    diffuseColor.a=1.;`)
  }
  const near=x>=-200&&x<=1000&&z>=-200&&z<=1000
  const grid=near?100:40
  const terrain=new T.PlaneGeometry(200,200,grid,grid).rotateX(-Math.PI/2).translate(x+100,0,z+100)
  const pos=terrain.attributes.position
  for(let i=0;i<pos.count;i++)pos.setY(i,terrainHeight(pos.getX(i),pos.getZ(i)))
  terrain.computeVertexNormals()
  const land=new T.Mesh(terrain,material);land.receiveShadow=true;group.add(land)
  const district=districtTile(group,neutral)
  const walls=[],colors=[],uv=[],bayData=[],openings=[],props=[],tints=[]
  const color=new T.Color()
  function quad(a,b,c,d,col,repeat=0,floors=0){
   const dst=repeat?walls:props,shades=repeat?colors:tints
   color.set(col)
   for(const v of [a,b,c,a,c,d]){dst.push(...v);shades.push(color.r,color.g,color.b)}
   if(repeat)uv.push(0,0,repeat,0,repeat,floors,0,0,repeat,floors,0,floors)
  }
  function box(x,y,z,w,h,d,a,col){
   const c=Math.cos(a),s=Math.sin(a)
   const corners=[[-1,-1],[1,-1],[1,1],[-1,1]].map(([u,v])=>[x+(u*w*c-v*d*s)/2,y,z+(u*w*s+v*d*c)/2])
   const top=corners.map(([x,y,z])=>[x,y+h,z])
   for(let j=0;j<4;j++){const k=(j+1)%4;quad(corners[j],top[j],top[k],corners[k],col)}
   quad(top[0],top[3],top[2],top[1],col)
  }
  for(const [id,kind,n,originalHeight,q] of cell.houses){
   const plan=neighbourhoods[id]||['flat',-1,'yes']
   const [,front,use,,,,entries]=plan
   // The compact Blender export uses the same OSM identifiers as the map.
   const [tone,cap,height,roofType,pitch,windowWidth,windowHeight,style,slope]=cityMassing[id]
   const h=height||originalHeight
   const home=use==='home',garage=use==='garage'||use==='garages'
   const k=home?0:garage?4:kind,trim=banderyStyles[id]
   const pts=[];let area=0,base=0
   for(let i=0;i<q.length;i+=2){
    pts.push(new T.Vector2(q[i],q[i+1]));base+=terrainHeight(q[i],q[i+1])
    area+=q[i]*q[(i+3)%q.length]-q[i+1]*q[(i+2)%q.length]
   }
   base/=pts.length
   const bespoke=district.landmark(id,base)
   if(bespoke===true)continue
   const roof=base+h,skirt='#736d63'
   if(garage){
    // Split both wall and roof edges at identical positions. A single level
    // can bury the uphill end of a 200 m garage row in the terrain.
    const point=(x,z)=>[x,terrainHeight(x,z)+h,z]
    function split(a,b){
     const length=Math.hypot(a[0]-b[0],a[2]-b[2])
     if(length<7)return null
     const m=point((a[0]+b[0])/2,(a[2]+b[2])/2)
     return length>24||Math.abs(m[1]-(a[1]+b[1])/2)>.12?m:null
    }
    const rim=pts.map(p=>point(p.x,p.y))
    const lift=([x,y,z],d)=>[x,y+d,z]
    function cover(a,b,c){
     const ab=split(a,b),bc=split(b,c),ca=split(c,a)
     if(!ab&&!bc&&!ca){const top=lift(c,.35);quad(lift(a,.35),lift(b,.35),top,top,cap);return}
     // Bisect the longest eligible edge first to avoid needle triangles.
     const size=(p,q,m)=>m?Math.hypot(p[0]-q[0],p[2]-q[2]):-1
     const u=size(a,b,ab),v=size(b,c,bc),w=size(c,a,ca)
     if(u>=v&&u>=w){cover(a,ab,c);cover(ab,b,c)}
     else if(v>=w){cover(b,bc,a);cover(bc,c,a)}
     else{cover(c,ca,b);cover(ca,a,b)}
    }
    for(const [a,b,c] of T.ShapeUtils.triangulateShape(pts,[]))
     cover(rim[a],rim[b],rim[c])
    function wall(p,q){
     const mid=split(p,q)
     if(mid){wall(p,mid);wall(mid,q);return}
     quad(lift(p,-h-.55),lift(q,-h-.55),lift(q,.29-h),lift(p,.29-h),skirt)
     const span=Math.hypot(p[0]-q[0],p[2]-q[2])
     for(let v=0;v<6;v++){bayData.push(span,h-.29,2);openings.push(0,0)}
     quad(lift(p,.29-h),lift(q,.29-h),q,p,id%3?'#b68b73':'#c3b59b',1,1)
     quad(p,q,lift(q,.35),lift(p,.35),cap)
    }
    for(let j=0;j<pts.length;j++){
     const next=(j+1)%pts.length
     wall(rim[j],rim[next])
     const {x:a,y:b}=pts[j],{x:u,y:v}=pts[next],l=Math.hypot(u-a,v-b)
     const c=(u-a)/l,s=(v-b)/l,sign=Math.sign(area),angle=Math.atan2(s,c)
     const row=garageFronts[id]?.[j]
     if(!row)continue
     const [bays,active]=row
     for(const g of active){
      const t=(g+.5)*l/bays,w=Math.min(3.04,l/bays-.18),H=Math.min(2.62,h-.22)
      // Independent, repeatable paint and hardware without advancing randomTown.
      const key=Math.imul(id^(j*517+g+1),0x45d9f3b)>>>0
      const paint=['#467471','#954b41','#607d96','#59756a','#636964','#88665a','#456780','#805044'][(key>>>17)%8]
      const door=key%5<2?'garageHood':key%5===2?'garage':'garagePlain'
      const x=a+c*t+s*sign*.07,z=b+s*t-c*sign*.07
      district.put(door,x,terrainHeight(x,z)+.03,z,-angle+(sign<0?Math.PI:0),w,H,1,paint)
     }
    }
    continue
   }
   let stack=null,longest=0
   for(let j=0;j<pts.length;j++){
    const a=pts[j],b=pts[(j+1)%pts.length],l=a.distanceTo(b)
    if(l>pts[longest].distanceTo(pts[(longest+1)%pts.length]))longest=j
   }
   for(let j=0;j<pts.length;j++){
    const {x:a,y:b}=pts[j],{x:u,y:v}=pts[(j+1)%pts.length],l=Math.hypot(u-a,v-b)
    if(l<.05)continue
    const c=(u-a)/l,s=(v-b)/l,sign=Math.sign(area),angle=Math.atan2(s,c)
    const panel=(low,high,col,count=0)=>quad([a,low,b],[u,low,v],[u,high,v],[a,high,b],col,count,n)
    panel(Math.min(base-1,terrainHeight(a,b)-.32,terrainHeight(u,v)-.32),base+.29,skirt)
    if(bespoke?.includes(j)){panel(base+.29,roof+.35,tone);continue}
    const clearSpan=!entries||((lowrise[id]?.[j]||prospect[id]?.[j])&&!entries.includes(j)&&!entries.includes((j+1)%pts.length))
    if(!bespoke&&clearSpan&&district.frontage(id,use,n,h,base,j,front>=0?front:longest,a,b,c,s,l,sign)){
     panel(base+.29,roof+.35,id===283851620?'#cebf9e':tone)
     continue
    }
    // A mapped entrance is a vertex shared by two nearly collinear edges.
    // Leave solid masonry beside the jambs on both edges.
    const mapped=entries?.includes(j)
    const inset=mapped?Math.min(l,1.22):0
    const end=entries?.includes((j+1)%pts.length)?Math.max(inset,l-1.22):l
    const span=end-inset
    const count=Math.max(1,Math.round(span/pitch))
    const windows=span>2.65&&k!==4
    if(windows)for(let v=0;v<6;v++){
     bayData.push(span/count,(h-.29)/n,style)
     openings.push(windowWidth,windowHeight)
    }
    if(windows&&(inset||end<l)){
     const section=(left,right,repeat)=>{
      if(right<=left)return
      const pt=(t,y)=>[a+t*c,y,b+t*s]
      quad(pt(left,base+.29),pt(right,base+.29),pt(right,roof),pt(left,roof),tone,repeat,n)
     }
     section(0,inset,0);section(inset,end,count);section(end,l,0)
    }else panel(base+.29,roof,tone,windows?count:0)
    panel(roof,roof+.35,cap)
    const local=(t,y,off,w,H,d,col)=>box(a+c*t+s*sign*off,base+y,b+s*t-c*sign*off,w,H,d,angle,col)
    if(l>4)local(l/2,h-.08,0,l+.08,.22,.38,'#d7cfc0')
    const entry=front>=0?front:longest
    const facing=-angle+(sign<0?Math.PI:0)
    if((home||k===1)&&l>5&&!mapped&&!bespoke){
     district.put('drain',a+c*.33+s*sign*.15,base+h/2,b+s*.33-c*sign*.15,facing,1,h)
     if(home&&j===longest&&id%4!==0){
      stack=[a+c*l*.35-s*sign*1.6,b+s*l*.35+c*sign*1.6,facing]
     }
    }
    if(home&&windows&&j===entry&&!entries&&n===1&&!bespoke){
     const bay=l/count
     for(let q=0;q<count;q++){
      const t=bay*(q+.5),X=a+c*t+s*sign*.09,Z=b+s*t-c*sign*.09
      if(q!==Math.floor(count*.5)){
       const frameHeight=(h-.29)*(windowHeight+.054)/.588
       district.put(trim?['stepTrim','blueTrim','oakTrim'][trim[1]]:'casing',X,base+.29+.53*(h-.29-frameHeight),Z,facing,bay*(windowWidth+.03)/.638,frameHeight)
      }else if(!trim&&id%3!==0&&bay>=2.64&&h>3.1){
       district.put('porch',X,base,Z,facing)
      }
     }
    }
    if(mapped||(!entries&&l>2.9&&(j===entry||k===1&&l>20))){
     const bay=l/count,t=mapped?0:(Math.floor(count*.5)+.5)*bay
     const offset=mapped?terrainHeight(a+s*sign*.9,b-c*sign*.9)-base:0
     const door=(x,y,...rest)=>local(x,y+offset,...rest)
     // Cover the complete ground-floor window bay before fitting a doorway.
     if(!mapped)door(t,.24,.021,Math.max(1.94,bay*.74),(h-.29)/n+.05,.06,tone)
     if(mapped){
      door(t,-.28,.6,2.32,.32,1.33,'#777368')
      if(k===1)for(let f=1;f<n;f++){
       const y=(h-.29)*f/n+.8
       local(t,y,.05,1.42,1.51,.13,'#c7c4b8')
       local(t,y+.1,.13,1.22,1.3,.04,'#485c67')
       local(t,y+.1,.16,.06,1.3,.045,'#ece8db')
       local(t,y,.16,1.56,.075,.29,'#827e77')
      }
     }
     if(trim&&home&&!mapped){
      district.put('sbDoor'+trim[0],a+c*t,base,b+s*t,facing,Math.min(1,bay/2.61))
      continue
     }
     door(t,0,.13,1.85,2.53,.28,'#393e40')
     door(t,2.54,.59,2.65,.18,1.48,'#676661')
     door(t,.03,.62,2.33,.14,1.35,'#908b80')
     if(home){
      door(t,.16,.29,1.12,2.25,.09,'#644936')
      door(t,1.39,.35,.82,.77,.038,'#384a52')
      door(t,.97,.4,.055,.23,.055,'#bba47b')
      door(t,.34,.35,.8,.71,.04,'#513a30')
     }
     if(mapped&&k===1){
      // Painted steel leaves, intercom and offset vertical pull.
      const steel=['#424c50','#474341','#3c5a51'][id%3]
      door(t,.17,.29,1.64,2.24,.07,steel)
      door(t+.31,.18,.34,.036,2.2,.06,'#242b2b')
      door(t+.16,.93,.4,.052,.56,.11,'#abb1ac')
      door(t+.57,1.24,.36,.19,.33,.06,'#232a2f')
      for(let i=0;i<4;i++)door(t+.57,1.27+.048*i,.399,.1,.015,.02,'#adb1ac')
      for(const d of [-1,1])door(t+d*1.04,.17,.16,.22,2.4,.49,'#b6ad98')
      door(t,2.42,.78,.62,.11,.24,'#ede7cd')
      door(t,2.52,1.32,2.7,.23,.09,steel)
     }else if(mapped&&lobby(k,plan)){
      // Glazed lobby with framed side lights under a wider canopy.
      const trim=use==='school'?'#d8ceb7':use==='hospital'?'#c2d6d3':'#485862'
      door(t,.17,.31,2.35,2.32,.11,trim)
      for(const d of [-1,1]){
       door(t+d*.41,.31,.38,.72,2.04,.047,'#415963')
       door(t+d*1,.31,.38,.24,2.04,.047,'#3a505b')
       door(t+d*.13,.95,.46,.046,.68,.11,'#c8c0ab')
       door(t+d*supportOffset,.02,supportDepth,.11,2.72,.11,trim)
      }
      door(t,.98,.437,2.39,.075,.05,trim)
      door(t,2.73,.95,3.55,.16,2.05,trim)
      door(t,2.53,1.93,3.58,.27,.12,'#8e9490')
     }else if(mapped||k===1||k===2){
      const paint=['#465353','#53534d','#514540','#364656'][id%4]
      door(t,.18,.278,1.54,2.23,.047,paint)
      for(const d of [-1,1]){
       door(t+.37*d,1.21,.31,.613,1.08,.031,'#283840')
       door(t+.37*d,.31,.31,.613,.78,.031,'#393c3a')
       door(t+.845*d,.16,.29,.097,2.36,.096,'#b1aaa0')
       door(t+.071*d,.97,.368,.035,.42,.072,'#b9b3a5')
      }
      door(t-.98,1.23,.17,.157,.29,.14,'#32383a')
      door(t,2.457,.74,.56,.076,.24,'#ede6d3')
      door(t,.17,.68,1.44,.024,.63,'#43413d')
      door(t,2.49,1.324,2.68,.22,.059,paint)
     }
    }
    if(k===1&&span>9)for(let m=id%3;m<count;m+=4){
     const t=inset+(m+.5)*span/count
     for(let f=1;f<n;f++){
      const y=h*f/n,seed=(id+m*107+f*37)%101
      const frame=seed%5===1?'#795d48':seed%4?'#e1dfd4':'#545a59'
      local(t,y,.53,2.94,.13,1.17,'#89857c')
      local(t,y+.11,1.05,2.8,.95,.12,['#b6b1a2','#91a7ac','#c3bbb2','#857e76'][seed%4])
      local(t,y+1.04,1.06,2.89,.063,.17,'#525755')
      for(const side of [-1,1])local(t+side*1.35,y+.1,.52,.11,.93,1.02,'#a8a397')
      if(seed%5<3){
       const H=h/n-1.23
       local(t,y+1.1,.54,2.7,H,1.02,seed%2?'#576d76':'#465459')
       const glassPoint=(d,r)=>[a+c*(t+d)+s*sign*1.056,base+y+1.1+r,b+s*(t+d)-c*sign*1.056]
       quad(glassPoint(-1.35,0),glassPoint(1.35,0),glassPoint(1.35,H),glassPoint(-1.35,H),'#ffffff',1,1)
       for(let v=0;v<6;v++){bayData.push(2.7,H,-1);openings.push(0,0)}
       for(let j=-2;j<=2;j++)local(t+j*.674,y+1.07,1.061,.06,H+.06,.075,frame)
       local(t,y+1.1+H*.73,1.06,2.76,.05,.07,frame)
       local(t,y+1.1+H, .56,2.92,.1,1.18,'#74736d')
      }else{
       for(const side of [-1,1])local(t+side*1.35,y+1.04,.535,.059,.059,1.07,'#525755')
       for(let j=-2;j<=2;j++)local(t+j*.654,y+.13,1.117,.034,.91,.032,'#656963')
      }
     }
    }
   }
   if(stack){
    const [x,z,rotation]=stack,support=roofSupport(x,z,rotation)
    neighbourhoodRoof(plan,pts,roof+.35,cap,tone,(a,b,c,d,color)=>{
     quad(a,b,c,d,color)
     support.face(a,b,c)
     if(c!==d)support.face(a,c,d)
    },roofType,slope)
    const top=support.level()
    if(top!==null)district.put('chimney',x,top,z,rotation)
   }else neighbourhoodRoof(plan,pts,roof+.35,cap,tone,quad,roofType,slope)
  }
  for(const [,name,u,v,a] of cell.furniture||[]){
   if(name==='shelter')district.put(name,u,terrainHeight(u,v),v,a)
   else fixture(name==='streetLight'?'lamp':name,u,v,a)
  }
  gardenWalls(cell,district)
  for(const [x,z,a] of cell.wheels||[])district.put("wheelStop",x,terrainHeight(x,z),z,a)
  for(const [name,x,z,a,d] of cell.sports||[])district.put(name,x,terrainHeight(x,z),z,a,1,1,d)
  for(const [name,x,z,a,d] of cell.play||[])district.put(name,x,terrainHeight(x,z),z,a,1,1,d)
  district.finish()
  // Reuse the tile's existing prop buffer and release it with the tile.
  function fixture(name,u,v,angle){
   const [vertices,groups]=cityKit[name]||districtKit[name],c=Math.cos(angle),s=Math.sin(angle)
   const level=terrainHeight(u,v)
   for(const [hex,indices] of Object.entries(groups)){
    color.set(hex)
    for(const index of indices){
     const i=index*3,a=vertices[i],b=vertices[i+2]
     props.push(u+c*a+s*b,level+vertices[i+1],v-s*a+c*b)
     tints.push(color.r,color.g,color.b)
    }
   }
  }
  for(const [u,v,a,name] of cell.stops){
   fixture('bus',u,v,a)
   if(name)fixture('stopPlate',u,v,a)
  }
  stopLabels(group,cell.stops)
  const placed=[]
  for(const [u,v,a] of cell.lamps){
   const i=4*(Math.floor((u-x)*2.56)+512*Math.floor((v-z)*2.56))
   if(pixels[i]<150||pixels[i+1]>pixels[i]||insideWall(u,v))continue
   if(underCanopy(cell,u,v))continue
   if(cell.furniture?.some(([,,X,Z])=>Math.hypot(X-u,Z-v)<2.8))continue
   if(placed.some(([X,Z])=>Math.hypot(X-u,Z-v)<14))continue
   if(cell.stops.some(([X,Z])=>Math.hypot(X-u,Z-v)<3))continue
   fixture('lamp',u,v,a)
   placed.push([u,v])
  }
  for(const [buf,tint,mat] of [[walls,colors,facade],[props,tints,neutral]])if(buf.length){
   const geo=new T.BufferGeometry()
   geo.setAttribute('position',new T.Float32BufferAttribute(buf,3))
   geo.setAttribute('color',new T.Float32BufferAttribute(tint,3))
   if(buf===walls)geo.setAttribute('uv',new T.Float32BufferAttribute(uv,2)).setAttribute('bayData',new T.Float32BufferAttribute(bayData,3)).setAttribute('opening',new T.Float32BufferAttribute(openings,2))
   geo.computeVertexNormals();geo.computeBoundingSphere()
   const mesh=new T.Mesh(geo,mat);mesh.castShadow=mesh.receiveShadow=true;group.add(mesh)
  }
  let seed=1+Math.abs(x*137+z*791)
  const rand=()=>((seed=seed*16807%2147483647)/2147483647)
  const species=Math.abs(x/200*7+z/200*13)%5
  const [treeBark,treeLeaves]=streetTrees[species===4?2:species%2]
  const trees=[]
  // Approximate courtyard trees visible in the SETAM view of No. 64.
  if(cell.houses.some(([id])=>id===128911417)){
   for(const [X,Z,size] of [[4426,1561,.77],[4427,1572,.63]]){
    placement.position.set(X,terrainHeight(X,Z),Z)
    placement.rotation.set(0,Z,0)
    placement.scale.setScalar(size);placement.updateMatrix()
    trees.push(placement.matrix.clone())
   }
  }
  for(const [id,X,Z] of cell.mappedTrees||[]){
   placement.position.set(X,terrainHeight(X,Z),Z)
   placement.rotation.set(0,id%101*.062,0)
   placement.scale.setScalar(.79+id%31*.014);placement.updateMatrix()
   trees.push(placement.matrix.clone())
  }
  for(let j=0;j<125;j++){
   const u=rand(),v=rand(),i=4*(Math.floor(u*512)+512*Math.floor(v*512))
   if(pixels[i+1]<=pixels[i]||pixels[i+2]>=pixels[i+1])continue
   const X=x+200*u,Z=z+200*v
   if(insideWall(X,Z)||X<1030&&X>=1000&&Z>204&&Z<249&&dynCourtHeight(X,Z)!=null)continue
   placement.position.set(X,terrainHeight(X,Z),Z);placement.rotation.set(0,rand()*6.28,0)
   placement.scale.setScalar(.54+rand()*.63);placement.updateMatrix()
   if(cell.courts?.some(([cx,cz,a,l,w])=>{
    const dx=X-cx,dz=Z-cz,c=Math.cos(a),s=Math.sin(a)
    return Math.abs(dx*c-dz*s)<l/2+2&&Math.abs(dx*s+dz*c)<w/2+2
   }))continue
   if(cell.mappedTrees?.some(([,u,v])=>Math.hypot(X-u,Z-v)<3.15))continue
   if(X>700&&X<725&&Z>=1000&&Z<1082&&millHeight(X,Z)!==null)continue
   if(underCanopy(cell,X,Z))continue
   if(cell.furniture?.some(([,,u,v])=>Math.hypot(X-u,Z-v)<2.57))continue
   if(districtSurvey.markers.some(([,u,v,name])=>Math.hypot(u-X,v-Z)<(name==='plane'?17:5)))continue
   if(Math.hypot(X-4564,Z-1324)<11||Math.hypot(X+2347,Z+1393)<7)continue
   trees.push(placement.matrix.clone())
   // Bake the root shadow into the grass mask before the first GPU upload.
   // Preserve the grass classification and the original placement samples.
   const radius=3.1*placement.scale.x
   const shade=ctx.createRadialGradient(X,Z,.13,X,Z,radius)
   shade.addColorStop(0,'#303f1c')
   shade.addColorStop(.38,'#48582cad')
   shade.addColorStop(1,'#66764400')
   ctx.fillStyle=shade
   ctx.fillRect(X-radius,Z-radius,2*radius,2*radius)
  }
  if(trees.length)for(const [geo,mat] of [[treeBark,bark],[treeLeaves,leaves.mat]]){
   const mesh=new T.InstancedMesh(geo,mat,trees.length)
   trees.forEach((m,i)=>{
    mesh.setMatrixAt(i,m)
    const tone=Math.sin(m.elements[12]*17+m.elements[14])
    mesh.setColorAt(i,color.setRGB(.91+.19*tone,1+.11*tone,.82-.08*tone))
   })
   mesh.receiveShadow=true
   if(mat===leaves.mat)mesh.customDepthMaterial=leaves.depth
   group.add(mesh)
  }
  world.add(group)
  const facades=group.children.filter(m=>m.userData.facades)
  let far=false
  return {group,detail(distance){
   const next=distance>(far?302:334)
   if(far===next)return
   far=next
   for(const mesh of facades){
    mesh.geometry=mesh.userData.facades[Number(far)]
    mesh.castShadow=!far
   }
  },dispose(){
   world.remove(group);material.dispose();tex.dispose()
   for(const m of group.children)if(m.isInstancedMesh)m.dispose();else{
    m.geometry.dispose()
    if(m.userData.districtSign){
     m.material.map.dispose();m.material.dispose()
    }
   }
  }}
 }
 const loaded=new Map()
 let lastX=Infinity,lastZ=Infinity
 function update(x,z){
  if(Math.abs(x-lastX)+Math.abs(z-lastZ)<18)return
  lastX=x;lastZ=z
  for(const [c,asset] of loaded){
   const dist=Math.hypot(x-c.x-100,z-c.z-100)
   if(dist>535){asset.dispose();loaded.delete(c)}
   else {asset.group.visible=dist<453;asset.detail(dist)}
  }
  for(let i=Math.floor(x/200)-3;i<=Math.floor(x/200)+3;i++)
   for(let j=Math.floor(z/200)-3;j<=Math.floor(z/200)+3;j++){
    const c=cells.get(key(i,j))
    if(!c||loaded.has(c))continue
    const dist=Math.hypot(x-c.x-100,z-c.z-100)
    if(dist<453){
     const asset=make(c)
     asset.detail(dist)
     loaded.set(c,asset)
    }
   }
 }
 function sidewalk(x,z){
  const cell=at(x,z)
  if(!cell||inside(x,z))return false
  let paved=false
  for(const [path,width,foot] of cell.roads){
   if(foot)continue
   g.lineWidth=width+.8
   if(g.isPointInStroke(path,x,z))return false
   g.lineWidth=width+(width>5?4.6:1.55)
   if(g.isPointInStroke(path,x,z))paved=true
  }
  return paved
 }
 return {sidewalk,height,covered,passable,starts,labels,districts,atlas,update,loaded}
}
