// Riverside park. Small untagged structures have estimated service doors.
const westSheds=new Set([819827468,819827469,819827470,819827471,819827472,819827478,819827479])
const westDoorChecks=[]
const westVenues=new Set([284503435,284503439,303381768])
function riverShelter(){
 const a=-.292,c=Math.cos(a),s=Math.sin(a)
 for(const dir of [-1,1]){
  const g=new T.BoxGeometry(17.91,.16,4.76).rotateX(dir*.37)
  batch(g,'#515a57',58.03+s*dir*2.18,3.54,427.38+c*dir*2.18,a)
  batch(new T.BoxGeometry(17.58,.23,.22),'#494446',58.03+s*dir*3.68,2.77,427.38+c*dir*3.68,a)
  for(const t of [-8,-4,0,4,8]){
   const x=58.03+t*c+dir*s*3.68,z=427.38-t*s+dir*c*3.68
   const post=new Path2D()
   post.arc(x,z,.13,0,Math.PI*2);indexWall(post,[[x,z]],.13)
   batch(new T.CylinderGeometry(.085,.12,3.8,8),'#545354',x,.93,z)
   if(dir===1)batch(new T.BoxGeometry(.21,.21,7.77),'#514940',58.03+t*c,2.76,427.38-t*s,a)
  }
 }
}
function westBank(id,edges,h,roof){
 if(id===303381768)return chaletHouse(h)
 const cottage=id===284503439,club=id===284503435,small=westSheds.has(id),wood='#5d4434'
 const score=e=>small&&id!==819827478?e.dz+(id>=819827470?1:-1)*e.dx:e.l*(1+.44*e.dz+.38*e.dx)
 const face=edges.reduce((a,b)=>score(a)>score(b)?a:b)
 for(const e of edges){
  const {l,boxAt:box}=e,m=l/2
  box(m,.025,.18,l,.39,.2,'#766e62')
  box(m,.06,h-.12,l+.3,.23,.53,small?wood:'#554945')
  if(small){
   if(l<1.6)continue
   const timber=id===819827468||id===819827469
   for(let j=0;j<13;j++)box(m,.068,.36+j*.18,l,.171,.112,timber?'#986644':'#77553d')
   for(const s of [.085,l-.085])box(s,.116,1.34,.16,2.52,.17,wood)
   if(e===face){
    westDoorChecks.push([id,...e.at(m,1.04)])
    for(const dir of [-1,1])box(m+dir*.68,.21,1.17,.102,2.34,.17,'#483426')
    box(m,.28,2.36,1.7,.11,.58,'#503c30')
    box(m,.1,1.14,1.31,2.28,.25,wood)
    for(let i=-3;i<=3;i++)box(m+i*.17,.26,1.13,.15,2.14,.095,'#896849')
    box(m+.44,.34,1.1,.07,.17,.08,'#2c2828')
    for(const y of [.37,1.83])box(m,.32,y,1.14,.097,.045,'#583b29')
    if(l>5)for(const dir of [-1,1]){
     box(m+dir*1.72,.17,1.48,1.06,1.14,.18,wood)
     box(m+dir*1.72,.28,1.48,.89,.98,.08,'#425156')
     box(m+dir*1.72,.34,1.48,.055,.98,.04,wood)
    }
   }
   continue
  }
  if(l<3.6)continue
  if(club){
   box(m,.09,h-.65,l+.24,.86,.27,'#644739')
   box(m,.16,3.69,l,.32,.35,'#d7cdbb')
   if(e!==face)continue
   for(const side of [-1,1]){
    box(m+side*(m-3.1),.29,h/2,5.67,h,.47,wood)
    for(let j=0;j<20;j++)box(m+side*(m-3.1),.58,.3+j*.36,5.6,.062,.1,'#a2795d')
   }
  }
  const n=club?7:Math.max(1,Math.floor(l/3.41)),step=club?(l-12)/n:l/n
  for(let i=0;i<n;i++){
   const t=m+(i-(n-1)/2)*step
   const entry=e===face&&i===Math.floor(n/2)
   for(let j=0;j<(club||cottage?1:2);j++){
    const door=entry&&!j,w=door?2.12:cottage?1.44:step*.8
    const base=door?.1:j*3.45+(cottage?.84:.48),height=door?2.74:cottage?1.86:2.39
    box(t,.16,base+height/2,w+.21,height+.21,.35,wood)
    for(const dir of [-1,1]){
     box(t+dir*w*.25,.36,base+height/2,w*.46,height,.09,door?'#303b42':'#546674')
     if(door)box(t+dir*.14,.47,1.37,.056,.61,.082,'#c7ac82')
    }
    box(t,.43,base+height*.73,w,.072,.054,wood)
    if(!door)box(t,.3,base-.12,w+.31,.13,.61,wood)
   }
   if(entry){
    box(t,1.33,3.12,club?8:3.74,.23,2.77,wood)
    for(const dir of [-1,1])box(t+dir*1.52,2.31,1.55,.14,3.11,.14,wood)
    box(t,1.36,-.28,3.56,.86,2.87,'#a89c87')
   }
  }
  if(!club&&!cottage&&l>17){
   box(m,.93,3.52,l,.27,2.12,wood)
   box(m,1.87,4.53,l,.14,.12,wood)
   for(let i=.14;i<l;i+=.28)box(i,1.87,4.04,.076,.96,.08,wood)
   for(let i=.47;i<l;i+=3.8){
    box(i,1.86,5.23,.17,3.39,.17,wood)
    box(i+1,2.05,4.05,1.45,.29,.41,'#81442b')
    for(let j=-2;j<=2;j++)box(i+1+j*.26,2.05,4.31,.24,.25,.32,j%2?'#657d41':'#b63555')
   }
  }
 }
 pitchedRoof(id,h,roof,edges)
}

// Mapped boundaries from OSM 132151019, 107842680, 297347326, 819827463 and 819827480.
function paintWestBank(){
 // Connect both courtyard entrances to the paved turning head.
 paint(new Path2D('M125.53,53.97 128.64,57.96 128.1,61.16 M110.48,64.95 119.23,62.7'),null,'#b7ac98',1.64)
 // Walks through the long yards at 13 and 15 and the turn towards 17.
 paint(new Path2D('M28.88,219.79 15.58,204.1 M20.21,226.06 6.61,211.23 M4.59,253.7 10.1,249.8 2.4,238.7 -5.6,228.5 -12,222'),null,'#ae9f87',1.45)
 // Walks through the two gates at 16/1 and the garage apron at 18.
 paint(new Path2D('M57.78,149.42 63.18,156.62 M46.66,162.78 49.66,166.78'),null,'#b3a68f',1.64)
 paint(new Path2D('M29.62,180.13 22.88,185.26 24.9,187.92 31.64,182.79Z'),'#a49e94')
 // Grodzynskykh 14/2. Keep the apron inside the posts and meet the sidewalk.
 paint(new Path2D('M78.86,132.89 71.44,138.34 76.72,145.53 84.14,140.08Z'),'#a9a092')
 paint(new Path2D('M75.13,135.62 80.4,142.8'),null,'#bdb3a2',1.68)
 paint(new Path2D('M224,445 244,431 250,440 230,454Z'),'#b3aa99')
 paint(new Path2D('M235,439 249,459'),null,'#b3aa99',3.65)
 paint(new Path2D('M196,447 206,438 215,449 202,460Z'),'#b6a48c')
 paint(new Path2D('M204,450 222,439 230,451'),null,'#ad9f89',2.55)
 // Kotliarevskoho 42. The apron widens at the end of the short wing.
 paint(new Path2D('M69,819 95,795 101,795 111,785 117,790 106,801 119,814 110,823 88,810 71,825Z'),'#9c978a')
 paint(new Path2D('M102,803 112,793 126,804 112,817 105,810Z'),'#aaa498')
 paint(new Path2D('M101,803 119,789 124,795 108,808Z'),'#928f81')
 paint(new Path2D('M68,823 75,831 82,824 106,850 116,840 91,812 101,802 96,797Z'),null,'#b3aca0',2.45)
 paint(new Path2D('M81,809 78,806'),null,'#b3aca0',3.3)
 for(const d of [
  'M111,365 126,347 162,381 139,402 130,393 133,388Z',
  'M108,249 147,212 165,233 128,264Z',
  'M127,191 154,177 161,196 134,207Z',
  'M156,188 183,172 198,196 169,212Z',
  'M65,203 88,182 119,217 93,240Z',
  'M144,113 167,97 177,110 152,127Z'
 ])paint(new Path2D(d),'#afa89d')
 const beach=new Path2D('M52 462L42 460 35 453 25 453 23 449 19 447 13 446 19 435 25 436 38 418 45 389 74 395 107 417 188 483 186 494 182 505 178 507 172 505 166 504 161 507 160 512 162 520 155 521 150 525 143 517 133 511 123 505 110 500 95 492 76 485 65 482 54 478 53 474Z')
 paint(beach,'#e6c997')
 paint(new Path2D('M-9 411L25 436 38 418 26 409 5 393 3 395Z'),'#a3a09b')
 paint(new Path2D('M236 469L250 459 264 477 271 472 295 504 298 508 284 518 264 491 257 496Z'),'#737170')
 paint(new Path2D('M184 451L172 463 193 482 197 482 208 473 204 469 203 467 202 466 195 458 193 461Z'),'#737170')
 g.save();g.translate(172.5,416);g.rotate(.747)
 g.fillStyle='#956951';g.fillRect(-23.3,-16.3,46.6,32.6)
 for(const x of [-10.4,10.4]){
  g.fillStyle='#536c75';g.fillRect(x-8.3,-14,16.6,28)
  g.strokeStyle='#fff5dd';g.lineWidth=.25;g.strokeRect(x-7.5,-14,15,28)
  g.beginPath();g.moveTo(x-7.5,0);g.lineTo(x+7.5,0);g.stroke()
  g.beginPath();g.arc(x,0,1.8,0,Math.PI*2);g.stroke()
  for(const sign of [-1,1]){
   g.strokeRect(x-2.45,sign*8.2,4.9,sign*5.8)
   g.beginPath();g.arc(x,sign*8.2,1.8,0,Math.PI*2);g.stroke()
   g.beginPath();g.arc(x,sign*12.43,6.6,sign>0?Math.PI:0,sign>0?2*Math.PI:Math.PI);g.stroke()
  }
 }
 g.restore()
}
function westBankGround(){
 // No. 11, inside the fence and clear of the canopy.
 plantTree(57.19,173.04,1,7.86,.75)
 chaletBoundary()
 // Keep the walk along the avenue and the northeast court open.
 for(const [x,z,h] of [[85,833,8.4],[94,844,11.3],[99,849,8.8],
  [117,828,9.3],[123,833,7.5],[130,824,11.6],[138,819,8.7],
  [133,810,10.4],[141,807,12.7],[127,797,7.4]]){
  if(!free(x,z))continue
  plantTree(x,z,x%2,h,z*.61)
  for(const a of [x,x+1.6,x+2.9])bush(x+1.8*Math.sin(a),z+1.6*Math.cos(a),.88+.34*Math.cos(2*a))
 }
 const angle=-.747,c=Math.cos(angle),s=Math.sin(angle)
 for(const u of [-10.4,10.4])for(const dir of [-1,1]){
  const X=172.5+c*u+s*dir*15,Z=416-s*u+c*dir*15
  pad=elevation(X,Z)
  batch(new T.CylinderGeometry(.085,.12,3.54,8),'#465556',X,1.77,Z)
  batch(new T.BoxGeometry(.13,.135,2.1),'#465556',X-dir*s,3.4,Z-dir*c,angle)
  batch(new T.BoxGeometry(1.81,1.05,.08),'#f1eada',X-dir*s*2.08,3.46,Z-dir*c*2.08,angle)
  batch(new T.TorusGeometry(.23,.026,6,20).rotateX(Math.PI/2),'#af442b',X-dir*s*2.4,3.05,Z-dir*c*2.4)
  const post=new Path2D();post.arc(X,Z,.13,0,Math.PI*2);indexWall(post,[[X,Z]],.13)
 }
 pad=null
 for(const [x,z] of [[11,409],[20,416]]){
  const ledge=new Path2D()
  for(const [t,r] of [[-2.8,-.67],[2.8,-.67],[2.8,.67],[-2.8,.67]])ledge.lineTo(x+.82*t-.573*r,z+.573*t+.82*r)
  ledge.closePath();indexWall(ledge,[[x,z]],3)
  batch(new T.BoxGeometry(5.5,.57,1.32),'#7b7974',x,.13,z,-.61)
  batch(new T.BoxGeometry(5.6,.09,1.35),'#a2a19d',x,.44,z,-.61)
  for(const side of [-1,1])batch(new T.CylinderGeometry(.038,.038,.82,7),'#454849',x+side*1.6,.82,z+side*1.12)
  batch(new T.BoxGeometry(4.32,.08,.08),'#454849',x,1.21,z,-.61)
 }
 const prev=seed
 seed=7281
 for(const [x,z] of [[274,442],[265,455],[276,460],[298,474],[316,480],[324,491],[340,470],[354,484],[349,500],[323,553],[289,542],[225,465],[218,464],[213,451],[207,430],[242,446],[241,459],[212,413],[205,422],[260,429],[281,436],[306,433],[318,443],[333,450],[335,458],[310,455],[272,454],[182,453],[169,442],[150,436],[138,420],[131,407],[121,414],[116,412],[91,410]]){
  if(free(x,z))addTree(x,z)
 }
 seed=prev
}

// Larger west-side footprints. The bay divisions and heights are estimates.
// Short return walls at the service yards deliberately have no windows.
const westBlocks=new Set([284303748,284464250,132151445,132151676,284493410,284493412,284493418])
function westBlock(id,edges,levels,roof){
 const h=levels.at(-1),light='#e7e5df',concrete='#948f86',iron='#575a58'
 const high=id===132151445,works=id===284493412,long=id===132151676
 const courtyard=id===284493418,road=id===284464250
 const entrance=edges[({284303748:6,284464250:3,132151445:0,132151676:2,284493410:1,284493412:1,284493418:6})[id]]
 pitchedRoof(id,h,roof,edges)
 for(const e of edges){
  const {boxAt:b,l}=e
  const trim=courtyard||road?light:concrete
  b(l/2,.095,.34,l,.68,.22,'#726b61')
  b(l/2,.18,h+.17,l+.22,.31,.43,iron)
  if(l<5)continue
  const n=Math.max(1,Math.round(l/(high?5.8:works?5.2:long?3.28:3.64))),w=l/n
  const door=e===entrance?Math.floor(n/2):-1
  for(let k=1;k<levels.length-1;k++)b(l/2,.15,levels[k],l,.18,.38,trim)
  for(const t of [.38,l-.38]){
   b(t,.12,h*.5,.54,h,.29,trim)
   const [x,z]=e.at(t,.36)
   batch(new T.CylinderGeometry(.065,.083,h,7),'#747770',x,h/2,z)
  }
  for(let i=0;i<n;i++){
   const t=(i+.5)*w
   if(high||works||long){
    b(i*w+.12,.18,h*.5,.28,h,.44,trim)
    if(high)for(let k=0;k<4;k++)b(t,.12,.98+.68*k,w-.44,.035,.16,'#79787a')
   }
   if(i===door){
    const wide=works||high,ww=wide?3.46:2.03
    b(t,.18,wide?1.71:1.36,ww,wide?3.42:2.72,.35,iron)
    if(wide){
     for(let j=0;j<13;j++)b(t,.39,.17+j*.25,ww-.19,.226,.087,'#777e7a')
    }else{
     boulevardPane(b,t,.29,1.42,ww-.21,2.34,'#c7c1af',2)
     b(t,.71,.055,2.63,.19,1.46,concrete)
     for(const s of [-1,1])b(t+.16*s,.58,1.25,.04,.47,.061,light)
    }
    b(t,.78,wide?3.62:2.94,ww+.94,.17,1.73,iron)
   }
   if(high||works){
    if(high||i!==door)boulevardPane(b,t,.05,high?4.94:3.19,w-.91,high?2.36:1.03,iron,high?5:3)
   }else{
    for(let k=0;k<levels.length-1;k++){
     if(k===0&&i===door)continue
     const y=levels[k]+(levels[k+1]-levels[k])*.56
     boulevardPane(b,t,.03,y,Math.min(w-.9,long?2.24:1.69),long?1.65:1.86,road?light:'#696460',long?3:2)
     if(road||courtyard)b(t,.25,y+1.12,2.08,.14,.53,light)
    }
   }
  }
  if(high||long){
   b(l/2,.31,h-.29,l+.42,.36,.78,trim)
   if(l>28)for(let i=0;i<3;i++){
    const t=l*(i+.5)/3
    b(t,-3.15,h+.85,1.27,1.19,1.43,concrete)
    b(t,-3.15,h+1.51,1.53,.18,1.75,iron)
   }
  }
 }
}

// Groups in the planted gaps between the mapped roofs. Do not scatter on lanes.
function courtyardTrees(){
 const green=(x,z)=>{
  if(!free(x,z))return false
  const [r,gc,b]=g.getImageData(Math.floor(x*3),Math.floor(z*3),1,1).data
  return gc>r+6&&r>b&&r<155
 }
 for(const [x,z,r] of [
  [18,31,11],[49,23,9],[84,9,16],[100,39,13],[154,61,11],
  [89,70,10],[104,83,9],[16,138,13],[37,150,8],[82,186,14],
  [113,178,15],[150,144,14],[183,134,11],[54,214,11],[18,261,8],
  [62,274,16],[90,268,13],[136,286,13],[160,299,14],[118,304,10],
  [104,338,11],[73,350,14],[88,370,11],[161,353,16],[185,348,15],
  [23,365,10],[39,354,12],[50,316,10],[11,294,12],[116,226,8],
  // Riverside tree belts north of the bridge and gardens along Kotliarevskoho.
  [12,614,12],[44,611,14],[79,616,13],[104,630,11],[128,659,16],
  [137,688,13],[149,717,14],[119,779,13],[88,710,10],[55,702,9],
  [64,726,10],[16,682,7],[37,765,8],[12,814,11],[61,796,9],
  [124,852,12],[159,866,14],[194,885,13],[204,910,9],[93,922,8],
  [26,914,12],[53,956,12],[82,974,16],[138,969,10],[177,991,14],
  // Zamkova lanes, river bank and the orchards between the service yards.
  [292,817,10],[305,838,11],[318,856,14],[331,879,12],[349,891,10],
  [365,916,13],[391,936,12],[412,963,11],[446,981,12],[486,985,13],
  [541,986,9],[575,990,11],[303,787,10],[332,799,9],[345,843,8],
  [372,841,8],[391,884,10],[407,862,9],[427,853,8],[437,869,10],
  [466,842,12],[485,829,8],[469,877,9],[489,903,7],[510,914,8],
  [516,880,9],[546,885,9],[565,861,10],[568,833,8],[594,899,9],
  // Tree groups in the gaps along Pekarska and the Nadrichna lanes.
  [834,613,12],[856,608,11],[871,633,7],[923,607,11],[957,618,13],
  [944,645,12],[892,656,8],[917,686,8],[798,688,9],[847,681,13],
  [874,711,15],[898,727,10],[921,744,10],[935,769,8],[960,758,9],
  [979,811,12],[954,827,13],[921,856,13],[905,878,15],[878,848,11],
  [871,888,11],[841,858,14],[823,846,10],[810,889,8],[854,923,12],
  [941,927,11],[969,865,8],[980,850,12],[906,805,11],[930,793,8]
 ]){
  for(let j=0;j<13;j++){
   const a=j*2.4+x,d=r*Math.sqrt(j/13)
   const u=x+d*Math.cos(a),v=z+d*Math.sin(a)
   if(!green(u,v)||yardApproaches.some(({front,uDoor})=>{
    const [px,pz]=front.at(uDoor,3)
    return Math.hypot(u-px,v-pz)<3.7
   }))continue
   if(j%3===1){bush(u,v,1.14+.43*Math.sin(a),1.96);continue}
   if(treeSites.some(([tx,tz])=>Math.hypot(tx-u,tz-v)<5.4))continue
   if([1.7,-1.7].every(k=>green(u+k,v)&&green(u,v+k)))plantTree(u,v,j%2,6.6+2*Math.cos(a),a)
  }
 }
}

// Southeast elevation and balcony from the Chalet hotel and restaurant photos.
function chaletHouse(h){
 const a=Math.atan2(13.71,19.7),{put,box:b,at}=parkFrame(229.04,430.89,a)
 const oak='#493127',rail='#77513a',trim='#e1d7bc',glass='#434849'
 b(0,5.59,0,24.22,3.98,18.43,oak)
 for(const s of [-1,1]){
  for(let i=0;i<16;i++){
   b(0,3.77+i*.24,s*9.235,24.21,.028,.06,'#30241e')
   b(s*12.13,3.77+i*.24,0,.06,.028,18.41,'#30241e')
  }
  put(new T.BoxGeometry(26.56,.19,10.96).rotateX(s*.29),0,h+1.71,s*5.2,'#514744')
  b(0,h+.16,s*10.43,26.58,.22,.15,oak)
  for(let i=-10;i<=10;i++)put(new T.BoxGeometry(.115,.17,1.58).rotateX(s*.29),i*1.26,h+.25,s*9.77,rail)
  const gable=new T.Shape()
  gable.moveTo(-9.25,0);gable.lineTo(0,2.77);gable.lineTo(9.25,0);gable.closePath()
  put(new T.ExtrudeGeometry(gable,{depth:.15,bevelEnabled:false}).rotateY(Math.PI/2),s*12-.07,h+.32,0,oak)
 }
 for(const x of [-7,-2,3]){
  put(new T.BoxGeometry(1.34,.17,1.3).rotateX(.29),x,h+1.66,6,'#79797a')
  put(new T.BoxGeometry(1.16,.19,1.08).rotateX(.29),x,h+1.68,6,'#4e6775')
 }
 b(5.2,h+2.86,1.65,.53,2.24,.68,'#785745')
 b(5.2,h+4.02,1.65,.68,.13,.8,'#463f39')
 b(0,h+3.26,0,26.64,.15,.3,'#493f39')
 for(let side=0;side<4;side++){
  const front=side===0,d=side%2?12.18:9.27,n=side%2?5:7
  const {box,put:beam}=parkFrame(229.04,430.89,a+side*Math.PI/2)
  for(let i=0;i<n;i++){
   const j=i-(n-1)/2,t=j*3.39
   for(let floor=0;floor<2;floor++){
    const door=front&&!j&&!floor,short=!floor&&Math.abs(j)===(n-1)/2
    const base=floor?3.77:short?1.09:.14,H=floor?2.54:short?1.46:2.55
    box(t,base+H/2,d,2.08,H+.27,.22,trim)
    box(t,base+H/2,d+.13,1.77,H,.12,rail)
    for(const dir of [-1,1]){
     box(t+dir*.422,base+H/2,d+.21,.764,H-.19,.06,glass)
     if(door)box(t+dir*.12,1.21,d+.28,.048,.5,.06,'#ceaf76')
    }
    box(t,base+H*.76,d+.25,1.7,.079,.06,rail)
    box(t,base-.077,d+.09,2.17,.12,.43,trim)
   }
  }
  if(!front)continue
  box(0,3.61,10.05,18.76,.24,2.02,oak)
  for(let i=-5;i<=5;i++){
   const t=i*1.68
   for(const dir of [-1,1])beam(new T.BoxGeometry(1.86,.075,.079).rotateZ(dir*.49),t,4.23,11,rail)
   box(t,4.52,11.14,1.04,.24,.31,'#695044')
   for(let j=-2;j<=2;j++)beam(new T.IcosahedronGeometry(.162,0),t+j*.19,4.7,11.14,j%2?'#537239':i%2?'#a03158':'#d7bc64')
  }
  for(let i=0;i<=11;i++)box((i-5.5)*1.68,4.21,11,.12,1.13,.14,oak)
  for(const y of [3.8,4.72])box(0,y,11,18.76,.096,.16,oak)
  for(const s of [-1,1])for(const y of [3.8,4.72])box(s*9.24,y,10.1,.13,.1,1.85,oak)
 }
 const [x,z]=at(0,9.71)
 letters('Chalet',6.5,.84,'#efe6cb',x,3.03,z,a)
 b(0,.045,10,3.44,.18,1.7,'#aba396')
}

// OSM retaining walls 819827465/6. Gate and booth estimated from the parking view.
function chaletBoundary(){
 const stone=['#80786e','#918579','#a69985','#736e66','#b3a68e']
 function wall(x,z,u,v,rail=false){
  const len=Math.hypot(u-x,v-z),n=Math.ceil(len/(rail?3.05:2.35)),step=len/n
  const {put,solid,at}=parkFrame(x,z,-Math.atan2(v-z,u-x))
  function box(t,y,d,w,h,b,col){
   const geo=new T.BoxGeometry(w,h,b),pos=geo.attributes.position
   const base=elevation(...at(t,d))
   for(let j=0;j<pos.count;j++){
    const level=elevation(...at(t+pos.getX(j),d))
    pos.setY(j,pos.getY(j)+level-base)
   }
   put(geo,t,y,d,col)
  }
  solid(len/2,0,len,.4)
  for(let i=0;i<n;i++){
   const t=(i+.5)*step,top=rail?.5:.84
   box(t,top/2-.42,0,step+.012,top+.84,.37,'#69635e')
   box(t,top,0,step+.01,.092,.45,'#b7b1a3')
   for(let j=0;j<(rail?3:5);j++){
    const count=5+j%2,w=step/count
    for(let k=0;k<count;k++){
     const y=top-.137-j*.18
     box(i*step+(k+.5)*w,y,0,w-.017,.167,.396,stone[(7*i+j*3+k*k)%5])
    }
   }
   if(rail){
    for(const y of [.68,.91])box(t,y,0,step,.185,.092,'#613c2c')
    box(i*step,.22,0,.43,1.6,.47,'#908577')
    box(i*step,1.06,0,.53,.085,.56,'#c7bdab')
   }
  }
 }
 for(const path of [
  [[195.29,458.25],[201.76,465.8],[207.48,461.52]],
  [[210.43,464.71],[204.46,469.06],[208.16,473.08],[223.03,461.77],[223.45,458.67],[236.32,449.87]]
 ])for(let i=1;i<path.length;i++)wall(...path[i-1],...path[i])
 const {at,box,put,solid}=parkFrame(248.12,458.34,.65)
 wall(236.4,468.79,...at(-1.6,0),true)
 for(const s of [-1,1]){
  box(1.6*s,.55,0,.24,2.3,.24,'#55372c')
  solid(1.6*s,0,.25,.25)
  for(const y of [.29,1.22])box(1.6*s,y,-.69,.105,.14,1.43,'#744837')
  for(let i=0;i<6;i++)box(1.6*s,.78,-.13-i*.235,.102,1.58-i*.06,.102,'#603c30')
  solid(1.6*s,-.69,.13,1.43)
 }
 const t=3.12
 const gable=new T.Shape()
 gable.moveTo(-.69,0);gable.lineTo(0,.71);gable.lineTo(.69,0);gable.closePath()
 put(new T.ExtrudeGeometry(gable,{depth:1.43,bevelEnabled:false}),t,2.34,-.715,'#dedace')
 for(let j=0;j<5;j++)bush(...at(4.4+j*.83,.14),.84+.13*Math.cos(j))
 solid(t,0,1.38,1.43)
 box(t,.98,0,1.38,2.74,1.43,'#e1ddcf')
 for(const s of [-1,1]){
  put(new T.BoxGeometry(1.23,.14,1.83).rotateZ(-s*.81),t+s*.405,2.68,0,'#4a4640')
  for(let i=-2;i<=5;i++){
   const y=.53*i+.18,lo=Math.max(-.68,y-2.23),hi=Math.min(.68,y-.11)
   if(hi>lo)put(new T.BoxGeometry((hi-lo)*Math.SQRT2,.185,.027).rotateZ(-Math.PI/4),t+(lo+hi)/2,y-(lo+hi)/2,s*.726,'#28252a')
  }
  box(t,1.57,s*.76,.69,1.16,.06,'#342b26')
  box(t,1.57,s*.81,.55,1.01,.058,'#1d2224')
 }
}
