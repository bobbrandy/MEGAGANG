"""Refresh the sector table without changing the research notes."""
from pathlib import Path
from collections import defaultdict, Counter
import csv,re
from building_review import ready,read,reviews
districts=defaultdict(Counter)
points=[(r['district'],500+(float(r['longitude'])-30.112)*72003,500+(49.793-float(r['latitude']))*111225) for r in read('district-points.csv')]
points.append(('Окрестности центра',500,500))
def district(r):
    if r['sector']=='0/0':return 'Центр'
    x,z=float(r['x']),float(r['z'])
    return min(points,key=lambda p:(p[1]-x)**2+(p[2]-z)**2)[0]
seen=set()
root=Path(__file__).resolve().parents[1]
progress=root/'CITY_PROGRESS.md'
sectors=defaultdict(Counter)
checks=Counter()
with (root/'survey/haiok-levels.csv').open() as f:
    estimated={r['osm']:r['model_levels'] for r in csv.DictReader(f)}
with (root/'survey/outer-levels.csv').open() as f:
    estimated.update({r['osm']:r['model_levels'] for r in csv.DictReader(f)})
with (root/'survey/buildings.csv').open() as f:
    for row in csv.DictReader(f):
        if row['status'] not in ('game','candidate'):continue
        counts=sectors[row['sector']]
        counts[row['status']]+=1
        if row['status']!='game':continue
        checks[row['photo_check']]+=1
        counts['source']+=bool(row['source'])
        assert row['osm'] not in seen
        seen.add(row['osm'])
        done=ready(row)
        counts['verified']+=done
        d=districts[district(row)]
        d['game']+=1
        d['verified']+=done
        review=reviews.get(row['osm'])
        if review and review['export_checked']=='verified':
            path=root/review['blend']
            assert path.suffix=='.blend' and path.is_file() and path.stat().st_size>0, path
            assert review['building_collection'] and review['site_collection']
            assert review['building_collection']!=review['site_collection']
            d['exported']+=1
        d['partial']+=not done and row['photo_check'] in ('partial','complete')
        d['disputed']+=row['photo_check']=='disputed'
        if row['type']=='apartments':
            counts['apartments']+=1
            # Every residential facade counts, including the individual centre models.
            facade=row['model'] not in ('','base','cornerShop')
            counts['detailed']+=facade
        levels=estimated.get(row['osm'],row['levels'])
        if levels=='5' and row['type']=='apartments':
            counts['five']+=1
            counts['low']+=facade
        if levels=='9' and row['type']=='apartments':
            counts['nine']+=1
            counts['model']+=facade
table=['| Сектор X/Z | В игре | Кандидаты | Есть источник | Фасады девятиэтажек | Фасады пятиэтажек | Все многоквартирные дома | Готово | Осталось | Проверено полностью |',
       '|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|']
for name,c in sorted(sectors.items()):
    models=f"{c['model']} / {c['nine']}" if c['nine'] else '—'
    low=f"{c['low']} / {c['five']}" if c['five'] else '—'
    total=f"{c['detailed']} / {c['apartments']}" if c['apartments'] else '—'
    ratio=c['verified']*100/max(1,c['game'])
    table.append(f"| {name} | {c['game']} | {c['candidate']} | {c['source']} | {models} | {low} | {total} | {c['verified']} | {c['game']-c['verified']} | {ratio:.2f}% |")
doc=progress.read_text()
with (root/'survey/photo-references.csv').open() as f:
    photos={r['image'] for r in csv.DictReader(f) if r['kind']=='photo' and r['image']}
sources=sum(c['source'] for c in sectors.values())
summary=(f"- Объектов со ссылками на источники — {sources}. "
         f"Частичная сверка — {checks['partial']}, расхождения — {checks['disputed']}, полная сверка — {checks['complete']}. "
         f"В [реестре снимков](survey/photo-references.csv) разных ссылок на фотографии — {len(photos)}. "
         "Рендеры исключены, один снимок может встречаться по разным адресам.")
doc=re.sub(r'^- Объектов со ссылками на источники .*$',summary,doc,flags=re.M)
a=doc.index('| Сектор X/Z')
b=doc.find('\n\n',a)
doc=doc[:a]+'\n'.join(table)+(doc[b:] if b!=-1 else '\n')
assert reviews.keys()<=seen
all_counts=sum(districts.values(),Counter())
assert all_counts['game']==len(seen)
assert all_counts['verified']==sum(c['verified'] for c in sectors.values())
summary=['## Счётчик по районам','',
         'В графе «Осталось» учтены все здания без полной приёмки, включая частично сверенные и спорные. Графа «Экспорт Blender» учитывает здания с проверенным экспортом сцены и участка по реестру. Она может пересекаться с другими графами и не означает полной сверки. [Правила проверки](AGENTS.md) · [Реестр](survey/building-review.csv) · [Скачать таблицу](survey/district-progress.csv).','',
         'Счётчик использует контуры OSM. Один комплекс может занимать несколько строк реестра. На Млиновой, 10 основной корпус Спасо-Преображенского собора и четыре угловые части учитываются как пять контуров одного здания. Никольская церковь учтена отдельно.','',
         'Центр — игровой сектор 0/0. Остальные районы приблизительные. Здания отнесены к ближайшей [точке OpenStreetMap](survey/district-points.csv) или окрестностям центра. Это рабочая группировка, административные границы не установлены. Точные итоги по сетке приведены ниже. [© OpenStreetMap contributors](https://www.openstreetmap.org/copyright).','',
         '| Район | Готово | Осталось | Всего | Экспорт Blender | Частично сверено | Расхождения | Готовность |','|---|---:|---:|---:|---:|---:|---:|---:|']
with (root/'survey/district-progress.csv').open('w',encoding='utf-8-sig') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['Район','Готово','Осталось','Всего','Экспорт Blender','Частично сверено','Расхождения','Готовность (%)'])
    for name,c in [('Весь город',all_counts),('Центр',districts['Центр'])]+sorted((k,v) for k,v in districts.items() if k!='Центр'):
        done,n=c['verified'],c['game']
        values=[name,done,n-done,n,c['exported'],c['partial'],c['disputed'],f'{100*done/n:.2f}']
        w.writerow(values)
        summary.append('| '+' | '.join(map(str,values))+'% |')
doc=re.sub(r'## Счётчик по районам.*?(?=## Центр · текущий район)','',doc,flags=re.S)
assert doc.count('## Центр · текущий район')==1
progress.write_text(doc.replace('## Центр · текущий район','\n'.join(summary)+'\n\n## Центр · текущий район'))
