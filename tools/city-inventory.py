"""Reconcile local OSM XML tiles against the game. Requires Shapely 2."""
import csv
import json
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path
from shapely import Polygon, box, union_all, STRtree

root = Path(__file__).resolve().parents[1]
out = root/'survey'
out.mkdir(exist_ok=True)
nodes, ways = {}, {}
street_links = {}
for file in sorted(Path(sys.argv[1]).glob('*.osm')):
    for e in ET.parse(file).getroot():
        i = e.get('id')
        if e.tag == 'node':
            nodes[i] = (round(500+(float(e.get('lon'))-30.112)*72003,2),
                        round(500+(49.793-float(e.get('lat')))*111225,2))
        elif e.tag == 'relation':
            tags = {t.get('k'): t.get('v') for t in e.findall('tag')}
            if tags.get('type') != 'associatedStreet' or not tags.get('name'):
                continue
            for member in e.findall('member'):
                if member.get('type') == 'way' and member.get('role') == 'house':
                    street_links.setdefault(member.get('ref'), set()).add((i, tags['name']))
        elif e.tag == 'way':
            tags = {t.get('k'):t.get('v') for t in e.findall('tag')}
            ways[i] = tags,[v.get('ref') for v in e.findall('nd')]
game = json.loads((root/'maps/avenue-data.js').read_text().split('const avenueData=')[1].strip().rstrip(';'))
zone = union_all([box(*z) for z in game['zones']]+[box(0,0,1000,1000)])
ids = {str(r[0]) for r in game['homes']}
central = json.loads((root/'maps/center.html').read_text().split('const data=\n')[1].splitlines()[0])
ids.update(str(r[4]) for r in central if r[0]>=6)
south=set(json.loads((out/'south.json').read_text()))
ids.update(south)
assert ids <= ways.keys()
ways = {i:v for i,v in ways.items() if i in ids or 'building' in v[0]}
# Fill only unambiguous links. Keep the relation ID for address audits.
with (out/'street-links.csv').open('w', encoding='utf-8', newline='') as f:
    write = csv.writer(f, lineterminator='\n').writerow
    write(['osm', 'relation', 'street'])
    for way in sorted(ways.keys() & street_links.keys(), key=int):
        tags = ways[way][0]
        if tags.get('addr:street') or tags.get('addr:place') or len(street_links[way]) != 1:
            continue
        relation, name = next(iter(street_links[way]))
        tags['addr:street'] = name
        write([way, relation, name])
sources = json.loads((root/'tools/district-sources.json').read_text())
sources['583191448']=dict(url='https://rieltor.ua/belaja-tserkov/houses-sale/view/12892259/')
sources['128911417'] = dict(url='https://setam.net.ua/auction/444414')
# Municipal register confirms residential use only, not the number of storeys.
for osm in ('283851612','283851615','283851622','192912490','283851620','192912487','192912488'):
    sources[osm]=dict(url='https://bc-rada.gov.ua/uk/actual/13735')
sources['283851620']=dict(url='https://setam.net.ua/auction/543114')
sources['283851613']=dict(url='https://maps.visicom.ua/c/30.04586%2C49.81147%2C17/f/ADR3K0MY2UTV4NM9XM?lang=uk')
sources['283851653']=dict(url='https://maps.visicom.ua/c/30.04564%2C49.81055%2C17/f/ADR3K0MY2UTVQ933DE?lang=uk')
sources['258199827']=dict(url='https://setam.net.ua/auction/289825')
sources['122454638']=dict(url='https://setam.net.ua/auction/573800')
sources['287092378']=dict(url='https://setam.net.ua/auction/370764')
sources['258199368']=dict(url='https://dom.ria.com/uk/realty-prodaja-kvartira-belaya-tserkov-tsentr-lyudmily-pavlichenko-ulitsa-35080231.html')
sources['283851621']=dict(url='https://lun.ua/sale/kyiv/vulicya-gayok-104')
sources['98644326']=dict(url='https://flagma.ua/uk/prodam-odnokimnatnu-kvartyru-v-tsentri-na-hrushevskoho-o6252333.html')
sources['192912485']=dict(url='https://lun.ua/new/kyiv/bila-tserkva-haiok-st-224b')
sources['91230497']=dict(url='https://ua.m2bomber.com/obj/1408831626/view/flat-rent/bilocerkivskii-raion-11-11913383/dovgotrivala-orenda-1k-kvartiri-na-bul-mihaila-grusevskogo-12a-id-35074914')
sources['122454867']=dict(url='https://setam.net.ua/auction/411380')
sources['98468963']=dict(url='https://meget.kiev.ua/prodazha-kvartir/details/2431703/')
mlynova={'96712812','96712811','96712877','96712817','154283273','288048004','154283268','131542629','284909388','284909389','95929665','98616297'}
sources['95929665']=dict(url='https://dom.ria.com/uk/realty-prodaja-kvartira-belaya-tserkov-tsentr-melnichnaya-gagarina-ulitsa-33449105.html')
sources['108639482']=dict(url='https://prozorro.sale/auction/LLP001-UA-20220203-57449/')
sources['108639477']=dict(url='https://bc-book.com.ua/index.php/kontakty')
sources['223289438']=dict(url='https://ukraine-streets.openalfa.com/streets/klubnyi-lane-bila-tserkva-kyiv-oblast')
sources['284255046']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.108320%2C49.796462&panorama%5Bdirection%5D=87.804878%2C4&panorama%5Bfull%5D=true')
sources['284255050']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.108089%2C49.796637&panorama%5Bdirection%5D=44%2C4&panorama%5Bfull%5D=true')
sources['284135116']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.109387%2C49.796469&panorama%5Bdirection%5D=300%2C4&panorama%5Bfull%5D=true')
sources['284135121']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.109862%2C49.796835&panorama%5Bdirection%5D=270%2C4&panorama%5Bfull%5D=true')
sources['284139288']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.109840%2C49.797171&panorama%5Bdirection%5D=270%2C4&panorama%5Bfull%5D=true')
sources['284139289']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.109828%2C49.797348&panorama%5Bdirection%5D=270%2C4&panorama%5Bfull%5D=true')
sources['288204930']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.109851%2C49.797002&panorama%5Bdirection%5D=122.951009%2C4&panorama%5Bfull%5D=true')
sources['287906999']=dict(url='https://minfin.com.ua/ua/company/pumb/branches/27551/')
sources['108637079']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.110143%2C49.796515&panorama%5Bdirection%5D=355%2C4&panorama%5Bfull%5D=true')
sources['288204931']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.110914%2C49.796584&panorama%5Bdirection%5D=355%2C4&panorama%5Bfull%5D=true')
sources['288204929']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.110664%2C49.796562&panorama%5Bdirection%5D=355%2C4&panorama%5Bfull%5D=true')
sources['288204928']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.110391%2C49.796538&panorama%5Bdirection%5D=32.67%2C4&panorama%5Bfull%5D=true')
sources['288204933']=dict(url='https://dovidka.city/bila-tserkva/perukarni/')
sources['288154267']=dict(url='https://asbek.com.ua/kompaniia/519938-mahazyn-helevykh-kulok-vitold-studio/')
sources['288204932']=dict(url='https://list.in.ua/%D0%9F%D1%80%D0%BE%D0%B4%D1%83%D0%BA%D1%82%D0%BE%D0%B2%D1%96-%D0%BC%D0%B0%D0%B3%D0%B0%D0%B7%D0%B8%D0%BD%D0%B8/517520/%D0%9C%27%D1%8F%D1%81%D0%BD%D0%B0-%D0%9A%D1%80%D0%B0%D1%97%D0%BD%D0%B0-%D0%91%D1%96%D0%BB%D0%B0-%D0%A6%D0%B5%D1%80%D0%BA%D0%B2%D0%B0')
sources['288154265']=dict(url='https://delengine.com/uk/bila-tserkva-10476/novaposhta/129723')
sources['288154266']=dict(url='https://www.medmonica.com/our-centers')
sources['223287531']=dict(url='https://bazaelectriki.prom.ua/ua/contacts')
sources['108637774']=dict(url='https://skybooking.ua/ru/city/bila-tserkva/')
sources['288092137']=dict(url='https://guide.in.ua/kyiv/flowers-у-білій-церкві')
sources['108637779']=dict(url='https://btnau.edu.ua/g2/')
club_lane={'288092137','108637779'}
kurbasa={'223289438','1058021521','108639477','108639482','1058017112','108639479','108639481'}
sources['1058017112']=dict(url='https://lun.ua/new/kyiv/bila-tserkva-central-park-construction')
sources['108639481']=dict(url='https://vykonkom.bc-rada.gov.ua/?id=174&p=khronolohiya_zasidan&sp=single')
sources['108639479']=dict(url='https://maps.visicom.ua/c/30.11373%2C49.79549%2C17/f/ADR3K0MY2UMHVCDP8N?lang=uk')
sources['98662830']=dict(url='https://ua.m2bomber.com/building/48951725-7/view/bilocerkivskii-raion-aroslava-mudrogo-vulica-7')
sources['108639469']=dict(url='https://list.in.ua/527002/%D0%9A%D0%B0%D0%B1%D1%96%D0%BD%D0%B5%D1%82%20%D0%B7%D0%B4%D0%BE%D1%80%D0%BE%D0%B2%27%D1%8F%20%D0%9F%D0%BE%D0%BB%D0%BE%D0%BD%D1%81%D1%8C%D0%BA%D0%B8%D1%85')
sources['96712815']=dict(url='https://dom.ria.com/uk/realty-prodaja-kvartira-belaya-tserkov-tsentr-yaroslava-mudrogo-ulitsa-35165909.html')
mudryi={'96712880','98662830','108639469','96712815','95928823','95928944','98662985','98663061'}
sources['98649872']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.110682%2C49.791967&panorama%5Bdirection%5D=324%2C4&panorama%5Bfull%5D=true')
sources['98649867']=dict(url='https://ua.igotoworld.com/ua/poi_object/1863_belocerkovskiy-kraevedcheskiy-muzey.htm')
sources['132151376']=dict(url='https://commons.wikimedia.org/wiki/File%3A%D0%91%D1%83%D0%B4%D0%B8%D0%BD%D0%BE%D0%BA_%D1%81%D0%BE%D1%86%D1%96%D0%B0%D0%BB%D1%96%D0%B7%D0%BC%D1%83%2C%D0%BC.%D0%91%D1%96%D0%BB%D0%B0_%D0%A6%D0%B5%D1%80%D0%BA%D0%B2%D0%B0.JPG')
sources['284503441']=dict(url='https://locator.in.ua/bila-cerkva/hoteli/gotel-sobornyy/p/435716/')
sources['141950580']=dict(url='https://misto.biz.ua/bila-tserkva/company/eva-2/')
sources['95929867']=dict(url='https://robota.ua/company0/vacancy9839258')
sources['491969493']=dict(url='https://barvyshvydkosti.com/catalog/details/196-sc-apelsin')
sources['95928822']=dict(url='https://lb.ua/society/2016/08/25/343514_zdanii_belotserkovskoy_rga.html')
sources['95928819']=dict(url='https://obukhiv.info/news/yak-viglyadala-golovna-vulitcya-biloi-tcerkvi-u-1990-kh/')
sources['95928821']=dict(url='https://btnau.edu.ua/g3/')
sources['98662985']=dict(url='https://ua.m2bomber.com/obj/1398086998/view/flat-sell/bilocerkivskii-raion-11-11913383/prodaz-1k-kvartiri-29-kv-m-na-vul-aroslava-mudrogo-26-id-34757059')
sources['98663061']=dict(url='https://procedure.prozorro.sale/api/documents/public/af415123fd1e4159afd523e68c6f09dc')
sources['95928823']=dict(url='https://domik.ua/uk/korysne/photoalbum/m-bila-cerkva-yaroslava-mudrogo-vul-10-87724.html')
brigade={'132151672','132151666','132151667'}
sources['132151672']=dict(url='https://bczhek1.com.ua/perelik-neobhidnyh-kapitalnyh-robit-po-budynkah/')
sources['284493400']=dict(url='https://hotelcentralua.blogspot.com/')
sources['108637777']=dict(url='https://commons.wikimedia.org/wiki/Category:6_Oleksandriiskyi_Boulevard%2C_Bila_Tserkva')
sources['132151666']=dict(url='https://bc-rada.gov.ua/uk/5527')
sources['132151667']=dict(url='https://commons.wikimedia.org/wiki/File%3A%D0%91%D1%96%D0%BB%D0%B0_%D0%A6%D0%B5%D1%80%D0%BA%D0%B2%D0%B0_P1920928_%D0%93%D0%B5%D1%80%D0%BE%D1%97%D0%B2_72-%D1%97_%D0%91%D1%80%D0%B8%D0%B3%D0%B0%D0%B4%D0%B8%2C_19.jpg')
sources['281028373']=dict(url='https://dom.ria.com/uk/realty-prodaja-dom-belaya-tserkov-zareche-stepana-bandery-chapaeva-ulitsa-35135019.html')
sources['1576361010']=dict(url='https://dom.ria.com/uk/novostroyka-zhk-dynastia-bc-6918/hod-stroitelstva/')
sources['284493416']=dict(url='https://nerukhomi.ua/ukr/n-zhk-riviera-m-bila-tserkva/stroitelstvo/')
sources['284464250']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.107146%2C49.796640&panorama%5Bdirection%5D=199.240348%2C4&panorama%5Bfull%5D=true')
sources['284275897']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.107146%2C49.796640&panorama%5Bdirection%5D=322.693645%2C4&panorama%5Bfull%5D=true')
sources['284464251']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.106579%2C49.796392&panorama%5Bdirection%5D=111.29849%2C4&panorama%5Bfull%5D=true')
sources['284291884']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.106579%2C49.796392&panorama%5Bdirection%5D=312.077941%2C4&panorama%5Bfull%5D=true')
sources['284464253']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.106579%2C49.796392&panorama%5Bdirection%5D=198.514798%2C4&panorama%5Bfull%5D=true')
sources['284464254']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.106066%2C49.796137&panorama%5Bdirection%5D=143%2C4&panorama%5Bfull%5D=true')
sources['284291885']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.106066%2C49.796137&panorama%5Bdirection%5D=32.157284%2C4&panorama%5Bfull%5D=true')
sources['284464255']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.105950%2C49.796080&panorama%5Bdirection%5D=182.409442%2C4&panorama%5Bfull%5D=true')
sources['284303712']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.105950%2C49.796080&panorama%5Bdirection%5D=317.068664%2C4&panorama%5Bfull%5D=true')
sources['284303749']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.105410%2C49.795781&panorama%5Bdirection%5D=32.411381%2C4&panorama%5Bfull%5D=true')
sources['284275898']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.106579%2C49.796392&panorama%5Bdirection%5D=18.97816%2C4&panorama%5Bfull%5D=true')
sources['284464261']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.105410%2C49.795781&panorama%5Bdirection%5D=197.798622%2C4&panorama%5Bfull%5D=true')
sources['284464256']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.104931%2C49.795516&panorama%5Bdirection%5D=140%2C4&panorama%5Bfull%5D=true')
sources['284464260']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.104931%2C49.795516&panorama%5Bdirection%5D=177.136931%2C4&panorama%5Bfull%5D=true')
sources['284275899']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.107413%2C49.797188&panorama%5Bdirection%5D=264.888025%2C4&panorama%5Bfull%5D=true')
sources['284275901']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.106579%2C49.796392&panorama%5Bdirection%5D=355%2C4&panorama%5Bfull%5D=true')
sources['284303713']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.106066%2C49.796137&panorama%5Bdirection%5D=318%2C4&panorama%5Bfull%5D=true')
sources['284291887']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.105695%2C49.796500&panorama%5Bdirection%5D=86.241888%2C4&panorama%5Bfull%5D=true')
sources['284291888']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.105312%2C49.796840&panorama%5Bdirection%5D=145%2C4&panorama%5Bfull%5D=true')
sources['284291889']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.105312%2C49.796840&panorama%5Bdirection%5D=75.492756%2C4&panorama%5Bfull%5D=true')
sources['284291890']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.105312%2C49.796840&panorama%5Bdirection%5D=3.630274%2C4&panorama%5Bfull%5D=true')
sources['284303714']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.105312%2C49.796840&panorama%5Bdirection%5D=145%2C4&panorama%5Bfull%5D=true')
sources['284303715']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.105312%2C49.796840&panorama%5Bdirection%5D=182.350797%2C4&panorama%5Bfull%5D=true')
sources['284303716']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.105312%2C49.796840&panorama%5Bdirection%5D=227.684864%2C4&panorama%5Bfull%5D=true')
sources['284291879']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.105312%2C49.796840&panorama%5Bdirection%5D=50.982798%2C4&panorama%5Bfull%5D=true')
sources['284291877']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.105312%2C49.796840&panorama%5Bdirection%5D=30.982092%2C4&panorama%5Bfull%5D=true')
sources['284291878']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.104836%2C49.797097&panorama%5Bdirection%5D=70.942262%2C4&panorama%5Bfull%5D=true')
sources['284291875']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.104836%2C49.797097&panorama%5Bdirection%5D=44.03556%2C4&panorama%5Bfull%5D=true')
sources['284291880']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.105312%2C49.796840&panorama%5Bdirection%5D=75.492756%2C4&panorama%5Bfull%5D=true')
sources['284291881']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.105695%2C49.796500&panorama%5Bdirection%5D=57.119385%2C4&panorama%5Bfull%5D=true')
sources['284291882']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.106579%2C49.796392&panorama%5Bdirection%5D=343.582293%2C4&panorama%5Bfull%5D=true')
sources['284275904']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.105312%2C49.796840&panorama%5Bdirection%5D=30%2C4&panorama%5Bfull%5D=true')
sources['284275905']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.105312%2C49.796840&panorama%5Bdirection%5D=30%2C4&panorama%5Bfull%5D=true')
sources['284275903']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.105312%2C49.796840&panorama%5Bdirection%5D=30%2C4&panorama%5Bfull%5D=true')
sources['284255053']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.107787%2C49.796871&panorama%5Bdirection%5D=349%2C2&panorama%5Bfull%5D=true')
sources['223584625']=dict(url='https://silpo.ua/stores/vul-gieroyiv-niebiesnoyi-sotni-2a')
sources['223584623']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.118252%2C49.800710&panorama%5Bdirection%5D=239%2C9&panorama%5Bfull%5D=true')
sources['96712878']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.116938%2C49.794716&panorama%5Bdirection%5D=40%2C4&panorama%5Bfull%5D=true')
sources['96712879']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.116938%2C49.794716&panorama%5Bdirection%5D=82%2C4&panorama%5Bfull%5D=true')
sources['1058024646']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.116938%2C49.794716&panorama%5Bdirection%5D=125%2C4&panorama%5Bfull%5D=true')
sources['288011649']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.117508%2C49.793882&panorama%5Bdirection%5D=337%2C6&panorama%5Bfull%5D=true')
sources['108639471']=dict(url='https://domik.ua/uk/korysne/photoalbum/m-bila-cerkva-yaroslava-mudrogo-vul-5-13-85299.html')
sources['108639473']=dict(url='https://gazeta.ua/articles/region-common-news/_vidkrili-atb-u-centri-mista/899718')
sources['1571745906']=dict(url='https://www.ucsc.org.ua/kfc-vidkryv-pershyj-restoran-u-bilij-czerkvi/')
sources['1058019869']=dict(url='https://commons.wikimedia.org/wiki/File:Парк_імені_Тараса_Шевченка_(Біла_Церква)._Вхід.jpg')
sources['1058017110']=dict(url='https://www.openstreetmap.org/way/1058017110')
sources['303381768']=dict(url='https://zruchno.travel/ObjectEntity/ObjectEntity?idCrm=c1c99162-1ea9-2c84-4bd9-592eb6c05030&lang=ua')
park_openings={'1576361010':'hillDynastia','284493416':'hillRiviera','135739158':'hillSport','371484184':'hillGeorge','98649661':'hillOrgan','141244579':'uniLane','131542631':'uniSouth','131542630':'uniNorth','131542628':'uniCourt','98649984':'uniArc','1576361009':'ctNorth','284909390':'ctCastle','284909388':'ctTwentySix','131542629':'ctTwentyFour','98616297':'ctNineteen','96712877':'ctFive','95928944':'ctEight','284913878':'weirFrame','284909396':'weirMill','284909394':'weirShop','284909389':'weir28','284906178':'weirRuins','132154153':'mlClinic','676054240':'mlStation','1070812860':'rosShade','279441856':'cy26','284906169':'cyLane1','583191449':'cy30a','98662986':'cyHall','132564101':'cyEast','132564102':'cyWest','132564103':'cyNorth','141244581':'cyDepot','154283270':'cy23','431573712':'cy80','1058021522':'cyKiosk','1058021528':'cyShed','1075662273':'cyLink','1075662276':'cyLong','279441852':'cy22','279441854':'cy24','279382366':'edgeKot26','279382367':'edgeKot28','279441858':'edgeBand','279441862':'edgeDru','284906163':'edgeZ14','284906166':'edgeZ18','284906170':'edgeLane3','284906171':'edgeLane5','284913888':'edgeFrank21','284913889':'edgeFrank23','583191448':'edgeDiamond','1163890752':'edgeCourt','95929873':'mlChapel','154283269':'mlSalon','288074903':'mlAuto','200224272':'mlTea','284909392':'mlSixteen','284909393':'mlSide','1075662280':'mlRetail','1075662281':'mlPawn','1075662279':'mlYard','1075662282':'mlBooth','287953621':'zcBack','288074904':'zcHip','288074905':'zcShop','288074895':'zcCurve','1080793138':'zcWall','1080793143':'zcCorner','284906125':'zcY125','284906127':'zcY127','284906128':'zcY128','284906129':'zcY129','284906130':'zcY130','284906131':'zcY131','284906133':'zcY133','284906134':'zcY134','284906136':'zcY136','284906143':'zcY143','284906146':'zcY146','284906148':'zcY148','284906149':'zcY149','284906150':'zcY150','284906151':'zcY151','131542633':'zcHall','131542632':'zcWing','284906147':'zcGarage','284906157':'zcBrick','284906160':'zcStore','284906158':'zcAnnex','284906159':'zcM24','284906162':'zcM30','284906165':'zcM16','284906167':'zcM20','284906173':'zcM26','284906174':'zcM32','284906175':'zcM34','284906177':'zcM36','134950647':'zcFirst4','284906123':'zcMain2','284906124':'zcFirst2','284906126':'zcFirst8','284906132':'zcFirst10','284906135':'zcSecond2','284906137':'zcSecond4','284906138':'zcRed','284906139':'zcWest','284906140':'zcLower','284906141':'zcSouth','284906144':'zcCourt','284906145':'zcBlue','284906152':'zcMain4','284906153':'zcMain6','284906154':'zcThird8','284906155':'zcThird10','284906156':'zcMain12','279441865':'dru3','279441867':'dru5','280631133':'druShop','1450768120':'dru7a','279652454':'zal79','279652455':'zal81','279652456':'zal83','279652457':'zal85','279652458':'zal87','279656086':'zal62','279656087':'zal64','279656089':'zal66','279869207':'zalLane10','279869208':'zalLane8','279875336':'zalLane13','279875338':'zalLane11','279875340':'zalLane9','279648708':'kot50','279652079':'kot48','279652080':'kot46','279652083':'kot44','279652084':'kot52','279652085':'kot54','279652086':'kot52a','279652087':'kot56','279652088':'kot58','279875367':'kot29','279875368':'kot31','279875369':'kot33','279648705':'kotFriend','98649724':'kot42','279437488':'kot25lane','279437489':'kot23','279437490':'kot23a','279437491':'kot21','279437492':'kot19','279437493':'kot17a','279437494':'kot17','279382363':'kot24','279382368':'kot30','279382369':'kot32','279382370':'kot34','279382371':'kot36','279382372':'kot40','287755274':'nadr39','287755273':'nadr41','287755272':'frank37','284913886':'frank10','287953603':'nadr38','287953594':'nadr48','287953591':'nadr50','287953588':'nadr52','288074900':'lane1','288074901':'lane3','284913881':'frank1','284913882':'frank2','284913883':'frank4','284913884':'frank6','284913885':'frank8','284913890':'frank19','287953596':'nadr46','287953598':'nadr44','287953604':'nadr42','287953600':'nadr40','288074886':'pek3','288074887':'pek5','288074888':'pek9','288074889':'pek11','288074890':'pek13','288074891':'pek7','288074892':'pek15','288074896':'pek10','288074897':'pek8','288074898':'pek6','288074899':'pek4','288048007':'holubCorner','288048011':'holub16','288048021':'holub18','288048022':'holub22','132197980':'holubWorks','287953616':'holub19','287953619':'holub25','288074893':'holub30','288074894':'holub28','287953615':'holub17','287953614':'holub15','288068003':'holub26','287951108':'sim21','287953609':'sim32','287953611':'sim30','287953612':'sim28','287953613':'sim26','288048017':'sim15','288048018':'sim17','288048020':'sim13','288068004':'sim20','288068005':'sim18','288068007':'sim16','288068008':'sim12','288068010':'sim10','288068011':'sim14','288048012':'simFive','288048013':'simSeven','288068002':'simEight','288048019':'simBarn','288048014':'simNine','288048016':'simEleven','288015053':'lebStreetSeven','288015054':'lebStreetFive','288015055':'lebStreetNine','288015064':'lebStreetFour','154283275':'lebStreetStore','288015049':'lebLaneFive','288015050':'lebLaneSeven','288015051':'lebLaneNine','288015052':'lebLaneEleven','288015060':'nechNine','288048006':'nechTen','288015059':'nechEleven','288048009':'nechTwelve','288015058':'nechThirteen','288048008':'nechFourteen','154283279':'nechWorks','288048002':'nechTwo','288015063':'nechThree','288048003':'nechFour','288015062':'nechFive','288048005':'nechSix','288015061':'nechSeven','288048010':'nechEight','154283268':'millFifteen','288048004':'millEleven','95928875':'transfiguration','154284455':'soborSW','154284456':'soborSE','154284457':'soborNE','154284460':'soborNW','95929666':'nicholas','95929665':'millEight','96712817':'millSix','154283273':'millSeven','154283274':'millNine','96712812':'millFour','96712811':'millFourA','96712813':'preNine','96712810':'preEleven','1058013869':'pressGarages','1058015868':'pressShed','1058015881':'komNorth','1058005747':'kyivPass','1058005748':'kyivWorkshop','1058005749':'kyivBay','1058005750':'kyivUtility','1058005751':'kyivService','1058005752':'kyivCorner','223252124':'pressYard','1058015870':'komShed','1058015872':'komDepot','1058015873':'komStore','1058015874':'komBooth','1058015878':'komLong','288092139':'komFour','288092140':'komSix','288092141':'komThree','288092142':'komFive','431283796':'komSeven','1058013868':'komSevenEast','288154271':'bankOffice','288154272':'bankThree','288154273':'bankTwelve','288156454':'bankEight','288156455':'bankTen','288204936':'bankSix','288204927':'sotni60','288204934':'sotniYard34','288204935':'sotniYard35','108637775':'sotniArches','108637777':'dormSix','1057999255':'sixStore','284493400':'central15','132151667':'round19','132151666':'brigadeFlat25','132151672':'brigadeFlat21','95930361':'exchange','1057999252':'nwCourt252','1057999253':'nwCourt253','1057999254':'nwCourt254','284255044':'nwCourt044','284255045':'nwCourt045','284135118':'nwCourt118','284135119':'nwCourt119','284135120':'nwCourt120','132151445':'nwCourt445','132151676':'nwCourt676','284493410':'nwCourt410','284493418':'nwCourt418','284493420':'roseEven420','284493423':'roseEven423','284493426':'roseEven426','284493428':'roseEven428','284493430':'roseEven430','284493436':'roseEven436','284493438':'roseEven438','284493411':'roseEven411','284493412':'roseEven412','284493451':'roseOdd9','284493447':'roseOdd11','284493445':'roseOdd13','284493442':'roseOdd15','284493409':'roseEight','284493413':'roseSixteen','284493404':'roseFour','284493402':'roseBank','284496634':'roseFive','284496632':'roseThree','284496271':'roseUtility','284496272':'roseGarage','303381768':'riverChalet','819827468':'shoreYard68','819827469':'shoreYard69','819827470':'shoreYard70','819827471':'shoreYard71','819827472':'shoreYard72','819827478':'shoreYard78','819827479':'shoreYard79','284503435':'shoreHall','284503439':'shoreDeck','147741369':'brigadeSeventeen','1070812859':'parkTwin','98858199':'danceStage','132151223':'brigadeThree','288092135':'kazkaTwo','288092136':'brigadeFour','491969485':'railStop','1058021519':'roundRide','1058017112':'central8','1058017110':'whiteCat','132563008':'pathCafe','1058019869':'parkArches','1058017111':'parkTent','490708061':'parkTrack'}
market_models={'1571745906':'parkDiner','1571745905':'parkWest','108639471':'clinic513','108639473':'crystal3','108639469':'yardNine','1058021525':'marketLong','1058021527':'marketShort'}
coffee_models={}
coffee_models['223289437']='cup11'
sources['223289437']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.115712%2C49.794883&panorama%5Bdirection%5D=315%2C4&panorama%5Bfull%5D=true')
coffee_models['1058021526']='cupWing'
sources['1058021526']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.115919%2C49.795009&panorama%5Bdirection%5D=268%2C4&panorama%5Bfull%5D=true')
coffee_models['98662830']='mint7'
sholom_models={}
sholom_models['287358223']='sholomRow4'
sources['287358223']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.118807%2C49.794942&panorama%5Bdirection%5D=294%2C3&panorama%5Bfull%5D=true')
sholom_models['287358224']='sholomRow6'
sources['287358224']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.118807%2C49.794942&panorama%5Bdirection%5D=280%2C3&panorama%5Bfull%5D=true')
sholom_models['287129647']='sholomRow7'
sources['287129647']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.118807%2C49.794942&panorama%5Bdirection%5D=42%2C3&panorama%5Bfull%5D=true')
sholom_models['287358227']='sholomRow8'
sources['287358227']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.118995%2C49.794808&panorama%5Bdirection%5D=260.296545%2C3&panorama%5Bfull%5D=true')
sholom_models['287358235']='sholomRow10'
sources['287358235']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.118995%2C49.794808&panorama%5Bdirection%5D=225%2C3&panorama%5Bfull%5D=true')
shevRow_models={}
shevRow_models['288011657']='shevRow4'
sources['288011657']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.118185%2C49.794011&panorama%5Bdirection%5D=264%2C2&panorama%5Bfull%5D=true')
shevRow_models['288011654']='shevRow6'
sources['288011654']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.118185%2C49.794011&panorama%5Bdirection%5D=250%2C2&panorama%5Bfull%5D=true')
shevRow_models['288011658']='shevRow8'
sources['288011658']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.118185%2C49.794011&panorama%5Bdirection%5D=215%2C2&panorama%5Bfull%5D=true')
shevRow_models['287358256']='shevRow9'
sources['287358256']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.118185%2C49.794011&panorama%5Bdirection%5D=320%2C2&panorama%5Bfull%5D=true')
shevRow_models['287358255']='shevRow11'
sources['287358255']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.118185%2C49.794011&panorama%5Bdirection%5D=45%2C2&panorama%5Bfull%5D=true')
shevRow_models['288011659']='shevRow12'
sources['288011659']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.118684%2C49.793682&panorama%5Bdirection%5D=282%2C2&panorama%5Bfull%5D=true')
shevRow_models['287358253']='shevRow13'
sources['287358253']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.118185%2C49.794011&panorama%5Bdirection%5D=85%2C2&panorama%5Bfull%5D=true')
shevRow_models['288011642']='shevRow14'
sources['288011642']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.118684%2C49.793682&panorama%5Bdirection%5D=227%2C2&panorama%5Bfull%5D=true')
shevRow_models['287358254']='shevRow15'
sources['287358254']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.118684%2C49.793682&panorama%5Bdirection%5D=5.015324%2C2&panorama%5Bfull%5D=true')
shevRow_models['288011643']='shevRow16'
sources['288011643']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.119196%2C49.793346&panorama%5Bdirection%5D=267%2C2&panorama%5Bfull%5D=true')
shevRow_models['287358252']='shevRow17'
sources['287358252']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.118684%2C49.793682&panorama%5Bdirection%5D=104%2C2&panorama%5Bfull%5D=true')
smoliana_models={}
smoliana_models['287358226']='smoliana1'
sources['287358226']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.118048%2C49.794564&panorama%5Bdirection%5D=52%2C3&panorama%5Bfull%5D=true')
smoliana_models['287358265']='smoliana2'
sources['287358265']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.118566%2C49.794261&panorama%5Bdirection%5D=266%2C3&panorama%5Bfull%5D=true')
smoliana_models['287358257']='smoliana3'
sources['287358257']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.118048%2C49.794564&panorama%5Bdirection%5D=94%2C3&panorama%5Bfull%5D=true')
smoliana_models['287358268']='smoliana4'
sources['287358268']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.118566%2C49.794261&panorama%5Bdirection%5D=193%2C3&panorama%5Bfull%5D=true')
smoliana_models['287358262']='smoliana5'
sources['287358262']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.118566%2C49.794261&panorama%5Bdirection%5D=1%2C3&panorama%5Bfull%5D=true')
smoliana_models['287358267']='smoliana6'
sources['287358267']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.118566%2C49.794261&panorama%5Bdirection%5D=136%2C3&panorama%5Bfull%5D=true')
smoliana_models['287358263']='smoliana7'
sources['287358263']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.118566%2C49.794261&panorama%5Bdirection%5D=105%2C3&panorama%5Bfull%5D=true')
smoliana_models['287358264']='smoliana9'
sources['287358264']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.118566%2C49.794261&panorama%5Bdirection%5D=136%2C3&panorama%5Bfull%5D=true')
sources['98662989']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.118048%2C49.794564&panorama%5Bdirection%5D=318%2C5&panorama%5Bfull%5D=true')
sources['1058024647']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.118048%2C49.794564&panorama%5Bdirection%5D=0%2C5&panorama%5Bfull%5D=true')
sources['91230519']=dict(url='https://www.trcgermes.com.ua/glavnaya/o-tsentre-germes')
sources['284275902']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.106579%2C49.796392&panorama%5Bdirection%5D=339%2C3&panorama%5Bfull%5D=true')
sources['284275895']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.108089%2C49.796637&panorama%5Bdirection%5D=218%2C4&panorama%5Bfull%5D=true')
sources['284275891']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.106992%2C49.797538&panorama%5Bdirection%5D=248%2C4&panorama%5Bfull%5D=true')
sources['431573713']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.107413%2C49.797188&panorama%5Bdirection%5D=19.780146%2C4&panorama%5Bfull%5D=true')
sources['284255056']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.106992%2C49.797538&panorama%5Bdirection%5D=118%2C4&panorama%5Bfull%5D=true')
sources['284275894']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.107787%2C49.796871&panorama%5Bdirection%5D=277.595814%2C4&panorama%5Bfull%5D=true')
sources['284275892']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.107413%2C49.797188&panorama%5Bdirection%5D=233%2C4&panorama%5Bfull%5D=true')
sources['284275893']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.107413%2C49.797188&panorama%5Bdirection%5D=293.809309%2C4&panorama%5Bfull%5D=true')
sources['284255054']=dict(url='https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.107413%2C49.797188&panorama%5Bdirection%5D=59%2C4&panorama%5Bfull%5D=true')
sources['284255048']=dict(url='https://zp.asnu.net/objects/83704/')
sources['132224303']=dict(url='https://postcode.in.ua/ua/codes/street/3cnes')
sources['107843310']=dict(url='https://snap.com.ua/rests/kiyiv-bila-tserkva')
square_fronts={'107843310','96713005','108642983','107843246','223292447','129649728'}
sources['96713005']=dict(url='https://book-ye.com.ua/contacts/bila-tserkva/')
sources['108642983']=dict(url='https://misto.biz.ua/bila-tserkva/company/grand-coffee/')
sources['107843246']=dict(url='https://dom.ria.com/uk/realty-prodaja-kvartira-belaya-tserkov-torgovaya-ploschad-35069968.html')
sources['223292447']=dict(url='https://dom.ria.com/uk/realty-dolgosrochnaya-arenda-ofisnye-pomescheniya-belaya-tserkov-torgovaya-ploschad-35251636.html')
sources['108642984']=dict(url='https://credit-agricole.ua/offices/druge-viddilennya-v-m-bila-cerkva-48')
sources['129649728']=dict(url='https://misto.biz.ua/bila-tserkva/company/nadrossya/')
square={'1058002879','146485666','223250924','223250925'}
with (out/'photo-references.csv').open() as f:
    for r in csv.DictReader(f):
        if r['osm']=='96712957':
            sources[r['osm']]=dict(url='https://commons.wikimedia.org/wiki/Category:Bila_Tserkva_City_Council')
        elif r['osm'] in square or r['osm'] in ('284906159','98649984','132151437','95850098','96712880','108643516','98645515','287358269','96712814'):sources[r['osm']]=dict(url=r['source'])
sources['96712970']=dict(url='https://yesyes.ua/catalog/u-26975')
sources['132373552']=dict(url='https://new.bc-rada.gov.ua/miska_rada/protokoly/obie_dnannia_spivvla_snykiv_bahatokvarty_rnoho_budy_nku/m_bila_tserkva__vulytsia_melnyka__45.html')
sources['98453330']=dict(url='https://new.bc-rada.gov.ua/zhyteliam/bezpeka/tsyvilnyi_zakhyst_ta_bezpeka_zhyttiediialnosti/perelik_skhovyshch_ta_naiprostishykh_ukryttiv_na_terytorii_bilotserkivskoi_miskoi_terytorialnoi_hromady/perelik_naiprostishykh_ukryttiv_bahatopoverkhovykh_zhytlovykh_budynkiv_na_terytorii_bilotserkivskoi_miskoi_terytorialnoi_hromady_Text.html')
sources['108635147']=dict(url='https://new.bc-rada.gov.ua/miska_rada/protokoly/obie_dnannia_spivvla_snykiv_bahatokvarty_rnoho_budy_nku/m_bila_tserkva__vulytsia_vodopiina__9a.html')
sources['132666127']=dict(url='https://setam.net.ua/auction/571565')
sources['282974923']=dict(url='https://setam.net.ua/auction/271377')
sources['108644888']=dict(url='https://setam.net.ua/auction/285697')
sources['1232635863']=dict(url='https://lun.ua/new/kyiv/bila-tserkva-zelenyi')
sources['110676348']=dict(url='https://dom.ria.com/uk/realty-dolgosrochnaya-arenda-kvartira-belaya-tserkov-dns-vasiliya-stusa-slavina-ulitsa-34840367.html')
sources['107790003']=dict(url='https://dom.ria.com/uk/realty-dolgosrochnaya-arenda-kvartira-belaya-tserkov-dns-vasiliya-stusa-slavina-ulitsa-34091218.html')
sources['141835185'] = dict(url='https://domik.ua/uk/korysne/photoalbum/m-bila-cerkva-levanyevskogo-vul-68-85308.html')
def shape(i):
    refs = ways[i][1]
    if len(refs)>=4 and refs[0]==refs[-1] and all(k in nodes for k in refs):
        return Polygon([nodes[k] for k in refs]).buffer(0)
shapes = {i:shape(i) for i in ways}
index = STRtree([shapes[i] for i in sorted(ids)])
prospect = json.loads((root/'maps/assets/prospect.js').read_text().split('const prospect=')[1])
lowrise=json.loads((root/'maps/assets/lowrise.js').read_text().split('const lowrise=')[1])
sources['293218157']=dict(url='https://commons.wikimedia.org/wiki/File:Вулиця_Січневого_прориву_%28Біла_Церква%29_фото.jpg')
sources['98869835']=dict(url='https://domik.ua/uk/korysne/photoalbum/m-bila-cerkva-oleksandriyskiy-bul-64-120616.html')
cottages=json.loads((root/'maps/assets/cottages.js').read_text().split('const cottages=')[1])
# Each lowrise column contains two characters per storey plus a parapet.
for osm,kind,levels,height,ring in game['homes']:
    sides=lowrise.get(str(osm))
    if sides:
        for cols in sides.values():
            assert cols and all(len(col)==2*(levels+1) for col in cols), (osm,levels)
assert set(cottages)<=ids-set(prospect)-set(lowrise)
assert set(prospect) <= ids and set(lowrise) <= ids and not set(lowrise).intersection(prospect)
with (out/'garage-fronts.csv').open() as f:
    garage_rows={r['osm'] for r in csv.DictReader(f) if int(r['doors'])>0}
garage_rows.update({'1058013869','1058021525','1058021527','1058023685','1058023684'})
assert garage_rows <= ids
bandery=set(json.loads((root/'maps/assets/banderyKit.js').read_text().splitlines()[0].split('=',1)[1]))
assert bandery <= ids
with (out/'facade-performance.csv').open() as f:
    measured={r['osm'] for r in csv.DictReader(f)}
if (out/'outer-performance.csv').exists():
    with (out/'outer-performance.csv').open() as f:
        measured.update(r['osm'] for r in csv.DictReader(f))
with (out/'outer-levels.csv').open() as f:
    provisional={r['osm'] for r in csv.DictReader(f)}
assert measured <= ids
counts = Counter()
with (out/'buildings.csv').open('w',encoding='utf-8',newline='') as f:
    write = csv.writer(f,lineterminator='\n').writerow
    write('osm,x,z,latitude,longitude,sector,street,number,type,area_m2,levels,roof,material,status,source,model,photo_check,performance'.split(','))
    for i in sorted(ways,key=int):
        t,refs = ways[i]
        p = shapes[i]
        use = t.get('building','unknown')
        if p is None or p.is_empty:
            coords = ['']*5
            status = 'geometry'
        else:
            x,z = p.centroid.coords[0]
            coords = [round(x,2),round(z,2),round(49.793-(z-500)/111225,7),round(30.112+(x-500)/72003,7),f'{int(x//1000)}/{int(z//1000)}']
            if i in ids:
                status = 'game'
            elif use in ('no','roof','ruins'):
                status = 'excluded'
            elif not zone.covers(p.centroid):
                status = 'outside'
            elif p.area<5:
                status = 'small'
            elif any(p.intersection(index.geometries[j]).area>.5*p.area for j in index.query(p)):
                status = 'overlap'
            else:
                status = 'candidate'
        counts[status]+=1
        sample = i=='128911417'
        write([i,*coords,t.get('addr:street','вулиця Ярослава Мудрого' if i=='108642984' else ''),'2/35' if i=='108637779' else t.get('addr:housenumber','17' if i=='108642984' else ''),use,round(p.area,2) if p else '',
               t.get('building:levels','9' if i in {'282974923','91230497','98644326'} else '4' if i in ('192912485','91230519') else '10' if i=='258199368' else '8' if i=='98468963' else ''),t.get('roof:shape',''),t.get('building:material',''),status,
               sources.get(i,{}).get('url',''),'mlyn3' if i=='288011649' else park_openings[i] if i in park_openings else market_models[i] if i in market_models else coffee_models[i] if i in coffee_models else sholom_models[i] if i in sholom_models else shevRow_models[i] if i in shevRow_models else smoliana_models[i] if i in smoliana_models else 'vega' if i=='223584625' else 'vegaTower' if i=='223584623' else 'kryla' if i=='96712878' else 'radon' if i=='96712879' else 'radonWing' if i=='1058024646' else 'lepsza' if i=='98662989' else 'serviceYard' if i=='1058024647' else 'germes' if i=='91230519' else 'sotni74' if i=='284255046' else 'hetman8' if i=='284255050' else 'sotni72' if i=='284135116' else 'row70' if i=='284135121' else 'row27' if i=='284139288' else 'row27a' if i=='284139289' else 'brigade8' if i=='288204930' else 'brigade8a' if i=='287906999' else 'sotni68' if i=='108637079' else 'sotni62' if i=='288204931' else 'sotni64' if i=='288204929' else 'sotni66' if i=='288204928' else 'sotni50' if i=='288204933' else 'sotni52' if i=='288154267' else 'sotni56' if i=='288204932' else 'sotni58' if i=='288154265' else 'sotni54' if i=='288154266' else 'sotni29' if i=='223287531' else 'sotni31' if i=='288092138' else 'saksahansky' if i=='108637774' else 'winterPalace' if i=='132151437' else 'museumHome' if i=='98649872' else 'hillMuseum' if i=='98649867' else 'sobornaOne' if i=='132151376' else 'sobornyi' if i=='284503441' else 'soborna11a' if i=='141950580' else 'soborna11' if i=='95929867' else 'apelsin' if i=='491969493' else 'mudroho2' if i=='95928822' else 'mudroho4' if i=='95928819' else 'mudroho10' if i=='95928823' else 'dorm12' if i=='95928821' else 'cityPark14' if i=='96712814' else 'mudroho26' if i=='98662985' else 'calypso' if i=='287358269' else 'ceremony' if i=='96712970' else 'cultureHall' if i=='98645515' else 'council' if i=='96712957' else 'mudroho17' if i=='108642984' else 'cinema' if i=='108643516' else 'brum' if i=='95850098' else 'station' if i=='95943974' else 'bandery207' if i=='281028373' else 'bandery' if i in bandery else 'garageRow' if i in garage_rows else 'dynastia' if i=='1576361010' else 'sotni' if i=='288204927' else 'angledBlock' if i=='1576361009' else 'riviera' if i=='284493416' else 'gro3' if i=='284464250' else 'gro8' if i=='284275897' else 'gro5' if i=='284464251' else 'gro12' if i=='284291884' else 'gro7' if i=='284464253' else 'gro9' if i=='284464254' else 'gro14' if i=='284291885' else 'gro11' if i=='284464255' else 'gro16' if i=='284303712' else 'gro18' if i=='284303749' else 'gro10' if i=='284275898' else 'gro13' if i=='284464261' else 'gro15' if i=='284464256' else 'gro17' if i=='284464260' else 'gro4' if i=='284275899' else 'gro6' if i=='284275901' else 'min3' if i=='284303713' else 'min2a' if i=='284291887' else 'min4' if i=='284291888' else 'min6' if i=='284291889' else 'min8' if i=='284291890' else 'min5' if i=='284303714' else 'min7' if i=='284303715' else 'min9' if i=='284303716' else 'hal9' if i=='284291879' else 'hal11' if i=='284291877' else 'hal13' if i=='284291878' else 'hal15' if i=='284291875' else 'hal7' if i=='284291880' else 'hal5' if i=='284291881' else 'hal3' if i=='284291882' else 'hal6' if i=='284275904' else 'hal8' if i=='284275905' else 'hal4' if i=='284275903' else 'hetman12' if i=='284255053' else 'halCourt' if i=='284275902' else 'sotni47' if i=='284275895' else 'hetman13' if i=='284275891' else 'hetman16' if i=='431573713' else 'hetman18' if i=='284255056' else 'hetman7' if i=='284275894' else 'hetman9' if i=='284275892' else 'hetman11' if i=='284275893' else 'hetman10' if i=='284255048' else 'hetman14' if i=='284255054' else 'theatre' if i=='132224303' else 'brigade' if i in brigade else 'mlynova' if i in mlynova else 'clubLane' if i in club_lane else 'kurbasa' if i in kurbasa else 'square16' if i=='96712815' else 'square18' if i=='96712880' else 'mudryi' if i in mudryi else 'tradeSquare' if i in square or i in square_fronts else 'haiok' if i=='192912485' else 'cottage' if i in cottages else 'cornerShop' if i=='293218157' else 'house64' if sample else 'lowrise' if i in lowrise else 'prospect' if i in prospect else 'south' if i in south else 'base' if i in ids else '',
               'disputed' if i in ('98616297','95928944','583191448','284906159','108637775','284493436','284493430','1571745906','98662830','287358223','287358256','129649728','132224303','141835185','283851621','258199827','122454867','223250924','132151667','132151666') else 'partial' if i in ('1576361010','284493416','135739158','98649661','141244579','98649984','284909388','131542629','96712877','284909396','284909389','284906178','132154153','676054240','1070812860','154283270','279382366','279382367','284906163','284906166','284906170','284913888','284913889','95929873','154283269','288074903','200224272','1075662281','288074895','1080793143','284906127','284906131','284906134','284906150','131542633','131542632','284906157','284906165','284906173','284906174','284906137','284906138','284906139','284906145','284906153','284906154','284906155','279656086','279869207','279869208','279875336','279648708','279652085','279652087','279875367','279875368','279875369','279437489','279437492','279437493','279382363','279382369','279382370','279382371','287755272','287953603','288074900','284913881','284913882','284913883','284913884','284913885','284913890','287953596','288074886','288074887','288074888','288074890','288074891','288074892','288074899','288048007','288048011','132197980','287953616','287953615','287953614','288068003','288048017','288048018','288048020','288068004','288068005','288068007','288068008','288068011','288048012','288048013','288068002','288048014','288048016','288015050','288015051','288015060','288048006','288015059','288015058','154283279','288048002','288015063','288015062','288048005','288015061','288048010','154283268','288048004','95928875','154284455','154284456','154284457','154284460','95929666','95929665','96712817','154283273','154283274','96712812','96712813','96712810','108637777','284493400','95930361','284493428','284493420','284493451','284493447','284493445','284493442','284493413','284493404','284493402','284496634','303381768','284503435','284503439','147741369','98858199','132151223','288092135','288092136','491969485','1058017110','1058019869','108639471','108639473') or sample or i=='288011649' or i in coffee_models or i in sholom_models or i in shevRow_models or i in smoliana_models or i in ('1058024647','98662989','1058024646','96712879','96712878','223584623','223584625','91230519','108637774','107843310','132151437','98649872','98649867','132151376','284503441','141950580','95929867','491969493','95928822','95928819','95928821','96712814','98662985','287358269','96712970','98645515','96712957','108642984','108643516','96712880','95850098','95943974','95928823','98663061','1058017112','107843246','96712815','284493416','1576361010','281028373') or i in square or i in ('132666127','282974923','108644888','122454638','287092378','283851620','192912485','98869835','293218157','1232635863') else 'estimated' if i in ('371484184','131542631','131542630','131542628','1576361009','284909390','284913878','284909394','279441856','284906169','583191449','98662986','132564101','132564102','132564103','141244581','431573712','1058021522','1058021528','1075662273','1075662276','279441852','279441854','279441858','279441862','284906171','1163890752','284909392','284909393','1075662280','1075662279','1075662282','287953621','288074904','288074905','1080793138','284906125','284906128','284906129','284906130','284906133','284906136','284906143','284906146','284906148','284906149','284906151','284906147','284906160','284906158','284906162','284906167','284906175','284906177','134950647','284906123','284906124','284906126','284906132','284906135','284906140','284906141','284906144','284906152','284906156','279441865','279441867','280631133','1450768120','279652454','279652455','279652456','279652457','279652458','279656087','279656089','279875338','279875340','279652079','279652080','279652083','279652084','279652086','279652088','279648705','98649724','279437488','279437490','279437491','279437494','279382368','279382372','287755274','287755273','284913886','287953594','287953591','287953588','288074901','287953598','287953604','287953600','288074889','288074896','288074897','288074898','288048021','288048022','287953619','288074893','288074894','287951108','287953609','287953611','287953612','287953613','288068010','288048019','288015053','288015054','288015055','288015064','154283275','288015049','288015052','288048009','288048008','288048003','96712811','1058013869','1058015868','1058015881','1058005747','1058005748','1058005749','1058005750','1058005751','1058005752','223252124','1058015870','1058015872','1058015873','1058015874','1058015878','288092139','288092140','288092141','288092142','431283796','1058013868','288154271','288154272','288154273','288156454','288156455','288204936','1057999255','288204934','288204935') or i in bandery or i in garage_rows or i in ('288204927','284255046','284255050','284135116','284135121','284139288','284139289','1576361009') or i in provisional or i in brigade or i in square_fronts or i in mlynova or i in ('288204930','287906999','108637079','288204931','288204929','288204928','288204933','288154267','288204932','288154265','288154266','223287531','288092138') or i in club_lane or i in kurbasa or i in ('284464250','284275897','284464251','284291884','284464253','284464254','284291885','284464255','284303712','284303749','284275898','284464261','284464256','284464260','284275899','284275901','284303713','284291887','284291888','284291889','284291890','284303714','284303715','284303716','284291879','284291877','284291878','284291875','284291880','284291881','284291882','284275904','284275905','284275903','284255053','284275902','284275895','284275891','431573713','284255056','284275894','284275892','284275893','284255048','284255054','95928944','108639469','1571745905','1058017111','490708061','132563008','1058021519','1070812859','819827468','819827469','819827470','819827471','819827472','819827478','819827479','284496271','284496272','284496632','284493423','284493426','284493438','284493411','284493412','284493409','284493410','284493418','132151445','132151676','1057999252','1057999253','1057999254','284255044','284255045','284135118','284135119','284135120') else '', 'tested' if sample or i in measured else ''])
assert counts['game']==len(ids)
print(counts)
