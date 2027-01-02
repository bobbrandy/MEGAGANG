# Надречная, центр 0/0

Автор bobbrandy, ветка `bobbrandy/centre-nadrichna`.

## Первые четыре участка

В Blender собраны дома №38, 48, 50 и 52 вместе со ступенями, подходами и оградами. На [северном виде](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.118766%2C49.789037&panorama%5Bdirection%5D=10%2C2&panorama%5Bfull%5D=true) видны голубые углы и белая стена. По [виду с юго-запада](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.118309%2C49.788674&panorama%5Bdirection%5D=37%2C2&panorama%5Bfull%5D=true) сделаны коралловые стены с белым карнизом, зелёная ограда и кровля соседнего дома. Год не установлен. Нумерация панорамы расходится с OSM, поэтому №48, 50 и 52 оценочные. №38 сверён частично. Независимые фото, точные границы дворов и задние фасады нужны для всех четырёх.

Запустить tools/nechuy.py в Blender Python по очереди с 287953603, 287953594, 287953591, 287953588. Отделка в tools/franko_yards.py. Сцены models/nadr*.blend, экспорт maps/assets/nadr*Kit.js, подключение maps/center.html и maps/club-lane.js. Реестры survey, tools/city-inventory.py, CITY_PROGRESS.md и проверки tools/route-check.py. В Chrome из (982,946) смотреть на (977,942). После первого теста входы трёх домов развёрнуты к улице, исправлены точки наблюдения.

Проверены повторное открытие сцен, экспорт, 16 ракурсов в Chrome, check-js, route-check, пересборка реестра, sector-progress и centre-audit. Все 122 проверки дворов и 166 проверок входов прошли.
