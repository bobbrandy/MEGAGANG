// North of the cathedral. Bay positions in the residential rows are estimates.
// 5/13 is based on the two street and yard views in the Domik photo album.
const mudrohoBlocks=new Set([98662985,98663061,1576361009,288204927,98616297,131542629,284909388,284909390,132151667,132151672,147741369,284493400,288092135,288092136,1070812859,97171417,108729261,132151666,284255048,284135121,284139288,284139289,284139290,284275895,287906999,288204930,96712877,288048004,154283268,154283273,96712812,96712815,96712880,287358256,95928821,96712811,96713005,98662830,108639469,108639471,108639479,108639481,223289437])
// Number 21. Both the casement pass and the geometry use the same bay indices.
function brigadeBay(n,j){return [1,3,5,7].some(k=>Math.floor(n*k/8)===j)}
function brigadeEntry(n,j){return j===Math.floor(n/4)||j===Math.floor(3*n/4)}
const brigadeDoors=[]
function mudrohoBlock(id,edges,levels){
 const h=levels.at(-1),clinic=id===108639471
 const light='#e9e3d6',stone='#92877c',iron='#4d4a47'
 function entry(e,t,wide=false){
  const b=e.boxAt,w=wide?3.42:1.75
  b(t,.21,1.43,w+.4,2.86,.42,'#69615c')
  b(t,.45,1.34,w,2.68,.14,'#383d3a')
  b(t,.54,1.55,w-.28,1.85,.07,wide?'#354c5a':'#484e49')
  b(t,.62,1.34,.075,2.63,.081,iron)
  b(t+.25,.68,1.11,.052,.44,.052,'#c0ab76')
  b(t-w*.5-.09,.48,1.49,.16,.29,.12,'#353435')
  b(t,.85,2.97,w+1,.18,1.86,'#605e58')
  b(t,.77,.024,w+.89,.16,1.68,stone)
  if(wide)for(const s of [-1,1]){
   b(t+s*1.95,.32,1.4,.31,2.8,.59,light)
   b(t+s*.81,.61,1.35,.067,2.69,.09,iron)
  }
 }
 function stack(e,t,style,width=2.92){
  const b=e.boxAt
  for(let k=1;k<levels.length-1;k++){
   const y=levels[k],dy=levels[k+1]-y
   const pair=id===288204927||id===1576361009||millFlats.has(id)||id===284255048||id===132151666||id===132151672||id===96712815||id===98662830||id===108639469||id===98662985||id===98663061||id===108639481||id===98616297
   const variant=(Math.round(t*2)+k*5+id)%11
   const frame=id===96712815&&k===1?light:pair?(variant===1||variant===4?'#775945':variant===6?'#9ca5a3':light):style===3&&k%3?"#8099ab":style===1||k%3===0?light:style===2?'#736054':'#a4a295'
   const glazed=id===96712815&&k===1||(pair?variant%4!==0:style===1||style===2||((k+style)%3===0))
   b(t,.62,y+.05,width+.18,.145,1.32,stone)
   for(const s of [-1,1])b(t+s*(width/2-.04),.62,y+.57,.09,1,1.17,frame)
   if(pair){
    const panel=glazed?(variant===6?'#9aafb3':variant===1?'#8f7761':'#dedbd0'):'#6d7476'
    b(t,1.19,y+.54,width,.91,.085,panel)
    for(let i=-5;i<=5;i++)b(t+width*i/12,1.245,y+.54,.025,.89,.032,glazed?'#b4b3ad':iron)
    if(glazed)for(const side of [-1,1])
     b(t+side*(width/2-.055),.65,y+(dy+1)/2,.083,dy-1,.99,frame)
   }else b(t,1.19,y+.58,width,.99,.085,frame)
   b(t,1.25,y+1.09,width+.06,.058,.15,iron)
   if((pair||id===132151672)&&!glazed){
    const hand=t>e.l/2?1:-1
    b(t+hand*.72,.085,y+1.23,.86,2.3,.19,light)
    b(t+hand*.72,.204,y+1.54,.71,1.48,.06,'#607880')
    b(t-hand*.43,.08,y+1.55,1.4,1.68,.17,light)
    for(const dir of [-1,1])b(t-hand*.43+dir*.326,.194,y+1.55,.59,1.52,.075,'#607880')
   }
   if(!glazed){
    for(let i=-5;i<=5;i++)b(t+width*i/11,1.25,y+.58,.034,.95,.034,iron)
    continue
   }
   b(t,.63,y+(dy+1)/2,width-.08,dy-1.1,1.05,'#526776')
   for(let i=0;i<=4;i++)b(t+width*(i/4-.5),1.2,y+(dy+1)/2,.072,dy-1,.086,frame)
   b(t,1.2,y+dy-.47,width,.075,.09,frame)
   b(t,.63,y+dy-.095,width+.19,.11,1.36,iron)
  }
 }
 if(id===98663061){
  // Prozorro, Yaroslav Mudryi 28. Street-facing commercial floor and a shared canopy.
  for(const e of edges){
   const {l,boxAt:b}=e,front=e.dz<0&&l>40
   b(l/2,.055,.32,l,.64,.14,'#817971')
   b(l/2,.13,h-.16,l,.29,.43,light)
   if(l<40){
    for(let k=0;k<levels.length-1;k++)
     for(const side of [-1,1])boulevardPane(b,l/2+side*3,.01,levels[k]+1.56,1.38,1.43,light,2)
    continue
   }
   const span=l/3
   for(let i=0;i<3;i++){
    const c=span*(i+.5)
    for(let j=-3;j<=3;j++){
     const t=c+j*span/7
     if(front&&Math.abs(j)===2)stack(e,t,3,3.35)
     for(let k=0;k<levels.length-1;k++){
      if(!k&&(front||!front&&!j)||k&&front&&Math.abs(j)===2)continue
      boulevardPane(b,t,0,levels[k]+1.57,j?1.67:1.28,1.44,(i+j+k)%5?light:'#866e5e',j?3:2)
     }
    }
    if(!front)entry(e,c)
    if(front){
     const accent=['#ac3531','#ac3531','#bd6945'][i]
     b(c,.14,1.52,span,3.04,.28,'#e1cfae')
     b(c,.38,2.77,span,.53,.49,accent)
     b(c,.71,2.48,span,.093,1.26,'#565550')
     b(c,1.31,2.54,span,.16,.098,accent)
     b(c,1.3,2.65,span,.044,.11,'#ddd7c8')
     for(const side of [-1,1]){
      const pillar=c+side*(span*.5-.18)
      b(pillar,.41,1.26,.34,2.48,.33,'#dfd2b9')
      b(pillar,.5,.31,.38,.61,.26,'#776e61')
      b(c+side*.16,.52,1.27,.05,.51,.074,'#d7dad8')
      b(c+side*.54,.485,.54,.99,.33,.079,'#64605c')
     }
     for(const j of [-3,-2,-1,1,2,3])
      b(c+j*span/7,.495,.4,3.15,.42,.18,'#8e7363')
     for(let j=-3;j<=3;j++)if(j)boulevardPane(b,c+j*span/7,.26,1.51,2.91,1.67,light,3)
     b(c,.34,1.4,2.22,2.18,.21,'#30434c')
     for(const s of [-1,0,1])b(c+s*1.07,.47,1.4,.08,2.16,.09,light)
     for(let j=0;j<3;j++)b(c,1.15,.06+j*.12,3.28,.12,2.3-j*.68,stone)
     for(const s of [-1,1]){
      for(const d of [.65,1.85])b(c+s*1.53,d,.68,.055,1.15,.055,iron)
      b(c+s*1.53,1.25,1.25,.065,.065,1.37,iron)
     }
    }
   }
   if(front){
    for(const t of [span*.67,span*1.5,span*2.18]){
     b(t,.36,3.67,.88,.53,.56,'#d4d0c4')
     for(let q=-2;q<=2;q++)b(t+.1,.651,3.67+q*.067,.56,.022,.035,'#737570')
    }
   }
   for(const t of [.4,span,2*span,l-.4]){
    b(t,.24,h/2,.14,h,.16,'#796f63')
    for(let k=1;k<levels.length-1;k++)b(t,.24,levels[k],.19,.065,.2,iron)
   }
  }
  return
 }
 const main=edges.reduce((a,b)=>a.l>b.l?a:b)
 for(const e of edges){
  const {boxAt:b,l}=e
  if(l<6)continue
  b(l/2,.095,.33,l,.66,.23,'#746d67')
  b(l/2,.15,h-.31,l,.18,.31,'#aaa295')
 }
 // Estimated balcony axes along the square and the Mlynova courtyard.
 if(id===1576361009){
  for(const [i,e] of edges.entries()){
   const {l,boxAt:b}=e
   b(l/2,.15,levels[1],l,.26,.38,stone)
   b(l/2,.16,h+.24,l,.46,.39,iron)
   if(i===1){
    for(let k=1;k<levels.length-1;k++){
     const y=levels[k]
     b(l/2,.49,y+1.43,l-.76,2.68,1.03,'#445760')
     b(l/2,1.04,y+.17,l-.56,.34,.19,iron)
     for(let q=1;q<=7;q++)b(q*l/8,1.06,y+1.47,.098,2.64,.13,light)
    }
    entry(e,l/2,true)
   }else if(l>15){
    const {n,step}=e.bays
    for(let j=0;j<n;j++)if(mudryiOpening(id,i+1,n,j,true))
     stack(e,step*(j+.5),1,Math.min(step-.24,3.62))
    for(const u of [.31,.69])b(l*u,.21,(h+levels[1])/2,.52,h-levels[1],.46,'#9b795e')
   }
  }
 }else if(id===288204927){
  const street=edges[1]
  const {n,step}=street.bays
  for(let j=0;j<n;j++){
   if(mudryiOpening(id,2,n,j,false))entry(street,(j+.5)*step)
   if(mudryiOpening(id,2,n,j,true))stack(street,(j+.5)*step,0,2.88)
   street.boxAt((j+.5)*step,.18,h-.68,2.53,.14,.42,light)
  }
  for(const {boxAt:b,l} of edges){
   b(l/2,.24,levels[1],l,.19,.53,light)
   for(const t of [.44,l-.44])for(let i=0;i<14;i++)b(t,.14,i*.45+.71,.74,.36,.33,'#d8c6ad')
  }
 }else if(id===284909390){
  for(const e of edges){
   if(e.l<45)continue
   for(const y of levels.slice(1,-1))e.boxAt(e.l/2,.14,y,e.l,.21,.34,light)
   for(let i=0;i<6;i++)e.boxAt((i+.5)*e.l/6,.14,h/2,.41,h,.37,light)
   if(e.dz>.6)for(const u of [.22,.71])entry(e,e.l*u,true)
  }
 }else if(millFlats.has(id)){
  const chamfer=id===288048004,corner=id===284909388,low=id===154283268||id===154283273
  for(const [index,e] of edges.entries()){
   const {l,boxAt:b,bays}=e
   if(chamfer&&l<6){
    b(l/2,.27,levels[1]/2,l+.04,levels[1],.54,'#534f49')
    for(let k=1;k<levels.length;k++)b(l/2,.29,levels[k],l+.32,.23,.62,light)
    for(let k=1;k<levels.length-1;k++){
     b(l/2,.14,levels[k]+1.56,l-.36,1.81,.19,'#485865')
     for(const j of [1,2])b(l*j/3,.27,levels[k]+1.56,.075,1.84,.09,light)
    }
    continue
   }
   if(!bays||l<4)continue
   const {step,n}=bays
   b(l/2,.19,levels[1],l,.21,.46,light)
   b(l/2,.16,h-.34,l+.1,.19,.4,low?'#ba9873':light)
   if(!chamfer)for(const t of [.43,l-.43]){
    if(low){
     for(let k=0;k<Math.floor((h-.7)/.42);k++)b(t,.16,.74+k*.42,k%2?.68:.92,.37,.31,light)
    }else b(t,.12,h/2,.67,h,.31,corner?'#c69879':id===96712877?'#e7d6bc':light)
   }
   if(corner&&[2,3,6].includes(index+1)){
    for(let k=1;k<levels.length-1;k++){
     b(l/2,.28,levels[k]+1.5,l-.84,2.42,.59,'#475761')
     for(let j=1;j<=4;j++)b(l*j/5,.62,levels[k]+1.5,.094,2.53,.1,light)
    }
   }
   for(let j=0;j<n;j++){
    const t=(j+.5)*step
    if(millOpening(id,index+1,n,j,true))stack(e,t,j%4,Math.min(step-.3,corner?3.54:chamfer?2.7:3.18))
    if(millOpening(id,index+1,n,j,false))entry(e,t,corner||id===131542629||id===96712877)
   }
  }
  if(id===96712812)squareFour(main,h)
 }else if(id===98616297){
  for(const e of edges){
   const {l,boxAt:b}=e
   if(l<5)continue
   b(l/2,.24,levels[1],l,.21,.52,light)
   for(const t of [.43,l-.43])b(t,.12,h/2,.76,h,.31,light)
   const {n,step}=e.bays
   const edge=edges.indexOf(e)+1
   for(let j=0;j<n;j++)if(mlynovaBalcony(id,edge,n,j))
    stack(e,(j+.5)*step,j%4,Math.min(3.16,step-.24))
   b(l/2,.17,h-.34,l+.1,.19,.4,light)
   b(l/2,.16,.28,l,.56,.36,stone)
  }
  entry(edges[4],edges[4].l*.5,true)
 }else if(id===132151667||id===132151672){
  const angled=id===132151667
  for(const e of edges){
   if(e.l<11)continue
   const {l,boxAt:b}=e
   b(l/2,.22,levels[1],l,.18,.46,light)
   if(l<19)continue
   if(!angled&&e.bays){
    b(l/2,.17,h-.34,l+.17,.26,.45,light)
    for(const t of [.38,l-.38]){
     b(t,.2,h/2,.13,h,.15,'#747679')
     for(const y of levels.slice(1,-1))b(t,.2,y,.19,.09,.21,iron)
    }
    const {n,step}=e.bays
    for(let j=0;j<n;j++){
     const t=(j+.5)*step
     if(brigadeBay(n,j))stack(e,t,(j+(e.dz>0?1:0))%4,2.87)
     if(e.dz<0&&brigadeEntry(n,j)){
      entry(e,t)
      brigadeDoors.push([e,t])
      g.save();g.scale(3,3)
      paint(new Path2D('M'+e.at(t,.3).join(',')+' L'+e.at(t,5).join(',')),null,'#b5ac9e',2.2)
      g.restore()
     }
    }
    const distance=e.dz<0?5:6.5
    g.save();g.scale(3,3)
    if(e.dz<0)paint(new Path2D('M'+e.at(l+3,5).join(',')+' L'+e.at(l+3,-19).join(',')),null,'#afa89a',2.45)
    paint(new Path2D('M'+e.at(-3,distance).join(',')+' L'+e.at(l+3,distance).join(',')),null,'#afa89a',e.dz<0?2.45:3.85)
    g.restore()
    continue
   }
   const count=l>30?4:2
   for(let j=0;j<count;j++)stack(e,l*(j+.5)/count,(j+id)%4,angled?3.12:2.87)
   if(!angled&&e.dz<0)for(const u of [.25,.75])entry(e,l*u)
   if(angled&&e.dx<-.8)entry(e,l*.49)
  }
 }else if([147741369,288092135,288092136].includes(id)){
  const park=id===147741369
  const front=park?edges[1]:edges[0]
  entry(front,front.l/2,true)
  for(const e of edges){
   const {l,boxAt:b}=e
   if(l<5)continue
   for(const t of [.43,l-.43])b(t,.13,h*.5,.73,h,.28,light)
   b(l/2,.21,levels[1],l,.18,.43,light)
   const n=Math.round(l/(park?3.46:4.08))
   for(let j=0;j<n;j++){
    const t=(j+.5)*l/n
    b(t,.2,h-.61,2.03,.14,.44,light)
    if(park)for(const s of [-1,1])b(t+s*.97,.18,h-1.64,.15,2.02,.37,light)
   }
  }
 }else if(id===132151666||id===284255048||id===284275895){
  const front=edges[id===132151666?2:id===284255048?1:0]
  const n=front.l>35?2:1
  for(let j=0;j<n;j++){
   const t=front.l*(j+.5)/n
   if(id===132151666||id===284255048){
    const {step,n:count}=front.bays
    const index=Math.floor(count*(j+.5)/n),mid=(index+.5)*step
    entry(front,mid)
    for(const side of [-1,1]){
     stack(front,mid+side*step,j+1,2.52)
     front.boxAt(mid+side*1.08,.65,.59,.056,1.12,.06,iron)
     front.boxAt(mid+side*1.08,.57,1.17,.064,.067,1.14,iron)
    }
   }else{
    entry(front,t)
    for(const s of [-1,1])stack(front,t+s*5.15,j+1,2.52)
   }
  }
  for(const e of edges){
   e.boxAt(e.l/2,.21,levels[1],e.l,.17,.42,light)
   for(const t of [.45,e.l-.45])for(let j=0;j<13;j++)
    e.boxAt(t,.12,.89+j*.46,.82,.31,.26,light)
  }
 }else if([97171417,108729261,284135121,284139288,284139289,284139290,287906999,288204930].includes(id)){
  const corner=id===284135121,bank=id===287906999
  const west=bank||id===288204930||id===97171417
  const e=edges.find(q=>q.l>7&&(west?q.dz<-.91:q.dz>.91))||main
  for(const side of edges){
   if(side.l<6)continue
   const {l,boxAt:b}=side
   if(levels.length>2)b(l/2,.17,levels[1],l,.24,.41,bank?iron:light)
   b(l/2,.22,h-.13,l+.21,.16,.49,light)
   for(const t of [.46,l-.46])b(t,.13,h*.5,.68,h-.12,.31,bank?iron:light)
   if(corner&&(side.dz>.9||side.dx<-.9)){
    const bays=side.bays.n
    for(let i=0;i<bays;i++){
     const t=l*(i+.5)/bays
     b(t,.26,h-.83,2.29,.21,.56,light)
     b(t,.31,h-.69,.37,.31,.54,'#dbc2a4')
     for(const k of [-1,1])b(t+k*.81,.24,h-1.04,.24,.28,.48,light)
     b(t,.25,levels[1]+.58,2.08,.14,.48,light)
     for(const s of [-1,1])b(t+s*.98,.21,levels[1]+1.49,.14,1.77,.41,light)
     if(side.dx<-.9||Math.abs(side.z+side.dz*t-78)>4)
      boulevardPane(b,t,.12,1.81,l/bays-.44,2.74,'#645447',3)
    }
   }
  }
  if(corner)entry(edges[5],edges[5].l*.42,true)
  else if(bank){
   e.boxAt(e.l*.5,.24,3.54,e.l,.43,.65,'#922f31')
   for(const t of [2.4,e.l-2.4])boulevardPane(e.boxAt,t,.21,1.65,3.36,2.61,iron,3)
  }else if(id===108729261||id===97171417){
   for(const side of edges.filter(q=>q.l>14)){
    for(let t=2;t<side.l-1;t+=4.2)side.boxAt(t,.23,h/2,.29,h,.54,stone)
   }
  }else entry(e,e.l*.52)
 }else if(id===287358256){
  // Shevchenka 9. Large panes are reported, their layout is estimated.
  for(const [i,e] of edges.entries()){
   const {boxAt:b,l,bays:{n,step}}=e
   b(l/2,.19,levels[1],l,.25,.5,stone)
   b(l/2,.18,h-.27,l+.12,.26,.45,light)
   for(let j=0;j<n;j++){
    const t=(j+.5)*step
    if(mudryiOpening(id,i+1,n,j,false))entry(e,t)
    if(!mudryiOpening(id,i+1,n,j,true))continue
    for(let k=1;k<levels.length-1;k++){
     const y=levels[k],dy=levels[k+1]-y
     b(t,.23,y+dy/2,step-.25,dy,.51,'#645c58')
     boulevardPane(b,t,.54,y+dy/2,step-.57,dy-.42,'#e1dbcf',3)
     b(t,.54,y,step-.15,.17,1.1,light)
    }
   }
  }
 }else if([96712815,96712880].includes(id)){
  const corner=id===96712815
  if(corner){
   for(const [i,e] of edges.entries()){
    const {n,step}=e.bays
    for(let j=0;j<n;j++){
     const t=(j+.5)*step
     if(mudryiOpening(id,i+1,n,j,true))stack(e,t,(j+id)%4,Math.min(step-.4,3.32))
     if(mudryiOpening(id,i+1,n,j,false))entry(e,t)
    }
    const b=e.boxAt
    b(e.l/2,.21,levels[1]+.09,e.l,.25,.5,light)
    b(e.l/2,.21,h-.37,e.l+.16,.17,.51,light)
    for(const t of [.6,e.l-.6])b(t,.1,(h+levels[1])/2,.82,h-levels[1],.26,light)
   }
   mudryiGarden(edges[2])
   // Bank terminal by the south branch. Recessed display, keypad and cash slot.
   const b=main.boxAt,t=47.83
   b(t,.24,1.15,1.14,2.3,.51,'#15564e')
   b(t,.51,1.19,.95,1.73,.1,'#727c7e')
   b(t,.59,1.48,.78,.62,.12,'#292f34')
   b(t,.655,1.49,.58,.41,.02,'#5b9294')
   b(t,.67,1.59,.48,.036,.014,'#c9e6d9')
   b(t,.69,1.03,.82,.09,.4,iron)
   b(t,.69,1.09,.27,.03,.18,'#b3b0a7')
   b(t,.58,.77,.53,.08,.08,'#222425')
   b(t,.54,2.22,1.24,.13,.67,'#18574c')
   for(const u of [16.8,31.6,47.9]){
    b(u,-2.36,h+1.32,1.31,2.49,.86,'#8f8276')
    b(u,-2.36,h+2.6,1.52,.13,1.1,'#535257')
   }
   return
  }
  // 18/1. The street wing has a pediment and a rendered base with stone joints.
  const sides=edges.filter(e=>e.l>20)
  const street=edges[2],mid=street.l/2
  const [X,Z]=street.at(mid,.26)
  facadePart('mudryiPediment',X,h,Z,street.A)
  for(const e of [edges[1],street,edges[3]]){
   const b=e.boxAt
   b(e.l/2,.078,.405,e.l,.81,.18,'#867568')
   b(e.l/2,.13,.84,e.l,.1,.29,'#776457')
   b(e.l/2,.178,.425,e.l,.018,.024,'#625448')
   for(let j=1;j<e.l;j+=1.24)b(j,.176,.41,.018,.81,.025,'#66574a')
   b(e.l/2,.145,h-.12,e.l+.22,.22,.46,'#f3dbb1')
   b(e.l/2,.121,h-.32,e.l+.13,.097,.31,'#af865c')
   for(let j=.24;j<e.l;j+=.55)b(j,.166,h-.46,.149,.21,.23,light)
   for(const t of [.18,e.l-.18]){
    b(t,.165,h*.5,.096,h-.25,.105,'#695445')
    for(let k=1;k<h;k+=2.2)b(t,.165,k,.134,.075,.137,'#463c36')
   }
  }
  for(const sign of [-1,1]){
   street.boxAt(mid+sign*3.79,.15,h*.5,.34,h-.34,.36,'#f6dfb1')
   stack(street,mid+sign*2.15,sign>0?3:1,2.83)
  }
  for(const shift of [-2.15,0,2.15]){
   const [u,v]=street.at(mid+shift,.21)
   facadePart('mudryiArch',u,.06,v,street.A)
  }
  for(const t of [5.4,street.l-6.1]){
   street.boxAt(t,-1.64,h+.88,1.16,1.96,.81,'#b09a7a')
   street.boxAt(t,-1.64,h+1.88,1.28,.11,.95,'#65564c')
  }
  for(const e of sides)if(e!==street){
   const count=Math.floor(e.l/10)
   for(let j=0;j<count;j++)stack(e,e.l*(j+.5)/count,(j+id)%4,2.72)
   e.boxAt(e.l/2,.21,levels[1]+.09,e.l,.25,.5,light)
   for(const t of [.6,e.l-.6])e.boxAt(t,.1,(h+levels[1])/2,.82,h-levels[1],.26,light)
  }
  squareBakery(edges[3],h)
  const yard=sides.find(e=>e.l<25)||main
  entry(yard,yard.l*.5)
 }else if(clinic){
  const face=edges[4],side=edges[5],yard=edges[1]
  for(const [t,k] of [[3,1],[9.2,0],[12.25,2],[19.42,3]])stack(face,t,k,2.58)
  for(const t of [9.6,13,28,31.4,49])stack(side,t,t===9.6?0:1)
  stack(yard,3.8,2)
  for(const t of [12,35])entry(yard,t)
  for(const e of [face,side]){
   const len=e===face?22:14,start=e===face?e.l-len:0
   const b=e.boxAt,n=Math.round(len/2.2)
   for(let j=0;j<n;j++){
    const step=len/n,t=start+(j+.5)*step
    b(t,.133,1.61,step,2.17,.063,'#354c5a')
    b(t-step/2,.17,1.6,.083,2.28,.071,light)
   }
   b(start+len/2,.14,2.93,len,.86,.11,'#922f43')
   b(start+len/2,.36,3.5,len,.13,.86,light)
  }
 }else if(id===98662830||id===108639469||id===108639481){
  for(const e of edges.filter(q=>q.l>30)){
   const {n,step}=e.bays,edge=edges.indexOf(e)+1
   for(let j=0;j<n;j++){
    const t=step*(j+.5)
    if(id===108639481?[1,4,n-5,n-2].includes(j):mudryiOpening(id,edge,n,j,true))
     stack(e,t,(j+id)%4,Math.min(step-.25,3.03))
    if(id===108639481?e.dx<0&&(j===2||j===n-3):mudryiOpening(id,edge,n,j,false))
     entry(e,t)
   }
   e.boxAt(e.l/2,.19,h-.29,e.l+.26,.25,.5,light)
   for(const t of [.32,e.l-.32]){
    e.boxAt(t,.19,h/2,.13,h,.15,'#747679')
    for(const y of levels.slice(1,-1))e.boxAt(t,.19,y,.19,.093,.21,iron)
   }
  }
 }else if(id===96713005||id===108639479){
  for(const e of edges.filter(q=>q.l>20)){
   for(let i=0;i<e.l;i+=4.2)e.boxAt(i+.21,.16,h-.54,.35,.36,.33,light)
   if(e.dx<0)entry(e,e.l*.51)
   if(id===108639479){
    const b=e.boxAt
    b(e.l/2,.21,h-.18,e.l+.33,.26,.56,light)
    b(e.l/2,.13,h-.88,e.l+.13,.1,.32,stone)
    for(const side of [-1,1]){
     const t=e.l/2+side*(e.l/2-.4)
     for(let k=0;k<Math.floor(h/.54);k++)b(t,.13,k*.54+.26,k%2?.62:.87,.48,.28,light)
     if(e.dx<0)b(e.l*.51+side*1.26,.42,1.43,.31,2.86,.79,light)
    }
   }
  }
 }else if(id===223289437){
  const front=edges.find(e=>e.dx<0&&e.dz>0&&e.l>10)
  if(front)for(const s of [-1,1]){
   const t=front.l/2+s*5
   front.boxAt(t,.16,1.65,4.33,2.42,.09,'#415765')
   for(const k of [-1,0,1])front.boxAt(t+k*2.14,.26,1.65,.094,2.53,.12,iron)
   front.boxAt(t,.58,3.13,4.54,.18,1.34,'#315457')
  }
 }
}

// Trees flanking the west walk and the service lane.
function brigadeGarden(){
 for(const [x,z,height] of [[307,271,10],[316,267,9],[323,265,7],[335,249,7]]){
  if(free(x,z)&&!treeSites.some(([u,v])=>Math.hypot(u-x,v-z)<4))plantTree(x,z,1,height,x*.16)
 }
 for(let i=0;i<37;i++){
  const x=302+.61*i,z=270.2-.177*i
  if(free(x,z))bush(x,z,1.14+.11*Math.cos(i),1.68)
 }
 for(const [x,z,h] of [[225,210,8],[224,219,11],[228,231,9],[233,239,8],[238,245,10],[252,199,8],[261,207,10],[267,219,9],[275,228,7]]){
  if(!free(x,z)||treeSites.some(([u,v])=>Math.hypot(u-x,v-z)<3.3))continue
  plantTree(x,z,x%2,h,z*.41)
  for(const s of [-1,1])bush(x+s*.87,z-s*.75,.95+.2*s)
 }
}

// No.19, adjoining the 2/17 wing. South and east faces from P1920927/8.
// The courtyard window rhythm is inferred.
let brigadeLanding=null
function brigadeBank(edges,h,roof){
 const brick='#aa634a',cream='#ebe5d7',iron='#463e39',glass='#607880'
 pitchedRoof(132151667,h,roof,edges.slice(0,7))
 function opening(b,t,y,width,door=false,frame=cream){
  const height=door?2.54:2.08,cy=y+height/2
  b(t,.053,cy,width+.22,height+.21,.13,'#553e33')
  b(t,.14,cy,width,height,.085,frame)
  for(const s of [-1,1])b(t+s*width*.234,.2,cy,width*.417,height-.17,.048,glass)
  b(t,.236,y+height-.51,width,.078,.057,frame)
  b(t,.195,y-.066,width+.25,.12,.38,'#b4a694')
  b(t,.141,y+height+.18,width+.34,.23,.17,'#b4997b')
  for(let j=-4;j<=4;j++)b(t+j*width/9,.24,y+height+.18,.063,.118,.041,'#745543')
 }
 for(const [i,e] of edges.entries()){
  const {boxAt:b,l}=e
  const lo=i===7?3.46:0,hi=i===8?l-3.52:l,m=(lo+hi)/2
  b(m,.1,.36,hi-lo,.72,.24,'#84786d')
  for(const y of [h-.32,h+.12])b(m,.1,y,hi-lo,.16,.35,brick)
  if(i===7||i===8){
   // Posterrr P1920927/8: projecting brick courses and recessed panels.
   for(const [y,height,depth] of [[.82,.13,.26],[3.93,.11,.34],[4.12,.17,.46],[4.34,.08,.28],[7.56,.14,.42],[7.83,.11,.57]])
    b(m,depth*.45,y,hi-lo,height,depth,brick)
   const count=Math.floor((hi-lo)/.43)
   for(let j=0;j<count;j++)b(lo+(j+.5)*(hi-lo)/count,.19,7.36,.18,.28,.24,brick)
  }
  if(i===8)continue
  const n=Math.max(1,Math.floor((hi-lo)/2.99))
  for(let j=0;j<n;j++){
   const t=lo+(hi-lo)*(j+.5)/n
   for(const y of [1.01,4.98])opening(b,t,y,1.43,false,i===7&&j%3===0?iron:cream)
   if(i===7){
    b(t,.13,4.61,1.64,.32,.2,'#8e5e47')
    for(let k=-3;k<=3;k++)b(t+k*.205,.29,2.03,.026,2.09,.033,iron)
    for(const y of [1.43,2.52])b(t,.3,y,1.49,.032,.045,iron)
   }
  }
 }
 const e=edges[8],b=e.boxAt
 for(const t of [1.62,4.04,7.44,10,12.58,15.46,18.05]){
  opening(b,t,4.98,1.48)
  if(t<11)opening(b,t,t===4.04?.38:1.03,1.42,t===4.04)
  if(t<11&&t!==4.04)for(let k=-3;k<=3;k++)b(t+k*.2,.295,2.07,.028,2.07,.034,iron)
 }
 for(const t of [.29,5.75,8.85]){
  b(t,.16,4.21,.56,8.39,.42,brick)
  b(t,.21,8.44,.75,.19,.56,brick)
 }
 for(const t of [5.75,8.74]){
  b(t,.49,2.38,.84,.64,.56,iron)
  b(t,.81,2.38,.82,.59,.1,'#d8d0bc')
  for(let k=0;k<6;k++)b(t-.29+k*.11,.875,2.38,.04,.47,.03,'#92877c')
 }
 b(7.32,.19,8.1,3.54,1.54,.48,brick)
 b(7.32,.45,8.18,1.3,.57,.055,'#503a2d')
 b(7.32,.21,8.94,3.92,.17,.63,brick)
 b(14.86,.061,1.86,8.32,3.23,.12,cream)
 for(const t of [10.84,12.93,15.1,17.14,18.99]){
  b(t,.18,1.86,.135,3.23,.18,cream)
  b(t,.19,3.29,.29,.26,.23,cream)
 }
 for(const t of [11.84,14.01,16.18])opening(b,t,.93,1.67)
 opening(b,18.08,.38,1.52,true,iron)
 b(18.08,.98,3.16,2.1,.135,1.8,iron)
 b(14.96,.4,3.68,8.64,.97,.45,'#739b42')
 const [x,z]=e.at(14.96,.65)
 letters('А-Банк',8.55,.91,'#73b82d',x,3.68,z,e.A+Math.PI)
 displayedBusinesses.push(['А-Банк',x,z])
 brigadeLanding={e,level:pad}
 for(const t of [4.04,18.08]){
  for(let i=0;i<3;i++)b(t,1.56-i*.27,.058+i*.105,3.16,.116,3.18-i*.54,'#a49183')
  for(const s of [-1,1]){
   parkFrame(...e.at(t+s*1.49,1.46),e.A).solid(0,0,.07,2.2)
   for(let j=0;j<7;j++)b(t+s*1.49,.42+j*.34,.77,.037,.89,.037,iron)
   b(t+s*1.49,1.46,1.22,.065,.069,2.2,iron)
  }
 }
 // Curved masonry, external balcony and vertical balusters.
 const cx=322.12,cz=253.96
 for(let j=0;j<20;j++){
  const a=-.3+(j+.5)*1.87/20,f=parkFrame(cx,cz,a)
  f.box(0,4.16,4.61,.474,8.75,.22,brick)
  f.box(0,8.56,4.69,.485,.19,.31,'#8e5e47')
  f.box(0,4.12,5.19,.584,.22,1.45,'#b8aa95')
  f.box(0,5.19,5.84,.566,.069,.083,iron)
  for(const y of [4.34,5.02])f.box(0,y,5.84,.56,.042,.054,iron)
  for(const t of [-.18,0,.18])f.box(t,4.69,5.84,.032,.97,.031,iron)
  for(const s of [-1,1])f.put(new T.BoxGeometry(.033,.74,.035).rotateZ(s*.6),0,4.68,5.87,iron)
  for(const y of [.83,3.98,7.65,7.91])f.box(0,y,4.79,.49,.13,.29,brick)
  f.box(0,7.42,4.79,.21,.31,.23,brick)
  f.box(0,.37,4.77,.48,.74,.14,'#84786d')
 }
 for(const a of [-.058,.63,1.31]){
  const f=parkFrame(cx,cz,a)
  const windowAt=(t,d,y,w,H,D,c)=>f.box(t,y,4.72+d,w,H,D,c)
  opening(windowAt,0,1.02,1.39)
  opening(windowAt,0,4.31,1.42,true,'#4e493e')
 }
}

// Hotel street elevation from the exterior photo. Bank and courtyard bays estimated.
function centralHotel(edges,levels,roof,podium){
 const h=levels[5],frame='#e2ded1'
 for(const [i,e] of edges.entries()){
  const {boxAt:b,l}=e,m=l/2
  b(m,.16,h-.29,l+.22,.86,.54,roof)
  b(m,.24,h+.17,l+.34,.09,.66,'#282831')
  for(const y of [levels[1],levels[2]])b(m,.06,y,l,.095,.16,frame)
  if(i!==2&&i!==3)b(m,.06,.53,l,.095,.16,frame)
  if(i===3){
   const [[x,z],[u,v]]=podium.slice(3,5)
   const span=Math.hypot(u-x,v-z),angle=-Math.atan2(v-z,u-x)
   const side=(t,d,y,w,H,D,c)=>batch(new T.BoxGeometry(w,H,D),c,x+t*Math.cos(angle)+d*Math.sin(angle),y,z-t*Math.sin(angle)+d*Math.cos(angle),angle)
   side(span/2,.035,.53,span,.08,.08,frame)
   for(const t of [2.4,6.1,9.8,13.5]){
    boulevardPane(side,t,-.03,1.93,1.43,1.39,frame,2,'#607880')
    side(t,.12,2.98,.43,.075,.26,'#474443')
    side(t,.13,2.93,.36,.045,.19,'#fff0cf')
   }
  }
  if(i>=4&&i<=6){
   for(let y=.95;y<levels[2];y+=.97)b(m,.012,y,l,.035,.035,'#c7c0ad')
   for(let y=levels[2]+.12;y<h-.8;y+=.16)b(m,.006,y,l,.018,.018,'#d7ad8a')
  }
  if(i===5){
   b(.52,.05,h/2,1.04,h-.8,.13,'#49464a')
   for(let j=1;j<5;j++)boulevardPane(b,.63,.1,levels[j]+1.36,.74,1.86,frame,1)
  }else if(l>3.5){
   for(let j=0;j<5;j++){
    if((i===3||i===6)&&!j)continue
    const n=i===4?(j<2||j===4?2:4):Math.round(l/2.65)
    for(let k=0;k<n;k++){
     const t=(k+.5)*l/n
     boulevardPane(b,t,.04,levels[j]+(j?1.39:1.93),l/n*(n===4?.56:.7),j===4?1.31:j<2?1.99:1.63,frame,j>=2&&n===4?1:2,j?undefined:'#607880')
    }
   }
  }
  if(i===5||i===6){
   const metalFrame='#343739',bank=i===6,w=bank?l-.6:2.66
   boulevardPane(b,m,.08,1.5,w,2.93,frame,bank?8:3,'#607880')
   const door=bank?w/8:w/3
   for(const side of [-1,1]){
    b(m+side*door,.29,1.22,.065,2.44,.09,metalFrame)
    b(m+side*.11,.39,1.16,.038,.61,.056,metalFrame)
   }
   b(m,.29,1.22,.052,2.44,.09,metalFrame)
   b(m,.29,2.44,door*2,.085,.09,metalFrame)
   b(m,.65,3.06,w+.31,.16,1.46,bank?'#446960':roof)
   if(bank){
    const [x,z]=e.at(m,.27)
    letters('OTP Bank',4.1,.78,'#f1f0e9',x,3.58,z,e.A+Math.PI)
    displayedBusinesses.push(['OTP Bank',x,z])
   }
  }
  if(i===5){
   for(const y of [9.4,13.8])b(.11,.69,y,.07,.07,1.42,roof)
   b(.11,1.09,11.6,.16,4.86,.86,roof)
   for(let j=0;j<6;j++)for(const side of [-1,1]){
    const [x,z]=e.at(.11+side*.095,1.09)
    letters('ГОТЕЛЬ'[j],.84,.79,frame,x,13.6-j*.8,z,e.A+side*Math.PI/2)
   }
  }
  if(i===5)for(const [t,y] of [[1.82,14.2],[2.65,14.2],[1.84,12.85],[1.85,9.95],[2.68,9.95],[2.23,6.1]]){
   b(t,.22,y,.72,.52,.45,'#d7cec0')
   b(t,.455,y,.41,.38,.04,'#676360')
   for(let k=-2;k<=2;k++)b(t,.49,y+k*.075,.42,.019,.02,'#aca79e')
  }
  if(i===4){
   for(const [name,y,w] of [['ГОТЕЛЬ',10.91,2.53],['ЦЕНТРАЛЬНИЙ',10.29,5.55]]){
    const [x,z]=e.at(m,.21)
    b(m,.1,y,w,.54,.18,'#895433')
    letters(name,w,.54,'#895433',x,y,z,e.A+Math.PI)
   }
  }
 }
 hotelLink(levels,roof)
 pitchedRoof(284493400,h,roof,edges)
}

// The street photo shows a glazed link above a walk-through opening.
// Depth inferred from the narrowing gap between ways 284493400 and 132151667.
function hotelLink(levels,roof){
 const brick='#c48560',metal='#393739',stone='#aaa498',trim='#e1ddd2'
 const box=(t,d,y,w,h,b,c)=>batch(new T.BoxGeometry(b,h,w),c,326.99+d,y,232.88+t)
 const base=levels[1]-.59,top=levels[3]+.52
 box(0,-1.86,(base+top)/2,1.93,top-base,3.72,stone)
 box(0,-1.86,base,1.96,.14,3.79,metal)
 box(0,-1.86,top,2.1,.37,4.04,roof)
 for(const y of [base+.18,levels[1],levels[2]])box(0,.026,y,1.9,.072,.11,trim)
 boulevardPane(box,0,0,levels[1]+1.32,1.56,1.81,trim,3)
 const deck=levels[2]+.16
 box(0,.11,(deck+top)/2,1.69,top-deck,.27,brick)
 boulevardPane(box,0,.24,deck+1.14,1.12,2.18,trim,2)
 const face=new T.Shape()
 face.moveTo(-.85,0);face.lineTo(.85,0);face.lineTo(0,.79);face.closePath()
 batch(new T.ExtrudeGeometry(face,{depth:3.98,bevelEnabled:false}),brick,323.28,top,232.88,Math.PI/2)
 for(const side of [-1,1])batch(new T.BoxGeometry(4.23,.12,1.39).rotateX(side*.745),metal,325.22,top+.43,232.88+side*.44)
 batch(new T.CylinderGeometry(.213,.213,.09,18).rotateZ(Math.PI/2),'#575450',327.29,top-.24,232.88)
 batch(new T.TorusGeometry(.221,.044,6,20),trim,327.35,top-.24,232.88,Math.PI/2)
 // Rounded balcony slab and wrought iron rail.
 batch(new T.CylinderGeometry(.74,.74,.15,24),stone,327.34,deck,232.88)
 for(let j=0;j<=16;j++){
  const a=Math.PI*j/16,t=.69*Math.cos(a),d=.36+.69*Math.sin(a)
  box(t,d,deck+.54,.028,.98,.028,metal)
 }
 for(const y of [.23,.93,1.04])batch(new T.TorusGeometry(.69,.023,5,24,Math.PI).rotateX(Math.PI/2),metal,327.35,deck+y,232.88,Math.PI/2)
}

// Share exact window axes with the wall generator. Positive values are balcony
// bays and negative values reserve the ground-floor opening for a stair door.
function mudryiOpening(id,edge,n,j,upper){
 if(id===288204927)return edge===2&&(upper?j===1||j===n-2:j===Math.floor(n/2))
 if(id===1576361009)return upper&&[1,3,5,7].includes(edge)&&(j===1||j===n-2)
 if(id===287358256)return (upper||edge===1)&&j===Math.floor(n/2)
 if(id===96712815){
  if(!upper)return edge===3&&(j===2||j===6)?-1:0
  if(edge===3)return [1,4,7,10,12].includes(j)?1:0
  if(edge===5)return [1,3,6,9,11,14,16].includes(j)?1:0
  return edge===6&&(j===1||j===4)?1:0
 }
 if((id!==98662830&&id!==108639469)||(edge!==1&&edge!==3))return 0
 if(!upper)return edge===1&&(j===2||j===n-3)?-1:0
 const bays=id===98662830?[1,4,n-5,n-2]:[1,5,8,12,n-2]
 return bays.includes(j)?1:0
}

// Low garden rails and pale balcony lining, based on the 16/2 yard view.
// The runs leave both entrance paths open.
function mudryiGarden(e){
 const b=e.boxAt,green='#405955'
 for(const [a,c] of [[.9,6.8],[11.8,21.4],[26.5,45.9]]){
  const n=Math.ceil((c-a)/2.4)
  for(let i=0;i<=n;i++)b(a+(c-a)*i/n,2.4,.4,.072,.98,.072,green)
  for(const y of [.23,.76])b((a+c)/2,2.4,y,c-a,.052,.054,green)
  for(let j=0;j<4*n;j++)b(a+(c-a)*(j+.5)/(4*n),2.4,.49,.032,.54,.032,green)
  b((a+c)/2,2.4,.029,c-a,.134,.18,'#92877c')
 }
}

const m26Angle=-Math.atan2(46.22,-50.6)
let m26Base
function mudroho26(){
 m26Base=pad
 const f=parkFrame(1018.92,77,m26Angle)
 Object.assign(cityKit,mudroho26Site)
 for(const name of ['mudroho26Street','mudroho26Entries','mudroho26Press'])facadePart(name,1018.92,0,77,m26Angle)
 f.solid(1.7,2.27,2.76,2.26)
 const [kx,kz]=f.at(1.7,3.56)
 letters('ПРЕСА',1.62,.35,'#235a9e',kx,2.55,kz,m26Angle)
 cityAdditions.push(['mudroho26Walk',1018.92,0,77,m26Angle,1,1,true])
 for(const d of [1.65,4.86,7.65])pavedEntrances.push([...f.at(34,d),Math.cos(m26Angle),-Math.sin(m26Angle),34])
 for(const [a,b] of [[0,19],[26,34],[40,46],[54,68]])f.solid((a+b)/2,9,b-a,.08)
 for(const t of [9,16,30,43,60])plantTree(...f.at(t,7.7),1,7.9,t)
 for(const [t,w,label] of [[22,9,'АПТЕКА'],[36,6,'ОПТИКА']]){
  const [x,z]=f.at(t,1.54)
  letters(label,w,.51,'#a13e40',x,2.81,z,m26Angle)
 }
}
function mudroho26Level(x,z){
 const c=Math.cos(m26Angle),s=Math.sin(m26Angle)
 const t=(x-1018.92)*c-(z-77)*s,d=(x-1018.92)*s+(z-77)*c
 if(d>=0&&d<=3.26&&[23,37,49].some(mid=>Math.abs(mid-t)<1.83))
  return Math.max(elevation(x,z),m26Base+.14*Math.min(4,1+Math.floor((3.26-d)/.36)))
 if(d>=.855&&d<=2.185&&t>=50.81&&t<=58.2)
  return Math.max(elevation(x,z),m26Base+.56-Math.max(t-52.2,0)*.084)
 return null
}

const dorm12Angle=-Math.atan2(46.61,-50.6)
let dorm12Base
function dorm12Level(x,z){
 const c=Math.cos(dorm12Angle),s=Math.sin(dorm12Angle)
 const t=(x-745.71)*c-(z-337.16)*s,d=(x-745.71)*s+(z-337.16)*c
 if(Math.abs(t-34.4)<1.56&&d>=0&&d<=2.08||
    Math.abs(t-33.46)<1.56&&d<=-15.29&&d>=-17.37)return Math.max(elevation(x,z),dorm12Base+.171)
 return null
}
function dorm12(){
 dorm12Base=pad
 const f=parkFrame(745.71,337.16,dorm12Angle)
 const [x,z]=f.at(32.54,.284)
 letters('12/7',.76,.42,'#22456a',x,2.17,z,dorm12Angle)
 for(let j=0;j<7;j++)pavedEntrances.push([...f.at(33.46,-18.62-j*3.1),Math.cos(dorm12Angle),-Math.sin(dorm12Angle),1.26])
 for(let j=0;j<4;j++)pavedEntrances.push([748.47+j*3.25,387.78,0,1,1.26])
 Object.assign(cityKit,dorm12Site)
 facadePart('dorm12Hall',745.71,0,337.16,dorm12Angle)
 cityAdditions.push(['dorm12Beds',745.71,0,337.16,dorm12Angle,1,1,true])
 facadePart('dorm12Stop',745.71,elevation(...f.at(60,7.42))-pad,337.16,dorm12Angle)
 for(const t of [5,13,22,28,40,47,54,65])plantTree(...f.at(t,3.8),1,9.3+t%3,t)
 for(const [t,d,w,r] of [[16.35,5.16,30.7,.79],[52.1,5.16,30,.79],[58.56,7.46,2.5,1.29],[61.6,7.15,2.69,.53],[63.04,6.74,.1,.1]])f.solid(t,d,w,r)
}
