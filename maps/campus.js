// The three short mapped chords on the west front fit a circle of radius 18.54 m.
// Portico offsets, colours and window axes are estimates from external views.
let campusSteps=(x,z,y)=>y
function campus(id,edges,heights){
 const main=id===98649984,central=id===131542628
 const h=heights.at(-1),stone='#a29b90',white='#fff4dc',ivory='#faf4e1',metal='#43505a'
 function windowBay(box,t,y,depth,width,span,formal){
  const wy=y+span*.53,hh=span*.622
  box(t,depth,wy,width+.24,hh+.24,.23,'#857e73')
  box(t,depth+.13,wy,width+.14,hh+.14,.12,white)
  box(t,depth+.21,wy,width,hh,.066,metal)
  for(const s of [-1,1]){
   box(t+s*width*.24,depth+.26,wy,width*.45,hh-.1,.048,'#607880')
   box(t+s*(width*.5+.12),depth+.18,wy,.11,hh+.28,.23,ivory)
  }
  box(t,depth+.3,wy,.063,hh,.043,white)
  box(t,depth+.3,wy+hh*.21,width,.072,.054,white)
  box(t,depth+.23,wy-hh/2-.09,width+.51,.15,.41,white)
  if(formal)box(t,depth+.25,wy+hh/2+.24,width+.6,.16,.51,white)
 }
 for(const e of edges){
  const {l,boxAt:box}=e,m=l/2
  if(main&&e.x<457&&e.x+e.dx*l<457&&l>7)continue
  box(m,.08,.28,l+.13,.59,.22,stone)
  for(const [y,b,d] of [[h-.5,.16,.32],[h-.19,.28,.62],[heights[1],.22,.39]])
   box(m,.09,y,l+.34,b,d,white)
  if(l<3.6)continue
  const n=Math.max(1,Math.floor(l/(main?3.58:3.85)))
  const entrance=central?e.dz<-.78&&Math.abs(e.z+e.dz*m-715)<2:
    id===131542630?e.dx<-.7&&l>35:id===131542631&&e.dz<-.9&&l>47
  for(let i=0;i<n;i++){
   const t=l*(i+.5)/n
   for(let j=0;j<heights.length-1;j++){
    if(entrance&&!j&&Math.abs(t-m)<2.9)continue
    windowBay(box,t,heights[j],.03,main?1.67:1.55,heights[j+1]-heights[j],j===1)
   }
  }
  if(l>11){
   for(const t of [.4,l-.4]){
    box(t,.16,h/2,.67,h-.48,.41,white)
    for(const y of [.65,h-.78])box(t,.2,y,.94,.29,.49,white)
   }
  }
  if(entrance){
   box(m,.19,1.56,3.98,3.13,.37,metal)
   for(let j=-1;j<=1;j++)box(m+j*1.26,.42,1.59,1.18,2.81,.07,'#647880')
   box(m,1.39,3.28,5.46,central?.13:.28,3.05,central?'#718992':white)
   for(const dir of [-1,1]){
    box(m+dir*2.52,2.7,1.63,.092,3.25,.092,metal)
    box(m+dir*2.52,1.49,3.17,.102,.15,3.12,metal)
   }
   box(m,1.47,0,5.69,.29,3.13,stone)
  }
 }
 if(!main)return
 const x=466.52,z=698.03,a=-1.689,w=.82,base=pad
 function frame(angle){
  const s=Math.sin(angle),c=Math.cos(angle)
  const at=(t,r)=>[x+r*s+t*c,z+r*c-t*s]
  function put(g,t,r,y,color){
   const [X,Z]=at(t,r)
   batch(g,color,X,y,Z,angle)
  }
  function box(t,r,y,width,height,depth,col){
   put(new T.BoxGeometry(width,height,depth),t,r,y,col)
  }
  return {at,box,put}
 }
 function band(r0,r1,y,height,col){
  const shape=new T.Shape()
  shape.absarc(0,0,r1,a-Math.PI/2-w,a-Math.PI/2+w,false)
  shape.absarc(0,0,r0,a-Math.PI/2+w,a-Math.PI/2-w,true)
  shape.closePath()
  batch(new T.ExtrudeGeometry(shape,{depth:height,bevelEnabled:false,curveSegments:26}).rotateX(-Math.PI/2),col,x,y,z)
 }
 band(16.6,18.62,0,h,ivory)
 band(16.6,21.32,h-.68,1.67,white)
 band(16.6,21.62,h+.99,.28,metal)
 band(18.5,21.65,h-.85,.24,white)
 band(20.9,21.44,h+.75,.16,stone)
 const arc=new Path2D()
 for(let j=0;j<=36;j++){
  const theta=a-w+2*w*j/36
  arc.lineTo(...frame(theta).at(0,18.68))
 }
 arc.closePath();indexWall(arc,[[x,z]],19)
 for(let i=-4;i<=4;i++){
  const f=frame(a+i*.177)
  for(let j=0;j<3;j++){
   if(j===0&&Math.abs(i)<=1){
    f.box(0,18.72,1.94,2.78,3.42,.24,'#534133')
    for(const side of [-1,1]){
     f.box(side*.64,18.87,2.16,1.13,2.14,.11,metal)
     f.box(side*.14,18.97,1.81,.052,.56,.11,'#ccaf79')
    }
   }else windowBay(f.box,0,heights[j],18.67,1.46,heights[j+1]-heights[j],false)
  }
 }
 for(let i=0;i<10;i++){
  const f=frame(a+(i-4.5)*.177)
  f.put(new T.CylinderGeometry(.41,.55,h-2.37,20),0,20.44,h/2+.06,white)
  for(const [y,r,d] of [[.85,.78,.42],[1.11,.66,.17],[1.27,.61,.18],[h-1.42,.53,.2],[h-1.12,.64,.41],[h-.87,.8,.15]])
   f.put(new T.CylinderGeometry(r,r,d,20),0,20.44,y,white)
  const barrier=new Path2D()
  barrier.arc(...f.at(0,20.44),.61,0,Math.PI*2);indexWall(barrier,[f.at(0,20.44)],.61)
 }
 const front=frame(a)
 front.put(new T.CylinderGeometry(.042,.055,4,8),0,20.72,h+3.03,metal)
 front.box(1.05,20.72,h+4.68,2.1,.65,.054,'#286ab0')
 front.box(1.05,20.72,h+4.03,2.1,.65,.054,'#f1c547')
 band(17.9,21.38,-1.16,1.85,stone)
 const [approachX,approachZ]=front.at(0,22.94)
 const rise=(base+.69-elevation(approachX,approachZ))/5
 for(let j=0;j<4;j++)band(21.37+.39*j,21.77+.39*j,-1.16,1.85-rise*(j+1),j%2?'#b9b3a8':'#aaa69d')
 campusSteps=(X,Z,y)=>{
  const dx=X-x,dz=Z-z
  if(dx>=0||dx< -24||Math.abs(dz)>20||Math.abs(Math.atan2(dx,dz)-a)>w)return y
  const r=Math.hypot(dx,dz)
  if(r>22.94||r<18)return y
  return Math.max(y,base+(r<21.38?.69:.69-rise*(1+Math.min(3,Math.floor((r-21.38)/.39)))))
 }
}

// Ancillary blocks in C4. Inferred uses, not surveyed doors or elevations.
function courtService(id,edges,h){
 const long=edges.reduce((a,b)=>a.l>b.l?a:b)
 const link=id===1075662273
 if(link){
  for(const t of [1.64,4.76]){
   long.boxAt(t,-2.16,h+.51,.64,.41,.76,'#838883')
   long.boxAt(t,-2.16,h+.76,.81,.11,.93,'#585c59')
  }
 }
 const annex=[288204934,288204935,1058015868,1058015870,1058015872,1058015873,1058015874,1058015878,1058015881,1075662282,284493440,284496271,284135118,284135119,284135120,284255044,284255045,1057999252,1057999253,1057999254,98662986,1058024646,1058024647].includes(id)||id>=1058021521&&id<=1058021528
 const shed=id>=284906130&&id<=284906151||annex
 for(const {boxAt:box,l,dz,dx} of edges){
  box(l/2,0,.19,l,.38,.28,'#716c63')
  box(l/2,.08,h-.08,l+.14,.17,.42,'#545553')
  if(link&&l>6){
   const span=l-1.18,bays=Math.round(span/1.26)
   box(l/2,.11,1.89,span+.27,2.14,.24,'#716c63')
   box(l/2,.25,1.89,span,1.92,.1,'#607880')
   for(let j=0;j<=bays;j++)box(.59+j*span/bays,.34,1.89,.083,2.04,.086,'#efe5d2')
   for(const y of [.91,2.37,2.89])box(l/2,.34,y,span+.15,.082,.084,'#efe5d2')
   box(l/2,.24,.81,span+.45,.11,.49,'#c7c0ac')
   box(l/2,.19,h+.24,l,.15,.51,'#8e9493')
  }
  if(!link&&!shed&&l>(id>=132564101&&id<=132564103?12:8)){
   const doors=id===132564101?dx<0:id===132564102?dx>0:id===132564103?dz>0:dx<-.86
   const n=Math.floor(l/(doors?3.5:5.2))
   for(let j=0;j<n;j++){
    const t=l*(j+.5)/n
    if(doors){
     box(t,.09,1.3,3.21,2.6,.19,'#393b38')
     for(const side of [-1,1]){
      box(t+side*.78,.21,1.28,1.52,2.45,.09,'#626b68')
      box(t+side*.12,.3,1.24,.037,.24,.055,'#323732')
     }
    }else{
     box(t,.15,2.43,2.1,.71,.12,'#41474c')
     box(t,.24,2.43,.07,.78,.08,'#9b948b')
    }
   }
  }
 }
 if(annex){
  const front=edges.find(e=>e.l>=long.l-.25&&e.dx<0)||long
  if([284135118,284135119,284135120,284255044,284255045,1057999252,1057999253,1057999254].includes(id)){
   for(const e of edges){
    const {boxAt:b,l}=e
    if(e!==front){
     const domestic=id===284255044
     const count=Math.floor(l/(domestic?3.5:5))
     for(let i=0;i<count;i++){
      const t=l*(i+.5)/count
      if(domestic)boulevardPane(b,t,0,1.9,1.38,1.65,'#ede6dc',2)
      else if(id<1000000000||l>10)boulevardPane(b,t,0,2.38,1.92,.71,'#8e8d81',3)
      else for(let j=0;j<6;j++)b(t,.12,2.19+j*.085,.92,.058,.15,'#505350')
     }
    }
    const [x,z]=e.at(l-.28,.25)
    batch(new T.CylinderGeometry(.065,.078,h,8),'#716d66',x,h*.5,z)
    b(l/2,.12,.43,l,.12,.28,'#a39c8b')
   }
  }
  const b=front.boxAt,t=front.l*.32
  b(t,.08,1.19,1.62,2.38,.2,'#393b38')
  b(t,.21,1.16,1.42,2.24,.09,id===1058021526?'#506b72':'#655f52')
  b(t+.51,.29,1.15,.048,.29,.098,'#b4b1a3')
  b(t,.41,2.46,2.11,.16,.96,'#484947')
  for(let i=0;i<6;i++)b(front.l*.74,.12,2.22+i*.084,1.53,.056,.19,'#41474c')
  const [x,z]=front.at(.36,.19)
  batch(new T.CylinderGeometry(.076,.076,h,8),'#636667',x,h*.5,z)
  for(const e of edges)e.boxAt(e.l/2,.095,h+.29,e.l+.26,.19,.4,'#656963')
 }else if(id===284906136){
  const b=long.boxAt,m=long.l/2
  b(m,.12,1.12,1.57,2.34,.26,'#483f36')
  for(let i=-4;i<=4;i++)b(m+i*.15,.28,1.12,.14,2.15,.095,'#716254')
  for(const y of [.31,1.93])b(m,.35,y,1.32,.08,.07,'#4e4235')
  b(m+.46,.41,1.14,.076,.25,.08,'#c9b895')
  b(m,.46,2.45,1.95,.11,1.12,'#666a68')
  for(const side of [-1,1]){
   b(m+side*.82,.33,2.36,.06,.12,.8,'#474745')
   b(m+side*1.98,.14,2.26,.78,.56,.11,'#484943')
   for(let j=0;j<5;j++)b(m+side*1.98,.24,2.06+j*.093,.79,.05,.14,'#848780')
  }
  g.save();g.scale(3,3)
  const [x,z]=long.at(m,.1)
  paint(new Path2D('M'+x+','+z+' L453,798 453,801 451,803 448,808'),null,'#b3a896',1.45)
  g.restore()
 }else if(shed){
  long.boxAt(long.l/2,.14,1.07,1.36,2.14,.32,'#59493d')
  long.boxAt(long.l/2+.48,.35,1.12,.07,.22,.07,'#b3a68c')
 }
 pitchedRoof(id,h,'#676b69',edges)
}
function plantCampus(){
 const paths=[[476,700,548,715],[548,715,574,793],[535,768,497,705],[529,675,508,707]]
 function clear(x,z){
  return paths.every(([a,b,c,d])=>{
   const dx=c-a,dz=d-b,k=Math.max(0,Math.min(1,((x-a)*dx+(z-b)*dz)/(dx*dx+dz*dz)))
   return Math.hypot(x-a-dx*k,z-b-dz*k)>4
  })
 }
 // A separate sequence keeps the rest of the city stable when trees are edited.
 const saved=seed
 seed=9347
 for(let z=676;z<768;z+=8.7)for(let x=483;x<566;x+=8.1){
  const u=x+rand()*5,v=z+rand()*5
  if(u>515+(v-676)*.61||!clear(u,v)||rand()<.16)continue
  if([[0,0],[4,0],[-4,0],[0,4],[0,-4]].every(([dx,dz])=>free(u+dx,v+dz)))addTree(u,v)
 }
 for(const [x,z] of [[550,644],[557,637],[559,652],[567,645],[560,666],[568,672],[493,687],[492,721],[534,702]]){
  if(free(x,z))addTree(x,z)
 }
 seed=saved
}

// Former Great Choral Synagogue. The college entrance faces Teatralna.
// Heights and planting reconstructed from photographs, not survey levels.
let choralLanding
function choralFloor(x,z){
 if(!choralLanding)return
 const {e,y}=choralLanding
 const t=(x-e.x)*e.dx+(z-e.z)*e.dz-e.l/2,d=(x-e.x)*e.dz-(z-e.z)*e.dx
 if(Math.abs(t)<=5.8&&d>=0&&d<5.32)
  return Math.max(elevation(x,z),y+.15*Math.min(9,Math.ceil((4.96-d)/.36)))
}
function choralCollege(edges,levels,roof){
 const cream='#fff7e6',jade='#74a6a0',green='#537d78',metal='#435552',h=levels[3]
 pitchedRoof(681590079,h,roof,edges)
 for(const [index,e] of edges.entries()){
  const {l,boxAt:b,A,at}=e,main=index===2,step=l/5
  const paint=main?jade:green
  b(l/2,.095,.64,l,1.28,.21,'#58818c')
  b(l/2,.25,10.06,l+.55,.32,.6,cream)
  b(l/2,.39,10.29,l+.82,.11,.86,metal)
  b(l/2,.25,h-.08,l+.52,.3,.63,cream)
  for(let j=0;j<5;j++){
   const t=(j+.5)*step,centre=main&&j===2,w=step-(centre?.54:1.04)
   b(t,.064,5.55,w,8.52,.17,paint)
   b(t,.064,12.58,w,4.36,.17,paint)
   for(const y of [9.56,14.57]){
    if(centre&&y>10)continue
    for(let k=-3;k<=3;k++){
     const a=t+k*w/7
     b(a,.21,y+.13,w/7+.012,.21,.23,cream)
     b(a+w/14,.22,y-.09,.14,.36,.25,cream)
     const [x,z]=at(a,.31)
     batch(new T.TorusGeometry(w/14-.06,.085,5,9,Math.PI),cream,x,y-.17,z,A)
    }
   }
   for(let k=0;k<4;k++)b(t+(k-1.5)*step/4,.31,h-.49,.24,.49,.5,cream)
   for(let k=0;k<3;k++){
    if(centre&&k!==1)continue
    const y=[3.43,7.53,12.49][k],width=j===0||j===4?1.98:2.96
    boulevardPane(b,t,.19,y,width,2.38,cream,width>2?4:3)
    if(main&&k===0)for(let q=-4;q<=4;q++)b(t+q*width/10,.48,y,.027,2.33,.034,metal)
   }
   if(!centre)for(const d of [-1,0,1])b(t+d*.88,.17,5.44,.69,1.17,.085,main?'#689b96':'#4b716c')
  }
  if(!main)continue
  const m=l/2
  for(const s of [-1,1]){
   const t=m+s*1.04,[x,z]=at(t,.22)
   boulevardPane(b,t,.19,11.86,1.72,2.53,cream,2)
   batch(new T.CylinderGeometry(.85,.85,.16,28).rotateX(Math.PI/2),'#49606b',x,13.12,z,A)
   batch(new T.TorusGeometry(.92,.115,7,24,Math.PI),cream,x,13.12,z,A)
   b(t,.44,13.49,.067,.9,.09,cream)
   b(t,.41,13.15,1.78,.09,.13,cream)
   b(m+s*2.88,.29,13.35,.42,6.21,.66,cream)
   const [u,v]=at(m+s*2.88,.25)
   batch(new T.CylinderGeometry(.16,.29,.55,10),cream,u,16.54,v)
   batch(new T.ConeGeometry(.22,.74,10),cream,u,17.15,v)
  }
  b(m,.33,15.46,5.54,1.85,.54,jade)
  for(let j=-15;j<=15;j++){
   const t=j*.19,y=16.48+.38*Math.cos(t*1.06)
   b(m+t,.32,y-.39,.205,.8,.65,jade)
   b(m+t,.4,y,.21,.14,.85,cream)
  }
  const [cx,cz]=at(m,.72)
  batch(new T.CylinderGeometry(.24,.24,.18,18).rotateX(Math.PI/2),metal,cx,15.83,cz,A)
  b(m,.18,3.54,5.22,4.42,.4,'#47423e')
  for(const s of [-1,1]){
   b(m+s*1.06,.43,3.11,1.49,3.57,.21,cream)
   b(m+s*1.06,.61,2.98,1.13,2.29,.17,'#35464e')
   b(m+s*1.06,.61,4.49,1.15,.52,.17,'#435159')
   b(m+s*.67,.76,2.67,.053,.51,.1,metal)
  }
  b(m,1.34,5.53,6.61,.21,2.94,'#36655a')
  b(m,2.7,5.75,4.1,.38,.16,'#3f675d')
  choralLanding={e,y:pad}
  b(m,.87,.08,11.61,2.54,1.76,'#908981')
  for(let j=0;j<10;j++){
   const y=1.35-j*.15
   b(m,1.9+j*.36,y-.83,11.6,1.66,.37,'#878481')
   b(m,2.045+j*.36,y,11.6,.035,.075,'#c7beb0')
  }
  g.save();g.scale(3,3);g.beginPath()
  for(const [t,d] of [[0,0],[l,0],[l,5],[m+4,5],[m+4,17.4],[m-4,17.4],[m-4,5],[0,5]])g.lineTo(...at(t,d))
  g.closePath();g.fillStyle='#b8afa0';g.fill();g.restore()
  const saved=pad
  pad=null
  for(const s of [-1,1]){
   const frame=parkFrame(...at(m+s*9.8,3.6),A)
   frame.box(0,.15,0,7.14,.55,2.52,'#938c80')
   frame.solid(0,0,7.14,2.52)
   for(let j=-4;j<=4;j++)bush(...frame.at(j*.77,0),1.49,2.14)
  }
  pad=saved
 }
}

// No. 4. Roof hue from aerial imagery. Entrance and trim are estimates.
function theatreAnnex(edges,h,roof){
 pitchedRoof(108643514,h,roof,edges)
 const e=edges[3],b=e.boxAt,m=e.l/2,green='#567a72',white='#f3e7d0'
 for(const side of [-1,1]){
  b(m+side*.64,.21,1.52,1.25,2.95,.35,green)
  b(m+side*.64,.41,1.82,.99,1.77,.17,'#35464e')
  b(m+side*.21,.54,1.32,.068,.51,.089,white)
  b(m+side*1.57,.22,1.63,.37,3.26,.51,white)
  b(m+side*1.57,.29,.34,.49,.68,.67,'#878278')
 }
 b(m,.89,3.37,4.52,.17,1.96,green)
 b(m,.72,.066,3.84,.18,1.64,'#8e8a82')
 const [x,z]=e.at(m+1.91,.37)
 letters('4',.43,.34,'#304867',x,2.32,z,e.A+Math.PI)
 for(const edge of edges){
  edge.boxAt(edge.l/2,.25,h-.08,edge.l+.31,.23,.55,white)
  for(const t of [.4,edge.l-.4]){
   const [u,v]=edge.at(t,.31)
   batch(new T.CylinderGeometry(.074,.091,h+.08,7),green,u,h/2,v)
  }
 }
}

// No. 5: non-residential shell. Join the two collinear street segments
// for a continuous front elevation. Window apertures and levels estimated.
function theatreShell(edges,levels,roof){
 const h=levels.at(-1),concrete='#a8a398',dark='#464744'
 pitchedRoof(223259307,h,roof,edges)
 for(const i of [0,1,2,4]){
  const e=edges[i],front=i===4,l=front?edges[3].l+e.l:e.l
  const b=e.boxAt,n=l>30?9:7,w=l/n
  b(l/2,.095,.64,l,1.3,.28,'#716e69')
  b(l/2,.28,h+.14,l+.64,.39,.61,dark)
  for(const y of levels.slice(1))b(l/2,.12,y-.16,l,.29,.36,concrete)
  for(let j=0;j<=n;j++){
   const t=j*w
   b(t,.105,h/2,.32,h,.29,concrete)
   if(j===n)continue
   for(let k=0;k<levels.length-1;k++){
    const u=t+w/2,y=levels[k]+(k===0?2.54:1.75)
    if(!k&&front&&j===3){
     b(u,.19,2.38,w-.28,3.54,.46,'#565653')
     for(let q=-5;q<=5;q++)b(u+q*.272,.45,2.36,.25,3.1,.08,'#707878')
     b(u,.58,4.14,w+.32,.19,1.31,concrete)
     continue
    }
    const a=w*(front?.71:.6),height=k?1.95:2.26
    b(u,.042,y,a+.17,height+.16,.12,'#8b8177')
    b(u,.12,y,a,height,.065,'#34393b')
    b(u,.17,y-.15,a,.056,.084,dark)
    b(u,.18,y,.075,height,.083,concrete)
    b(u,.19,y-height/2-.06,a+.28,.125,.43,concrete)
   }
  }
 }
}

// No. 3: flat roof with stair cores, a paved entrance and a green strip.
const theatreTrees=[]
function theatreThree(edges,h){
 const street=edges[3],b=street.boxAt,m=street.l/2
 for(const e of edges)e.boxAt(e.l/2,-.08,h+.37,e.l+.22,.47,.34,'#797974')
 for(const t of [6.5,m,street.l-6.5]){
  b(t,-6.8,h+.87,2.64,1.29,1.72,'#938c80')
  b(t,-6.8,h+1.54,2.83,.16,1.94,'#666765')
 }
 b(m,.07,1.31,2.61,2.64,.18,'#8c8981')
 for(const e of [street,edges[1]]){
  e.boxAt(e.l/2,.19,h-.38,e.l+.21,.16,.53,'#e1ddd2')
  for(const t of [.45,e.l-.45]){
   e.boxAt(t,.22,h/2,.145,h,.16,'#747679')
   for(let y=1;y<h;y+=2.95)e.boxAt(t,.22,y,.2,.08,.23,'#4d4a47')
  }
 }
 for(const s of [-1,1]){
  b(m+s*1.23,.29,1.36,.19,2.69,.49,'#d8d0bc')
  b(m+s*1.23,.61,2.17,.145,.32,.16,'#f3d9a1')
 }
 const saved=pad
 pad=null
 for(const t of [4,11.3,street.l-10.9,street.l-4]){
  const [x,z]=street.at(t,3.48)
  // Outside the centre free() is only available after avenue creation.
  theatreTrees.push([x,z])
  plantTree(x,z,1,6.8+1.2*Math.sin(t),t)
 }
 pad=saved
}

// OSM 1075662272, enclosed hedge in the east courtyard.
const campusHedge=[[573.93,635.95],[573.72,634.78],[573.16,633.74],[572.29,632.94],[571.21,632.45],[570.03,632.34],[568.87,632.6],[567.86,633.23],[567.09,634.17],[566.68,635.32],[566.66,636.53],[567.05,637.69],[567.8,638.64],[568.82,639.31],[570,639.6],[571.22,639.49],[572.33,638.98],[573.18,638.16],[573.74,637.12]]
function campusCourt(){
 paint(new Path2D('M503,786 554,774 562,786 582,781 596,788 606,789 606,794 554,799 528,803 507,798Z'),'#a9a092')
 paint(new Path2D('M549,779 554,789 560,795 577,791 597,788'),null,'#77716d',4.4)
 const p=new Path2D()
 for(const [x,z] of campusHedge)p.lineTo(x,z)
 p.closePath()
 indexWall(p,campusHedge)
 paint(p,null,'#afa699',3.65)
 paint(p,'#75894b')
 paint(new Path2D('M566,638L554,645 M574,636L583.6,631.58 M572,640L577,647 586.8,647.2 587.8,649 M586.8,647.2L597,642'),null,'#b3a995',1.85)
}
function hedgePlanting(){
 campusHedge.forEach(([x,z],i)=>{
  const [u,v]=campusHedge[(i+1)%campusHedge.length]
  for(let j=0;j<3;j++){
   const X=x+(u-x)*j/3,Z=z+(v-z)*j/3
   batch(new T.IcosahedronGeometry(.41+.05*Math.sin(i+4*j),1).scale(.99,1.13,.99),['#496338','#516c3d','#445d35'][(i+j)%3],X,.49,Z)
   bush(X,Z,1.07+.12*Math.sin(i+j),1.32)
  }
 })
 for(const [x,z,h] of [[554,634,10],[552,640,8],[561,649,9],[567,653,11],[589,623,7],[600,640,7]]){
  if(free(x,z)&&!treeSites.some(([u,v])=>Math.hypot(u-x,v-z)<4))plantTree(x,z,1,h,x*.49)
 }
}
function campusVents(e,h){
 for(const t of [5,11,16,24,30]){
  e.boxAt(t,-2.62,h+1.01,.71,2.61,.78,'#a8a397')
  e.boxAt(t,-2.62,h+2.35,.86,.14,.95,'#54585a')
 }
}
