// Street-facing elevations. Positions are projections onto the mapped outlines.
const clubFronts=new Map([
 [288154271,[439,31,'ДЕРЖАВНА НОТАРІАЛЬНА КОНТОРА','#193757']],
])
const millEightDoors=[]
const millBarriers=[]
const sotniCourts={
 279441856:['cy26',cy26Kit,cy26Plot,3],
 284906169:['cyLane1',cyLane1Kit,cyLane1Plot,3],
 583191449:['cy30a',cy30aKit,cy30aPlot,3],
 98662986:['cyHall',cyHallKit,cyHallPlot,1],
 132564101:['cyEast',cyEastKit,cyEastPlot,1],
 132564102:['cyWest',cyWestKit,cyWestPlot,0],
 132564103:['cyNorth',cyNorthKit,cyNorthPlot,3],
 141244581:['cyDepot',cyDepotKit,cyDepotPlot,3],
 154283270:['cy23',cy23Kit,cy23Plot,0],
 431573712:['cy80',cy80Kit,cy80Plot,0],
 1058021522:['cyKiosk',cyKioskKit,cyKioskPlot,0],
 1058021528:['cyShed',cyShedKit,cyShedPlot,1],
 1075662273:['cyLink',cyLinkKit,cyLinkPlot,2],
 1075662276:['cyLong',cyLongKit,cyLongPlot,2],
 279441852:['cy22',cy22Kit,cy22Plot,3],
 279441854:['cy24',cy24Kit,cy24Plot,3],
 279382366:['edgeKot26',edgeKot26Kit,edgeKot26Plot,1,edgeKot26Height],
 279382367:['edgeKot28',edgeKot28Kit,edgeKot28Plot,1,edgeKot28Height],
 279441858:['edgeBand',edgeBandKit,edgeBandPlot,3,edgeBandHeight],
 279441862:['edgeDru',edgeDruKit,edgeDruPlot,0,edgeDruHeight],
 284906163:['edgeZ14',edgeZ14Kit,edgeZ14Plot,2,edgeZ14Height],
 284906166:['edgeZ18',edgeZ18Kit,edgeZ18Plot,0,edgeZ18Height],
 284906170:['edgeLane3',edgeLane3Kit,edgeLane3Plot,3,edgeLane3Height],
 284906171:['edgeLane5',edgeLane5Kit,edgeLane5Plot,0,edgeLane5Height],
 284913888:['edgeFrank21',edgeFrank21Kit,edgeFrank21Plot,3,edgeFrank21Height],
 284913889:['edgeFrank23',edgeFrank23Kit,edgeFrank23Plot,3,edgeFrank23Height],
 583191448:['edgeDiamond',edgeDiamondKit,edgeDiamondPlot,0,edgeDiamondHeight],
 1163890752:['edgeCourt',edgeCourtKit,edgeCourtPlot,0,edgeCourtHeight],
 95929873:['mlChapel',mlChapelKit,mlChapelPlot,3],
 154283269:['mlSalon',mlSalonKit,mlSalonPlot,0],
 288074903:['mlAuto',mlAutoKit,mlAutoPlot,0],
 200224272:['mlTea',mlTeaKit,mlTeaPlot,1],
 284909392:['mlSixteen',mlSixteenKit,mlSixteenPlot,3],
 284909393:['mlSide',mlSideKit,mlSidePlot,2],
 // details() skips the initial 0.95 m bevel when indexing edges.
 1075662280:['mlRetail',mlRetailKit,mlRetailPlot,2],
 1075662281:['mlPawn',mlPawnKit,mlPawnPlot,1],
 1075662279:['mlYard',mlYardKit,mlYardPlot,2],
 1075662282:['mlBooth',mlBoothKit,mlBoothPlot,0],
 287953621:['zcBack',zcBackKit,zcBackPlot,3],
 288074904:['zcHip',zcHipKit,zcHipPlot,1],
 288074905:['zcShop',zcShopKit,zcShopPlot,2],
 288074895:['zcCurve',zcCurveKit,zcCurvePlot,0],
 1080793138:['zcWall',zcWallKit,zcWallPlot,4],
 1080793143:['zcCorner',zcCornerKit,zcCornerPlot,0],
 284906125:['zcY125',zcY125Kit,zcY125Plot,2],
 284906127:['zcY127',zcY127Kit,zcY127Plot,3],
 284906128:['zcY128',zcY128Kit,zcY128Plot,3],
 284906129:['zcY129',zcY129Kit,zcY129Plot,5],
 284906130:['zcY130',zcY130Kit,zcY130Plot,1],
 284906131:['zcY131',zcY131Kit,zcY131Plot,2],
 284906133:['zcY133',zcY133Kit,zcY133Plot,3],
 284906134:['zcY134',zcY134Kit,zcY134Plot,0],
 284906136:['zcY136',zcY136Kit,zcY136Plot,2],
 284906143:['zcY143',zcY143Kit,zcY143Plot,4],
 284906146:['zcY146',zcY146Kit,zcY146Plot,2],
 284906148:['zcY148',zcY148Kit,zcY148Plot,2],
 284906149:['zcY149',zcY149Kit,zcY149Plot,3],
 284906150:['zcY150',zcY150Kit,zcY150Plot,5],
 284906151:['zcY151',zcY151Kit,zcY151Plot,0],
 131542633:['zcHall',zcHallKit,zcHallPlot,2],
 131542632:['zcWing',zcWingKit,zcWingPlot,2],
 284906147:['zcGarage',zcGarageKit,zcGaragePlot,1],
 284906157:['zcBrick',zcBrickKit,zcBrickPlot,0],
 284906160:['zcStore',zcStoreKit,zcStorePlot,2],
 284906158:['zcAnnex',zcAnnexKit,zcAnnexPlot,1],
 284906159:['zcM24',zcM24Kit,zcM24Plot,0],
 284906162:['zcM30',zcM30Kit,zcM30Plot,0],
 284906165:['zcM16',zcM16Kit,zcM16Plot,3],
 284906167:['zcM20',zcM20Kit,zcM20Plot,3],
 284906173:['zcM26',zcM26Kit,zcM26Plot,0],
 284906174:['zcM32',zcM32Kit,zcM32Plot,1],
 284906175:['zcM34',zcM34Kit,zcM34Plot,2],
 284906177:['zcM36',zcM36Kit,zcM36Plot,1],
 134950647:['zcFirst4',zcFirst4Kit,zcFirst4Plot,5],
 284906123:['zcMain2',zcMain2Kit,zcMain2Plot,2],
 284906124:['zcFirst2',zcFirst2Kit,zcFirst2Plot,2],
 284906126:['zcFirst8',zcFirst8Kit,zcFirst8Plot,3],
 284906132:['zcFirst10',zcFirst10Kit,zcFirst10Plot,3],
 284906135:['zcSecond2',zcSecond2Kit,zcSecond2Plot,2],
 284906137:['zcSecond4',zcSecond4Kit,zcSecond4Plot,2],
 284906138:['zcRed',zcRedKit,zcRedPlot,3],
 284906139:['zcWest',zcWestKit,zcWestPlot,2],
 284906140:['zcLower',zcLowerKit,zcLowerPlot,3],
 284906141:['zcSouth',zcSouthKit,zcSouthPlot,3],
 284906144:['zcCourt',zcCourtKit,zcCourtPlot,3],
 284906145:['zcBlue',zcBlueKit,zcBluePlot,3],
 284906152:['zcMain4',zcMain4Kit,zcMain4Plot,0],
 284906153:['zcMain6',zcMain6Kit,zcMain6Plot,4],
 284906154:['zcThird8',zcThird8Kit,zcThird8Plot,4],
 284906155:['zcThird10',zcThird10Kit,zcThird10Plot,1],
 284906156:['zcMain12',zcMain12Kit,zcMain12Plot,2],
 279441865:['dru3',dru3Kit,dru3Plot,3],
 279441867:['dru5',dru5Kit,dru5Plot,0],
 280631133:['druShop',druShopKit,druShopPlot,0],
 1450768120:['dru7a',dru7aKit,dru7aPlot,0],
 279652454:['zal79',zal79Kit,zal79Plot,1],
 279652455:['zal81',zal81Kit,zal81Plot,1],
 279652456:['zal83',zal83Kit,zal83Plot,1],
 279652457:['zal85',zal85Kit,zal85Plot,2],
 279652458:['zal87',zal87Kit,zal87Plot,1],
 279656086:['zal62',zal62Kit,zal62Plot,3],
 279656087:['zal64',zal64Kit,zal64Plot,3],
 279656089:['zal66',zal66Kit,zal66Plot,3],
 279869207:['zalLane10',zalLane10Kit,zalLane10Plot,3],
 279869208:['zalLane8',zalLane8Kit,zalLane8Plot,3],
 279875336:['zalLane13',zalLane13Kit,zalLane13Plot,1],
 279875338:['zalLane11',zalLane11Kit,zalLane11Plot,2],
 279875340:['zalLane9',zalLane9Kit,zalLane9Plot,1],
 279648708:['kot50',kot50Kit,kot50Plot,1],
 279652079:['kot48',kot48Kit,kot48Plot,2],
 279652080:['kot46',kot46Kit,kot46Plot,0],
 279652083:['kot44',kot44Kit,kot44Plot,0],
 279652084:['kot52',kot52Kit,kot52Plot,1],
 279652085:['kot54',kot54Kit,kot54Plot,1],
 279652086:['kot52a',kot52aKit,kot52aPlot,3],
 279652087:['kot56',kot56Kit,kot56Plot,1],
 279652088:['kot58',kot58Kit,kot58Plot,1],
 279875367:['kot29',kot29Kit,kot29Plot,3],
 279875368:['kot31',kot31Kit,kot31Plot,3],
 279875369:['kot33',kot33Kit,kot33Plot,3],
 279648705:['kotFriend',kotFriendKit,kotFriendPlot,0],
 98649724:['kot42',kot42Kit,kot42Plot,2],
 279437488:['kot25lane',kot25laneKit,kot25lanePlot,2],
 279437489:['kot23',kot23Kit,kot23Plot,3],
 279437490:['kot23a',kot23aKit,kot23aPlot,3],
 279437491:['kot21',kot21Kit,kot21Plot,3],
 279437492:['kot19',kot19Kit,kot19Plot,2],
 279437493:['kot17a',kot17aKit,kot17aPlot,2],
 279437494:['kot17',kot17Kit,kot17Plot,2],
 279382363:['kot24',kot24Kit,kot24Plot,1],
 279382368:['kot30',kot30Kit,kot30Plot,1],
 279382369:['kot32',kot32Kit,kot32Plot,1],
 279382370:['kot34',kot34Kit,kot34Plot,1],
 279382371:['kot36',kot36Kit,kot36Plot,1],
 279382372:['kot40',kot40Kit,kot40Plot,1],
 287755274:['nadr39',nadr39Kit,nadr39Plot,0],
 287755273:['nadr41',nadr41Kit,nadr41Plot,0],
 287755272:['frank37',frank37Kit,frank37Plot,0],
 284913886:['frank10',frank10Kit,frank10Plot,0],
 287953603:['nadr38',nadr38Kit,nadr38Plot,1],
 287953594:['nadr48',nadr48Kit,nadr48Plot,2],
 287953591:['nadr50',nadr50Kit,nadr50Plot,2],
 287953588:['nadr52',nadr52Kit,nadr52Plot,2],
 288074900:['lane1',lane1Kit,lane1Plot,2],
 288074901:['lane3',lane3Kit,lane3Plot,3],
 284913881:['frank1',frank1Kit,frank1Plot,3],
 284913882:['frank2',frank2Kit,frank2Plot,3],
 284913883:['frank4',frank4Kit,frank4Plot,3],
 284913884:['frank6',frank6Kit,frank6Plot,3],
 284913885:['frank8',frank8Kit,frank8Plot,3],
 284913890:['frank19',frank19Kit,frank19Plot,5],
 287953596:['nadr46',nadr46Kit,nadr46Plot,3],
 287953598:['nadr44',nadr44Kit,nadr44Plot,2],
 287953604:['nadr42',nadr42Kit,nadr42Plot,1],
 287953600:['nadr40',nadr40Kit,nadr40Plot,1],
 288074886:['pek3',pek3Kit,pek3Plot,1],
 288074887:['pek5',pek5Kit,pek5Plot,1],
 288074888:['pek9',pek9Kit,pek9Plot,1],
 288074889:['pek11',pek11Kit,pek11Plot,0],
 288074890:['pek13',pek13Kit,pek13Plot,0],
 288074891:['pek7',pek7Kit,pek7Plot,0],
 288074892:['pek15',pek15Kit,pek15Plot,1],
 288074896:['pek10',pek10Kit,pek10Plot,2],
 288074897:['pek8',pek8Kit,pek8Plot,3],
 288074898:['pek6',pek6Kit,pek6Plot,2],
 288074899:['pek4',pek4Kit,pek4Plot,2],
 288048007:['holubCorner',holubCornerKit,holubCornerPlot,2],
 288048011:['holub16',holub16Kit,holub16Plot,2],
 288048021:['holub18',holub18Kit,holub18Plot,2],
 288048022:['holub22',holub22Kit,holub22Plot,2],
 132197980:['holubWorks',holubWorksKit,holubWorksPlot,11],
 287953616:['holub19',holub19Kit,holub19Plot,0],
 287953619:['holub25',holub25Kit,holub25Plot,0],
 288074893:['holub30',holub30Kit,holub30Plot,2],
 288074894:['holub28',holub28Kit,holub28Plot,2],
 287953615:['holub17',holub17Kit,holub17Plot,1],
 287953614:['holub15',holub15Kit,holub15Plot,0],
 288068003:['holub26',holub26Kit,holub26Plot,3],
 287951108:['sim21',sim21Kit,sim21Plot,1],
 287953609:['sim32',sim32Kit,sim32Plot,3],
 287953611:['sim30',sim30Kit,sim30Plot,3],
 287953612:['sim28',sim28Kit,sim28Plot,3],
 287953613:['sim26',sim26Kit,sim26Plot,3],
 288048017:['sim15',sim15Kit,sim15Plot,1],
 288048018:['sim17',sim17Kit,sim17Plot,1],
 288048020:['sim13',sim13Kit,sim13Plot,1],
 288068004:['sim20',sim20Kit,sim20Plot,3],
 288068005:['sim18',sim18Kit,sim18Plot,2],
 288068007:['sim16',sim16Kit,sim16Plot,3],
 288068008:['sim12',sim12Kit,sim12Plot,3],
 288068010:['sim10',sim10Kit,sim10Plot,3],
 288068011:['sim14',sim14Kit,sim14Plot,3],
 288048012:['simFive',simFiveKit,simFivePlot,1],
 288048013:['simSeven',simSevenKit,simSevenPlot,1],
 288068002:['simEight',simEightKit,simEightPlot,3],
 288048019:['simBarn',simBarnKit,simBarnPlot,1],
 288048014:['simNine',simNineKit,simNinePlot,1],
 288048016:['simEleven',simElevenKit,simElevenPlot,1],
 288015053:['lebStreetSeven',lebStreetSevenKit,lebStreetSevenPlot,1],
 288015054:['lebStreetFive',lebStreetFiveKit,lebStreetFivePlot,1],
 288015055:['lebStreetNine',lebStreetNineKit,lebStreetNinePlot,1],
 288015064:['lebStreetFour',lebStreetFourKit,lebStreetFourPlot,3],
 154283275:['lebStreetStore',lebStreetStoreKit,lebStreetStorePlot,3],
 288015049:['lebLaneFive',lebLaneFiveKit,lebLaneFivePlot,3],
 288015050:['lebLaneSeven',lebLaneSevenKit,lebLaneSevenPlot,3],
 288015051:['lebLaneNine',lebLaneNineKit,lebLaneNinePlot,3],
 288015052:['lebLaneEleven',lebLaneElevenKit,lebLaneElevenPlot,3],
 288015060:['nechNine',nechNineKit,nechNinePlot,1],
 288048006:['nechTen',nechTenKit,nechTenPlot,3],
 288015059:['nechEleven',nechElevenKit,nechElevenPlot,1],
 288048009:['nechTwelve',nechTwelveKit,nechTwelvePlot,3],
 288015058:['nechThirteen',nechThirteenKit,nechThirteenPlot,1],
 288048008:['nechFourteen',nechFourteenKit,nechFourteenPlot,3],
 154283279:['nechWorks',nechWorksKit,nechWorksPlot,0],
 288048002:['nechTwo',nechTwoKit,nechTwoPlot,3],
 288015063:['nechThree',nechThreeKit,nechThreePlot,1],
 288048003:['nechFour',nechFourKit,nechFourPlot,3],
 288015062:['nechFive',nechFiveKit,nechFivePlot,1],
 288048005:['nechSix',nechSixKit,nechSixPlot,3],
 288015061:['nechSeven',nechSevenKit,nechSevenPlot,1],
 288048010:['nechEight',nechEightKit,nechEightPlot,5],
 154283268:['millFifteen',millFifteenKit,millFifteenPlot,2],
 288048004:['millEleven',millElevenKit,millElevenPlot,0],
 95929665:['millEight',millEightKit,millEightPlot,0],
 96712817:['millSix',millSixKit,millSixPlot,4],
 154283273:['millSeven',millSevenKit,millSevenPlot,3],
 154283274:['millNine',millNineKit,millNinePlot,0],
 96712812:['millFour',millFourKit,millFourPlot,2],
 96712811:['millFourA',millFourAKit,millFourAPlot,2],
 96712813:['preNine',preNineKit,preNinePlot,3],
 96712810:['preEleven',preElevenKit,preElevenPlot,3],
 1058013869:['pressGarages',pressGaragesKit,pressGaragesPlot,2],
 1058015868:['pressShed',pressShedKit,pressShedPlot,5],
 1058015881:['komNorth',komNorthKit,komNorthPlot,4],
 1058005747:['kyivPass',kyivPassKit,kyivPassPlot,0],
 1058005748:['kyivWorkshop',kyivWorkshopKit,kyivWorkshopPlot,0],
 1058005749:['kyivBay',kyivBayKit,kyivBayPlot,3],
 1058005750:['kyivUtility',kyivUtilityKit,kyivUtilityPlot,0],
 1058005751:['kyivService',kyivServiceKit,kyivServicePlot,0],
 1058005752:['kyivCorner',kyivCornerKit,kyivCornerPlot,2],
 223252124:['pressYard',pressYardKit,pressYardPlot,8],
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
const preobFronts=[]
const sotniCourtPaths=[],sotniCourtAccess=[]
function addSotniCourt(id,edges,[x,z]){
 const [name,kit,[doors,rails,areas],index=1]=sotniCourts[id],e=edges[index]
 openParkKit(name,kit,x,z,0)
 if(id===288048004){
  facadePart(name+'Stairs',x,0,z)
  squareStairs.push({e,centre:1.49,width:2.52,d:2.64,n:6,rise:.16,base:pad})
  squareStairs.push({e:edges[10],centre:1.1,width:2.22,d:2.64,n:6,rise:.16,base:pad})
  sotniCourtPaths.push([...edges[10].at(1.1,1.93),edges[10].dx,edges[10].dz,1.705,1.93])
 }
 if(id===154283268){
  facadePart(name+'Stairs',x,0,z)
  squareStairs.push({e,centre:doors[0],width:2.44,d:1.8,n:2,rise:.15,base:pad})
  const side=edges[0]
  sotniCourtPaths.push([...side.at(side.l/2,1.04),side.dx,side.dz,side.l/2,1.04])
  for(const t of [5.67,14.4]){
   const [u,v]=side.at(t,3.54)
   if(free(u,v))plantTree(u,v,1,8.4,t)
  }
 }
 if(name==='holubCorner'){
  const side=edges[3],frame=parkFrame(side.x,side.z,side.A)
  for(const t of [.35,side.l-.35])frame.solid(t,-.71,.29,.29)
 }
 if(name==='holubWorks'){
  facadePart(name+'Stairs',x,0,z)
  squareStairs.push({e,centre:doors[0],width:4.01,d:3.55,n:7,rise:.16,base:pad})
 }else if(name.startsWith('nech')||name.startsWith('lebLane')||name.startsWith('lebStreet')||/^(lane|frank|nadr|kot|zal|dru|zc|ml|edge|cy)/.test(name)||name.startsWith('pek')||name.startsWith('holub')||name.startsWith('sim')){
  for(const t of ({frank4:[2.2,11.8],lane3:[5.6],nadr40:[6.5],pek7:[1.07],pek9:[8.95],pek13:[12.3,18.3],pek6:[4.8],pek15:[2.5],holub15:[4.2],simFive:[1.37],simSeven:[3.8,18.1],simNine:[2.17],simEight:[10.23],lebStreetFive:[1.9],lebStreetSeven:[9.5],lebStreetFour:[1.6],lebLaneSeven:[2.15,6.8],lebLaneEleven:[8.4],nechFour:[1.24,9.89],nechSix:[1.42],nechThree:[1.65],nechFive:[10.7]})[name]||[]){
   const [u,v]=e.at(t,2.24)
   if(free(u,v))plantTree(u,v,1,6.11+t*.22,t)
  }
  facadePart(name+'Stairs',x,0,z)
  squareStairs.push({e,centre:doors[0],width:2.04,d:1.69,n:2,rise:.14,base:pad})
 }
 if(id===95929665){
  facadePart('millEightStairs',x,0,z)
  for(const [i,t,offset,w,d,n] of millEightEntries){
   const side=edges[i],f=parkFrame(side.x,side.z,side.A)
   f.solid(t,-offset/2,w,offset)
   squareStairs.push({e:side,centre:t,width:w+.21,d,n,rise:.142,base:pad})
   millEightDoors.push([side,t,offset,d])
   sotniCourtPaths.push([...side.at(t,d/2),side.dx,side.dz,w/2,d/2])
  }
  for(const [i,t,title,w,y,c] of [[2,3.43,'ПриватБанк',6.41,3.44,'#338551'],[3,6.78,'Буквоїд',2.73,3.24,'#285447']]){
   const [u,v]=edges[i].at(t,.32)
   letters(title,w,.47,c,u,y,v,edges[i].A+Math.PI)
   displayedBusinesses.push([title,u,v])
  }
  for(const t of [4.6,18.3,22.94]){
   const [u,v]=e.at(t,5.23)
   if(free(u,v))plantTree(u,v,1,6.5+t*.12,t)
  }
 }
 if(id===96712817||id===154283273||id===154283274){
  const [steps,titles,solids]=id===96712817?millSixShops:id===154283273?millSevenShops:millNineShops
  facadePart(name+'Stairs',x,0,z)
  for(const [i,a,t,b,w,d] of solids){
   const [u,v]=id===154283274?[x,z]:[edges[i].x,edges[i].z]
   parkFrame(u,v,a).solid(t,b,w,d)
   millBarriers.push([u+t*Math.cos(a)+b*Math.sin(a),v-t*Math.sin(a)+b*Math.cos(a)])
  }
  if(id===154283274){
   const [u,v]=e.at(4.28,2.79)
   if(free(u,v))plantTree(u,v,1,9.3,5.3)
  }
  for(const [centre,width,d,n,rise] of steps)squareStairs.push({e,centre,width,d,n,rise,base:pad})
  for(const [text,t,d,y,w,h,c] of titles){
   const [u,v]=e.at(t,d)
   letters(text,w,h,c,u,y,v,e.A+Math.PI)
   displayedBusinesses.push([text,u,v])
  }
 }
 if(id===96712812){
  const street=edges[4]
  for(const [t,h] of [[4.5,9.6],[27.2,12.4]]){
   const [u,v]=street.at(t,7.8)
   if(free(u,v))plantTree(u,v,1,h,t)
  }
  facadePart('millFourStairs',x,0,z)
  for(const [centre,label] of [[6.92,'Перукарня'],[15.95,'FLAO café']]){
   squareStairs.push({e:street,centre,width:2.68,d:1.66,n:2,rise:.146,base:pad})
   const [u,v]=street.at(centre,.34)
   letters(label,3.15,.42,'#674535',u,3.99,v,street.A+Math.PI)
   displayedBusinesses.push([label,u,v])
  }
 }
 if(id===96712813||id===96712810){
  const front=edges[1],west=edges[0]
  if(id===96712813)parkFrame(west.x,west.z,west.A).solid(4.945,-.68,9.8,.26)
  for(const [t,d,type,h] of id===96712813?preNineGarden:preElevenGarden){
   const [u,v]=front.at(t,d)
   if(free(u,v))plantTree(u,v,type,h,t)
  }
  sotniCourtPaths.push([...front.at(front.l/2,1.53),front.dx,front.dz,front.l/2,1.42])
  preobFronts.push({id,front,west})
 }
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
 if(name.startsWith('ml')){
  const label={mlSalon:'Салон',mlTea:'Велико-Британія',mlSixteen:'Твої улюблені',mlAuto:'Автомагазин',mlPawn:'Ломбард'}[name]
  if(label)displayedBusinesses.push([label,...e.at(e.l/2,.61)])
 }
 if(eastHomes[id]){
  const setback=eastHomes[id][1]
  yardApproaches.push({id,front:e,uDoor:doors[0],setback,walk:setback-3.55})
 }
 if(name==='zcMain2'||name==='zcFirst2'){
  const length=areas[0][3]
  zamAccess.push({id,front:e,uDoor:doors[0],length})
 }
 if(id>=1058005747&&id<=1058005752)hotelYardDoors.push({id,e})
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
