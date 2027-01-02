# Повторная сверка центра с улицы

Автор bobbrandy, ветка `bobbrandy/centre-facade-review`, основа bc39223.

## Ярослава Мудрого, 8 и Млиновая, 19

На [панораме дома № 8](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.114986%2C49.793761&panorama%5Bdirection%5D=220%2C12&panorama%5Bfull%5D=true) два ряда окон, рядом отдельный высокий дом № 10. Уточнены высота, уклон кровли, цоколь и два дерева. На [Млиновой, 19](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.115688%2C49.792055&panorama%5Bdirection%5D=90%2C12&panorama%5Bfull%5D=true) виден нижний ярус с рельефной кладкой и мансарда с зелёной облицовкой. Добавлены откосы, рёбра, кондиционеры и ограда. Даты панорам не установлены. По OSM этажей пять и четыре. Исходные данные сохранены. Обе записи спорные до независимой проверки. Положение входов, тыл, длина забора, проём, размеры и дальние стены оценочные.

Пересобрать в окружении с bpy командой `python tools/centre_flats.py 95928944` и повторить с 98616297. Исходники models/ctEight* и ctNineteen*, игровые ресурсы maps/assets/ctEightKit.js и ctNineteenKit.js. Высоты, размещение и препятствия в maps/district.js и center.html. Обновлены ракурсы в survey/building-review.csv и замеры в survey/facade-performance.csv.

Смотреть от (715, 415) к (708, 440) и от (765.6, 605) к (781, 605). Проверены две сцены и их экспорт, 10 видов Chrome, sh tools/check-js.sh, tools/route-check.py с тестом обеих секций и прохода, centre-audit и sector-progress. В восьми замерах на ширине 1152 средние 59,99–60,01 FPS, худший p95 18,4 мс.

Обновлён survey/centre-walks.csv. Прежняя таблица от 8fcf705 отличается на семи линиях. Запустил tools/centre-walks.py с review/osm-tiles для предыдущей веб-сборки 200a4f52c864df3f9ad22226.js и новой 3404f452b69b37fb32f5690c.js. Все 284 строки отчёта после 94 806 проб совпали побайтно. Прежние пересечения требуют разбора, в частности way/820435714.

## Млиновая, 9. Третий участок

[Уличный вид](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.116477%2C49.793677&panorama%5Bdirection%5D=136%2C12&panorama%5Bfull%5D=true) показывает побелку, два рельефных вазона и опоры козырька. В tools/mill-shops.py, models/millNine-154283274.blend и maps/assets/millNineKit.js обновлены детали. В maps/club-lane.js дерево перенесено к вазону, восемь проб ближе 85 см к стволу на way/820435714 устранены. В survey обновлены centre-walks и facade-performance. Историческая вывеска отличается, точная дата и двор не проверены.

Воспроизвести через bpy с аргументом 154283274, смотреть с (822, 425). Проверены четыре вида, повторное открытие сцены, check-js, route-check, centre-walks, три замера Chrome с p95 до 19,3 мс.

## Пять ограждений и подходов, всего 8 из 35

Участки Шевченко [8–10](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.118185%2C49.794011&panorama%5Bdirection%5D=165%2C12&panorama%5Bfull%5D=true), [14](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.118684%2C49.793682&panorama%5Bdirection%5D=166%2C12&panorama%5Bfull%5D=true) и [16](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.119196%2C49.793346&panorama%5Bdirection%5D=267%2C12&panorama%5Bfull%5D=true). Укорочена глухая секция, уточнены прутья, кирпичные столбы, колпаки и ширина штакетника. В tools/shevchenka-row.py и maps/shevchenka-row.js используются общие смещения. Даты и точная глубина участков неизвестны.

У [арок магазина](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.110914%2C49.796584&panorama%5Bdirection%5D=173%2C12&panorama%5Bfull%5D=true) уменьшены клумбы, сделана частая светлая решётка. Маркер 35 на панораме расходится с адресом 32, статус спорный. У [Укртелекома](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.109914%2C49.795502&panorama%5Bdirection%5D=310%2C12&panorama%5Bfull%5D=true) уточнены цоколь, опоры и длина посадок. Форма клумб оценочная. Исходники tools/sotni-arches.py и brigade23.py, размещение maps/boulevard.js. Изменены пять .blend в models и ресурсы maps/assets. Для дерева (225, 465) в maps/environment.js закреплена позиция из survey/walk-trees.csv, чтобы случайный цвет травы не отменял перенос.

Для повтора используйте bpy с аргументами 288011658, 288011642 и 288011643 по одному для домов Шевченко, два остальных скрипта без аргументов. В Chrome проверить три дорожки из survey/centre-walks.csv. На 820435714 убраны 122 заблокированные пробы, на 500530028 снята 31, на 1057999243 ещё 34. Результат по каждой линии нулевой, сохранены препятствия за пределами оси. В tools/route-check.py добавлен проход у клумб. Проверены sh tools/check-js.sh, route-check, centre-walks, sector-progress, совпадение пяти сцен с экспортом и 16 видов. В survey/facade-performance.csv 15 замеров, минимум 59,96 FPS и худший p95 19 мс. По всему центру остаются 1299 заблокированных проб, в том числе по пересекающимся линиям. Это не число уникальных препятствий.

### Ярослава Мудрого 4 и 26 · 10/35

По панорамам 2011 года сузил газон у №4 и перенёс красно-белую ограду №26 к дороге вместе с коллизией. Обновлены tools/mudroho4.py и mudroho26.py, обе сцены models, экспорты Site.js, maps/district.js и mudroho.js. Для повторения пройти вдоль посадок и ограды, затем запустить tools/city-check.py и tools/centre-walks.py на локальной сборке. Blender, check-js, route-check и шесть видов Chrome прошли. В survey/centre-walks.csv на way/98616641 теперь 0 из 3017 точек заблокировано вместо 220. Замеры в survey/facade-performance.csv. Независимое подтверждение вывесок и дворов остаётся открытым, в готовые не включены.

### Горсовет · 11/35

По панораме со стороны площади и линиям OSM уточнил клумбу и пять елей слева от здания. В tools/council.py, models/council-96712957.blend и maps/assets/councilSite.js обновлена посадка, в maps/east-square.js синхронизирован бордюр. Для проверки пройти от площади вдоль левого торца. Добавлены проверки обоих направлений в tools/city-check.py. Проверены повторное открытие Blender, check-js, route-check, восемь кадров и шесть замеров Chrome. В survey/centre-walks.csv на путях 1366692302, 1595467761 и 1595467794 из 493 проб заблокировано 0 вместо 141. Замеры в survey/facade-performance.csv. Габариты клумбы оценочные, дальняя сторона участка требует независимой сверки.

### Краеведческий музей · 12/35

По виду с Соборной уточнил белую решётку, навершия и торцевую опору ступенчатой стены. Сместил секции на 0,94 м к участку и заново измерил рельеф. Изменены tools/hill-museum.py, models/hill-museum-98649867.blend, maps/assets/hillMuseumSite.js и maps/castle-hill.js. Для проверки пройти от входа вниз вдоль каменной стены. В tools/route-check.py перенесена проверка стены, tools/city-check.py проверяет пять секций и тротуар. Выполнены Blender, check-js, route-check, осмотр пяти кадров Chrome и три замера в survey/facade-performance.csv. По survey/centre-walks.csv на way/1070821835 осталось 6 из 70 заблокированных проб за пределами музея. Форма решётки и размеры оценочные, дальняя сторона требует проверки.

### Соборная 1/1 · 13/35

Переставил юго-западный ограничитель на 84 см к фасаду и добавил опорные пластины с крепежом в tools/social-house.py. Обновлены models/soborna-one-132151376.blend, maps/assets/sobornaOneSite.js, maps/district.js. Проверить проход от музея к торцу. В tools/city-check.py добавлена проверка непрерывности пути. Blender, check-js, route-check, пять кадров и три замера Chrome прошли. В survey/centre-walks.csv на way/1070821835 свободны все 655 точек. Результаты в survey/facade-performance.csv. На панораме виден номер 2, вид ограничителей у 1/1 остаётся оценочным.

### Главный корпус БНАУ · 14/35

По панораме и [фото Urc 7 от 06.09.2014](https://commons.wikimedia.org/wiki/File:Agricultural_University.jpg) смоделировал фонари на опорах и профили капителей. Обновлены tools/academic_lots.py, models/uniArc-98649984.blend, maps/assets/uniArcKit.js, tools/city-inventory.py, survey/buildings.csv, survey/photo-references.csv и CITY_PROGRESS.md. Для проверки обойти портик снаружи и подойти к центру. В tools/city-check.py проверены десять опор и 201 точка дуги. Исходная линия OSM остаётся пересечённой колоннами. Пройдены Blender, check-js, route-check, centre-audit и sector-progress. Осмотрено пять кадров, четыре замера Chrome в survey/facade-performance.csv. На фото другой фронтон с надписью, высота ступеней и тыльная часть не подтверждены.

### Четыре корпуса университетского квартала · 18/35

По двум видам с улицы у 141244579 один этаж, трубы, решётки, кондиционер и каменная стенка. Направление 320° от точки южного корпуса пересекает 131542633 в 11 м. Вернул 131542631 в оценочные, фасад 141244579 частично сверён. Фото внутренних дворов нет. Размеры и входы остаются оценочными.

Изменены tools/academic_lots.py, четыре сцены uniCourt, uniNorth, uniSouth, uniLane в models и их Kit в maps/assets. В maps/center.html, campus.js и district.js передан контур для привязки препятствий, исправлена этажность. Обновлены tools/city-inventory.py, survey/buildings.csv и building-review.csv. Для проверки пройти к четырём дверям между вазонами, сверить северо-восточный фасад 141244579. В tools/city-check.py добавлены проверки проходов и опор. В survey/facade-views.csv у южного корпуса изменены две камеры из-за соседних стен. Проверены Blender, check-js, route-check, centre-audit, sector-progress, 20 кадров и 16 замеров Chrome в survey/facade-performance.csv. После переноса вазонов и сокращения стенки все 94 806 проб на 284 маршрутах совпали с исходными по сводке centre-walks.

### Зал и длинное крыло у Замковой · 20/35

По панорамам с юга в tools/zamkovi.py уточнил переплёты зала, цоколь с участками открытого кирпича и водостоки. Вместо типовых клумб добавил полосу травы с разрывами у входов. Обновлены models/zcHall и zcWing, соответствующие Kit в maps/assets. Пройти вдоль улицы от (555,820) до (604,816). Проверены Blender, check-js, route-check, 11 кадров и 8 замеров Chrome в survey/facade-performance.csv. Сводка 284 маршрутов без изменений. Характер износа и недоступные со стороны улицы фасады оценочные.
