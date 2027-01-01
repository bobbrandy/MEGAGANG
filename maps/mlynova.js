// Mlynova at the avenue. Dimensions are inferred from the mapped footprint.
// The clinic's upper street bays follow the oblique entrance photograph.
const mlynovaSites=new Set([132154153,676054240,95929873,154283269,288074903,200224272,284909392,284909393,1075662280,1075662281,1080793143])
function clinicFront(edges,h){
 const gray='#555b62',silver='#c3c6c6',frame='#e5e3dd'
 for(const [i,e] of edges.entries()){
  const {boxAt:b,l}=e,m=l/2,street=i<=12
  b(m,.08,1.79,l+.09,3.58,.22,gray)
  b(m,.23,3.73,l+.19,.85,.58,silver)
  b(m,.14,h+.25,l+.2,.19,.44,gray)
  if(l<1.65)continue
  if(i===5){
   boulevardPane(b,m,.17,1.96,l-.51,2.52,frame,5)
   for(const s of [-1,1]){
    const [x,z]=e.at(m+s*2.88,.69)
    batch(new T.CylinderGeometry(.24,.24,3.34,16),gray,x,1.69,z)
   }
   squareSteps(e,m,6.17,2.53,4,.162)
   const [x,z]=e.at(m,.78)
   b(m,.42,3.77,l+.18,.9,.64,'#dddeda')
   displayedBusinesses.push(['BELADENT',x,z])
   letters('BELADENT',4.92,.68,'#53575d',x,3.75,z,e.A+Math.PI)
  }else if(i===0||i===12||i===14){
   const n=Math.floor(l/3.5)
   for(let j=0;j<n;j++)boulevardPane(b,(j+.5)*l/n,.14,1.87,l/n-.57,2.28,gray,3)
  }
  if(i>=6&&i<=11){
   if(l>2.2){
    boulevardPane(b,m,.035,6.29,1.02,2.46,gray,1)
    boulevardPane(b,m,.14,1.97,1.11,1.65,gray,1)
   }
   continue
  }
  for(const y of [5.59,8.85]){
   if(!street&&l<6)continue
   const n=Math.max(1,Math.round(l/(street?5.15:3.85)))
   for(let j=0;j<n;j++){
    const w=l/n,t=w*(j+.5)
    boulevardPane(b,t,.025,y,Math.min(w-.52,street?3.7:1.88),street?1.98:1.72,frame,w>3?3:2)
   }
  }
  if(street&&l>6){
   for(const t of [m-.72,m+.72]){
    b(t,.41,7.23,1.08,.64,.65,silver)
    const [x,z]=e.at(t,.76)
    batch(new T.CircleGeometry(.24,14).rotateY(Math.PI),gray,x,7.24,z,e.A)
   }
  }
 }
 // Set-back roof storey above the west wing only.
 const e=edges[0],b=e.boxAt
 b(6,-6.11,h+1.43,10.36,2.41,10.31,'#454e59')
 b(6,-6.11,h+2.69,10.71,.19,10.64,gray)
 for(let j=0;j<3;j++)boulevardPane(b,2.84+j*3.12,-.93,h+1.37,2.65,1.36,gray,3)
}
let stationEdge
function busOffice(edges,h){
 const steel='#50565c',rail='#777b7b'
 for(const [i,e] of edges.entries()){
  const {boxAt:b,l}=e,m=l/2
  b(m,.15,.25,l,.5,.32,'#746a60')
  b(m,.18,h+.26,l+.2,.27,.39,steel)
  if(l<4)continue
  const n=Math.floor(l/3.1)
  for(let j=0;j<n;j++){
   const t=l*(j+.5)/n
   boulevardPane(b,t,.08,1.64,l/n-.45,1.57,steel,3)
   if(i===4||i===3)b(t,.39,.91,l/n-.31,.14,.68,'#9b9088')
  }
  if(i!==4&&i!==3)continue
  b(m,.98,h-.38,l+.12,.14,2.02,'#653b30')
  b(m,1.95,h-.48,l+.14,.26,.12,'#844738')
  for(let j=0;j<n;j++)b(l*(j+.5)/n,.9,h-.57,.085,.12,1.93,steel)
  if(i!==4)continue
  const [x,z]=e.at(m,2.06)
  letters('АВТОСТАНЦІЯ',6.33,.52,'#53463a',x,h-.43,z,e.A+Math.PI)
  stationEdge=e
  const f=parkFrame(...e.at(0,0),e.A)
  for(let j=0;j<3;j++){
   const t=2.69+j*5.61
   for(const s of [-1,1])b(t+s*1.53,2.36,.52,.082,1.05,.08,steel)
   for(const y of [.39,.97])b(t,2.36,y,3.14,.074,.08,rail)
   f.solid(t,-2.36,3.14,.09)
   b(t,2.36,1.39,.082,2.78,.08,steel)
   b(t,2.36,2.68,.79,.69,.1,'#655536')
   const [u,v]=e.at(t,2.43)
   letters(String(j+2),.73,.63,'#947217',u,2.68,v,e.A+Math.PI)
  }
 }
}

// Front elevations around the intersection. Shop widths, openings and trims
// are reconstructions. The first field is the street edge of the mapped outline.
function avenueFront(id,edges,h,roof){
 const [face,name,trim]={
  95929873:[3,'','#eee5cd'],154283269:[0,'Десяте королівство','#654046'],
  288074903:[0,'','#80433e'],200224272:[1,'Велико-Британія','#364c50'],
  284909392:[3,'Твої улюблені','#763831'],284909393:[2,'','#695c4e'],
  1075662280:[3,'','#4a5554'],1075662281:[1,'','#5b4b42'],1080793143:[0,'','#65594b']
 }[id]
 const front=edges[face],chapel=id===95929873,market=id===1075662281
 pitchedRoof(id,h,roof,edges)
 for(const e of edges){
  const {boxAt:b,l}=e
  const street=e===front||market&&e.dx<-.6||id===200224272||id===1075662280&&e.dx<-.65
  b(l/2,.12,.32,l,.64,.27,'#726b63')
  b(l/2,.18,h-.14,l+.25,.22,.46,trim)
  if(market&&l>=1.88&&l<5.6){
   boulevardPane(b,l/2,.12,1.66,l-.54,1.83,trim,2)
   b(l/2,.36,2.77,l,.13,.86,trim)
   continue
  }
  if(l<3.6)continue
  const n=Math.max(1,Math.round(l/(chapel?4.12:3.37))),w=l/n
  for(let i=0;i<n;i++){
   const t=w*(i+.5),door=e===front&&i===Math.floor(n/2)
   if(chapel){
    const r=door?1.06:.68,y=door?2.45:3.09
    b(t,.12,y/2+(door?0:.57),r*2,door?y:y-1.14,.2,door?'#574335':'#3e4b4c')
    const [x,z]=e.at(t,.22)
    batch(new T.CircleGeometry(r,20,0,Math.PI).rotateY(Math.PI),door?'#574335':'#3e4b4c',x,y,z,e.A)
    batch(new T.TorusGeometry(r+.06,.106,6,24,Math.PI),trim,x,y,z,e.A)
    for(const s of [-1,1])b(t+s*(r+.06),.24,y/2,.18,y,.19,trim)
    if(!door)b(t,.25,2.52,.07,2.56,.06,trim)
    continue
   }
   if(e!==front&&l<5&&!street)continue
   const frame=street?trim:'#807c74'
   boulevardPane(b,t,.08,door?1.39:street?1.62:1.9,w*(street?.82:.57),door?2.68:street?2.06:1.39,frame,street?3:2)
   if(h>6)boulevardPane(b,t,.04,h-1.64,w*.59,1.85,'#ebe1ce',2)
   if(street){
    b(i*w+.12,.19,1.61,.24,3.22,.44,trim)
    b(t,.61,3.04,w+.01,.16,1.34,trim)
    if(door)b(t,.64,.06,w,.16,1.34,'#a69b8a')
   }
  }
  if(e===front&&name){
   const t=l/2,w=Math.min(l-.35,Math.max(4.5,name.length*.43))
   b(t,.41,3.53,w+.18,.79,.27,trim)
   const [x,z]=e.at(t,.57)
   displayedBusinesses.push([name,x,z])
   letters(name,w,.7,trim,x,3.53,z,e.A+Math.PI)
  }
  if(chapel){
   b(l/2,.25,h-.49,l+.14,.21,.56,'#dac7a4')
   for(const t of [.43,l-.43])b(t,.14,h/2,.78,h,.35,trim)
  }
 }
 if(chapel){
  const [x,z]=front.at(front.l/2,-.54)
  batch(new T.BoxGeometry(.115,1.83,.12),'#65543c',x,h+1.26,z,front.A)
  batch(new T.BoxGeometry(.97,.11,.12),'#65543c',x,h+1.55,z,front.A)
 }
}

// Mlynova 8 and 19. Share bay indices with cityWall to avoid frames behind doors.
// The listing for 8 describes two balconies. Their positions are estimates.
function mlynovaBalcony(id,edge,n,j){
 if(id===95929665)return edge===1&&(j===1||j===n-2)
 if(id!==98616297)return false
 if(edge===1)return j===1||j===n-2
 if(edge===4||edge===5)return j===1||j===n-2||n%2===1&&j===Math.floor(n/2)
 return false
}
function mlynovaEight(e,level){
 const {boxAt:b,bays:{n,step}}=e,trim='#eee5cd',frame='#e2ded1',iron='#4d4a47'
 for(let j=0;j<n;j++){
  if(!mlynovaBalcony(95929665,1,n,j))continue
  const t=(j+.5)*step,w=Math.min(3.43,step-.25)
  b(t,.12,level+1.23,w-.23,2.4,.28,frame)
  for(const k of [-1,0,1]){
   const u=t+k*(w-.24)/3
   b(u,.29,level+1.23,(w-.24)/3-.086,2.21,.08,k?'#526776':'#415765')
  }
  b(t,.35,level+1.94,w-.26,.071,.06,frame)
  b(t,.79,level+.02,w+.18,.17,1.66,trim)
  b(t,1.56,level+.61,w,1.03,.07,iron)
  for(let k=0;k<12;k++)b(t+w*((k+.5)/12-.5),1.61,level+.6,w/12-.025,.86,.06,'#92877c')
  b(t,1.59,level+1.14,w+.1,.071,.14,iron)
  for(const d of [-1,1]){
   b(t+d*w/2,.93,level+.61,.063,1.04,1.31,iron)
   b(t+d*w/2,.93,level+1.14,.11,.07,1.4,iron)
  }
 }
}

// Estimated openings by footprint edge (one-based). Share the window grid
// with cityWall so a balcony never straddles two unrelated casements.
const millFlats=new Set([96712812,96712811,96712877,154283273,288048004,154283268,131542629,284909388])
function millOpening(id,i,n,j,upper){
 const mid=Math.floor(n/2),pair=j===1||j===n-2
 switch(id){
  case 96712812:return upper?(i===3&&pair||i===5&&[1,4,7,n-2].includes(j)):i===3&&j===mid
  case 96712811:return i===3&&(upper?pair:j===mid)
  case 96712877:return upper?pair:i===3&&j===mid
  case 154283273:return i===1&&j===mid
  case 154283268:return i===1&&j===mid
  case 288048004:return upper?[1,3,4,6].includes(i)&&(n===3?j===mid:pair):i===3&&j===mid
  case 131542629:return upper?pair||n===7&&j===mid:i===3&&j===mid
  case 284909388:return upper?[1,4,5,7,8].includes(i)&&pair:i===7&&j===mid
 }
 return false
}
