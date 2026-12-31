"""Refresh the sector table without changing the research notes."""
from pathlib import Path
from collections import defaultdict, Counter
import csv
root=Path(__file__).resolve().parents[1]
progress=root/'CITY_PROGRESS.md'
sectors=defaultdict(Counter)
with (root/'survey/haiok-levels.csv').open() as f:
    estimated={r['osm']:r['model_levels'] for r in csv.DictReader(f)}
with (root/'survey/buildings.csv').open() as f:
    for row in csv.DictReader(f):
        if row['status'] not in ('game','candidate'):continue
        counts=sectors[row['sector']]
        counts[row['status']]+=1
        if row['status']!='game':continue
        counts['source']+=bool(row['source'])
        counts['verified']+=row['photo_check']=='complete'
        if row['type']=='apartments':
            counts['apartments']+=1
            counts['detailed']+=row['model'] in ('house64','prospect','lowrise','cottage','haiok')
        levels=estimated.get(row['osm'],row['levels'])
        if levels=='5' and row['type']=='apartments':
            counts['five']+=1
            counts['low']+=row['model']=='lowrise'
        if levels=='9' and row['type']=='apartments':
            counts['nine']+=1
            counts['model']+=row['model'] in ('house64','prospect')
table=['| Сектор X/Z | В игре | Кандидаты | Есть источник | Фасады девятиэтажек | Фасады пятиэтажек | Все многоквартирные дома | Проверено полностью |',
       '|---|---:|---:|---:|---:|---:|---:|---:|']
for name,c in sorted(sectors.items()):
    models=f"{c['model']} / {c['nine']}" if c['nine'] else '—'
    low=f"{c['low']} / {c['five']}" if c['five'] else '—'
    total=f"{c['detailed']} / {c['apartments']}" if c['apartments'] else '—'
    ratio=c['verified']*100/max(1,c['game'])
    table.append(f"| {name} | {c['game']} | {c['candidate']} | {c['source']} | {models} | {low} | {total} | {ratio:g}% |")
doc=progress.read_text()
a=doc.index('| Сектор X/Z')
b=doc.find('\n\n',a)
progress.write_text(doc[:a]+'\n'.join(table)+(doc[b:] if b!=-1 else '\n'))
