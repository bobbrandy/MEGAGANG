"""Refresh the sector table without changing the research notes."""
from pathlib import Path
from collections import defaultdict, Counter
import csv,re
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
        counts['verified']+=row['photo_check']=='complete'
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
table=['| Сектор X/Z | В игре | Кандидаты | Есть источник | Фасады девятиэтажек | Фасады пятиэтажек | Все многоквартирные дома | Проверено полностью |',
       '|---|---:|---:|---:|---:|---:|---:|---:|']
for name,c in sorted(sectors.items()):
    models=f"{c['model']} / {c['nine']}" if c['nine'] else '—'
    low=f"{c['low']} / {c['five']}" if c['five'] else '—'
    total=f"{c['detailed']} / {c['apartments']}" if c['apartments'] else '—'
    ratio=c['verified']*100/max(1,c['game'])
    table.append(f"| {name} | {c['game']} | {c['candidate']} | {c['source']} | {models} | {low} | {total} | {ratio:g}% |")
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
progress.write_text(doc[:a]+'\n'.join(table)+(doc[b:] if b!=-1 else '\n'))
