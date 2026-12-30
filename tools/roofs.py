"""Offline build step. Python 3.12, py_straight_skeleton==0.1.0.
Roof outlines follow OSM with estimated projections on two Zamkova roofs.
"""
import json,csv,math
from pathlib import Path
from py_straight_skeleton import compute_skeleton
root=Path(__file__).resolve().parents[1]
src=(root/'maps/center.html').read_text()
rows=json.loads(src.split('const data=\n')[1].splitlines()[0])
# Visual reference: Esri World Imagery, approximate dominant roof tone only.
tones={98649872:'66635d',284906136:'999a94',131542633:'686667',223289438:'53585b',1058024646:'bcb9b1',1058024647:'a09d94',96712878:'737574',98662985:'706f6b',98663061:'797673',131542632:'575558',134950647:'514e50',284906160:'afafab',284906157:'686865',284906147:'a29b90',284906158:'706867',98649724:'706d67',288092137:'6d6964',288092138:'655e5a',288092139:'736861',288092140:'817b71',288154266:'817e77',288154267:'74685d',288154272:'ada89e',288204929:'56585a',95929873:'475458',98616297:'5e6263',131542629:'655c5c',284909388:'6e6261',
 154283269:'9b4844',288074903:'933d38',284909390:'6a6360',284909392:'8a453e',284909393:'736963',
 1075662280:'ad453b',1080793143:'735a4e',287953616:'745c52',288074905:'8a5141',284909389:'736c62',284909394:'6c8081',284909396:'696052',284303748:'ae5243',284464250:'a6a199',284493418:'865548',284493410:'938e82',132151667:'6e6c63',132151672:'736e64',147741369:'8a826f',284493400:'595354',284493411:'796858',284496272:'5c5b57',288092135:'634d50',288092136:'77585a',1070812859:'93453e',108637079:'9f9e98',284135121:'674840',284139288:'67534c',284139289:'635f58',284139290:'68615c',284255048:'726963',284275895:'8f8d84',284135116:'78685f',284255044:'ab5545',288204930:'784342',287906999:'8a8782',96712877:'544e50',288048004:'575655',154283268:'625c56',154283273:'98958b',154283274:'76615b',154283275:'71675e',154283279:'828582',287358252:'796361',96712812:'87847c',96712815:'625e5a',96712880:'767570',96712879:'bab9b4',288011649:'645853',132151376:'595854',132151223:'76716b',95928819:'397366',95928944:'626163',95929665:'625e56',95929867:'767570',
 96712810:'555453',96712813:'babbbc',96712817:'b2b5b4',141950580:'555a61',
 284503439:'684434',141244579:'929ba0',108637777:'a84239',108637779:'903a36',95928821:'a4373b',95928822:'973b3c',
 98649984:'88979d',131542630:'7f9098',131542628:'898e8c',131542631:'889396',
 108639481:'635d56',108639479:'4e555b',96712811:'696361',98662830:'716e6b',108639471:'746f67',108642983:'5c6366',
 288204927:'646461',96713005:'595b5e',223259307:'bcc1c0',108643514:'86a9a0',681590079:'777a76',129649728:'b5b4aa',223292447:'8e4746',223250925:'505851',146485666:'537064',223250924:'b2b1a6',107843310:'53688a',108639477:'477154',223252124:'58795e',132151666:'796f67'}
def area(p):
 return sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(p,p[1:]+p[:1]))/2
def roof(p):
 if area(p)<0:p.reverse()
 s=compute_skeleton(exterior=p,holes=[])
 v=[[round(n.position.x,3),round(n.position.y,3),round(n.time,3)] for n in s.nodes]
 f=[a[:-1] for a in s.get_faces()]
 assert all(0<=a[2]<35 for a in v)
 assert abs(sum(abs(area([v[i] for i in a])) for a in f)-area(p))<.2
 return v,f
def zam_eaves(p,id):
 # Trace cross wings in local coordinates. Only the eave outline changes.
 x,z=p[0]
 def axis(pt):
  a,b=pt[0]-x,pt[1]-z
  d=math.hypot(a,b)
  return a/d,b/d,d
 a,b,w=axis(p[1]); c,d,l=axis(p[3])
 if id==284906123:
  ring=[(0,0),(w,0),(w,10),(w+2,10),(w+2,l),(-.95,l),(-.95,10),(0,10)]
 else:
  ring=[(0,0),(7,0),(7,-2.4),(15,-2.4),(15,0),(w,0),(w,l),(w-6,l),(w-6,l+1.6),(w-14,l+1.6),(w-14,l),(0,l)]
 return [(x+u*a+v*c,z+u*b+v*d) for u,v in ring]

out={}
audit=[]
for row in rows:
 if row[0]<6:continue
 _,d,l,_,id,kind=row
 p=[tuple(map(float,q.split(','))) for q in d[1:].split(' M')[0].split()]
 if p[0]==p[-1]:p.pop()
 candidate=id in (819827468,819827469,819827470,819827471,819827472,819827478,819827479) or kind in ('house','detached') or (kind=='yes' and not l and id>200000000 and id<400000000 and abs(area(p))<450 and id not in (288154265,288204932,288204933,288154266))
 if not candidate and id not in tones:continue
 assert ' M' not in d
 if id==132151667:p[8:9]=[(323.52,258.45),(326.82,253.96)]
 if id in (284906123,284906124):p=zam_eaves(p,id)
 v,f=roof(p)
 peak=max(a[2] for a in v)
 slope=min(.13 if id==284493400 else .31 if id==223259307 else .22 if id==681590079 else .26 if id in (146485666,223250924) else .21 if id in (284906136,131542633,131542632,284906160,284906157,284906147,284906158) else .44 if id in tones else .54,4.2/peak)
 out[id]=[v,f,round(slope,4),tones.get(id)]
 audit.append([id,len(p),len(f),round(slope*peak,2),tones.get(id,''),'estimated'])
(root/'maps/roof-data.js').write_text('const roofPlans='+json.dumps(out,separators=(',',':'))+'\n')
with (root/'review/roofs.csv').open('w') as stream:
 w=csv.writer(stream);w.writerow(['osm','edges','faces','rise_m','approx_tone','geometry']);w.writerows(audit)
print(len(out),'roofs',sum(len(r[1]) for r in out.values()),'facets')
