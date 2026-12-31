"""Refresh the sector table without changing the research notes."""
from pathlib import Path
from collections import defaultdict, Counter
import csv
root=Path(__file__).resolve().parents[1]
progress=root/'CITY_PROGRESS.md'
sectors=defaultdict(Counter)
with (root/'survey/buildings.csv').open() as f:
    for row in csv.DictReader(f):
        if row['status'] not in ('game','candidate'):continue
        counts=sectors[row['sector']]
        counts[row['status']]+=1
        if row['status']!='game':continue
        counts['source']+=bool(row['source'])
        counts['verified']+=row['photo_check']=='complete'
        if row['levels']=='5' and row['type']=='apartments':
            counts['five']+=1
            counts['low']+=row['model']=='lowrise'
        if row['levels']=='9' and row['type']=='apartments':
            counts['nine']+=1
            counts['model']+=row['model'] in ('house64','prospect')
table=['| Сектор X/Z | В игре | Кандидаты | Есть источник | Фасады девятиэтажек | Фасады пятиэтажек | Проверено полностью |',
       '|---|---:|---:|---:|---:|---:|---:|']
for name,c in sorted(sectors.items()):
    models=f"{c['model']} / {c['nine']}" if c['nine'] else '—'
    low=f"{c['low']} / {c['five']}" if c['five'] else '—'
    ratio=c['verified']*100/max(1,c['game'])
    table.append(f"| {name} | {c['game']} | {c['candidate']} | {c['source']} | {models} | {low} | {ratio:g}% |")
doc=progress.read_text()
a=doc.index('| Сектор X/Z')
b=doc.find('\n\n',a)
progress.write_text(doc[:a]+'\n'.join(table)+(doc[b:] if b!=-1 else '\n'))
