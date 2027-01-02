// Street-facing elevations. Positions are projections onto the mapped outlines.
const clubFronts=new Map([
 [288154271,[439,31,'ДЕРЖАВНА НОТАРІАЛЬНА КОНТОРА','#193757']],
 [223252124,[611,175,'КНИЖКОВА ФАБРИКА','#314558']],
])
function clubLane(id,edges,h){
 const institution=clubFronts.get(id)
 if(!institution&&id!==1058013869)return
 const targets={
  1058013869:[565,159]
 }
 const [x,z,title,ink]=institution||targets[id]
 const score=e=>Math.hypot(e.x+e.dx*e.l/2-x,e.z+e.dz*e.l/2-z)
 const face=edges.reduce((a,b)=>score(a)<score(b)?a:b)
 const {l,boxAt:box,at,A}=face,m=l/2
 function label(t,d,y,w,height,text,color){
  const [X,Z]=at(t,d)
  letters(text,w,height,color,X,y,Z,A+Math.PI)
 }
 if(id===1058013869){
  for(const e of edges){
   e.boxAt(e.l/2,.085,.19,e.l,.38,.22,'#68665d')
   e.boxAt(e.l/2,.12,h+.27,e.l+.22,.15,.36,'#4e4b46')
  }
  garageDoors(id,face,Math.max(1,Math.floor(l/3.3)))
  return
 }
 if(institution){
  const factory=id===223252124
  if(factory){
   for(const e of edges){
    if(e.l<9)continue
    for(let i=.35;i<e.l;i+=6)e.boxAt(i,.21,h/2,.56,h,.53,'#bf987c')
    e.boxAt(e.l/2,.32,h-.1,e.l,.42,.71,'#9b795e')
   }
   box(m+8,.48,1.83,5.1,3.7,1,'#474545')
   for(let j=0;j<14;j++)box(m+8,1, .2+j*.25,4.76,.22,.07,'#757975')
  }
  const w=factory?8:4.7
  box(m,.27,1.74,w,3.48,.57,factory?'#b28162':'#ead9b9')
  box(m,.65,1.42,2.46,2.75,.34,'#473934')
  for(const s of [-1,1]){
   box(m+s*.56,.86,1.73,1,1.81,.06,'#46545d')
   box(m+s*.13,.95,1.36,.04,.47,.12,'#cfbda3')
   box(m+s*1.52,1.66,1.57,.14,3.14,.14,'#555353')
  }
  box(m,.97,2.87,w,.17,2.12,'#5f5751')
  box(m,.7,3.28,w,.69,.32,ink)
  label(m,.88,3.28,w-.08,.61,title,ink)
  label(m-1.83,.61,1.97,.73,.41,houseNumbers[id],ink)
  box(m,1.1,-.28,3.55,.91,2.32,'#a39c90')
  return
 }
}

const sotniCourts={
 1058015870:['komShed',komShedKit,komShedPlot,4],
 1058015872:['komDepot',komDepotKit,komDepotPlot,2],
 1058015873:['komStore',komStoreKit,komStorePlot,2],
 1058015874:['komBooth',komBoothKit,komBoothPlot,3],
 1058015878:['komLong',komLongKit,komLongPlot,2],
 288092139:['komFour',komFourKit,komFourPlot,3],
 288092140:['komSix',komSixKit,komSixPlot,6],
 288092141:['komThree',komThreeKit,komThreePlot,3],
 288092142:['komFive',komFiveKit,komFivePlot,1],
 431283796:['komSeven',komSevenKit,komSevenPlot,2],
 1058013868:['komSevenEast',komSevenEastKit,komSevenEastPlot,1],
 288154271:['bankOffice',bankOfficeKit,bankOfficePlot,3],
 288154272:['bankThree',bankThreeKit,bankThreePlot,3],
 288154273:['bankTwelve',bankTwelveKit,bankTwelvePlot,1],
 288156454:['bankEight',bankEightKit,bankEightPlot,1],
 288156455:['bankTen',bankTenKit,bankTenPlot,1],
 288204936:['bankSix',bankSixKit,bankSixPlot,1],
 288204927:['sotni60',sotni60Kit,sotni60Plot],
 288204934:['sotniYard34',sotniYard34Kit,sotniYard34Plot],
 288204935:['sotniYard35',sotniYard35Kit,sotniYard35Plot]
}
const sotniCourtPaths=[],sotniCourtAccess=[]
function addSotniCourt(id,edges,[x,z]){
 const [name,kit,[doors,rails,areas],index=1]=sotniCourts[id],e=edges[index]
 openParkKit(name,kit,x,z,0)
 if(id===288154271){
  const [,,title,ink]=clubFronts.get(id)
  for(const [t,h,w,b,text] of [[e.l/2,3.21,4.74,.61,title],[e.l/2-1.76,1.87,.71,.41,houseNumbers[id]]]){
   const [u,v]=e.at(t,.36)
   letters(text,w,b,ink,u,h,v,e.A+Math.PI)
  }
 }
 if(id===288204927){
  facadePart('sotni60Stairs',x,0,z)
  squareStairs.push({e,centre:doors[0],width:2.49,d:3.63,n:5,rise:.16,base:pad})
  displayedBusinesses.push(['Бояриня',...e.at(e.l/2+.92,.19)])
 }
 const f=parkFrame(e.x,e.z,e.A)
 for(const [t,d,w,b] of rails)f.solid(t,-d,w,b)
 for(const [t,d,w,b] of areas)sotniCourtPaths.push([...e.at(t,d),e.dx,e.dz,w/2,b/2])
 if(eastHomes[id]){
  const setback=eastHomes[id][1]
  yardApproaches.push({id,front:e,uDoor:doors[0],setback,walk:setback-3.55})
 }
 sotniCourtAccess.push({id,e,doors})
}

let sotniArchesFront
function addSotniArches(e,side){
 squareStairs.push({e:side,centre:side.l-2,width:2.8,d:1.95,n:3,rise:.14,base:pad})
 displayedBusinesses.push(['Паладіум',...side.at(side.l-2,.35)])
 sotniArchesFront=e
 openParkKit('sotniArches',sotniArchesKit,e.x,e.z,0)
 facadePart('sotniArchesStep',e.x,0,e.z)
 const frame=parkFrame(e.x,e.z,e.A)
 for(const [t,d,w,b] of sotniArchesRails)frame.solid(t,-d,w,b)
 squareStairs.push({e,centre:e.l/2,width:15.2,d:2.28,n:1,rise:.15,base:pad})
 displayedBusinesses.push(['Комод',...e.at(e.l/2,.27)])
}

// Front edge index, estimated window spacing and trim.
const clubRows={
 98649724:[5,3.54,'#58636b'],
 288154268:[2,3.7,'#515453'],
 288204939:[2,4.1,'#646057']
}
function clubRow(id,edges,levels,roof){
 const [face,spacing,trim]=clubRows[id],front=edges[face],h=levels.at(-1)
 const light='#eee5cd',stone='#83776d'
 pitchedRoof(id,h,roof,edges)
 for(const e of edges){
  const {boxAt:b,l}=e,street=e===front
  b(l/2,.119,.32,l,.64,.27,stone)
  b(l/2,.18,h-.18,l+.17,.24,.43,light)
  if(l<3.6)continue
  const n=Math.max(1,Math.round(l/(street?spacing:4.39))),w=l/n
  for(const t of [.38,l-.38]){
   b(t,.13,h*.5,.53,h,.28,light)
   const [x,z]=e.at(t,.37)
   batch(new T.CylinderGeometry(.062,.075,h,7),'#747570',x,h*.5,z)
  }
  for(let j=0;j<n;j++){
   const t=w*(j+.5)
   const door=street&&(j===Math.floor(n/2))
   const frame='#e2ded1'
   boulevardPane(b,t,.05,door?1.39:1.88,w*.51,door?2.67:1.7,frame,2)
   if(door){
    if(id===98649724){
     // An opaque entrance avoids the automatic shop display on tall panes.
     for(const side of [-1,1]){
      const leaf=t+side*w*.1275
      b(leaf,.192,1.01,w*.255-.085,1.72,.068,trim)
      b(leaf,.232,.67,w*.255-.21,.74,.035,'#465359')
      b(leaf,.19,2.34,w*.255-.085,.68,.054,'#364650')
      b(t+side*(w*.5-.25),.42,2.66,.08,.42,.09,trim)
      b(t+side*(w*.5-.25),.81,2.81,.08,.12,1.52,trim)
     }
    }
    b(t,.65,.055,w-.13,.15,1.42,stone)
    b(t,.84,2.95,w+.13,.16,1.85,trim)
    for(const s of [-1,1])b(t+s*.134,.34,1.24,.058,.49,.092,'#c6ad83')
   }
   for(let k=1;k<levels.length-1;k++){
    const y=levels[k]+1.68
    boulevardPane(b,t,.035,y,Math.min(w-.9,1.92),1.81,frame,3)
    if(street){
     b(t,.22,y+1.11,2.26,.15,.46,light)
    }
   }
  }
  if(street&&levels.length>2)b(l/2,.21,levels[1],l,.19,.47,light)
 }

}

// Service yards along Zamkova. The openings and cladding are reconstructed.
function zamWorkshop(id,edges,h,roof){
 const [face,,paint]=zamWorks[id],storage=id===284906160,garage=id===284906147
 pitchedRoof(id,h,roof,edges)
 for(const [i,e] of edges.entries()){
  const {boxAt:b,l}=e,loading=i===face
  if((id===131542633&&i===3)||(id===131542632&&i===1))continue
  const n=Math.max(1,Math.round(l/(garage?3.5:storage?8.9:6.4))),step=l/n
  b(l/2,.08,.28,l,.56,.25,'#76726c')
  b(l/2,.13,h-.22,l,.24,.31,'#827f76')
  for(let j=0;j<=n;j++){
   const t=Math.max(.15,Math.min(l-.15,j*step))
   b(t,.105,h/2,.33,h,.28,'#aca493')
   if(j===0||j===n){
    const [x,z]=e.at(t,.31)
    batch(new T.CylinderGeometry(.076,.076,h,8),'#676968',x,h/2,z)
   }
   if(j===n||step<3)continue
   const c=(j+.5)*step
   if(loading&&(garage||storage||j%3===0)){
    const w=Math.min(step-.49,storage?4.6:3.72),y=Math.min(h-.42,3.8)
    b(c,.1,y/2,w+.2,y+.2,.21,'#373937')
    b(c,.23,y/2,w,y,.09,paint)
    for(let k=1;k<10;k++)b(c,.3,k*y/10,w,.038,.045,'#414849')
    b(c,.55,y+.23,w+.47,.12,1.25,roof)
    for(const s of [-1,1])b(c+s*(w/2+.15),.25,.47,.13,.94,.13,'#cb963e')
   }else if(!garage&&(!storage||l<20)){
    boulevardPane(b,c,.04,h-.98,Math.min(3.55,step-.8),1.04,'#545d60',4)
   }
  }
 }
}

const cl3Angle=-Math.atan2(-19,-18.2)
const cl3Frame=parkFrame(563.7,203.43,cl3Angle)
let cl3Base
function clubThreeSteps(x,z){
 const t=(x-563.7)*Math.cos(cl3Angle)-(z-203.43)*Math.sin(cl3Angle)
 const d=-(x-563.7)*Math.sin(cl3Angle)-(z-203.43)*Math.cos(cl3Angle)
 if(d<0||d>3.86||Math.abs(t-13.45)>1.605)return null
 for(let j=6;j>=0;j--)if(d<=3.36-.289*j)return cl3Base+.148*(j+1)
 return cl3Base
}
function clubThree(){
 cl3Base=pad
 Object.assign(cityKit,clubThreeKit)
 for(const name of Object.keys(clubThreeKit))facadePart(name,563.7,0,203.43,cl3Angle)
 cl3Frame.solid(4.5,-1.03,5.53,2.06)
 for(const t of [9.07,20.44])cl3Frame.solid(t,-1.3,3.65,1.95)
 for(const t of [11.82,15.08])cl3Frame.solid(t,-1.73,.14,3.24)
}

const dormTwoFaces=[[465.6,123.42,38.5,40.5],[504.1,163.92,-12.1,11.41]].map(([x,z,u,v])=>{
 const a=-Math.atan2(v,u)
 return {x,z,a,f:parkFrame(x,z,a),mid:Math.hypot(u,v)/2}
})
let dormTwoBase
function dormTwoSteps(x,z){
 for(const e of dormTwoFaces){
  const t=(x-e.x)*Math.cos(e.a)-(z-e.z)*Math.sin(e.a)
  const d=-(x-e.x)*Math.sin(e.a)-(z-e.z)*Math.cos(e.a)
  if(d<0||d>1.98||Math.abs(t-e.mid)>1.435)continue
  return dormTwoBase+(d<=1.36?.39:d<=1.67?.26:.13)
 }
 return null
}
function clubDorm(){
 dormTwoBase=pad
 Object.assign(cityKit,clubDormKit)
 for(const name of Object.keys(clubDormKit))facadePart(name,465.6,0,123.42,dormTwoFaces[0].a)
 for(const {f,mid} of dormTwoFaces)for(const s of [-1,1])f.solid(mid+s*1.46,-.73,.16,1.49)
 const {f,mid,a}=dormTwoFaces[1]
 const [x,z]=f.at(mid+2.32,-.31)
 letters('ГУРТОЖИТОК №2',1.35,.27,'#2e4765',x,2.71,z,a+Math.PI)
 letters('2/35',.74,.22,'#2e4765',x,2.39,z,a+Math.PI)
}

const sotni31Angle=-Math.atan2(-20.11,23)
const sotni31Frame=parkFrame(505.7,96.61,sotni31Angle)
function sotni31(){
 Object.assign(cityKit,sotni31Kit)
 for(const name of Object.keys(sotni31Kit))facadePart(name,505.7,0,96.61,sotni31Angle)
 const f=sotni31Frame
 for(const s of [-1,1])f.solid(15.2+s*1.79,-1.08,.088,1.31)
 for(const t of [7.1,22.58]){
  const [x,z]=f.at(t,-1.12)
  if(free(x,z))plantTree(x,z,1,6.4+.88*Math.cos(t),t)
 }
 const [x,z]=f.at(27.5,-.35)
 letters('31/2',.74,.29,'#275385',x,4.99,z,sotni31Angle+Math.PI)
}

const sotni29Angle=-Math.atan2(-14.4,14.7)
const sotni29Frame=parkFrame(538.6,67.6,sotni29Angle)
let sotni29Base
function sotni29Steps(x,z){
 const t=(x-538.6)*Math.cos(sotni29Angle)-(z-67.6)*Math.sin(sotni29Angle)
 const d=-(x-538.6)*Math.sin(sotni29Angle)-(z-67.6)*Math.cos(sotni29Angle)
 if(d<0||d>2.28||Math.abs(t-8.37)>1.225)return null
 return sotni29Base+(d<=1.6?.402:d<=1.94?.268:.134)
}
function sotni29(){
 sotni29Base=pad
 Object.assign(cityKit,sotni29Kit)
 for(const name of Object.keys(sotni29Kit))facadePart(name,538.6,0,67.6,sotni29Angle)
 const f=sotni29Frame
 for(const s of [-1,1])f.solid(8.37+s*1.34,-1.76,.11,2.63)
 for(const t of [2.88,16.11]){
  const [x,z]=f.at(t,-2.14)
  if(free(x,z))plantTree(x,z,1,7.6+.7*Math.cos(t),t)
 }
 const [x,z]=f.at(8.37,-.35)
 letters('БАЗА ЕЛЕКТРИКИ',6.9,.68,'#2c3032',x,4.13,z,sotni29Angle+Math.PI)
 displayedBusinesses.push(['БАЗА ЕЛЕКТРИКИ',x,z])
}

const sotni54Angle=-Math.atan2(15.6,-18.8)
const sotni54Frame=parkFrame(536.5,41.7,sotni54Angle)
function sotni54(){
 Object.assign(cityKit,sotni54Kit)
 for(const name of Object.keys(sotni54Kit))facadePart(name,536.5,0,41.7,sotni54Angle)
 for(const t of [8,16.3]){
  const [x,z]=sotni54Frame.at(t,-1.18)
  if(free(x,z))plantTree(x,z,1,7.8+.6*Math.sin(t),t)
 }
}

const sotni56Angle=-Math.atan2(1.9,-6.3),sotni58Angle=-Math.atan2(7.6,-23.1)
const sotni56Frame=parkFrame(510.2,62.9,sotni56Angle),sotni58Frame=parkFrame(501.6,68.8,sotni58Angle)
let sotni58Base
function sotni58Steps(x,z){
 const t=(x-501.6)*Math.cos(sotni58Angle)-(z-68.8)*Math.sin(sotni58Angle)
 const d=-(x-501.6)*Math.sin(sotni58Angle)-(z-68.8)*Math.cos(sotni58Angle)
 if(d<0||d>2.31||Math.abs(t-12.16)>1.985)return null
 return sotni58Base+(d<=1.63?.36:d<=1.97?.24:.12)
}
function sotniShop(id){
 const small=id===288204932,kit=small?sotni56Kit:sotni58Kit
 const f=small?sotni56Frame:sotni58Frame,a=small?sotni56Angle:sotni58Angle
 Object.assign(cityKit,kit)
 for(const name of Object.keys(kit))facadePart(name,small?510.2:501.6,0,small?62.9:68.8,a)
 function sign(t,d,h,w,b,title,col){
  const [x,z]=f.at(t,-d)
  letters(title,w,b,col,x,h,z,a+Math.PI)
  displayedBusinesses.push([title,x,z])
 }
 if(small){
  sign(3.29,.49,3.77,3.28,.53,'М’ЯСНА КРАЇНА','#922b31')
  f.solid(5.96,-.74,.39,.41)
  for(const [x,z,u,v] of [[510.2,62.9,517.7,57.3],[503.9,64.8,501.6,68.8]])
   parkFrame((x+u)/2,(z+v)/2,-Math.atan2(v-z,u-x)).solid(0,0,Math.hypot(u-x,v-z),.13)
 }else{
  sotni58Base=pad
  for(const t of [8.44,17.92]){
   const [x,z]=f.at(t,-1.7)
   if(free(x,z))plantTree(x,z,1,7.9+.72*Math.sin(t),t)
  }
  for(const t of [10.33,13.99])f.solid(t,-.91,.31,1.66)
  f.solid(5.1,-.66,3,1.17)
  sign(5.1,1.31,1.94,2.77,.24,'ПОШТОМАТ №39974','#b72626')
  sign(12.16,1.58,3.23,3.96,.6,'АЛКОМ ПЛЮС','#612832')
 }
}

const sotni50Angle=-Math.atan2(3.2,-3.5),sotni52Angle=-Math.atan2(10.1,-13.6)
const sotni50Frame=parkFrame(567.2,6.49,sotni50Angle),sotni52Frame=parkFrame(560.6,14.39,sotni52Angle)
let sotni50Base
function sotni50Steps(x,z){
 const t=(x-567.2)*Math.cos(sotni50Angle)-(z-6.49)*Math.sin(sotni50Angle)
 const d=-(x-567.2)*Math.sin(sotni50Angle)-(z-6.49)*Math.cos(sotni50Angle)
 const r=Math.hypot(t-2.27,Math.max(0,d-.32))
 if(d<0||r>2.21)return null
 return sotni50Base+(r<=1.53?.408:r<=1.87?.272:.136)
}
function sotni50(){
 sotni50Base=pad
 Object.assign(cityKit,sotni50Kit)
 for(const name of Object.keys(sotni50Kit))facadePart(name,567.2,0,6.49,sotni50Angle)
 for(const t of [.85,3.69])sotni50Frame.solid(t,-1.18,.08,1.76)
 const [x,z]=sotni50Frame.at(2.37,-1.09)
 letters('ПЕРУКАРНЯ',4.15,.36,'#657499',x,3.46,z,sotni50Angle+Math.PI)
 const [u,v]=sotni50Frame.at(.83,-.2)
 letters('Жасмін',.83,.41,'#555568',u,5.04,v,sotni50Angle+Math.PI)
 displayedBusinesses.push(['Жасмін',x,z])
}
function sotni52(){
 Object.assign(cityKit,sotni52Kit)
 for(const name of Object.keys(sotni52Kit))facadePart(name,560.6,0,14.39,sotni52Angle)
 for(const [t,d,w,b] of [[2.1,.76,3.16,1.52],[14.6,.955,4.64,1.91],[7.34,1.04,4.71,2.01],[10.75,1.91,2.02,.96],[4.28,2.49,1.32,.1],[12.48,2.49,1.21,.1],[13.46,2.59,.05,1.23],[15.74,2.59,.05,1.23]])sotni52Frame.solid(t,-d,w,b)
}

const sotniWestSites={
 288204931:[428.7,85.91,-9.5,.5,1.98,sotni62Kit,[4.23,7.56]],
 288204929:[413,84.71,-10,1.3,6.38,sotni64Kit,[2.93]],
 288204928:[397.8,88.81,-10.6,.6,8.35,sotni66Kit,[1.78,5.75]]
}
function sotniWest(id){
 const [x,z,u,v,door,kit,trees]=sotniWestSites[id],a=-Math.atan2(v,u),f=parkFrame(x,z,a)
 Object.assign(cityKit,kit)
 for(const name of Object.keys(kit))facadePart(name,x,0,z,a)
 // Yard paths measure positive distance outwards, opposite to parkFrame.
 const front={x,z,at:(t,d)=>f.at(t,-d)}
 yardApproaches.push({id,front,uDoor:door,setback:id===288204931?14.4:id===288204928?14.8:15,walk:9})
 if(id!==288204931){
  for(const [start,end] of [[-.32,door-.99],[door+.99,Math.hypot(u,v)+.36]])
   f.solid((start+end)/2,-3.1,end-start,.16)
 }
 for(const t of trees){
  const [X,Z]=f.at(t,-2.36)
  if(free(X,Z))plantTree(X,Z,1,8.7+.75*Math.sin(t),t)
 }
 const [X,Z]=f.at(id===288204931?4.64:id===288204929?7.45:9.55,-.106)
 letters(houseNumbers[id],.49,.288,'#334c62',X,2.4,Z,a+Math.PI)
}
