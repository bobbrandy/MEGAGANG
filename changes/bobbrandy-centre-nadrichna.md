# Надречная, центр 0/0

Автор bobbrandy, ветка `bobbrandy/centre-nadrichna`.

## Первые четыре участка

В Blender собраны дома №38, 48, 50 и 52 вместе со ступенями, подходами и оградами. На [северном виде](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.118766%2C49.789037&panorama%5Bdirection%5D=10%2C2&panorama%5Bfull%5D=true) видны голубые углы и белая стена. По [виду с юго-запада](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.118309%2C49.788674&panorama%5Bdirection%5D=37%2C2&panorama%5Bfull%5D=true) сделаны коралловые стены с белым карнизом, зелёная ограда и кровля соседнего дома. Год не установлен. Нумерация панорамы расходится с OSM, поэтому №48, 50 и 52 оценочные. №38 сверён частично. Независимые фото, точные границы дворов и задние фасады нужны для всех четырёх.

Запустить tools/nechuy.py в Blender Python по очереди с 287953603, 287953594, 287953591, 287953588. Отделка в tools/franko_yards.py. Сцены models/nadr*.blend, экспорт maps/assets/nadr*Kit.js, подключение maps/center.html и maps/club-lane.js. Реестры survey, tools/city-inventory.py, CITY_PROGRESS.md и проверки tools/route-check.py. В Chrome из (982,946) смотреть на (977,942). После первого теста входы трёх домов развёрнуты к улице, исправлены точки наблюдения.

Проверены повторное открытие сцен, экспорт, 16 ракурсов в Chrome, check-js, route-check, пересборка реестра, sector-progress и centre-audit. Все 122 проверки дворов и 166 проверок входов прошли.

## Южная граница центра, 8 из 35

Автор bobbrandy, ветка `bobbrandy/centre-nadrichna`. Контуры Надречной №39 и 41/39, Ивана Франко №10 и 37 загружаются из maps/avenue-data.js. Теперь tools/nechuy.py читает эти кольца напрямую. В maps/center.html использованы сцены Blender, в maps/avenue.js отключена повторная отрисовка стандартных домов с сохранением препятствий.

[Панорама №37](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.118309%2C49.788674&panorama%5Bdirection%5D=100%2C2&panorama%5Bfull%5D=true) показывает два этажа вместо одного в игровых данных. Добавлены остеклённый выступ и красная крыша. Форма кровли, угол выступа и границы участка приблизительны. [Мансарда и зелёные ворота](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.118766%2C49.789037&panorama%5Bdirection%5D=155%2C2&panorama%5Bfull%5D=true) видны за деревьями, нумерация расходится с OSM. [№10](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.116973%2C49.789590&panorama%5Bdirection%5D=159%2C2&panorama%5Bfull%5D=true) с дороги не просматривается. Год съёмки не установлен. №37 частично сверён, остальные три оценочные. Для всех нужны независимые фотографии, сверка дворов и скрытых стен.

Повторить через Blender Python с tools/nechuy.py и ID 287755274, 287755273, 287755272, 284913886. Детали в tools/franko_yards.py, исходники models, экспорт maps/assets, подключение maps/club-lane.js, реестры survey, tools/city-inventory.py и CITY_PROGRESS.md. В Chrome из (982,996) смотреть на (991,998). Проверки маршрутов в tools/route-check.py.

Прошли повторное открытие сцен, экспорт, 16 ракурсов Chrome, check-js, route-check (126 дворов и 170 входов), пересборка реестра, sector-progress и centre-audit.
