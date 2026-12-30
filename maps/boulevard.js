// Street elevations from the telecom leasing sheet and the university hall photo series.
// Field dimensions and rear elevations are estimates.
function boulevardPane(b,t,off,y,w,h,frame,bars,glass='#49606b'){
 b(t,off+.049,y,w+.21,h+.19,.12,'#504e48')
 b(t,off+.13,y,w,h,.076,glass)
 for(let j=0;j<=bars;j++)b(t+w*(j/bars-.5),off+.19,y,.072,h+.08,.075,frame)
 for(const v of [-.5,.5,.21])b(t,off+.19,y+h*v,w+.095,.073,.072,frame)
 b(t,off+.19,y-h/2-.084,w+.31,.105,.36,'#c5bfaf')
}
function instituteHall(edges,levels){
 const h=levels.at(-1),brick='#c69879',metal='#514d47',frame='#ede6d9'
 for(const e of edges){
  const {boxAt:b,l}=e,m=l/2
  b(m,.12,.43,l,.86,.27,'#817568')
  if(l<20){
   b(m,.08,h+1.54,l+.1,3.21,.36,brick)
   b(m,.08,h+3.18,l+.29,.12,.53,metal)
   continue
  }
  const front=e.dz<0
  b(m,.38,h-.05,l,.25,.92,metal)
  // Two metal slopes meet on a ridge parallel to the street.
  const [x,z]=e.at(m,-4.04)
  const roof=new T.BoxGeometry(l-.16,.16,9.79)
  roof.rotateX(-.275)
  batch(roof,'#a73535',x,h+1.57,z,e.A)
  for(let i=1;i<53;i++){
   const p=e.at(i,-4.04),seam=new T.BoxGeometry(.046,.068,9.79)
   seam.rotateX(-.275);batch(seam,'#852e2d',p[0],h+1.67,p[1],e.A)
  }
  b(m,.24,(h+2.87)/2,11.02,h+2.87,.55,brick)
  b(m,.26,h+2.91,11.2,.12,.68,metal)
  for(const s of [-1,1]){
   for(let j=0;j<6;j++){
    const t=m+s*(7.63+j*3.4)
    for(let k=0;k<3;k++)boulevardPane(b,t,0,levels[k+1]-1.46,1.94,1.76,frame,3)
   }
   for(let k=0;k<3;k++)boulevardPane(b,m+s*3.51,.52,levels[k+1]-1.46,1.94,1.76,frame,3)
   b(m+s*5.79,.32,h*.5,.135,h,.16,'#685448')
  }
  for(const k of [1,2]){
   const y=levels[k]
   boulevardPane(b,m,.52,y+1.39,1.93,2.65,frame,3)
   if(front&&k===1)continue
   b(m,1.22,y,4.46,.23,1.94,'#938879')
   b(m,2.13,y+1.04,4.42,.09,.09,metal)
   for(let j=-12;j<=12;j++)b(m+j*.18,2.13,y+.55,.043,.96,.045,metal)
   for(const s of [-1,1])b(m+s*2.15,1.32,y+1.04,.073,.08,1.65,metal)
  }
  b(m,1.1,2.38,5.2,3.95,1.38,'#b38973')
  b(m,1.84,2.35,1.58,2.74,.15,'#543f35')
  b(m+.5,1.96,2.29,.058,.52,.11,'#b5a68e')
  squareSteps(e,m,5.96,4.05,6,.16)
  if(front){
   const arc=new T.Shape()
   arc.absarc(0,0,3.62,.79,Math.PI-.79,false)
   arc.absarc(0,0,3.47,Math.PI-.79,.79,true)
   arc.closePath()
   const canopy=new T.ExtrudeGeometry(arc,{depth:2.55,bevelEnabled:false,curveSegments:18})
   const [cx,cz]=e.at(m,2.91)
   batch(canopy,frame,cx,1.65,cz,e.A)
   for(const t of [4.1,13.7,37.5,46.6]){
    const [x,z]=e.at(t,5.25)
    if(free(x,z))plantTree(x,z,0,7.8+1.23*Math.sin(t),t)
   }
  }
 }
}
function exchangeHouse(edges,levels){
 const h=levels.at(-1),trim='#e7e5df',aluminium='#a6aaa6'
 for(const e of edges){
  const {boxAt:b,l}=e,m=l/2
  b(m,.13,.43,l,.86,.28,'#80766b')
  b(m,.17,h+.34,l+.08,.64,.38,trim)
  b(m,.18,h+.71,l+.16,.13,.49,'#585c59')
  if(l<8)continue
  const main=e.dz>.94&&l>19
  const n=Math.round(l/3.36),w=l/n
  for(let i=0;i<n;i++){
   const t=w*(i+.5)
   for(let k=0;k<5;k++){
    if(main&&!k)continue
    const y=levels[k+1]-1.58
    b(t,.06,y,w,2.47,.16,'#928e83')
    boulevardPane(b,t,.15,y,w-.71,1.98,aluminium,3)
   }
   b(t-w*.5,.31,h/2,.38,h,.65,trim)
  }
  if(e.dz>.9){
   for(let i=0;i<n;i++){
    const t=(i+.5)*w
    b(t,.66,h*.5,.22,h,.6,'#dad8cd')
   }
  }
  if(!main)continue
  b(m,.62,2.1,l-.64,4.21,.61,'#444a4a')
  for(let i=0;i<14;i++)boulevardPane(b,(i+.5)*l/14,.96,1.88,l/14-.18,3.33,aluminium,1)
  b(m,2.63,4.28,l+.45,.62,5.55,'#8e887a')
  b(m,5.39,4.36,l+.49,.43,.16,trim)
  for(const s of [-1,1])for(const offset of [3.58,8.73]){
   const t=m+s*offset
   b(t,4.6,2,.61,4.03,.72,'#bdb4a5')
   const p=e.at(t,4.6)
   parkFrame(...p,e.A).solid(0,0,.61,.72)
  }
  const [x,z]=e.at(m,5.52)
  letters('УКРТЕЛЕКОМ',6.3,.55,'#344e67',x,4.34,z,e.A+Math.PI)
 }
}

// No. 68/8. The south elevation follows the frontal listing photo.
// Side window spacing and the back of the parapet are reconstructed.
function ornateCorner(edges,h,roof){
 const cream='#f1ebdc',sand='#d9b786',clay='#a45743',slate='#505456',glass='#35464e'
 pitchedRoof(108637079,h,roof,edges)
 for(const e of edges){
  const {boxAt:b,l}=e,m=l/2,front=e.dx<-.9,side=e.dz<-.9
  function put(g,t,d,y,c){
   const [x,z]=e.at(t,d)
   batch(g,c,x,y,z,e.A)
  }
  function round(t,d,y,r,w,c){
   put(new T.TorusGeometry(r,w,6,36),t,d,y,c)
  }
  function curve(path,d,c,r){
   const points=path.map(([t,y])=>new T.Vector3(t,y,0))
   put(new T.TubeGeometry(new T.CatmullRomCurve3(points),24,r,6,false),0,d,0,c)
  }
  b(m,.08,.42,l,.84,.21,slate)
  for(const [y,w] of [[.93,.19],[5.3,.16],[h-1.11,.12],[h-.19,.28],[h+.13,.21]])
   b(m,.19,y,l+.34,w,.49,cream)
  for(const t of front?[.4,m-3.13,m+3.13,l-.4]:[.4,l-.4]){
   b(t,.18,h/2,.67,h,.43,cream)
   b(t,.41,5,.54,.88,.13,sand)
   b(t,.18,h+.65,.57,1.31,.53,clay)
   b(t,.18,h+1.29,.43,.28,.4,clay)
  }
  const axes=front?[-8.37,-6.17,-3.97,3.97,6.17,8.37].map(a=>m+a):
   Array.from({length:8},(_,j)=>l*(j+.5)/8)
  for(const t of axes){
   for(const y of [2.98,7.67]){
    if(side&&y<4&&t===axes[4]){
     boulevardPane(b,t,0,1.92,1.92,3.48,cream,2)
     continue
    }
    const w=front?1.27:1.43
    boulevardPane(b,t,.06,y,w,2.38,cream,3)
    for(const s of [-1,1])b(t+s*(w/2+.102),.24,y,.13,2.53,.16,cream)
    if(!front&&!side)continue
    curve([[t-.84,y+1.1],[t-.67,y+1.37],[t,y+1.51],[t+.67,y+1.37],[t+.84,y+1.1]],.25,cream,.103)
    for(let i=0;i<4;i++)b(t,.18,y-1.36-i*.13,1.74-.32*i,.14,.29,cream)
    if(y>4)round(t,.32,y-1.74,.19,.05,clay)
   }
  }
  if(!front&&!side)continue
  for(let i=0;i<Math.floor(l/.78);i++){
   const t=.52+i*.78
   b(t,.27,h-.65,.18,.79,.27,cream)
   b(t,.31,h-.4,.31,.25,.36,cream)
   b(t,.25,h+.6,.04,.62,.045,slate)
  }
  b(m,.25,h+.87,l,.06,.062,slate)
  if(!front)continue
  b(m,.23,5.08,5.92,.66,.54,cream)
  b(m,.23,2.61,5.55,3.86,.52,cream)
  boulevardPane(b,m,.51,2.98,3.28,3.46,cream,4)
  for(const s of [-1,1])b(m+.84*s,.76,1.94,1.38,1.65,.11,cream)
  squareSteps(e,m,5.65,2.88,6,.17)
  put(new T.CircleGeometry(1.19,40).rotateY(Math.PI),m,.21,7.66,glass)
  round(m,.28,7.66,1.25,.148,cream)
  round(m,.26,7.66,1.49,.044,cream)
  for(const i of [-1,0,1])b(m+i*.62,.29,7.66,.064,i?2.02:2.33,.07,cream)
  const crest=[[-2.95,0],[-2.8,.89],[-1.95,1.34],[-.83,1.52],[0,2.25],[.83,1.52],[1.95,1.34],[2.8,.89],[2.95,0]]
  const path=new T.Shape(crest.map(([x,y])=>new T.Vector2(x,y)))
  put(new T.ExtrudeGeometry(path,{depth:.38,bevelEnabled:false}),m,.32,h,sand)
  curve(crest.map(([x,y])=>[m+x,y+h]),.4,cream,.119)
  for(const s of [-1,1]){
   const fan=new T.Shape([new T.Vector2(0,0),new T.Vector2(s*1.14,0),new T.Vector2(s*.6,1.19)])
   put(new T.ExtrudeGeometry(fan,{depth:.055,bevelEnabled:false}),m,.42,h+.09,glass)
   curve([[m+s*1.26,h],[m+s*.61,h+1.26],[m,h+.1]],.5,cream,.082)
   curve([[m+s*1.23,h+.1],[m+s*1.89,h+.97],[m+s*2.85,h+.8]],.43,cream,.081)
  }
  round(m,.46,h+1.72,.24,.082,cream)
 }
}

// Holubyna 11. The four-storey bay follows the factory courtyard photograph.
// The lower volumes and the neighbouring corner block are inferred from the roofs.
function breadWorks(id,edges,levels){
 if(id===132197980)holubynaRoofs(levels[2])
 const works=id===132197979,trim='#d9d4c7',metal='#5b5f61',base='#64615c'
 for(const [index,e] of edges.entries()){
  const {boxAt:b,l}=e,high=works&&index>=13&&index<=15
  const floors=high?4:2,h=levels[floors],n=Math.max(1,Math.round(l/(works?5.95:3.74))),w=l/n
  b(l/2,.095,.47,l,.94,.23,base)
  b(l/2,.11,h+.16,l+.24,.42,.33,metal)
  if(l<3.8)continue
  if(high&&index===15){
   const t=l/2
   for(const s of [-1,1]){
    for(let k=1;k<4;k++)boulevardPane(b,t+s*l*.29,0,levels[k]+2.02,6.12,2.77,'#8c8a83',5)
    b(t+s*l*.47,.11,h/2,.46,h,.31,trim)
   }
   for(let j=0;j<6;j++)boulevardPane(b,t,.05,4.93+j*1.95,1.9,1.14,metal,1)
   b(t,.95,3.98,l,.21,2.14,metal)
  }
  for(let i=0;i<n;i++){
   const t=w*(i+.5)
   const delivery=works&&(index===15||index===0)&&i%3===1
   const door=!works&&(index===11||index===8)&&i===Math.floor(n/2)
   if(delivery){
    b(t,.12,1.86,4.46,3.72,.23,base)
    for(let j=0;j<16;j++)b(t,.29,.12+j*.21,4.11,.19,.12,'#617c83')
    b(t,.99,3.78,4.95,.19,2.14,metal)
   }else if(door){
    b(t,.12,1.4,2.18,2.74,.19,metal)
    for(const s of [-1,1]){
     b(t+s*.51,.23,1.39,.99,2.59,.094,'#475859')
     boulevardPane(b,t+s*.51,.24,1.89,.74,1.03,trim,1)
     b(t+s*.13,.36,1.16,.06,.36,.15,trim)
    }
    b(t,.76,3.03,3.53,.14,1.58,metal)
    b(t,.65,.065,2.64,.15,1.43,base)
   }else boulevardPane(b,t,.05,works?2.45:1.9,w*(works?.69:.52),works?1.54:1.73,metal,works?4:3)
   if(index!==15)for(let k=1;k<floors;k++)
    boulevardPane(b,t,.04,levels[k]+1.93,w*(works?.72:.51),works?2.41:1.88,'#847f75',works?4:2)
   if(!works||!high)b(i*w+.13,.14,h/2,.27,h,.33,trim)
  }
  if(l>15){
   for(const t of [.45,l-.45]){
    const [x,z]=e.at(t,.37)
    batch(new T.CylinderGeometry(.076,.092,h,8),metal,x,h*.5,z)
   }
   if(!high)b(l/2,.13,levels[1],l,.17,.41,trim)
   if(works)for(let t=6;t<l;t+=12){
    b(t,-2.14,h+.76,1.62,1.13,1.18,metal)
    b(t,-2.14,h+1.36,1.84,.12,1.36,base)
   }
  }
 }
 if(works){
  const [x,z]=edges[15].at(0,0),[u,v]=edges[13].at(edges[13].l,0)
  const l=Math.hypot(u-x,v-z)
  batch(new T.BoxGeometry(l,.42,.35),metal,(x+u)/2,levels[4]+.16,(z+v)/2,-Math.atan2(v-z,u-x))
 }
}
function pekarskaShops(id,edges,h,roof){
 const curved=id===288074895,shop=id===288074905
 const trim=curved?'#e7e5df':'#ded1ba',metal='#474a4a'
 pitchedRoof(id,h,roof,edges)
 for(const [i,e] of edges.entries()){
  const {boxAt:b,l}=e
  const street=curved?i!==7:shop?i===2||i===3:i===1
  const n=Math.max(1,Math.round(l/3.45)),w=l/n
  b(l/2,.11,.24,l,.48,.27,'#6d665e')
  b(l/2,.16,h+.18,l+.24,.31,.43,metal)
  if(curved){
   b(l/2,.24,3.49,l+.14,.29,.59,trim)
   b(l/2,.18,h+.46,l+.16,.39,.39,trim)
  }
  for(let j=0;j<n;j++){
   const t=(j+.5)*w
   const door=i===(curved?3:shop?2:1)&&j===Math.floor(n/2)
   boulevardPane(b,t,.045,door?1.38:1.8,w*(street?.82:.57),door?2.64:street?2.21:1.42,metal,street?3:2)
   if(curved)boulevardPane(b,t,.04,5.08,w*.7,1.93,metal,2)
   if(door){
    b(t,.75,2.9,w+.35,.15,1.72,metal)
    b(t,.56,.075,w,.15,1.22,'#8b857e')
   }
   if(street)b(j*w+.12,.17,h*.5,.27,h,.42,trim)
  }
 }
}

// Holubyna 13/19. Separate roof fields in the aerial view. The slopes,
// vents and parapet heights are estimates in local footprint coordinates.
function holubynaRoofs(h){
 const {put,box}=parkFrame(984.02,685.14,-Math.PI/6)
 const base=h+.36
 function ridge(x,z,w,d,r,tone){
  const half=w*.5,run=half+.23,angle=Math.atan2(r,half)
  const section=new T.Shape()
  section.moveTo(-half,0);section.lineTo(half,0);section.lineTo(0,r);section.closePath()
  put(new T.ExtrudeGeometry(section,{depth:d,bevelEnabled:false}),x,base,z-d/2,'#b9b3a5')
  for(const s of [-1,1]){
   const len=run/Math.cos(angle)
   const slab=new T.BoxGeometry(len,.135,d+.32).rotateZ(-s*angle)
   put(slab,x+s*run/2,base+r-run*r/w,z,tone)
   box(x+s*run,base-.11,z,.13,.17,d+.32,'#57595a')
  }
  box(x,base+r+.06,z,.23,.19,d+.36,'#707776')
 }
 ridge(4.6,12.76,9.2,25.52,1.33,'#777978')
 ridge(19.77,34.06,20.98,17.04,2.14,'#45585b')
 for(const [x,w,tone] of [[47.6,7.9,'#767675'],[56.15,9.1,'#878786'],[65.2,8.85,'#696966']])
  ridge(x,45.55,w,16.18,1.03,tone)
 for(const [x,z,w,d] of [[4.58,32,8.88,12.59],[21.21,48.12,17.91,10.81],[36.93,50.31,13.07,6.51]]){
  box(x,base+.05,z,w,.14,d,'#86817b')
  for(const s of [-1,1])box(x+s*(w/2-.09),base+.22,z,.18,.44,d,'#a39c90')
 }
 box(4.35,base+.68,35.04,5.07,1.35,4.35,'#bbb5a8')
 box(4.35,base+1.4,35.04,5.36,.18,4.61,'#555b5e')
 for(let j=0;j<5;j++)box(4.35,base+.43+j*.14,37.25,2.48,.078,.11,'#484e52')
}
