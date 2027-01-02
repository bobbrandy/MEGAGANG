// Mlynova at the avenue. Dimensions are inferred from the mapped footprint.
// The clinic's upper street bays follow the oblique entrance photograph.
const mlynovaSites=new Set([132154153,676054240,95929873,154283269,288074903,200224272,284909392,284909393,1075662280,1075662281,1080793143])
let stationEdge
function mlynovaEntrance(id,edges,origin){
 const station=id===676054240
 const key=station?'mlStation':'mlClinic'
 Object.assign(cityKit,station?mlStationKit:mlClinicKit)
 for(const part of ['House','Site'])facadePart(key+part,origin[0],0,origin[1])
 if(station){
  stationEdge=edges[4]
  const f=parkFrame(...stationEdge.at(0,0),stationEdge.A)
  for(const t of [2.69,8.30,13.91])f.solid(t,-2.36,3.14,.09)
 }else{
  const e=edges[5],centre=e.l/2
  displayedBusinesses.push(['BELADENT',...e.at(centre,.91)])
  squareStairs.push({e,centre,width:6.17,d:2.53,n:4,rise:.162,base:pad})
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
const centreFlats={
 95928944:['ctEight',ctEightKit],
 96712877:['ctFive',ctFiveKit],
 98616297:['ctNineteen',ctNineteenKit],
 131542629:['ctTwentyFour',ctTwentyFourKit],
 284909388:['ctTwentySix',ctTwentySixKit],
 284909390:['ctCastle',ctCastleKit],
 1576361009:['ctNorth',ctNorthKit]
}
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
