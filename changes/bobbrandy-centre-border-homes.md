# Центр, дома у границы сектора и берег

Автор bobbrandy, ветка `bobbrandy/centre-border-homes`.

## Три участка

Бандеры, 26 и 30а, третий Замковый переулок, 1. В tools/nechuy.py и tools/court_yards.py добавлены фронтон, карниз, угловая кладка, водостоки, ограды и клумбы. Сцены models/cy26*, cy30a* и cyLane1* подключены из maps/assets через maps/center.html и maps/club-lane.js. Реестр survey, CITY_PROGRESS.md, tools/city-inventory.py и tools/route-check.py обновлены. Проверить южную границу у x=80, z=979. Сохранить исключение этих домов из повторной отрисовки соседним сектором.

Панорамы из survey/building-review.csv показывают фрагменты за оградой и соседними домами. Номера на Бандеры расходятся с геометрией участков, не подтверждены дальние стены и год съёмки. Все три оценки требуют фото. Проверены Blender, экспорт, check-js, route-check, инвентаризация, sector-progress, centre-audit и 12 ракурсов Chrome, 59,98–60,04 FPS.
