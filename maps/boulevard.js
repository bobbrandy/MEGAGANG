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

// The front and rear stairs are meshes in the Blender site collection.
function ornateCorner(edges){
 const front=edges[1],rear=edges[3]
 Object.assign(cityKit,sotni68Kit)
 for(const name of Object.keys(sotni68Kit))facadePart(name,front.x,0,front.z,front.A)
 squareStairs.push({e:front,centre:front.l/2,width:5.65,d:2.88,n:6,rise:.17,base:pad},
                   {e:rear,centre:10.43,width:3.25,d:2.64,n:6,rise:.17,base:pad})
 const f=parkFrame(rear.x,rear.z,rear.A)
 f.solid(17.02,-1.16,6.04,2.41)
 for(const t of [8.14,12.72])f.solid(t,-1.67,.41,.41)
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

function brigadeEight(id,e){
 const bank=id===287906999,kit=bank?brigade8aKit:brigade8Kit
 Object.assign(cityKit,kit)
 for(const name of Object.keys(kit))facadePart(name,e.x,0,e.z,e.A)
 squareStairs.push({e,centre:e.l/2,width:bank?5.1:3.08,d:bank?3.61:2.4,n:4,rise:.14,base:pad})
 if(!bank)return
 const [x,z]=e.at(e.l/2,2.184)
 letters('ПУМБ',2.36,.91,'#af2533',x,4.01,z,e.A+Math.PI)
 displayedBusinesses.push(['ПУМБ',x,z])
 const f=parkFrame(e.x,e.z,e.A)
 for(const s of [-1,1])f.solid(e.l/2+s*2.38,-2.27,.086,2.58)
 const stop=parkFrame(359.7,49.5,e.A)
 for(const k of [-1.5,-.5,.5,1.5])stop.solid(k*3.16,0,.77,1.06)
 for(const k of [-1,0,1])stop.solid(k*3.16,.34,2.57,.66)
}

function brigadeRow(id,edges){
 const corner=id===284135121,bank=id===284139288
 const e=edges[corner?3:2],w=e.l,f=parkFrame(e.x,e.z,e.A)
 for(const [t,h] of corner?[[8,7.7],[27,9.3]]:bank?[]:[[3,8.7],[15,7.9]])plantTree(...e.at(t,3.98),0,h,t)
 const kit=corner?row70Kit:bank?row27Kit:row27aKit
 Object.assign(cityKit,kit)
 for(const name of Object.keys(kit))facadePart(name,e.x,0,e.z,e.A)
 for(const centre of corner?[12.94]:bank?[2.65,w-2.65]:[w/2]){
  const n=bank&&centre>w/2?5:2
  squareStairs.push({e,centre,width:3.48,d:corner?1.34:2.67,n,rise:.3/n,base:pad})
  if(!corner)for(const s of [-1,1])f.solid(centre+s*1.55,-1.84,.26,.26)
 }
 if(corner){
  const [x,z]=e.at(15.1,.46)
  letters('СВІТ ВЗУТТЯ     ОБУFF',8.5,.57,'#392b2c',x,3.54,z,e.A+Math.PI)
  displayedBusinesses.push(['Світ взуття ОБУFF',x,z])
  const side=edges[4]
  parkFrame(side.x,side.z,side.A).solid(side.l-2.07,-1.1,3.94,2.2)
  f.solid(5,-2.47,8,.73)
  f.solid(31,-2.47,20,.73)
 }else if(bank)f.solid(6.3,-2.94,3.4,.21)
 else for(const [a,b] of [[0,7],[11,w]])f.solid((a+b)/2,-2.94,b-a,.21)
}

function sotni72(e){
 Object.assign(cityKit,sotni72Kit)
 for(const name of Object.keys(sotni72Kit))facadePart(name,e.x,0,e.z,e.A)
 squareStairs.push({e,centre:6.72,width:2.73,d:1.55,n:1,rise:.125,base:pad})
 const f=parkFrame(e.x,e.z,e.A)
 f.solid(-3.895,-.16,7.78,.45)
}

function hetmanCorner(id,e){
 const villa=id===284255050,kit=villa?hetman8Kit:sotni74Kit
 Object.assign(cityKit,kit)
 for(const name of Object.keys(kit))facadePart(name,e.x,0,e.z,e.A)
 squareStairs.push({e,centre:villa?5.94:2.45,width:2.12,d:1.54,n:1,rise:.129,base:pad})
 const f=parkFrame(e.x,e.z,e.A)
 if(villa){
  f.solid(2.02,-5,5.38,.47)
  f.solid(9.805,-5,5.27,.47)
 }else{
  f.solid(-2.93,-3.04,8.14,.16)
  f.solid(10.88,-3.04,14.24,.16)
  f.solid(-7,2.96,.15,12)
 }
}

function hetmanTwelve(e){
 const f=parkFrame(e.x,e.z,e.A),uDoor=6.28
 Object.assign(cityKit,hetman12Kit)
 for(const name of Object.keys(hetman12Kit))facadePart(name,e.x,0,e.z,e.A)
 yardApproaches.push({id:284255053,front:e,uDoor,setback:12.1,walk:8.55})
 squareStairs.push({e,centre:uDoor,width:2.18,d:1.42,n:1,rise:.115,base:pad})
 for(const [a,b] of [[0,uDoor-1.42],[uDoor+1.42,e.l]]){
  f.solid((a+b)/2,-6.37,b-a+.17,.18)
  for(const t of [a+.72,b-.72])bush(...e.at(t,2.4),1.23)
 }
 plantTree(...e.at(2.4,4.64),0,5.84,12)
 g.save();g.scale(3,3);g.beginPath();g.moveTo(...e.at(uDoor,.04));g.lineTo(...e.at(uDoor,8.55))
 g.lineWidth=1.48;g.strokeStyle='#b9ac99';g.stroke();g.restore()
}
function hetmanNorth(id,edges){
 const ten=id===284255048,kit=ten?hetman10Kit:hetman14Kit
 const e=edges[ten?1:2],f=parkFrame(e.x,e.z,e.A)
 Object.assign(cityKit,kit)
 for(const name of Object.keys(kit))facadePart(name,e.x,0,e.z,e.A)
 if(ten){
  f.solid(e.l/2,-2.93,e.l+.13,.16)
  for(const t of [4.1,17.1,22.2])plantTree(...e.at(t,1.98),0,6.45+.7*Math.sin(t),t)
 }else{
  yardApproaches.push({id,front:e,uDoor:10.39,setback:8,walk:5.94})
  f.solid(4.41,-1.85,8.08,1.11)
  for(let k=0;k<8;k++)bush(...e.at(1+k,2.12),1.45+.25*Math.sin(k))
 }
 squareStairs.push({e:ten?edges[3]:e,centre:ten?11.67:10.39,width:ten?2.35:2.44,d:ten?1.36:1.44,n:1,rise:.125,base:pad})
}

function hetmanOdd(id,edges){
 const [edge,setback]=eastHomes[id],front=edges[edge]
 const [kit,uDoor,d]=id===284275894?[hetman7Kit,25.02,4.2]:id===284275892?[hetman9Kit,8.64,2.13]:[hetman11Kit,1.6,3.54]
 Object.assign(cityKit,kit)
 for(const name of Object.keys(kit))facadePart(name,front.x,0,front.z,front.A)
 const f=parkFrame(front.x,front.z,front.A),w=front.l
 yardApproaches.push({id,front,uDoor,setback,walk:setback-3.55})
 squareStairs.push({e:front,centre:uDoor,width:2.24,d:1.52,n:1,rise:.122,base:pad})
 function fence(lo,hi){f.solid((lo+hi)/2,-d,hi-lo+.22,.31)}
 if(id===284275893){
  fence(3.21,w)
  f.solid(w+.42,1.76,.39,10.6)
  for(const s of [-1,1])f.solid(1.6+s*1.41,-1.44,.15,.17)
  for(const t of [4,7.8,11.6])plantTree(...front.at(t,4.58),1,4.12+.31*Math.sin(t),t)
 }else{
  fence(0,uDoor-1.56)
  if(id===284275892)fence(uDoor+1.56,11.44)
  else{
   f.solid(w+.41,1.76,.39,11.92)
   for(let j=0;j<7;j++)bush(...front.at(8+j*1.37,3.77),2.02+.26*Math.cos(j))
  }
 }
}

function hetmanEdge(id,edges){
 const [edge,setback]=eastHomes[id],front=edges[edge]
 const [kit,uDoor]=id===284275891?[hetman13Kit,3.42]:id===431573713?[hetman16Kit,5.67]:[hetman18Kit,7.53]
 Object.assign(cityKit,kit)
 for(const name of Object.keys(kit))facadePart(name,front.x,0,front.z,front.A)
 const f=parkFrame(front.x,front.z,front.A)
 yardApproaches.push({id,front,uDoor,setback,walk:setback-(setback>8?3.55:2.06)})
 squareStairs.push({e:front,centre:uDoor,width:2.13,d:1.42,n:1,rise:.115,base:pad})
 if(id===284275891){
  f.solid(.49,-3.09,3.12,.16)
  f.solid(8.43,-3.09,6.96,.11)
  for(let i=0;i<7;i++)bush(...front.at(5.41+i,3.06),1.69+.18*Math.cos(i))
 }else if(id===431573713)f.solid(2.26,-1.89,4.12,.09)
 else{
  f.solid(3.04,-1.14,6.01,.31)
  f.solid(11.87,-.57,4.85,1.16)
  plantTree(...front.at(3.21,.82),0,5.81,1)
 }
}

function sotni47(e){
 Object.assign(cityKit,sotni47Kit)
 for(const name of Object.keys(sotni47Kit))facadePart(name,e.x,0,e.z,e.A)
 const f=parkFrame(e.x,e.z,e.A)
 for(const [centre,d] of [[1.94,1.54],[27.5,2.91]]){
  squareStairs.push({e,centre,width:2.15,d,n:1,rise:.115,base:pad})
 }
 for(const t of [.31,3.57])f.solid(t,-1.43,.094,.1)
 f.solid(25.71,-.89,5.43,1.8)
 f.solid(14.725,-2.28,22.53,.18)
 f.solid(30.505,-2.28,3.01,.18)
 f.solid(32.44,3.72,.27,12)
 for(const depth of [2.83,6.1])plantTree(...f.at(34.48,depth),0,7.3+depth*.26,depth)
}

function hrodzynsky(id,edges){
 const large=id===284464250,kit=large?gro3Kit:gro8Kit,front=edges[large?3:2]
 const {x,z,A,l}=front,f=parkFrame(x,z,A),uDoor=large?l/2:6.91
 Object.assign(cityKit,kit)
 for(const name of Object.keys(kit))facadePart(name,x,0,z,A)
 if(!large){
  const setback=eastHomes[id][1]
  yardApproaches.push({id,front,uDoor,setback,walk:setback-3.55})
  f.solid(8,-.67,4.9,1.34)
 }
 squareStairs.push({e:front,centre:uDoor,width:2.13,d:large?1.42:2.45,n:1,rise:.115,base:pad})
 for(const [a,b] of [[0,uDoor-1.42],[uDoor+1.42,l]])f.solid((a+b)/2,large?-3.12:-4.12,b-a,.15)
}

function groCottage(id,edges){
 const old=id===284464251,kit=old?gro5Kit:gro12Kit
 const [edge,setback]=eastHomes[id],front=edges[edge],{x,z,A,l}=front
 const uDoor=old?l/2:7.47,f=parkFrame(x,z,A)
 Object.assign(cityKit,kit)
 for(const name of Object.keys(kit))facadePart(name,x,0,z,A)
 yardApproaches.push({id,front,uDoor,setback,walk:setback-(old?2.06:3.55)})
 squareStairs.push({e:front,centre:uDoor,width:2.13,d:1.42,n:1,rise:.115,base:pad})
 if(old){
  f.solid(-3.06,1.58,4.38,5.46)
  for(const [a,b] of [[-.87,uDoor-1.25],[uDoor+1.25,l]])f.solid((a+b)/2,-1.04,b-a,.14)
 }else{
  f.solid(2.51,-2.89,6.76,.39)
  f.solid(-.68,3.57,.39,12.67)
 }
}

function groRow(id,front){
 const high=id===284464253,kit=high?gro7Kit:gro9Kit
 const {x,z,A}=front,uDoor=high?17.4:3.8,setback=eastHomes[id][1]
 Object.assign(cityKit,kit)
 for(const name of Object.keys(kit))facadePart(name,x,0,z,A)
 yardApproaches.push({id,front,uDoor,setback,walk:setback-2.06})
 squareStairs.push({e:front,centre:uDoor,width:2.13,d:1.42,n:1,rise:.115,base:pad})
 const f=parkFrame(x,z,A)
 if(high){
  f.solid(3.99,-1.83,7.88,.41)
  f.solid(11.9,-1.83,7.68,.09)
 }else{
  f.solid(1.04,-1.56,2.24,.1)
  f.solid(11.44,-1.56,12.1,.09)
  f.solid(20.7,-.81,5.76,1.62)
  for(const [t,h,w] of [[6.7,1.53,1.76],[8.18,2.52,2.47],[10.22,1.9,2.07],[13.93,1.25,1.55],[15.39,1.79,1.72]])bush(...front.at(t,.86),h,w)
 }
}

function groBend(id,edges){
 const loft=id===284291885,kit=loft?gro14Kit:gro11Kit
 const [edge,setback]=eastHomes[id],front=edges[edge],{x,z,A,l}=front,uDoor=loft?4.9:8.1
 Object.assign(cityKit,kit)
 for(const name of Object.keys(kit))facadePart(name,x,0,z,A)
 yardApproaches.push({id,front,uDoor,setback,walk:setback-(loft?3.7:2.06)})
 squareStairs.push({e:front,centre:uDoor,width:2.13,d:1.42,n:1,rise:.115,base:pad})
 const f=parkFrame(x,z,A)
 if(loft){
  f.solid(l+1.16,2.36,.1,12)
  for(const t of [0,l])f.solid(t,-3.46,.34,.34)
  for(let i=0;i<7;i++)bush(...front.at(l+1.64,3-i*1.35),1.04+.26*Math.cos(i),1.67)
 }else{
  for(const [a,b] of [[0,uDoor-1.42],[uDoor+1.42,l]])f.solid((a+b)/2,-2.16,b-a,.16)
  for(const t of [4.56,11.12])f.solid(t,-1.16,.08,.08)
  for(const t of [5.36,10.17,12.25,13.85])bush(...front.at(t,1.22),1.89+.45*Math.sin(t),1.87)
 }
}

function groWest(id,edges){
 const corner=id===284303712,kit=corner?gro16Kit:gro18Kit
 const [edge,setback]=eastHomes[id],front=edges[edge],{x,z,A}=front,uDoor=corner?2:1.44
 Object.assign(cityKit,kit)
 for(const name of Object.keys(kit))facadePart(name,x,0,z,A)
 yardApproaches.push({id,front,uDoor,setback,walk:setback-3.55})
 squareStairs.push({e:front,centre:uDoor,width:2.13,d:1.42,n:1,rise:.115,base:pad})
 const f=parkFrame(x,z,A)
 if(corner){
  f.solid(18.9,-.61,4.8,6.82)
  for(const [a,b] of [[-.6,.59],[3.41,17.42],[20.36,23.1]])f.solid((a+b)/2,-6,b-a,.14)
  for(const t of [4.67,6.01,8.52,10.36,13.66,15.46])bush(...front.at(t,5.17),1.83+.47*Math.cos(t),2.33)
  plantTree(...front.at(7.46,3.83),0,7.88,1.3)
 }else{
  f.solid(16.18,.57,3.54,6.08)
  f.solid(20.13,.18,4.36,6.08)
  f.solid(12.43,-2.99,3.78,.13)
  f.solid(6.7,-3.03,7.65,.12)
  f.solid(-1.68,-3.03,3.22,.09)
  for(const t of [3.92,5.11,9.37])bush(...front.at(t,2.17),1.64,1.81)
 }
}

function groTen(front){
 const id=284275898,{x,z,A,l}=front,uDoor=8.25,setback=eastHomes[id][1]
 Object.assign(cityKit,gro10Kit)
 for(const name of Object.keys(gro10Kit))facadePart(name,x,0,z,A)
 yardApproaches.push({id,front,uDoor,setback,walk:setback-3.55})
 squareStairs.push({e:front,centre:uDoor,width:2.13,d:1.42,n:1,rise:.115,base:pad})
 const f=parkFrame(x,z,A)
 for(const [a,b] of [[0,6.76],[9.74,l]])f.solid((a+b)/2,-4.35,b-a+.28,.31)
 f.solid(l-2.06,18.95,4.28,4.84)
 f.solid(l+.49,-1.75,.15,5.39)
 for(const t of [1.32,3.54,5.85,10.94,12.12])bush(...front.at(t,3.46),1.52+.41*Math.sin(t),1.86)
}

function groGardens(id,edges){
 const [edge,setback]=eastHomes[id],front=edges[edge],{x,z,A}=front
 const [kit,uDoor,porch]=id===284464261?[gro13Kit,3.8,1.65]:id===284464256?[gro15Kit,5.74,0]:[gro17Kit,7.44,0]
 Object.assign(cityKit,kit)
 for(const name of Object.keys(kit))facadePart(name,x,0,z,A)
 yardApproaches.push({id,front,uDoor,setback,walk:setback-3.55,porch})
 squareStairs.push({e:front,centre:uDoor,width:2.13,d:1.42+porch,n:1,rise:.115,base:pad})
 const f=parkFrame(x,z,A)
 if(id===284464261){
  f.solid(3.8,-.81,3.32,1.63)
  f.solid(16.4,-18.51,5.97,.15)
  f.solid(11.16,-15.49,4.55,6.42)
  for(const [a,b] of [[-2,2.45],[5.15,8.85]])f.solid((a+b)/2,-18.48,b-a+.39,.39)
  for(const t of [1.32,6.81,8.15])bush(...front.at(t,4.09),1.72,1.93)
 }else if(id===284464256){
  f.solid(-.28,-15.18,4.79,5.72)
  f.solid(3.41,-10.17,.22,17.55)
  for(const [t,d,h] of [[.33,4.78,6.9],[1.33,9.12,6.15],[-4.34,13.07,7.71],[9.2,12.41,6.46]])plantTree(...front.at(t,d),0,h,d*.27)
 }else{
  f.solid(-17.2,-1.13,4.06,6.67)
  for(const [a,b] of [[-14.9,6.04],[8.84,10.24]])f.solid((a+b)/2,-4.25,b-a,.15)
  for(const t of [-13,-9,-5,2])bush(...front.at(t,3.29),1.57,2.08)
 }
}

function groCourt(id,front){
 const small=id===284275899,kit=small?gro4Kit:gro6Kit
 const {x,z,A,l}=front,uDoor=small?1.58:5.21,setback=eastHomes[id][1]
 Object.assign(cityKit,kit)
 for(const name of Object.keys(kit))facadePart(name,x,0,z,A)
 yardApproaches.push({id,front,uDoor,setback,walk:setback-3.55})
 squareStairs.push({e:front,centre:uDoor,width:2.13,d:1.42,n:1,rise:.115,base:pad})
 const f=parkFrame(x,z,A)
 for(const [a,b] of small?[[3.02,l]]:[[0,3.77],[6.65,l]]){
  f.solid((a+b)/2,small?-2.91:-3.25,b-a+.28,.33)
  for(const t of [a+.87,b-.91])bush(...front.at(t,small?1.92:2.18),1.23+.36*Math.sin(t),1.68)
 }
}

function miniailaWalk(id,front,uDoor,setback){
 // Match the narrow path even on skewed plots. Project the entrance onto the lane.
 const [x,z]=front.at(uDoor,0),[u,v]=front.at(uDoor,1)
 const path=miniailaPath.slice(1).split(' ').map(pair=>pair.split(',').map(Number))
 let walk=Infinity
 for(let i=1;i<path.length;i++){
  const [a,b]=path[i-1],dx=path[i][0]-a,dz=path[i][1]-b,len=Math.hypot(dx,dz)
  const across=(x,z)=>((x-a)*dz-(z-b)*dx)/len
  const offset=across(x,z),rate=offset-across(u,v)
  if(Math.abs(rate)<.1)continue
  const d=(offset-Math.sign(offset)*3.94)/rate
  const [X,Z]=front.at(uDoor,d),along=((X-a)*dx+(Z-b)*dz)/len
  if(d>0&&along>=0&&along<=len)walk=Math.min(walk,d)
 }
 if(!Number.isFinite(walk))walk=setback-2.06
 yardApproaches.push({id,front,uDoor,setback,walk})
 g.save();g.scale(3,3);g.beginPath();g.moveTo(x,z);g.lineTo(...front.at(uDoor,walk))
 g.lineWidth=1.36;g.lineCap='butt';g.strokeStyle='#b9ac99';g.stroke();g.restore()
}
function miniaila(id,front){
 const brick=id===284303713,kit=brick?min3Kit:min2aKit
 const {x,z,A}=front,uDoor=brick?8.4:8.92,setback=eastHomes[id][1]
 Object.assign(cityKit,kit)
 for(const name of Object.keys(kit))facadePart(name,x,0,z,A)
 miniailaWalk(id,front,uDoor,setback)
 squareStairs.push({e:front,centre:uDoor,width:2.13,d:1.42,n:1,rise:.115,base:pad})
 const f=parkFrame(x,z,A),length=uDoor-1.42
 f.solid(length/2,brick?-3.62:-3.17,length+.16,brick?.17:.23)
 if(!brick)f.solid(front.l-.35,-1.34,.51,.51)
 for(const t of [1.73,5.22]){
  for(const s of [-1,0,1])bush(...front.at(t+s*.71,1.69),.71+.21*Math.cos(t+s),1.05)
 }
}

// House number, entrance, fence offset, wall, roof, fence and panorama bearing.
const minNorth={"284291888": [4, 7.94, 3.04, "e1c4a4", "514d49", "7e9285", 145], "284291889": [6, 7.78, 3.61, "e1ded4", "454952", "c2c1ba", 75.492756], "284291890": [8, 1.8, 3.37, "df9776", "786e60", "4b8467", 3.630274], "284303714": [5, 6.52, 4.35, "c2ac97", "616165", "686654", 145], "284303715": [7, 1.61, 3.51, "c98364", "56524f", "417b68", 182.350797], "284303716": [9, 1.68, 4.21, "a4513e", "55565a", "67453a", 227.684864]}
function minNorthSite(id,front){
 const [number,uDoor,d]=minNorth[id],{x,z,A,l}=front,setback=eastHomes[id][1]
 const kit={4:min4Kit,5:min5Kit,6:min6Kit,7:min7Kit,8:min8Kit,9:min9Kit}[number]
 Object.assign(cityKit,kit)
 for(const name of Object.keys(kit))facadePart(name,x,0,z,A)
 miniailaWalk(id,front,uDoor,setback)
 squareStairs.push({e:front,centre:uDoor,width:2.13,d:1.42,n:1,rise:.115,base:pad})
 const [a,b]=uDoor<3?[uDoor+1.42,l]:[0,uDoor-1.42]
 parkFrame(x,z,A).solid((a+b)/2,-d,b-a+.35,.36)
 if(number===7){
  const frame=parkFrame(x,z,A)
  frame.solid(-7.4,-.8,6.48,3.8)
  frame.solid(-2.31,-d,4.02,.18)
  frame.solid(-4.24,-3.07,.1,.88)
 }
 for(const t of [a+1,b-1])bush(...front.at(t,1.64),number===6?.64:1.27,1.22)
}

function halchusaNine(front){
 const id=284291879,{x,z,A,l}=front,uDoor=l/2,setback=eastHomes[id][1],walk=setback-3.55
 Object.assign(cityKit,hal9Kit)
 for(const name of Object.keys(hal9Kit))facadePart(name,x,0,z,A)
 yardApproaches.push({id,front,uDoor,setback,walk})
 squareStairs.push({e:front,centre:uDoor,width:2.13,d:1.42,n:1,rise:.115,base:pad})
 const f=parkFrame(x,z,A)
 f.solid(5,10.65,12.46,.44)
 for(const [a,b] of [[-1,uDoor-1.65],[uDoor+1.65,11]]){
  f.solid((a+b)/2,-11.76,b-a+.46,.44)
  for(const s of [-1,0,1])bush(...front.at((a+b)/2+s,3.83),1.1+.23*s,1.48)
 }
 g.save();g.scale(3,3);g.beginPath();g.moveTo(...front.at(uDoor,.04));g.lineTo(...front.at(uDoor,walk))
 g.lineWidth=1.55;g.strokeStyle='#b9ac99';g.stroke();g.restore()
}

// House number, entrance, fence offset and provisional materials.
const halOdd={"284275902":["Court",1.77,4.87,"d4ad8e","514e50","486d66"],"284275903":[4,8.91,3.54,"c4bcb0","746e66","927363"],"284275904":[6,9.42,5.63,"edcfab","5b6666","566661"],"284275905":[8,1.63,3.83,"c69879","605b56","896553"],"284291880":[7,1.62,4.14,"c6b6a1","676565","596251"],"284291881":[5,8.46,2.88,"b16e52","625953","6b5144"],"284291882":[3,5.02,7.84,"d8bf98","645c54","676a6a"],"284291877":[11,1.73,3.73,"e7dfca","7a5141","635141"],"284291878":[13,6.48,3.59,"ba8467","787875","445a4d"],"284291875":[15,9.83,3.48,"d4c5a6","95785b","406274"]}
function halOddSite(id,front){
 const [number,uDoor,d]=halOdd[id],{x,z,A,l}=front,setback=eastHomes[id][1]
 const kit={Court:halCourtKit,4:hal4Kit,6:hal6Kit,8:hal8Kit,3:hal3Kit,5:hal5Kit,7:hal7Kit,11:hal11Kit,13:hal13Kit,15:hal15Kit}[number],walk=setback-(setback>8?3.55:2.06)
 Object.assign(cityKit,kit)
 for(const name of Object.keys(kit))facadePart(name,x,0,z,A)
 yardApproaches.push({id,front,uDoor,setback,walk})
 squareStairs.push({e:front,centre:uDoor,width:2.13,d:1.42,n:1,rise:.115,base:pad})
 const f=parkFrame(x,z,A)
 const sections=number===3?[[0,uDoor-1.42],[uDoor+1.42,l]]:[uDoor<3?[uDoor+1.42,l]:[0,uDoor-1.42]]
 for(const [a,b] of sections){
  f.solid((a+b)/2,-d,b-a+.25,.25)
  for(const t of [a+1,b-1])bush(...front.at(t,1.69),1+.22*Math.sin(t),1.28)
 }
 g.save();g.scale(3,3);g.beginPath();g.moveTo(...front.at(uDoor,.04));g.lineTo(...front.at(uDoor,walk))
 g.lineWidth=1.48;g.strokeStyle='#b9ac99';g.stroke();g.restore()
}
