# Млиновая у проспекта и юг центра

Автор bobbrandy, ветка `bobbrandy/centre-mlynova-east`.

## Первые десять участков

В [салоне у №21](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.115548%2C49.791664&panorama%5Bdirection%5D=146%2C2&panorama%5Bfull%5D=true) сделана двухэтажная округлая витрина. [Соседний автомагазин](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.115548%2C49.791664&panorama%5Bdirection%5D=80%2C2&panorama%5Bfull%5D=true) получил тёмную крышу и светлую обшивку. Участки с общей стеной оставлены без окон на стыках. С проспекта видны [зелёная кровля и небольшой купол](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.114619%2C49.791334&panorama%5Bdirection%5D=44%2C2&panorama%5Bfull%5D=true), [арка над входом в ломбард](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.114178%2C49.791586&panorama%5Bdirection%5D=217%2C2&panorama%5Bfull%5D=true) и [решётки павильона](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.115209%2C49.790985&panorama%5Bdirection%5D=303%2C2&panorama%5Bfull%5D=true). Не подтверждены год съёмки, независимые фотографии, положение купола в глубине участка, актуальность надписей и все дворы. Пять частичных сверок и пять оценочных сцен.

Повторить через tools/nechuy.py с ID из строк mlChapel, mlSalon, mlAuto, mlTea, mlSixteen, mlSide, mlRetail, mlPawn, mlYard, mlBooth в survey/buildings.csv. Отделка и буквы в tools/mlynova_east.py, сцены models/ml*.blend, экспорт maps/assets/ml*Kit.js, подключение maps/center.html и maps/club-lane.js. Реестры survey, tools/city-inventory.py и CITY_PROGRESS.md. В Chrome из (757,657) смотреть на (769,659). Для 1075662280 короткий скос пропускается движком, положение лестницы проверяется по координатам входа в tools/route-check.py.

Прошли сравнение 10 Blender-сцен с экспортами, 40 измерений Chrome, check-js, route-check с проверкой лестницы, пересборка инвентаря, sector-progress и centre-audit. Для салона и торгового ряда повторены замеры после исправлений. В тесте на Apple M4 59,95–60,05 FPS, без кадров дольше 50 мс.

## Южная граница центра, ещё 12 участков

В models/edge* и maps/assets/edge*Kit.js разделены дома и участки. В tools/nechuy.py и tools/south_detail.py добавлены фронтоны, навесы, ограждения, ромб и три слуховых отверстия. tools/south.py теперь экспортирует только контуры в maps/assets/south.js. В maps/center.html и maps/club-lane.js контуры используются для коллизий и исключения посадок внутри домов. Реестры survey, CITY_PROGRESS.md, tools/city-inventory.py и tools/route-check.py обновлены.

Для проверки открыть центр в Chrome и пройти к x=35, z=945. Сравнить [панораму](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.105520%2C49.789186&panorama%5Bdirection%5D=162%2C2&panorama%5Bfull%5D=true) и [фото Дружбы, 5а](https://rieltor.ua/belaja-tserkov/houses-sale/view/12892259/). Номера на панораме расходятся, привязка 583191448 спорная. Год съёмки не подтверждён. Дворы и невидимые стены требуют фото. После расширения калитки пройдены check-js, route-check, сверка Blender, повторная инвентаризация, sector-progress и centre-audit. По 22 экспортам есть 88 замеров Chrome, 59,95–60,05 FPS. Полной приёмки нет.

## Ещё 13 участков, всего 35 новых экспортов

В tools/court_yards.py и tools/nechuy.py добавлены три ряда гаражей, длинный корпус с обшивкой, пристройки и жилые участки. В models/cy* и maps/assets/cy*Kit.js хранятся исходники и игровые сетки. maps/center.html и maps/club-lane.js подключают участки в том числе на границе карты. tools/city-inventory.py, tools/route-check.py, survey/*.csv и CITY_PROGRESS.md учитывают новые экспорты и дополнительные проходы.

В Chrome проверить проезд между гаражами у x=662, z=502 и фасад Млиновой, 23 за салоном. Для повторного экспорта запустить Blender Python с tools/nechuy.py и числовым OSM ID из survey/building-review.csv. У [гаражей](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.114635%2C49.792823&panorama%5Bdirection%5D=315%2C2&panorama%5Bfull%5D=true) видна часть кирпичной стены, ворота и покрытия оценочные. На Бандеры точка съёмки смещается к дому с ромбом. Виды за стенами, число секций, типы пристроек и годы съёмки не подтверждены. Для 12 участков сохранена оценка, у №23 частичное совпадение. Все 13 требуют независимых фотографий. Напарнику сохранить привязку borderCourts при обновлении соседнего сектора.

Проверены check-js, route-check, сверка 35 сцен Blender с экспортами, инвентаризация, sector-progress, centre-audit и 140 ракурсов Chrome. В замерах 59,95–60,05 FPS, максимальный p95 19,4 мс, кадров свыше 50 мс нет. В центре 476 экспортов из 504, без полной приёмки.
