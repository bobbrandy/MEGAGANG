"""Нечуя-Левицкого, Петра Лебединцева Симиренко и Голубиная. Панорамы 2011, дворы и размеры по оценке."""
import json,sys
from math import hypot,atan2,pi,sin,cos
from mesh_kit import bar,bm,rod
from square_kit import rotate,face
from site_export import root,scene,finish,export
from flats_joinery import pane,balcony
from holubyna import meeting_house,balustrade,works_wall,north_wall
import pekarska,franko_yards,kotlia,zalizniaka,druzhby,zamkovi,mlynova_east,south_detail,court_yards
from sim_details import street_details,window_detail,posts

# street edge in original OSM order, eaves, masonry, roof, bays, entrance, fence
houses={
 '279441856':('cy26',3,3.54,'e4e0d4','535862',3,0,'b6bec3'),
 '284906169':('cyLane1',3,3.47,'e6dbcd','545451',5,3,'656a60'),
 '583191449':('cy30a',3,6.12,'ce9674','6d5f57',3,1,'584c41'),
 '98662986':('cyHall',1,3.98,'bca992','686763',4,1,None),
 '132564101':('cyEast',1,3.18,'bb8263','625855',7,0,None),
 '132564102':('cyWest',0,3.07,'e3dcd1','606561',6,5,None),
 '132564103':('cyNorth',3,3.2,'cc9574','67574c',6,2,None),
 '141244581':('cyDepot',3,6.32,'c7bea9','58585a',8,3,None),
 '154283270':('cy23',0,3.64,'d4ad8e','67665c',3,1,'4c483f'),
 '431573712':('cy80',0,3.42,'d6c6b7','66594b',3,1,'4b635e'),
 '1058021522':('cyKiosk',0,3.11,'c69879','545559',2,1,None),
 '1058021528':('cyShed',1,3.4,'c4bcb0','626364',3,0,None),
 '1075662273':('cyLink',2,3.08,'faf4e1','899699',2,0,None),
 '1075662276':('cyLong',2,3.5,'bdb6a8','51524f',14,6,None),
 '279441852':('cy22',3,3.22,'e4d4bb','69645e',2,0,'596054'),
 '279441854':('cy24',3,3.36,'dac3ad','575356',3,2,'586169'),
 '279382366':('edgeKot26',1,3.33,'e1c4a4','716963',3,1,'584c42'),
 '279382367':('edgeKot28',1,3.32,'e8e7e1','676660',3,2,None),
 '279441858':('edgeBand',3,3.57,'d7bca2','6e625d',3,0,'586e62'),
 '279441862':('edgeDru',0,6.17,'d2b999','735442',4,1,None),
 '284906163':('edgeZ14',2,3.35,'e5e3d8','666363',3,0,None),
 '284906166':('edgeZ18',0,3.47,'e9e7dc','824339',4,3,None),
 '284906170':('edgeLane3',3,3.13,'d8cbb1','565351',2,0,'657269'),
 '284906171':('edgeLane5',0,3.33,'b8815b','875f4a',4,1,'705040'),
 '284913888':('edgeFrank21',3,3.26,'dad7c8','615e59',4,2,'465c58'),
 '284913889':('edgeFrank23',3,3.41,'b47f61','696663',4,0,'426c6a'),
 '583191448':('edgeDiamond',0,6.01,'dedecb','514d4d',2,1,None),
 '1163890752':('edgeCourt',0,3.63,'d4c3a9','68645f',5,1,'75615c'),
 '95929873':('mlChapel',3,4.1,'eeefe7','357965',5,2,None),
 '154283269':('mlSalon',0,6.65,'dfb887','85463a',5,0,None),
 '288074903':('mlAuto',0,3.98,'e5e3db','424953',5,3,None),
 '200224272':('mlTea',1,3.94,'e5e3df','844644',3,1,None),
 '284909392':('mlSixteen',3,4.03,'c99779','8a4739',3,1,None),
 '284909393':('mlSide',2,3.48,'ddd5c1','716458',3,1,'695e50'),
 '1075662280':('mlRetail',3,3.68,'d9d4c3','964339',7,3,None),
 '1075662281':('mlPawn',1,3.81,'cdced1','77777d',7,3,None),
 '1075662279':('mlYard',2,3.07,'b9b3a5','695f54',6,2,None),
 '1075662282':('mlBooth',0,3.19,'bdb8ae','74777a',2,1,None),
 '287953621':('zcBack',3,3.54,'ded4b9','5f6365',2,1,'807764'),
 '288074904':('zcHip',1,3.25,'dbccb0','6b635b',3,1,'636959'),
 '288074905':('zcShop',2,3.87,'c48e73','90483e',3,1,None),
 '288074895':('zcCurve',0,9.84,'afb4b7','62686a',3,1,None),
 '1080793138':('zcWall',4,3.06,'a5795e','736b61',5,1,None),
 '1080793143':('zcCorner',0,6.51,'c6b8a6','59544f',4,3,None),
 '284906125':('zcY125', 2, 3.25, 'b68c6d', '73675b', 4, 2, None),
 '284906127':('zcY127', 3, 3.48, 'e3e0d9', '666761', 4, 1, '526b61'),
 '284906128':('zcY128', 3, 3.39, 'ccb997', '878784', 3, 2, '4f6e54'),
 '284906129':('zcY129', 5, 3.61, 'dfc9a6', '5e5651', 4, 2, None),
 '284906130':('zcY130', 1, 2.95, 'd5d0be', '746858', 3, 1, None),
 '284906131':('zcY131', 2, 3.15, 'a55d43', '848789', 3, 1, None),
 '284906133':('zcY133', 3, 2.99, 'c5bdb0', '6b675e', 2, 1, None),
 '284906134':('zcY134', 0, 3.14, 'd5dcda', 'a2a7ac', 3, 1, None),
 '284906136':('zcY136', 2, 2.92, 'af9474', '595957', 3, 1, None),
 '284906143':('zcY143', 4, 3.34, 'c9aa8b', '934f3b', 2, 0, None),
 '284906146':('zcY146', 2, 3.06, 'b68465', '817365', 2, 0, None),
 '284906148':('zcY148', 2, 2.94, 'beae97', '6c6862', 2, 1, None),
 '284906149':('zcY149', 3, 3.6, 'bd845d', '6f645a', 5, 1, '6c5143'),
 '284906150':('zcY150', 5, 3.38, 'c18358', '7b5850', 3, 1, None),
 '284906151':('zcY151', 0, 3.21, 'a47558', '644c45', 3, 0, None),
 '131542633':('zcHall',2,4.35,'eee9da','68655e',4,0,None),
 '131542632':('zcWing',2,4.35,'efebde','706e65',19,12,None),
 '284906147':('zcGarage',1,3.05,'bba68f','655950',12,1,None),
 '284906157':('zcBrick',0,4.15,'bb805d','555454',11,9,None),
 '284906160':('zcStore',2,5.23,'d3cdbf','878985',6,2,None),
 '284906158':('zcAnnex',1,3.75,'e8e4d8','716d66',3,2,'63766c'),
 '284906159':('zcM24',0,4.52,'b75837','827f76',7,5,None),
 '284906162':('zcM30',0,3.54,'e2d9c6','777366',3,2,'685e50'),
 '284906165':('zcM16',3,3.29,'e1dfd7','733f37',3,1,None),
 '284906167':('zcM20',3,3.47,'c9b196','726b66',4,0,'64554c'),
 '284906173':('zcM26',0,4.16,'e3e1d7','887448',4,3,'594f46'),
 '284906174':('zcM32',1,4.58,'d09a74','525757',5,1,'b6b1a3'),
 '284906175':('zcM34',2,3.25,'c2997e','666767',4,2,'395949'),
 '284906177':('zcM36',1,5.92,'ded4bd','844939',6,4,'41584b'),
 '134950647':('zcFirst4', 5, 3.48, 'b98661', '54555b', 4, 2, '456659'),
 '284906123':('zcMain2', 2, 3.89, 'e2c599', '954e41', 5, 1, '526442'),
 '284906124':('zcFirst2', 2, 4.19, 'ded9cc', '585451', 5, 4, None),
 '284906126':('zcFirst8', 3, 3.24, 'e8e4d7', '808178', 3, 0, '657363'),
 '284906132':('zcFirst10', 3, 3.38, 'c38d6e', '5e6267', 3, 2, None),
 '284906135':('zcSecond2', 2, 3.34, 'dedbd1', '865346', 3, 1, None),
 '284906137':('zcSecond4', 2, 3.28, 'e3e0db', '555457', 3, 0, None),
 '284906138':('zcRed', 3, 5.32, 'b34e30', '646560', 3, 1, None),
 '284906139':('zcWest', 2, 4.65, 'bc754d', '545250', 4, 3, None),
 '284906140':('zcLower', 3, 3.22, 'd2c5ad', '877462', 2, 0, None),
 '284906141':('zcSouth', 3, 3.43, 'bbb7a7', '76695f', 2, 1, None),
 '284906144':('zcCourt', 3, 3.13, 'dcd9cd', '948d79', 2, 1, None),
 '284906145':('zcBlue', 3, 3.12, 'e1e0db', '525155', 2, 1, None),
 '284906152':('zcMain4', 0, 3.45, 'dfc3a2', '5c605f', 3, 0, '647457'),
 '284906153':('zcMain6', 4, 3.66, 'b58061', '5c5a59', 5, 3, '556863'),
 '284906154':('zcThird8', 4, 3.51, 'b07853', '6c5647', 6, 1, '754738'),
 '284906155':('zcThird10', 1, 3.58, 'e5e5e3', '575455', 3, 2, None),
 '284906156':('zcMain12', 2, 3.36, 'e7e2d9', '8c8f8e', 4, 1, '577468'),
 '279441865':('dru3',3,3.98,'bb8066','673e39',5,1,'536456'),
 '279441867':('dru5',0,3.61,'e1dfd4','6e645d',2,1,'387763'),
 '280631133':('druShop',0,3.51,'e2cd90','224aaa',5,3,None),
 '1450768120':('dru7a',0,3.23,'e6e2d9','555557',2,0,'817367'),
 '279652454':('zal79',1,3.26,'cfb598','887467',3,2,'516253'),
 '279652455':('zal81',1,3.08,'e2d9c5','766858',3,0,None),
 '279652456':('zal83',1,3.54,'b37354','57595d',4,1,None),
 '279652457':('zal85',2,3.76,'dbd0b8','875347',3,1,'4c7561'),
 '279652458':('zal87',1,3.25,'dedbd1','815145',3,0,None),
 '279656086':('zal62',3,3.33,'e4e6df','8c8370',4,1,None),
 '279656087':('zal64',3,3.51,'d7d9d3','72736f',2,0,'618070'),
 '279656089':('zal66',3,3.82,'bd8669','5b5149',5,3,'465d75'),
 '279869207':('zalLane10',3,3.29,'d8d8d1','5c6061',4,1,None),
 '279869208':('zalLane8',3,5.92,'9b5b40','675552',3,2,None),
 '279875336':('zalLane13',1,3.45,'e3e3da','73695e',4,3,None),
 '279875338':('zalLane11',2,3.17,'e6e5dc','818164',4,2,None),
 '279875340':('zalLane9',1,3.19,'b66a44','46593a',3,0,'687164'),
 '279648708':('kot50',1,4.24,'b95e3b','324353',3,2,'a65739'),
 '279652079':('kot48',2,3.54,'e7dac8','7a6857',3,1,'786157'),
 '279652080':('kot46',0,3.16,'d7d1bb','6d685d',3,0,None),
 '279652083':('kot44',0,3.35,'c2ab92','605453',3,2,None),
 '279652084':('kot52',1,3.48,'d9d4c3','786860',3,2,'525755'),
 '279652085':('kot54',1,6.17,'bc6842','50494a',3,0,'654e48'),
 '279652086':('kot52a',3,3.72,'d8d1c5','8b705a',3,1,'724e3f'),
 '279652087':('kot56',1,3.37,'bb845f','7b7869',3,0,'355d42'),
 '279652088':('kot58',1,3.23,'ddded4','696763',2,1,'665d54'),
 '279875367':('kot29',3,3.46,'aa785c','5d5857',2,0,'675244'),
 '279875368':('kot31',3,6.83,'d9d9cf','535158',3,1,'635b54'),
 '279875369':('kot33',3,3.66,'eae7df','46484e',3,2,'315949'),
 '279648705':('kotFriend',0,3.29,'b0b4b1','96433e',4,0,None),
 '98649724':('kot42',2,3.78,'c0d8bc','616362',11,6,None),
 '279437488':('kot25lane',2,2.95,'b2cdcc','686661',2,0,'677c7a'),
 '279437489':('kot23',3,4.14,'b46547','463c39',3,1,'824936'),
 '279437490':('kot23a',3,3.54,'bf775a','544846',3,0,'6f5146'),
 '279437491':('kot21',3,3.26,'e6e3db','60636b',3,2,'74695c'),
 '279437492':('kot19',2,3.15,'eae8df','686d76',4,1,None),
 '279437493':('kot17a',2,3.62,'bd7855','615c59',4,3,'6b5144'),
 '279437494':('kot17',2,6.12,'f1eee5','505765',3,0,'3f6351'),
 '279382363':('kot24',1,3.26,'eae7df','666760',3,2,'46433e'),
 '279382368':('kot30',1,3.64,'e2cbbf','b33825',4,1,'473835'),
 '279382369':('kot32',1,6.18,'dededa','224576',3,0,None),
 '279382370':('kot34',1,6.31,'ae6547','484647',3,0,None),
 '279382371':('kot36',1,6.37,'dfded8','4b4945',3,2,'78726d'),
 '279382372':('kot40',1,3.17,'e6e8df','843830',3,1,'536453'),
 '287755274':('nadr39',0,3.54,'bc856b','524847',3,2,'385d43'),
 '287755273':('nadr41',0,3.33,'d7d2c7','515963',4,1,'4c6056'),
 '287755272':('frank37',0,6.14,'eee9dd','993b35',3,1,'392e31'),
 '284913886':('frank10',0,3.41,'e5dcc9','746657',3,0,'666155'),
 '287953603':('nadr38',1,3.21,'eeeae2','9a9181',4,3,None),
 '287953594':('nadr48',2,3.46,'edeadf','257153',3,2,'514138'),
 '287953591':('nadr50',2,3.26,'d98269','817565',3,1,'397352'),
 '287953588':('nadr52',2,3.67,'c9755c','766f62',4,0,'24644a'),
 '288074900':('lane1',2,3.39,'e2dacf','754138',3,1,'655242'),
 '288074901':('lane3',3,3.17,'cdc1ac','675c58',3,0,'81756a'),
 '284913881':('frank1',3,3.27,'e1d8c6','94918b',3,1,'347456'),
 '284913882':('frank2',3,3.38,'eae7df','626569',4,0,'463830'),
 '284913883':('frank4',3,3.57,'e6e1d8','706762',4,1,None),
 '284913884':('frank6',3,5.51,'dbd9d4','514f4b',3,2,None),
 '284913885':('frank8',3,3.31,'e6e7e4','747e89',3,2,None),
 '284913890':('frank19',5,3.77,'bd8968','56514b',5,3,'4c7565'),
 '287953596':('nadr46',3,6.11,'dbdcd0','53794e',3,0,'3f6b52'),
 '287953598':('nadr44',2,3.59,'e9e2cd','328365',3,2,'784936'),
 '287953604':('nadr42',1,3.72,'c5775c','786957',3,1,'326d50'),
 '287953600':('nadr40',1,3.39,'deddd2','908579',3,0,'969b95'),
 '288074886':('pek3',1,3.39,'dbc7a8','286563',5,0,None),
 '288074887':('pek5',1,3.48,'cccac2','797366',4,3,'436d58'),
 '288074888':('pek9',1,3.37,'e4e1d9','514844',3,0,'385d56'),
 '288074889':('pek11',0,3.24,'e0dcd2','878276',3,1,'536356'),
 '288074890':('pek13',0,3.63,'d7d4cb','534438',7,1,'786f5e'),
 '288074891':('pek7',0,6.53,'e5e2d9','535157',3,1,None),
 '288074892':('pek15',1,3.71,'d8cbb1','795244',5,3,'54745c'),
 '288074896':('pek10',2,3.55,'dadbd8','697684',3,2,'334f49'),
 '288074897':('pek8',3,3.1,'d7d9d4','64645f',3,1,'427871'),
 '288074898':('pek6',2,3.41,'c9beb0','675950',3,0,'69675a'),
 '288074899':('pek4',2,3.54,'ab7458','42715e',4,2,'a39989'),
 '288048007':('holubCorner',2,9.87,'b1684a','6a5a51',3,1,None),
 '288048011':('holub16',2,3.36,'e5dfce','ac3431',4,1,'294b41'),
 '288048021':('holub18',2,3.49,'ac5345','654038',3,2,'514f4a'),
 '288048022':('holub22',2,3.41,'ded2b7','686662',3,0,'357164'),
 '132197980':('holubWorks',11,12.63,'c1c5c6','666a6e',8,1,None),
 '287953616':('holub19',0,3.42,'dddfe0','454650',7,3,None),
 '287953619':('holub25',0,3.28,'ded2bc','585858',3,0,'758979'),
 '288074893':('holub30',2,3.83,'c8875b','773d33',4,3,'396452'),
 '288074894':('holub28',2,3.14,'ebe8e3','78463c',3,2,'954e43'),
 '287953615':('holub17',1,3.98,'bb6949','474343',3,1,None),
 '287953614':('holub15',0,3.37,'e2dfd8','625f58',4,3,'38695e'),
 '288068003':('holub26',3,3.82,'908b80','736d60',5,4,None),
 # South of the junction only distant rooflines were visible.
 '287951108':('sim21',1,3.89,'aa8061','635955',5,1,'547361'),
 '287953609':('sim32',3,3.65,'dfc8a9','695549',4,2,'705448'),
 '287953611':('sim30',3,3.44,'dad7cf','515258',3,1,'5f7268'),
 '287953612':('sim28',3,3.67,'c7c1b6','694842',4,1,'597264'),
 '287953613':('sim26',3,3.74,'cf9973','55565a',4,2,'c5b9aa'),
 '288048017':('sim15',1,3.46,'e5e0d6','545255',3,2,'438ca0'),
 '288048018':('sim17',1,3.61,'e6ded0','505054',4,0,'418b82'),
 '288048020':('sim13',1,3.58,'c79461','495963',5,3,'658e8d'),
 '288068004':('sim20',3,3.44,'dcd9ce','735c47',4,1,'4c795a'),
 '288068005':('sim18',2,3.57,'deded4','5a5a58',3,1,'786c65'),
 '288068007':('sim16',3,3.96,'c9985c','595859',4,2,'705441'),
 '288068008':('sim12',3,3.78,'e1dfdc','818b90',4,0,'728884'),
 '288068010':('sim10',3,3.29,'cfcec6','907c6a',3,1,'5487a2'),
 '288068011':('sim14',3,6.32,'c19555','53535a',3,0,'65594b'),
 '288048012':('simFive',1,6.99,'b9744e','5a4841',6,4,'568476'),
 '288048013':('simSeven',1,6.57,'bf865d','796c5c',7,2,'86614c'),
 '288068002':('simEight',3,3.55,'e4ded2','504c44',5,0,'666764'),
 '288048019':('simBarn',1,3.08,'a47c59','747465',4,1,'80614e'),
 '288048014':('simNine',1,3.61,'e1ddd2','847869',5,3,'658581'),
 '288048016':('simEleven',1,3.52,'ad957c','545455',3,0,'aeafad'),
 # Limited sight lines from the two ends of the street. All five are estimates.
 '288015053':('lebStreetSeven',1,3.54,'c0b49e','746e62',4,1,'8d8272'),
 '288015054':('lebStreetFive',1,3.87,'c7a290','605853',5,3,'723f36'),
 '288015055':('lebStreetNine',1,3.42,'ded5c5','776e5f',4,2,'648379'),
 '288015064':('lebStreetFour',3,3.29,'c79f7a','908a7e',3,1,'888885'),
 '154283275':('lebStreetStore',3,3.48,'bb9278','71675e',6,2,None),
 '288015049':('lebLaneFive',3,3.55,'c1c2bb','64696c',4,2,'955754'),
 '288015050':('lebLaneSeven',3,3.78,'b79472','664f49',4,3,'76675e'),
 '288015051':('lebLaneNine',3,3.39,'91b7ac','4e5353',3,1,'345247'),
 '288015052':('lebLaneEleven',3,3.62,'b99576','676461',5,1,'75393e'),
 '288015060':('nechNine',1,3.54,'e1dcd1','847863',4,0,'426452'),
 '288048006':('nechTen',3,5.87,'dedbd1','524f48',4,2,'a39e96'),
 '288015059':('nechEleven',1,3.73,'ede9de','858780',4,0,'8d806e'),
 '288048009':('nechTwelve',3,3.52,'af775e','666362',6,4,'686e65'),
 '288015058':('nechThirteen',1,3.66,'dbdada','596372',4,1,'747d78'),
 '288048008':('nechFourteen',3,3.45,'995d46','525052',3,1,'925346'),
 '154283279':('nechWorks',0,3.54,'b77f70','625b54',12,9,None),
 '288048002':('nechTwo',3,6.42,'af7052','504c48',7,1,None),
 '288015063':('nechThree',1,3.23,'cb8976','93918b',5,1,'345c4d'),
 '288048003':('nechFour',3,3.56,'ccad89','765143',4,2,'5c6e60'),
 '288015062':('nechFive',1,3.74,'ad5c35','817d70',5,2,'396655'),
 '288048005':('nechSix',3,3.33,'c4c9bd','554e47',3,1,'647565'),
 '288015061':('nechSeven',1,3.48,'e0ded3','494642',3,0,'aba99f'),
 '288048010':('nechEight',5,3.29,'d6d2c8','746c63',10,6,'405650')
}
osm=scene['osm']=sys.argv[1]
key,index,h,wall,cap,count,entrance,fence=houses[osm]
white,metal='ece7db','443f39'
data=json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
border=key in ('cy26','cyLane1','cy30a','cy22','cy24','dru7a','kot17a','kot17','kot24','nadr39','nadr41','frank37','frank10')
southern=key.startswith('edge')
if southern:
    p=json.loads((root/'survey/south.json').read_text())[osm]
elif border:
    homes=json.loads((root/'maps/avenue-data.js').read_text().split('avenueData=')[1])['homes']
    ring=next(r[4] for r in homes if r[0]==int(osm))
    p=list(zip(ring[::2],ring[1::2]))
    p.append(p[0])
else:
    p=[tuple(map(float,s.split(','))) for s in next(r[1] for r in data if len(r)>4 and r[4]==int(osm))[1:].split()]
X,Z=p[0]
positive=sum(x*v-z*u for (x,z),(u,v) in zip(p,p[1:]))>0
assert positive==(key in ('holubWorks','kot42','dru3','zcFirst10','zcBlue','zcThird10','zcHall','zcWing','zcY150','zcShop','mlAuto','mlTea','mlYard','mlBooth','edgeDiamond','edgeCourt','cyHall','cyWest','cyDepot','cyKiosk','cyShed','cy30a'))

def canopy(t,w,d):
    for j in range(10):
        def pt(k,a):
            return (t+w*(k/10-.5),a,2.64+.42*sin(pi*k/10))
        face([pt(j,0),pt(j+1,0),pt(j+1,d),pt(j,d)],'657884')
        rod(pt(j,d),pt(j+1,d),.039,metal,n=5)
    for s in [-1,1]:
        a=t+s*w/2
        rod((a,.1,2.05),(a,d,2.64),.034,metal,n=5)

for i,((u,v),(x,z)) in enumerate(zip(p,p[1:])):
    if positive:u,v,x,z=x,z,u,v
    prev=set(bm.verts)
    L=hypot(u-x,v-z)
    axis=atan2(z-v,u-x),x-X,Z-z
    m=L/2
    street=i==index
    if street:front=axis;span=L
    if key=='kot34' and street:
        door=L/4
        kotlia.shell(L)
        kotlia.street_detail(key,L,h,door)
        rotate(prev,*axis)
        continue
    bar(m,-.13,h/2-.65,L,.27,h+1.3,'dedfdc' if key=='holub17' and i==1 else wall)
    if key.startswith('cy'):
        if street:door=L*(entrance+.5)/count
        court_yards.wall(key,L,h,i,street,count,entrance,metal)
        rotate(prev,*axis)
        continue
    if key.startswith('ml') and (L<1.37 or (key,i) in {
        ('mlSalon',3),('mlSalon',4),('mlSalon',5),('mlAuto',3),('mlAuto',4),
        ('mlYard',1),('mlBooth',2),('mlRetail',1),('mlPawn',11)}):
        rotate(prev,*axis)
        continue
    if (key,i) in (('zcHall',3),('zcWing',1)):
        rotate(prev,*axis)
        continue
    bar(m,.04,-.11,L,.13,1.04,'786960')
    if key!='holub19':bar(m,.074,h-.12,L+.18,.26,.18,cap)
    rod((.19,.18,.23),(.19,.18,h),.059,'74675e',n=6)
    if key=='druShop':
        if street:
            door=druzhby.shop(L,h)
            drdepth=hypot(p[1][0]-p[2][0],p[1][1]-p[2][1])
            druzhby.barrel(L,drdepth,h)
        else:
            bar(m,.12,h-.23,L,.26,.56,cap)
            if i in (1,3):
                for j in range(4):bar((j+.5)*L/4,.08,1.66,L/4-.18,.14,2.24,'2d519d')
        rotate(prev,*axis)
        continue
    if key=='dru3':
        if street:
            for t in (L*.4,L*.6):pane(t,5.08,1.24,'e1dfd1',1.57)
        for j in range(22):bar(m,.012,.51+.15*j,L,.019,.011,'d09475')
    if key=='dru5' and street:
        bar(m,.18,h-.34,L,.31,.16,'eae7db')
        pane(m,4.44,1.04,'e7e5df',1.18)
    if key=='holubWorks':
        works_wall(i,L,h)
        if street:door=7.7
        rotate(prev,*axis)
        continue
    if key.startswith(('lane','frank','nadr')):franko_yards.walls(key,i,L,h,street)
    if key in ('zcCurve','zcCorner','zcWall','zcBack','zcShop'):
        zamkovi.boulevard(key,L,h,i)
    if southern:south_detail.detail(key,L,h,i,street)
    if key.startswith('ml'):mlynova_east.wall(key,i,L,h,street)
    if key.startswith('zc'):zamkovi.walls(key,L,h,i,street)
    if key.startswith('zal'):zalizniaka.walls(key,L,h,i,street)
    if street and key.startswith(('kot','edgeKot')):
        kotlia.street_detail(key,L,h,L*(entrance+.5)/count)
    if key.startswith('kot'):kotlia.walls(key,L,street,i)
    if key=='pek15' and i==2:pekarska.dormer(m,h)
    if key.startswith('pek'):pekarska.walls(key,L,h,street)
    north_wall(key,i,L,h)
    if key=='simFive':
        bar(m,.095,3.52,L+.09,.21,.128,'965d43')
        bar(m,.15,h-.21,L+.29,.37,.19,'784c37')
        for k in range(round(L/.42)):
            bar(.21+k*.42,.16,h-.39,.14,.27,.21,'99583a')
    if street and key=='simEleven':
        for k in range(24):
            bar(.44+.42*(k%6),.036,2.59+.14*(k//6),.38,.05,.109,('d9c4a4','91593f','cfb8a2')[k%3])
    if street and key=='lebStreetSeven':
        for s in (-1,1):
            t=m+s*(m-.34)
            bar(t,.14,1.79,.44,.17,3.21,'70685e')
            for z in (1.03,2.52):
                for j in range(4):
                    def diamond(k):return (t+.18*cos(k*pi/2),.24,z+.24*sin(k*pi/2))
                    rod(diamond(j),diamond(j+1),.019,white,n=4)
    if street and key=='lebStreetFive':
        for j in range(3):bar(m,.17+j*.04,h-.48+j*.12,L,.23,.094,'ddc9ae')
    if street and key=='lebStreetNine':
        for j in range(12):
            bar(.19+j*.48,.91,2.86,.043,1.93,.038,white)
        bar(2.84,.91,2.78,5.69,1.94,.13,cap)
        for t in (.23,5.39):bar(t,1.79,1.18,.093,.092,3.18,'62615c')
    if street and key=='lebLaneSeven':
        for t in (L*.125,L*.375):
            for side in (-1,1):
                bar(t+side*.79,.19,1.71,.15,.13,1.84,'6c84a1')
            bar(t,.18,2.61,1.93,.19,.16,'536e8b')
    if street and key=='lebLaneNine':
        # Transverse gable above the mint street wing.
        a,b,c=(m-3.34,.23,h-.14),(m,.23,h+2.86),(m+3.34,.23,h-.14)
        face([a,b,c],wall)
        for k,q in enumerate((a,c)):
            r=(q[0],-5.15,q[2])
            v=(m,-5.15,b[2])
            face([r,v,b,q] if not k else [q,b,v,r],cap)
            rod(q,b,.16,white,n=5)
        bar(m,.27,h+2.09,.24,.14,.24,'484946')
        rod((.4,.24,2.87),(L-.4,.24,2.87),.044,'aa8844',n=6)
    if street and key=='nechFive':bar(L*.73,.024,h/2+.18,L*.54,.054,h-.36,white)
    if street and key in ('nechSeven','nechTwo','nechEight'):
        rod((.1,.29,3.08),(L-.1,.29,3.08),.047,'ad853d',n=6)
        rod((L-.54,.29,.85),(L-.54,.29,3.08),.044,'ad853d',n=6)
        bar(L-.54,.24,.92,.4,.32,.49,'676560')
    if street and key=='nechWorks':
        for k in range(14):
            bar(k*L/14+.18,.09,1.73,.34,.21,3.35,'ac7160')
        for k in (3,5,7,10,12):
            bar(k*L/14+.76,.053,2.64,.29,.08,.91,'453633')
        for k in range(35):
            t=4.21+(k%7)*.33+(k//7%2)*.14
            bar(t,.05,1.2+(k//7)*.127,.312,.08,.113,('ab7056','bb8366','9d6956')[k%3])
    if key=='holub17':
        bar(m,.08,.23,L,.19,1.14,'5e5853')
        if i==0:
            # Exposed red brick gable with an attic light above the barred window.
            for row in range(45):
                width=L if row<22 else L*(45-row)/23
                bar(m,.028,.84+row*.146,width,.039,.013,'97593f')
            for j in range(26):
                t=(j+.5)*L/26
                bar(t,.19,.55+.085*sin(j*6.7),L/26-.02,.055,.31,'746961' if j%3 else '524f49')
            pane(m,5.13,1.42,'e3dcd1',1.17,2)
            bar(m,.15,3.85,L,.3,.12,'9a523a')
    if street and key=='holub19':
        meeting_house(L,hypot(p[2][0]-p[1][0],p[2][1]-p[1][1]),wall,cap)
    if key=='holub30' and street:
        for j in range(23):bar(m,.021,.5+j*.14,L,.03,.013,'9f6849')
        bar(m,.19,h-.38,L+.16,.39,.21,'935d40')
        for j in range(17):bar(.22+j*.58,.18,h-.6,.21,.33,.31,'c2976d')
    n=count if street else max(1,round(L/(5 if key=='nechWorks' else 3.55)))
    if key=='zcM20' and street:
        door=m
        zamkovi.steel_gate(m)
        n=0
    for j in range(n):
        t=L*(j+.5)/n
        if street and j==entrance:
            door=t
            bar(t,.15,1.42,1.38,.26,2.29,metal)
            bar(t,.3,1.45,1.21,.08,2.14,'624834' if not fence else fence)
            bar(t-.43,.39,1.29,.052,.09,.28,'c4b799')
            if key in ('zcY136','zcY151','zcY130','zcY148'):
                for k in range(-4,5):bar(t+k*.14,.38,1.39,.128,.09,2.14,'775e48')
                for y in (.63,2.13):bar(t,.44,y,1.31,.068,.087,'433e36')
                bar(t-.43,.49,1.25,.057,.12,.19,'d0bc93')
                canopy(t,1.82,.94)
            elif key.startswith('pek'):pekarska.porch(key,t)
            elif key=='holub16':
                bar(t,.38,1.42,1.19,.07,2.13,'873c27')
                bar(t,.44,1.93,.79,.07,.87,'536268')
                bar(t-.43,.45,1.27,.064,.08,.28,'ddbd85')
            elif key=='holub19':
                bar(t,.38,1.43,1.22,.06,2.14,'265b9c')
                bar(t-.43,.45,1.29,.052,.09,.28,'c4b799')
                bar(t,.22,2.61,1.56,.52,.11,'e6e9ea')
            elif key!='nechWorks':
                bar(t,.36,1.93,.84,.05,.79,'445761')
                if key not in ('edgeDiamond','zcM24','zcFirst2','zcRed','zcBlue','simFive','holub26','frank37','kot36','kot32'):canopy(t,2.04,1.29)
        elif street and (key in ('kot32','kot40') or (key=='kot36' and j==1)):continue
        elif key=='zalLane13' and street and j<2:continue
        elif key=='edgeDiamond' and street:pass
        elif key.startswith('ml'):mlynova_east.bay(key,t,L/n,street,i,j)
        elif key=='zcWall':continue
        elif key=='zcCurve':
            if i in (0,1,2,3,4,5):pane(t,1.66,L/n-.37,'696f73',2.45,3)
        elif key=='zcShop' and i in (2,3):
            pane(t,1.72,L/n-.48,'e4e0d9',2.29,3)
        elif key.startswith('zcY'):
            zamkovi.court_bay(key,t,j,L/n,i,street)
        elif key in ('zcHall','zcWing','zcGarage','zcBrick','zcStore'):
            zamkovi.workshop_bay(key,t,j,L/n,street)
        elif key=='zcM24':
            pane(t,3.47,1.31,'e2ded1',.58,1)
        elif key in ('zcM26','zcM32'):
            pane(t,1.98,1.39,'655345',2.03,2)
            bar(t,.115,3.16,1.94,.28,.24,'e5deca')
            bar(t,.12,.87,1.73,.32,.13,'ece3cd')
            for side in (-1,1):bar(t+.79*side,.083,2.01,.17,.19,2.16,'eee8de')
        elif key=='zcFirst2' and street:
            pane(t,1.74,1.24,'f1eee4',1.96,2)
            bar(t,.15,2.88,1.66,.25,.19,'ede7da')
        elif key=='zcRed':
            pane(t,2.01,1.58,'edded0',2.08,3)
            bar(t,.16,3.18,1.94,.37,.22,'efdfce')
        elif key=='zcWest':
            pane(t,2.01,1.07,'6b4c37',2.14)
            bar(t,.14,3.23,1.39,.28,.19,'9c492c')
        elif key=='kot42':
            kotlia.long_window(t,street and j>=7)
        elif key=='kot21' and street:
            if j==0:kotlia.double_gate(L)
        elif key=='kot24' and street:
            pane(t,1.66,1.02,'6a5343',1.57)
            bar(t,.24,2.56,1.35,.17,.22,'3d65bd')
        elif key in kotlia.WINDOWS:
            kotlia.glazing(key,t,L/n,street)
        elif key=='kot34':
            for z in (1.66,4.73):
                bar(t,.025,z,1.34,.08,1.72,'45332c')
                bar(t,.088,z+.94,1.66,.19,.15,'988d83')
        elif key.startswith(('lane','frank','nadr')) and street:franko_yards.window(key,t,j)
        elif key.startswith('pek') and street:pekarska.window(key,t,j)
        elif key=='holub22' and street:
            pane(t,1.77,1.51,'853731',1.48,2)
            for k in range(11):bar(t+(k-5)*.15,.115,2.71,.132,.18,.27,'e6dbbe')
            for jx in (-.37,.37):
                for k in range(8):
                    def arch_pt(q):return (t+jx+.31*cos(q*pi/8),.24,2.36+.082*sin(q*pi/8))
                    rod(arch_pt(k),arch_pt(k+1),.019,'f1e7d6',n=4)
        elif key=='holub19' and street:continue
        elif key=='holub28':
            if not street or j==1:
                pane(t,1.65,.91,'375a85' if street else white,1.47,2)
                if street:bar(t,.21,.87,1.32,.32,.13,'375a85')
        elif key=='holub25' and street:
            pane(t,1.66,1.19,'785c4b',1.45,2)
            for k in range(6):bar(t-.5+k*.2,.27,1.66,.025,.04,1.44,'454848')
        elif key=='holub17' and i==0:
            if j==1:
                pane(m,2.1,2.06,'643d32',1.69,3)
                for k in range(13):
                    t=m+(k-6)*.16
                    rod((t,.37,1.3),(t,.37,2.93),.019,'302d2c',n=5)
                for z in (1.32,1.65,2.64,2.94):
                    bar(m,.37,z,2.09,.053,.04,'302d2c')
        elif key=='holub26':
            # Recessed infill below the raw lintel.
            bar(t,.05,1.96,1.31,.13,2.38,'393833')
            bar(t,.13,1.54,1.16,.06,1.53,'895949' if j%2 else '796e65')
            for z in range(6):
                bar(t,.17,.89+.24*z,1.16,.03,.021,'ab9c87')
            bar(t,.14,3.17,1.68,.22,.21,'756f63')
        elif key=='holub15':
            pane(t,1.69,1.09,'47678b',1.64,2)
            if street or i==1:
                if j!=1:
                    a=t+.98
                    for k in range(13):
                        def chip(q):
                            r=.73+.24*sin(19*q+17*j+i)
                            u=2*pi*q/13
                            return (a+.46*r*cos(u),.028,1.31+.32*j+.94*r*sin(u))
                        face([(a,.028,1.31+.32*j),chip(k+1),chip(k)],'b3a793')
                if j==0:rod((0,.16,2.69),(L,.16,2.69),.035,'726452',n=6)
        elif street and key[3:].isdigit() and key.startswith('sim'):
            pane(t,1.73,1.4,'423c3c' if key=='sim14' else white,1.51,3)
            window_detail(key,t,1.73)
        elif key=='simFive':
            pane(t,1.79,1.07,'703e2a',1.91)
            bar(t,.14,2.96,1.54,.21,.2,'918578')
        elif key=='simEight' and street:
            pane(t,1.68,1.42,'403d51',1.79)
            bar(t,.21,2.69,1.83,.24,.14,'514a4a')
        elif key=='simEleven' and street:
            pane(t,1.67,1.16,'485171',1.67)
        elif key=='lebStreetStore' and street and j in (0,4,5):
            bar(t,.12,1.38,3.14,.24,2.93,'676259')
            for side in (-1,1):
                bar(t+side*.77,.27,1.39,1.49,.08,2.67,'805c48')
                bar(t+side*.18,.34,1.27,.063,.071,.32,metal)
        elif key=='lebStreetFour' and street:
            pane(t,1.77,1.41,'616f75',1.72,3)
            for s in (-1,1):bar(t+s*.93,.18,1.77,.29,.12,1.88,'536675')
        elif street and key=='nechNine':
            pane(t,1.81,3.07 if j==2 else 1.14,'7d452a',1.57,5 if j==2 else 2)
            for k in range(10):
                bar(t,.207,1.29+k*.086,2.96 if j==2 else 1.01,.021,.017,'b4a577')
        elif street and key=='nechEleven' and j==3:
            bar(t,.12,h/2,L/4,.27,h,wall)
            bar(t,.45,h-.32,L/4+.12,1.06,.14,cap)
        elif street and key=='nechWorks':continue
        elif key=='nechWorks' and i==4 and j in (1,4,7):
            bar(t,.11,1.48,3.68,.22,3.09,'605952')
            for k in range(14):bar(t+(k-6.5)*.25,.25,1.5,.04,.05,2.94,'787268')
        elif not (key=='nechSix' and street and j==0):
            pane(t,1.72,1.02 if key=='nechFive' else 1.38,
                 '7195aa' if key=='nechSix' else white,1.43,3 if key=='nechSeven' else 2)
        if key in ('edgeDiamond','edgeDru'):south_detail.upper(key,t,street,j)
        if key=='mlSalon' and (not street or j==0):pane(t,4.73,1.44,white,1.79)
        if key=='zcCorner':
            if street and j==1:
                balcony(t,3.21,2.38,'827262','4e4740',closed=False,cap=cap,nine=False)
            else:pane(t,4.76,1.25,'604e43',1.73,2)
        if key=='zcM36':pane(t,4.52,1.28,'846752',1.64,2)
        if key=='simFive':
            pane(t,5.13,1.1,'76432c' if i==1 else white,1.94)
            bar(t,.16,6.27,1.56,.23,.21,'9c8973')
        if key=='simSeven':
            if street and j==3:
                balcony(t,3.36,3.14,'dad6c9',white,cap=cap,nine=True)
            else:pane(t,4.92,1.43,white,1.65)
        if key=='sim14':
            pane(t,4.91,1.37,'473b35',1.53,3)
            if street:window_detail(key,t,4.91)
        if key=='nechTen':
            pane(t,4.52,1.49,white,1.47,3)
        if key=='nechTwo':
            if street and j in (1,5):
                balcony(t,3.28,2.76,'bdbeb7',white,cap=cap,nine=True)
            else:pane(t,4.91,1.28,white)
    if street and key=='nechSeven':
        rod((L-.91,.24,1.79),(L-.91,.24,h+1.23),.108,'87898a',n=9)
        bar(L-.91,.24,h+1.24,.38,.38,.07,metal)
    if street and key=='nechThree':
        canopy(L-3.1,4.66,2.45)
        for t in (L-5.43,L-.77):bar(t,2.38,1.18,.083,.083,2.91,metal)
    if street and key=='nechEleven':
        for j in range(26):
            bar((j+.5)*L/26,.16,h-.29,.17,.22,.21,'dad6c9')
    if street and key in ('nechTwelve','nechFourteen'):
        w=L*.48
        bar(w/2,.67,2.78,w,1.45,.16,cap)
        for j in range(19):bar((j+.5)*w/19,.67,2.86,.049,1.47,.05,'85817c')
        for a in (.12,w-.12):bar(a,1.32,1.18,.12,.12,3.11,'625546')
        rod((.58,.81,2.69),(.58,.81,4.37),.088,'827d77',n=8)
    if street and key=='nechNine':
        for j in range(11):bar(L-.37,.07,.63+j*.137,.49+.16*(j%2),.12,.116,'a26751')
        rod((0,.24,2.99),(L,.24,2.99),.042,'af8b43',n=6)
    if street and key=='simFive':
        for side in (-1,1):
            t=door+side*1.07
            bar(t,1.47,1.26,.11,.11,2.92,'803c30')
            for j in range(9):
                a=j*pi/18
                b=(j+1)*pi/18
                def arc(c):return door+side*1.07*cos(c),1.47,2.63+1.07*sin(c)
                rod(arc(a),arc(b),.069,'87392e',n=6)
                rod((door,1.47,2.63),arc(a),.024,'9a4935',n=4)
                face([arc(a),arc(b),(arc(b)[0],0,arc(b)[2]),(arc(a)[0],0,arc(a)[2])][::side],'625656')
    if street and key in ('simEight','simBarn'):
        width=4.52 if key=='simEight' else 3.06
        rise=2.84 if key=='simEight' else 2.19
        t=m+.84
        for j in range(31):
            dy=rise*(1-abs(j-15)/15.5)
            bar(t+(j-15)*width/15.5,.067,h+dy/2-.16,width/15.5-.007,.18,dy+.31,'665343')
        for side in (-1,1):
            a=(t+side*width,.27,h)
            b=(t,.27,h+rise)
            face([a,b,(t,-4,h+rise),(a[0],-4,h)][::side],cap)
            rod(a,b,.092,'514336',n=6)
        bar(t,.19,h+1,.63,.1,.79,'383633')
    if street:street_details(key,L,h,door,cap,wall)
    rotate(prev,*axis)
verts,faces,slope,_=json.loads((root/'maps/roof-data.js').read_text().split('=',1)[1]).get(osm,([],[],0,None))
assert verts or key.startswith("cy") or southern or border or key in ('holubWorks','zcWall','mlTea','mlPawn','mlYard','mlBooth')
pts=[(x-X,Z-z,h+d*(.21 if key=='nechWorks' else slope)) for x,z,d in verts]
if key=='holubWorks':
    face([(x-X,Z-z,h-.19) for x,z in reversed(p[:-1])],cap)
elif key in ('holub19','druShop'):
    pts=[]
elif key in ('cyHall','cyEast','cyWest','cyNorth','cyKiosk','cyShed','cyLink','mlTea','mlPawn','mlYard','mlBooth'):
    ring=[(x-X,Z-z,h-.08) for x,z in p[:-1]]
    face(ring[::-1] if positive else ring,cap)
    pts=[]
elif key in ('holub26','zcWall','zcCurve'):
    # Roof not visible behind parapet, provisional inset slab.
    face([(x-X,Z-z,h-.16) for x,z in p[:-1]],cap)
    pts=[]
elif key=='zalLane10':
    pts=[zalizniaka.mansard([(x-X,Z-z,h) for x,z in p[:-1]],h,wall,cap)]
elif southern or border or key in ('cyDepot','cyLong','zcY125','zcY127','zcY130','zcY134','zcY146','zcY149','zcBrick','zcGarage','zcAnnex','zcM16','zcM34','zcM36','zcFirst10','zcBlue','zcThird10','zcFirst2','zcCourt','dru3','dru5','zalLane8','zalLane13','zalLane9','zal79','zal83','zal87','kot50','kot29','kot33','kot52','kot54','kot56','kot23','kot21','kot30','kot34','nechThirteen','holub17','holub16','pek5','pek7','pek13'):
    # Ridge between the short gable ends. Preserve all four mapped corners.
    corners=[(x-X,Z-z,h) for x,z in p[:-1]]
    if key in ("cyDepot","cy30a","edgeDiamond","edgeCourt","zcBlue","zcFirst10","zcThird10"):corners.reverse()
    a,b,c,d=corners
    if key in ('cyLane1','cyDepot','cy24','edgeKot26','edgeZ14','edgeDiamond','edgeFrank21','edgeFrank23','zcY130','zcY149','zcGarage','zcM36','zcFirst10','holub17','pek5','nadr39','kot17a','kot17','dru5','dru7a'):a,b,c,d=d,a,b,c
    def peak(a,b):
        return ((a[0]+b[0])/2,(a[1]+b[1])/2,h+{'cyLane1':2.46,'cy26':2.28,'cy30a':1.93,'cyDepot':2.17,'cyLong':1.72,'cy22':2.12,'cy24':2.29,'edgeKot28':3.14,'edgeDiamond':2.06,'edgeDru':2.68,'edgeZ18':3.08,'edgeKot26':2.14,'edgeLane3':1.79,'zcY125':2.29,'zcY127':3.78,'zcY130':1.39,'zcY134':1.78,'zcY146':1.28,'zcY149':2.51,'zcBrick':2.05,'zcGarage':.67,'zcAnnex':2.58,'zcM16':2.74,'zcM34':2.05,'zcM36':3.04,'zcFirst10':2.35,'zcBlue':1.68,'zcThird10':2.61,'zcFirst2':2.49,'zcCourt':1.63,'dru3':4.08,'dru5':2.63,'dru7a':2.12,'zalLane8':2.54,'zalLane13':2.62,'zalLane9':2.64,'zal79':2.13,'zal83':2.28,'zal87':2.25,'kot50':3.67,'kot29':2.11,'kot33':2.78,'kot52':2.34,'kot54':2.02,'kot56':2.21,'kot17a':3.58,'kot17':2.37,'kot24':1.68,'kot23':3.69,'kot21':2.12,'kot30':3.51,'kot34':3.69,'frank37':2.14,'nadr39':3.11,'nadr41':2.08,'frank10':2.37,'holub17':3.37,'pek5':2.2,'pek7':2.46,'pek13':2.33}.get(key,4.41))
    r,q=peak(b,c),peak(d,a)
    face([a,b,r,q],cap)
    face([r,c,d,q],cap)
    if key=='holub16':
        # The ridge runs parallel to the street. Raised tile courses on both slopes.
        def mix(a,b,t):return tuple(x*(1-t)+y*t for x,y in zip(a,b))
        for left,right in ((a,b),(d,c)):
            for k in range(1,18):
                rod(mix(left,q,k/18),mix(right,r,k/18),.038,'902d29',n=5)
            for k in range(1,33):
                rod(mix(left,right,k/33),mix(q,r,k/33),.046,'c44338',n=5)
        rod(q,r,.115,'ad362f',n=7)
    for u,v,w in ((b,c,r),(d,a,q)):
        face([u,v,w],wall)
        for t in (u,v):rod(t,w,.106,'404952',n=6)
    pts=[peak(q,r)]
else:
    for ids in faces:face([pts[j] for j in reversed(ids)],cap)
for x,y,z in ([] if key in ('mlChapel','edgeDiamond') else pts[-1:]):
    bar(x,y,z+.23,.55,.72,1.52,'995c40')
    bar(x,y,z+1,.71,.86,.12,'745447')
finish(key+'House','building')
if key=='holubWorks':
    for j in range(7):
        d=3.55-.32*j
        bar(door,d/2,.16*(j+1)-.74,4.01,d,1.48,'888a90')
elif key=='zcM20':
    bar(door,.22,-.047,3.55,.44,.17,'676969')
else:
    for j,d in enumerate((1.69,1.37)):bar(door,d/2,.14*(j+1)-.5,2.04,d,1,'92877c')
rotate(set(),*front)
finish(key+'Stairs','site')
rails=[]
if key=='holubWorks':
    for t in (.46,5.1,10.33,13.43):rails.append([t,1,.72,2])
    rails.append([2.78,.235,4.04,.47])
if key=='holubCorner':
    for t in (.35,span-.35):rails.append([t,.71,.29,.29])
if key=='sim14':rails.append([span*2/3,.5,3.55,1])
walk_length={'zcMain2':31.625,'zcFirst2':24.598,'zal81':2.09,'zal83':1.91,'zal87':1.72}.get(key,4.68)
walk_width=3.62 if key=='zcM20' else 2.27
areas=[(door,walk_length/2,walk_width,walk_length)]
bar(door,walk_length/2,-.03,walk_width,walk_length,.083,'a09a90')
if key.startswith(('lane','frank','nadr')):franko_yards.site(key,span,door,rails,areas)
if key in ('zcGarage','zcStore'):
    depth=4.32 if key=='zcGarage' else 6.18
    bar(span/2,depth/2,-.024,span,depth,.08,'958e84')
    areas.append((span/2,depth/2,span,depth))
elif key in ('cy26','cy30a','cyLane1'):zamkovi.site(key,span,door,areas)
elif key.startswith('cy'):court_yards.site(key,span,door,areas)
elif key=='edgeDiamond':south_detail.screen(span,rails)
elif key.startswith(('zc','ml','edge')):zamkovi.site(key,span,door,areas)
if key.startswith('zal'):zalizniaka.site(key,span,door,rails,areas)
if key.startswith(('kot','edgeKot')):kotlia.verge(key,span,door)
if key.startswith('kot'):kotlia.site(key,span,door,rails,areas)
if key=='druShop':
    bar(span/2,1.79,-.025,span+.65,3.56,.087,'999790')
    areas.append([span/2,1.79,span+.65,3.56])
    for t in (.11,span-.11):
        bar(t,1.27,1.54,.12,.12,3.08,'334978')
        rails.append([t,1.27,.12,.12])
elif key in ('dru3','dru5'):
    end=9.15 if key=='dru3' else 12.21
    step=(end-4.68)/10
    for j in range(10):
        bar(door,4.68+(j+.5)*step,-.031,2.27,step,.126,'a09a90')
    areas.append([door,(end+4.68)/2,2.27,end-4.68])
if key=='pek11':pekarska.garage(rails,areas)
if key=='holub19':
    balustrade(span,door,rails,areas)
if key=='holub17':
    # Gate continues the building line down the street.
    gate_before=set(bm.verts)
    rails.append([span+.21,2.54,.46,5.12])
    areas.append([span+1.1,2.54,2.2,5.12])
    bar(-2.54,1.1,-.03,5.12,2.2,.09,'918982')
    for t in (-4.94,-3.48,-.22):
        bar(t,.21,1.13,.42,.49,2.33,wall)
        for k in range(15):bar(t,.21,.15*k,.43,.5,.015,'97593f')
        bar(t,.21,2.34,.54,.56,.14,'5d504a')
    for a,b in ((-4.74,-3.68),(-3.28,-1.86),(-1.84,-.42)):
        bar((a+b)/2,.23,1.01,b-a,.16,2.08,'403638')
        for k in range(7):
            bar(a+(b-a)*(k+.5)/7,.33,1.04,.032,.05,1.96,'554446')
        for z in (.19,1.96):bar((a+b)/2,.35,z,b-a,.06,.062,'241f22')
    # Rotate the gate from the street frame into the side entry frame.
    rotate(gate_before,-pi/2,span,0)
    bar(span-2.42,3.47,-.032,4.87,1.91,.083,'968e83')
    areas.append([span-2.42,3.47,4.87,1.91])
if key=='holub26':
    # Stone footing and block wall, leave the approach clear.
    width=door-1.6
    rails.append([width/2,2.45,width,.34])
    bar(width/2,2.45,.81,width,.31,1.78,'796d60')
    for row in range(4):
        for j in range(16):
            shade=('64564c','948371','87766b','685f53','a48e74')[(row*7+j*j+j//3)%5]
            t=(j+.5+.21*sin(row*4+j))*width/16
            z=.14+.26*row+.032*sin(j*9)
            stone=[]
            for k in range(7):
                u=-2*pi*k/7
                stone.append((t+(.25+.035*cos(j*3+k))*cos(u),2.62,z+.125*sin(u)))
            face(stone,shade)
    for row in range(3):
        for j in range(12):
            bar((j+.5)*width/12,2.63,1.19+.23*row,width/12-.024,.09,.21,'afa79b')
    for t in (.15,width/2,width-.15):
        bar(t,2.44,.96,.34,.51,2.11,'958979')
    bar(width/2,2.45,1.8,width,.49,.1,'534d45')
    for t in (1,4.6):bar(t,2.44,2.4,.08,.08,2.1,metal)
    bar(2.8,2.44,2.94,4.39,.14,1.69,'442e2b')
    for z in (2.24,3.62):bar(2.8,2.53,z,4.17,.03,.048,'e5b973')
    for t in (1.45,2.65,3.85):
        bar(t,2.55,2.82,.66,.06,.32,'d8a444')
        bar(t-.17,2.55,3.12,.33,.06,.34,'dbb564')
        bar(t+.36,2.55,3.05,.05,.06,.76,'c4b8aa')
        bar(t+.55,2.55,2.7,.42,.06,.05,'c4b8aa')
        for side in (-1,1):
            rod((t+side*.21,2.55,2.65),(t+side*.21,2.63,2.65),.14,'272523',n=9)
if key=='simBarn':
    # Long sheet-metal garage beside the gate, approximate setback.
    rails.append([10.67,6.45,7.06,3.54])
    bar(10.67,6.45,1.05,7.06,3.54,2.54,'884f3a')
    for s in (-1,1):
        a,b=(7.01,6.45+s*1.93,2.31),(14.33,6.45+s*1.93,2.31)
        c,d=(14.33,6.45,2.64),(7.01,6.45,2.64)
        face([a,b,c,d][::-s],'835442')
        rod(a,b,.055,metal,n=5)
        for j in range(10):
            t=7.15+j*.78
            bar(t,6.45+s*1.78,1.14,.043,.053,2.36,'623c32')
            rod((t,6.45+s*1.93,2.31),(t,6.45,2.64),.027,'674433',n=4)
        x=10.67+s*3.53
        face([(x,4.68,2.31),(x,8.22,2.31),(x,6.45,2.64)][::s],'814731')
        bar(7.09,6.45+s*.81,1.07,.1,1.59,2.23,'714333')
        bar(7.01,6.45+s*.18,1.05,.08,.063,.27,metal)
    areas.append((10.67,6.45,7.1,3.61))
if key=='lebLaneFive':
    # Attic garage under a broken pitched roof, set beside the gate.
    cx=2.29
    rails.append([cx,4.35,4.21,5.6])
    bar(cx,4.35,1.04,4.21,5.6,2.83,'925d49')
    ridge=[(-2.16,2.42),(-1.51,4.16),(0,5.01),(1.51,4.16),(2.16,2.42)]
    def corner(i,y):
        dx,z=ridge[i]
        return cx+dx,y,z
    for i in range(4):
        face([corner(i,7.32),corner(i,1.36),corner(i+1,1.36),corner(i+1,7.32)],cap)
        rod(corner(i,7.32),corner(i+1,7.32),.077,metal,n=5)
        for j in range(1,21):
            y=1.36+j*.28
            rod(corner(i,y),corner(i+1,y),.025,'57514b',n=4)
    for y,order in [(7.15,range(5)),(1.55,reversed(range(5)))]:
        face([corner(i,y) for i in order],'9b6b56')
    for s in (-1,1):
        bar(cx+s*.81,7.19,1.09,1.59,.12,2.27,'633e34')
        bar(cx+s*.21,7.28,1.11,.064,.11,.31,metal)
    bar(cx,7.21,3.55,.94,.13,1.38,white)
    for s in (-1,1):bar(cx+s*.215,7.29,3.52,.38,.06,1.24,'445261')
    bar(cx,7.34,3.79,.93,.06,.061,white)
    for j in range(5):
        for side in (-1,1):
            bar(cx+side*(.81+.28*(j%2)),7.18,2.83+j*.26,.35,.08,.113,'cdc3ad')
    bar(cx,8.32,-.044,4.31,2.44,.11,'a09c91')
    areas.append((cx,8.32,4.31,2.44))
if key=='lebStreetStore':
    for t in (1.81,16.3,19.93):
        bar(t,2.01,-.036,3.41,4.02,.09,'a19b92')
        areas.append((t,2.01,3.41,4.02))
if fence:
    gap=1.94 if key=='zcM20' else 1.42
    fences=[(4.4 if key=='lebLaneFive' else 0,door-gap),(door+gap,span)]
    if key=='kot21':
        fences=[(0,.39),(span*.65,door-1.42),(door+1.42,span)]
        areas.append([span/3,2.52,span*.57,5.04])
        bar(span/3,2.52,-.038,span*.57,5.04,.105,'8e8983')
    if key=='pek10':
        # Leave the garage driveway open beside the pedestrian entrance.
        fences=[(0,span/2-1.87),(door+1.42,span)]
        areas.append([span/2,2.38,3.65,4.76])
        bar(span/2,2.38,-.045,3.65,4.76,.11,'897f75')
    for a,b in fences:
        w=b-a
        if w<.28:continue
        t=(a+b)/2
        rails.append([t,3.1,w,.17])
        if key=='holub16':
            bar(t,3.1,.22,w,.12,.52,fence)
            for k in range(round(w/.16)):
                bar(a+.08+.16*k,3.1,.98,.038,.06,1.21,fence)
            for x in (a,b):
                bar(x,3.1,.91,.36,.38,1.94,'ae684a')
                bar(x,3.1,1.93,.44,.47,.12,'784f43')
        else:bar(t,3.1,.77,w,.12,1.67,fence)
        for z in (.21,1.53):bar(t,3.19,z,w,.071,.074,metal)
        n=max(1,round(w/.31))
        for k in range(n):bar(a+(k+.5)*w/n,3.17,.82,.026,.032,1.54,'5a5951')
        for k in range(1+round(w/2.5)):
            bar(a+k*w/max(1,round(w/2.5)),3.1,.85,.14,.19,1.94,'827664')
    for s in (-1,1):bar(door+s*(gap-.01),3.1,.9,.18,.21,2.04,metal)
    if key in ('simFive','simEleven','simBarn'):
        for a,b in [(0,door-1.42),(door+1.42,span)]:
            if b-a<.3:continue
            n=max(1,round((b-a)/1.39))
            for j in range(n):
                left=a+j*(b-a)/n
                right=left+(b-a)/n
                for v in (left,right):
                    rod((v,3.18,1.59),((left+right)/2,3.18,1.94),.038,fence,n=4)
            bar((a+b)/2,3.18,1.94,b-a,.08,.08,fence)
    posts(key,door)
    if key=='lebLaneEleven':
        for t in (.26,door-1.54,door+1.54,span-.26,span-3.5):
            bar(t,3.1,.94,.42,.42,2.06,'d6d2c7')
            bar(t,3.1,2.01,.54,.54,.12,'83817f')
            for j in range(9):bar(t,3.325,.19+j*.19,.42,.024,.021,'aba79e')
    if key=='nechTen':
        for side in (-1,1):
            bar(door+side*1.52,3.1,1.04,.39,.39,2.33,'a5a29b')
        for j in range(16):
            def arc(k):
                return door+1.52*cos(pi*k/16),3.1,2.19+.65*sin(pi*k/16)
            rod(arc(j),arc(j+1),.18,'c6c2b9',n=7)
    if key=='nechEleven':
        for t in (4.11,7.36,9.98):bar(t,2.07,1.22,.065,.065,2.69,metal)
        for j in range(4):bar(7.05,2.07,1.81+j*.23,5.96,.041,.039,'74614c')
    for t in (1.3,span-1.3):
        if abs(t-door)<2 or key=='kot21':continue
        bar(t,1.25,.014,2.14,1.1,.12,'594535')
        for j in range(6):bar(t-.85+j*.34,1.25,.26,.38,.81,.41+.16*sin(j),'5b6d41')
else:
    bar(span/2,.89,-.043,span,1.78,.11,'a4988b')
    areas.append((span/2,.89,span,1.78))
    for j in range(int(span/2)):
        bar(j*2+.92,1.82,.028,1.97,.16,.17,'91897c')
rotate(set(),*front)
finish(key+'Site','site')
export(f'{key}-{osm}.blend',key+'Kit',layout=True)
with (root/'maps/assets'/f'{key}Kit.js').open('a') as f:
    f.write('const '+key+'Plot='+json.dumps([[door],rails,areas])+'\n')
    if southern:f.write('const '+key+'Height='+str(h)+'\n')
