# Белая Церковь · 86 открытых навесов

Ветка bobbrandy/city-audit продолжает городскую версию 9a48164. Для 151 исключённого контура building=roof проведена отдельная проверка. В survey/canopies.csv записаны 86 предварительных моделей, 37 пересечений, 26 нестандартных размеров или форм и 2 пограничных участка. Эти конструкции не входят в счётчик домов. Источник геометрии © OpenStreetMap contributors, ODbL. Высоты, материалы и каркас оценочные, фотографии каждого места ещё нужны.

Запустить tools/canopies.py с каталогом XML-выгрузок OSM, затем tools/canopy-kit.py в Blender 5.3.1, tools/district-source.py и tools/district-layout.py. В maps/streets.js и maps/avenue.js добавлены размещение по секторам и проверка свободного пространства для процедурных деревьев и фонарей. Игровые коллизии не менялись.

Проверены sh tools/check-js.sh, tools/build-web.py, tools/district-verify.py (337 962 экземпляра), движение у рынка и 12 пар кадров Chrome. За 100 кадров у рынка получено 60,2 FPS до и 60,3 после. Отдельная точка просмотра X 1658,17 и Z 1461,41. Перед общей публикацией нужна интеграция с последними игровыми изменениями.

## Посадка труб на скаты

Автор bobbrandy, ветка bobbrandy/city-audit. В maps/avenue.js и maps/neighbourhoods.js высота опоры теперь определяется по треугольникам конкретной крыши. В tools/district-kit.py переработаны основание и оголовок. Пересобраны maps/assets/districtKit.js, models/district-kit.blend и models/districts.blend. В survey/photo-references.csv и CITY_PROGRESS.md добавлены противоречивые данные по Шевченко, 118. Высоту этого дома оставили без изменений.

После tools/district-source.py запустить python3 tools/roof-check.py. Проверены 7 256 оснований, 337 962 экземпляра сцены, sh tools/check-js.sh, веб-сборка и 12 пар кадров Chrome. За 100 кадров у рынка около 60 FPS в обеих версиях. Для воспроизведения подойдёт дом 278658914. Реальное расположение труб на этих домах ещё предстоит сверить по фотографиям.

## Привокзальная, 34 · вокзал

Автор bobbrandy, ветка bobbrandy/city-audit. В tools/district-kit.py восстановлены обе стороны вокзала, боковые фронтоны и клумбы. В maps/district-models.js подключена единая модель на месте старого фасада. Платформы из tools/platforms.py подключены через maps/center.html и maps/avenue.js. Сохранены Blender-сцены и игровые ресурсы. Обновлены tools/city-inventory.py, реестр, четыре ссылки на снимки и две точки проверки в survey.

После генерации платформ из локальных OSM-выгрузок и веб-сборки запустить tools/city-check.py --facades --osm 95943974. Пройдены sh tools/check-js.sh, проверка 337 949 экземпляров Blender и 7 256 оснований труб. Сравнены 12 пар кадров. В Chrome со стороны площади и платформы получено около 60 FPS при ширине 1152, 95-й процентиль 18,0 и 18,2 мс. По фотографиям исправлены скаты над крыльями. Боковые стены, точные размеры и озеленение оценочные. Для общей публикации остаётся объединить город с актуальной игровой веткой.

## Центр · БРУМ и учёт района

Автор bobbrandy, ветка bobbrandy/city-audit. Работа сосредоточена на секторе 0/0 до полной сверки зданий и окружения. В CITY_PROGRESS.md отдельные счётчики для 504 зданий и 810 объектов OSM. Запустить tools/centre-audit.py с каталогом XML после обновления survey/buildings.csv. Ручные пометки в survey/centre-surroundings.csv сохраняются по идентификаторам.

По девяти фотографиям уточнены материалы БРУМа, добавлены 22 фонаря и четыре комплекта мебели в галерее. Оценочные места расстановки требуют дополнительной сверки. Изменены maps/arcade.js, tools/city-kit.py, models/centre.blend, models/city-kit.blend, maps/assets/cityKit.js, maps/assets/cityShade.js, tools/city-inventory.py и реестры survey. Для воспроизведения запустить tools/city-check.py --facades --osm 95850098 на запущенной сборке.

Проверены sh tools/check-js.sh, генерация центра, 14 пар кадров Chrome, сравнение 508 зданий Blender (изменён только БРУМ) и 1 724 группы затенения. Два замера во дворе и у входа дали 60 FPS, 95-й процентиль 18,4 мс. Персонажи, правила движения и интерфейс сохранены.

## Озеленение центра · bobbrandy · bobbrandy/city-audit

В maps/center.html, maps/assets/centreGreen.js и maps/environment.js добавлена привязка деревьев и изгородей к OSM и устранено обрезание кустов после 18 тысяч плоскостей. Лишние группы отсекаются по видимости. Генерация через python3 tools/centre-green.py ПАПКА_OSM, затем после сборки python3 tools/centre-green-check.py URL_ИГРЫ и запуск tools/centre-green-blender.py с bpy. Состояние размещения хранится в survey/centre-surroundings.csv и survey/centre-plantings.csv, сводка в CITY_PROGRESS.md обновляется tools/centre-audit.py. В models/centre-green.blend показаны стволы и примерные объёмы крон. Размеры и шаг рядов требуют проверки по фото.

Проверены 12 пар кадров Chrome, сборка, sh tools/check-js.sh, 33 объекта размещения. Два замера в центре на M4 при ширине 1152 пикселя дали 59,7 и 60 кадров/с. Тесты не охватывают слабые устройства.

## БРУМ · галерея кафе · bobbrandy · bobbrandy/city-audit

В tools/city-kit.py добавлены раскрытые ставни brOpen, экспорт в models/city-kit.blend и maps/assets/cityKit.js. В maps/arcade.js они заменяют четыре одинаковые двери. Источники и лицензия в CITY_PROGRESS.md. Проверены sh tools/check-js.sh, сборка, равенство всех прежних модулей, два встречных вида галереи и 100 кадров Chrome у рынка (60 FPS). Стекло в тени пока слишком тёмное.

## Окна БРУМа · bobbrandy · bobbrandy/city-audit

Обновлён только модуль brOpen в tools/city-kit.py, models/city-kit.blend, maps/assets/cityKit.js. Изменены профиль ставней и рама. Сборка прошла, 100 кадров Chrome у рынка дали 60,4 FPS до и после. Сравнение крупного плана показало более читаемое стекло. Тон оценочный.

## Ярослава Мудрого · bobbrandy · bobbrandy/city-audit

Фасад hallFront11 в tools/city-kit.py, models/city-kit.blend и maps/assets/cityKit.js установлен через maps/east-square.js. В maps/center.html и maps/roadside.js добавлено мощение и освобождён подход со стороны улицы. Сверка по присланному виду 2011 года описана в CITY_PROGRESS.md. Проверены sh tools/check-js.sh, веб-сборка, четыре ракурса Chrome, включая верхний вид для проверки дороги. При 1152×720 на маршруте у рынка получено 60,1 FPS за 100 кадров. Точное положение и размеры требуют дополнительных ракурсов.

## Ярослава Мудрого 18/1 · bobbrandy · bobbrandy/city-audit

Обновлены tools/city-kit.py, models/city-kit.blend, maps/assets/cityKit.js, maps/city.js, maps/mudroho.js и maps/district.js. В tools/city-inventory.py, survey/buildings.csv, survey/photo-references.csv и CITY_PROGRESS.md отражена частичная сверка. Проверены браузерная сборка, sh tools/check-js.sh, tools/centre-audit.py и шесть видов дома в Chrome. Контрольные 100 кадров у рынка дали 60,3 FPS. Замер не характеризует производительность непосредственно у дома. Витрины и двор ещё не приняты.

## Кинотеатр · bobbrandy · bobbrandy/city-audit

Обновлены tools/city-kit.py, models/city-kit.blend, maps/assets/cityKit.js, maps/east-square.js, maps/district.js, maps/center.html. Отмечены источники и частичная проверка в CITY_PROGRESS.md, tools/city-inventory.py и реестрах survey. Сборка и sh tools/check-js.sh прошли. Проверены пять видов кинотеатра. Замеры tools/city-check.py --facades --osm 108643516,96712880,96712957 в Chrome на M4 дали около 60 FPS во всех трёх точках без кадров длиннее 50 мс. Задняя часть кинотеатра требует фото.

## Счётчик по районам · bobbrandy · bobbrandy/city-audit

В AGENTS.md добавлена обязательная работа в Blender над зданием вместе с участком. Общая проверка tools/building_review.py используется в tools/sector-progress.py и tools/centre-audit.py. Источники подсчёта — survey/building-review.csv и survey/district-points.csv. Результат в CITY_PROGRESS.md и survey/district-progress.csv. Центр сохраняет сектор 0/0, остальные районы сгруппированы приблизительно по ближайшим точкам OSM. Проверены повторная генерация без изменений, суммы по 15 460 объектам и отсутствие дублей. До полной приёмки здания остаются в графе «Осталось».

## Сцена кинотеатра и участок · bobbrandy · bobbrandy/city-audit

Файл models/cinema-108643516.blend и maps/assets/cinemaSite.js собирает tools/cinema-site.py. Проверка через tools/cinema-site-check.py сопоставила 25 объектов с веб-версией, включая вершины, индексы, цвета и размещение. В maps/center.html и maps/east-square.js подключена геометрия Blender. Результаты в CITY_PROGRESS.md, survey/building-review.csv и survey/facade-performance.csv. Проверены sh tools/check-js.sh, сборка, пять игровых ракурсов и 180 кадров у входа. На M4 60,03 FPS. Окружение частично проверено, тыл требует сверки.

## Театральная · bobbrandy · bobbrandy/city-audit

Обновлены tools/cinema-site.py, models/cinema-108643516.blend, maps/assets/cinemaSite.js, maps/east-square.js и maps/center.html. Проверены 28 объектов через tools/cinema-site-check.py, sh tools/check-js.sh, сборка, семь видов в Chrome и tools/city-check.py --facades --osm 108643516. На M4 при ширине 1152 получено 60 FPS. Ссылки и ограничения в CITY_PROGRESS.md, состояние и измерения в survey/building-review.csv и survey/facade-performance.csv. Западная стена и часть двора не подтверждены.

## Служебный двор кинотеатра · bobbrandy · bobbrandy/city-audit

В tools/cinema-site.py добавлены западная стена, входы, ступени и пять посадок с макетами крон. Исходник models/cinema-108643516.blend и экспорт maps/assets/cinemaSite.js проверяет tools/cinema-site-check.py. В maps/center.html и maps/environment.js добавлены дорожки и посадки. Пропорции закрытых деревьями участков приблизительны. Статус частичный.

Проверка — запустить оба скрипта по порядку с bpy, затем sh tools/check-js.sh. В Chrome проверить проход с запада и вход со стороны площади через tools/city-check.py --facades --osm 108643516. Результаты в CITY_PROGRESS.md и survey/facade-performance.csv.

## Театральная, 3 · bobbrandy · bobbrandy/city-audit

tools/theatre-three.py формирует models/teatralna-132224303.blend, проверяет геометрию после повторного открытия и пишет maps/assets/teatralnaThree.js. В maps/center.html, campus.js, city.js и district.js подключена отдельная модель с входными площадками. По двум панорамам 2011 года видны три этажа. Расхождение с пятью этажами в исходных данных отмечено в tools/city-inventory.py, survey и CITY_PROGRESS.md. Современное состояние не подтверждено.

Проверки — запуск генератора с bpy, sh tools/check-js.sh, Chrome через tools/city-check.py --facades --osm 132224303 и пересчёт реестра, центра и районов.

## Торговая площадь, 18 · bobbrandy · bobbrandy/city-audit

Общий модуль tools/site_export.py сохраняет и проверяет сцены из tools/theatre-three.py и tools/trade-eighteen.py. Для дома № 18 добавлены models/trade-129649728.blend и maps/assets/tradeEighteen.js. В maps/center.html, maps/city.js и maps/east-square.js подключены индивидуальный фасад и участок. Исправлена видимая этажность по панорамам 2011 года. В tools/city-inventory.py, survey и CITY_PROGRESS.md сохранено расхождение до независимой проверки.

Проверены оба генератора с bpy, экспорт Театральной, 3 совпал с предыдущим. Запущены sh tools/check-js.sh, tools/city-check.py --facades --osm 129649728 в Chrome и пересчёт инвентаризации, центра и районов. Ограничения — двор и торцы пока оценочные.

## Ярослава Мудрого, 17 · bobbrandy · bobbrandy/city-audit

tools/mudroho-seventeen.py создаёт models/mudroho-108642984.blend и maps/assets/mudrohoSouth.js. maps/center.html и maps/mudroho17.js подключают юго-восточный фасад с арочным входом, двумя крыльцами, оградой и четырьмя посадками. Адрес дополнен по карточке банка. В tools/city-inventory.py, survey и CITY_PROGRESS.md учтена частичная проверка. Внутренний двор и остальные фасады пока не приняты. Механика лестницы на северо-западе не менялась.

Для проверки запустить генератор с bpy, sh tools/check-js.sh и tools/city-check.py --facades --osm 108642984 в Chrome. Позиции для двух замеров добавлены в survey/facade-views.csv.

## Проезд в дом № 17 · bobbrandy · bobbrandy/city-audit

Обновлены tools/mudroho-seventeen.py, models/mudroho-108642984.blend, maps/assets/mudrohoSouth.js, maps/center.html и maps/mudroho17.js. Западное крыло получило вход с двумя лестницами и проём под вторым этажом. Контур препятствий соответствует проёму. Движок движения не менялся. Размеры оценочные, фасад сверен с панорамами 2011 года.

Проверка — генератор с bpy, sh tools/check-js.sh, tools/city-check.py --facades --osm 108642984 с тестом свободного прохода и боковых стен. Четыре ракурса и замеры в survey/facade-views.csv, survey/facade-performance.csv и CITY_PROGRESS.md.

## Ярослава Мудрого, 17 · крыша и двор · bobbrandy · bobbrandy/city-audit

Обновлены tools/mudroho-seventeen.py, models/mudroho-108642984.blend, maps/assets/mudrohoSouth.js и maps/mudroho17.js. Северо-западная стена и обе лестницы перенесены в Blender с сохранением прежних размеров ступеней. Крыша, восточная сторона и четыре внутренние стены собраны по контуру OSM. Участки за деревьями и во дворе приблизительны.

Проверки — запуск генератора с bpy, sh tools/check-js.sh, затем tools/city-check.py --facades --osm 108642984 в Chrome. Тест сравнивает высоту опоры игрока с пересечением вертикального луча и треугольников модели по центру каждой ступени и площадки. Дополнительные точки и измерения в survey/facade-views.csv, survey/facade-performance.csv и CITY_PROGRESS.md.

## Горсовет · bobbrandy · bobbrandy/city-audit

tools/council.py создаёт models/council-96712957.blend и maps/assets/councilSite.js. В maps/center.html, city.js, east-square.js, environment.js и castle-hill.js заменён старый фасад, добавлены светильники и озеленение, согласованы высоты подхода и пандуса. Атрибуция Frank Treak и CC BY-SA 3.0, ограничения и замеры в CITY_PROGRESS.md и survey. Второй торец оценочный.

Проверки — запуск генератора с bpy, sh tools/check-js.sh, tools/city-check.py --facades --osm 96712957 в Chrome, пересчёт tools/city-inventory.py, tools/centre-audit.py и tools/sector-progress.py.

## Горсовет · вид с площади · bobbrandy · bobbrandy/city-audit

Обновлены tools/council.py, models/council-96712957.blend, maps/assets/councilSite.js и maps/east-square.js. По двум дополнительным панорамам и снимкам уточнены торцы и задняя стена. Добавлены газон, тумбы и ели с общей геометрией. Атрибуции и ограничения в CITY_PROGRESS.md и survey. tools/city-inventory.py ссылается на подборку фотографий.

Проверки — запуск tools/council.py с bpy, sh tools/check-js.sh, tools/city-check.py --facades --osm 96712957 в Chrome и пересчёт реестра. Проверяются площадка, проходы между тумбами, количество елей, ступени и пандус.

## Ярослава Мудрого, 20 · bobbrandy · bobbrandy/city-audit

tools/culture-hall.py создаёт models/culture-98645515.blend и maps/assets/cultureSite.js. В maps/center.html и maps/shevchenko.js подключены фасады и ступени, добавлен контур выступа и уточнён проезд. Год и ограничения источников в CITY_PROGRESS.md и survey. Инвентаризация обновлена в tools/city-inventory.py.

Проверки — запуск генератора с bpy, sh tools/check-js.sh, tools/city-check.py --facades --osm 98645515 в Chrome, пересчёт центра и районов. Проверяются пять ступеней, проезд и задняя стена.

### bobbrandy · bobbrandy/city-audit · Ярослава Мудрого, 22

Запуск tools/ceremony.py с bpy создаёт models/ceremony-96712970.blend и maps/assets/ceremonySite.js. В maps/center.html и maps/east-square.js подключены кровля, декор, газон, ограда и деревья. Форма крыши и посадки приблизительные, двор и независимое фото требуют сверки. Обновлены survey и CITY_PROGRESS.md.

Проверено через sh tools/check-js.sh и tools/city-check.py --facades --osm 96712970 в Chrome. Для повторения подойти со стороны площади к лестнице, пройти вдоль ограды и проверить оба крыла. Шесть ступеней проходимы, ограда блокирует проход.

### bobbrandy · bobbrandy/city-audit · Перенос РАЦС в Blender

В tools/ceremony.py, models/ceremony-96712970.blend и maps/assets/ceremonySite.js перенесены стены, окна, фронтоны, дверь, ступени и перила. Убрано дублирование в maps/center.html и maps/east-square.js. При экспорте проверяются границы лестницы, чтобы перенос ограды не затрагивал перила.

Проверки — запуск генератора с bpy, sh tools/check-js.sh, шесть ракурсов в Chrome и два прогона tools/city-check.py --facades --osm 96712970. В обоих около 60 FPS. Размер занятой кучи JS менялся от 644 до 1036 МБ между прогонами. Для воспроизведения подойти с площади к двери и обойти оба крыла. Независимое фото, двор и высоты пока не подтверждены.

### bobbrandy · bobbrandy/city-audit · «Каліпсо»

Запуск tools/calypso.py с bpy создаёт models/calypso-287358269.blend и maps/assets/calypsoSite.js. В maps/center.html и maps/east-square.js подключены ресторан и терраса, добавлены коллизии. Обновлены survey и CITY_PROGRESS.md. Боковая пристройка и служебные фасады требуют уточнения.

Проверки — sh tools/check-js.sh, tools/city-check.py --facades --osm 287358269, пять видов в Chrome и пересчёт района. Пройти от бассейна к ресторану вдоль ограды и подняться на пять ступеней. Проход проверен в 41 точке.

### bobbrandy · bobbrandy/city-audit · Боковой вход «Каліпсо»

В tools/calypso.py, models/calypso-287358269.blend и maps/assets/calypsoSite.js дверь перенесена на торец, кровля собрана из наклонных плоскостей с фальцами, добавлены водосток и кондиционер. В maps/east-square.js исправлена коллизия пристройки. Ширина оценена по фото Tomato.ua.

Проверено через bpy, sh tools/check-js.sh и tools/city-check.py --facades --osm 287358269. При подходе от террасы дверь видна слева от лестницы. Тест проверяет свободный проход к ней и непроходимость стены. Замеры обновлены в survey/facade-performance.csv.

### bobbrandy · bobbrandy/city-audit · Ярослава Мудрого, 26

Запуск tools/mudroho26.py с bpy создаёт models/mudroho26-98662985.blend и maps/assets/mudroho26Site.js. В maps/center.html и maps/mudroho.js подключены фасад и тротуар с привязкой к рельефу. Высота ступеней и пандуса учитывается в maps/castle-hill.js. Обновлены реестр survey и CITY_PROGRESS.md. Вид с улицы относится к 2011 году, двор и торцы остаются приблизительными.

Проверки — sh tools/check-js.sh, tools/city-check.py --facades --osm 98662985 и пересчёт района. Пройти через разрывы ограды ко всем трём лестницам и вдоль пандуса. Проверено 12 ступеней и 21 точка пандуса. Сравнены пять видов в Chrome.

### bobbrandy · bobbrandy/city-audit · Торцы и киоск на Ярослава Мудрого, 26

Генератор tools/mudroho26.py добавляет крышу по плану roof-data.js, торцы, дворовую стену и киоск в models/mudroho26-98662985.blend и maps/assets/mudroho26Site.js. В maps/center.html, maps/district.js и maps/mudroho.js отключены дубли. Для maps/city-kit.js и maps/avenue.js вынесен общий расчёт рельефа в maps/avenue-height.js. Раньше на границе тротуар перекрывал киоск. Положение дворовых входов и вентиляции приблизительное.

Проверки — запуск с bpy, sh tools/check-js.sh и tools/city-check.py --facades --osm 98662985 в Chrome. Со стороны кинотеатра посмотреть на киоск, подойти к прилавку, проверить открытые проходы. Проверены коллизия киоска, совпадение высот в 350 точках и три замера по 180 кадров. Кадров дольше 50 мс не было.

### bobbrandy · bobbrandy/city-audit · City Park Hotel, Ярослава Мудрого, 14

Генератор tools/citypark14.py сохраняет models/citypark-96712814.blend и maps/assets/cityPark14Site.js. В maps/center.html и maps/district.js заменена прежняя модель, в maps/castle-hill.js учтены уровни ступеней и террасы. База survey и счётчик обновлены. На панораме стройка, для главного фасада и летней площадки использованы фотографии отеля. Двор, торцы и крыша требуют проверки.

Для воспроизведения запустить генератор с bpy, sh tools/check-js.sh и tools/city-check.py --facades --osm 96712814 в Chrome. Подойти от тротуара к центральной двери, подняться по четырём ступеням и обойти стол со стороны входа. Проверяются проход, высота площадки и коллизии ограды и мебели.

### bobbrandy · bobbrandy/city-audit · Общежитие № 3 БНАУ

Генератор tools/dorm12.py с bpy сохраняет models/dorm12-95928821.blend и maps/assets/dorm12Site.js. В maps/center.html, maps/district.js, maps/scale.js и maps/mudroho.js подключена четырёхэтажная модель, зелёные полосы, дорожка и остановка. Пороги учитываются в maps/castle-hill.js. Обновлены реестр survey и счётчик. Для двора и расположения декоративных элементов нужны дополнительные фото.

Для проверки запустить sh tools/check-js.sh и tools/city-check.py --facades --osm 95928821. Пройти к двери с улицы, обойти остановку и пройти по дорожке от дворового входа. Проверить проезд вдоль City Park Hotel.

### bobbrandy · bobbrandy/city-audit · Ярослава Мудрого, 10

tools/mudroho10.py сохраняет models/mudroho10-95928823.blend и maps/assets/mudroho10Site.js. В maps/center.html и maps/district.js подключены балконы, крыша, подходы и клумбы. В maps/city-kit.js добавлен необязательный масштаб по глубине для хвойных посадок. В survey/photo-references.csv исправлены подписи и исключён снимок интерьера. Сведения о дворе и покрытии крыши приблизительные.

Для проверки запустить генератор с bpy, sh tools/check-js.sh и tools/city-check.py --facades --osm 95928823. Проверены точки трёх магазинов, 117 точек подхода, ограждение и велопарковка. В пяти замерах Chrome кадров дольше 50 мс не было.

### Ярослава Мудрого, 4 · 95928819

По [панораме](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.113758%2C49.793697&panorama%5Bdirection%5D=164%2C4&panorama%5Bfull%5D=true) вход смещён к №10. В Blender собраны фасады, крыша, козырёк, крыльцо и участок с оградой. [Историческая публикация](https://obukhiv.info/news/yak-viglyadala-golovna-vulitcya-biloi-tcerkvi-u-1990-kh/) подтверждает прежнее назначение. Современная вывеска, двор и точные размеры требуют проверки. Статус частичный.

Chrome на M4 при ширине 1152, три точки около 60 FPS, p95 до 18,2 мс. Проверены подход, четыре ступени и ограда.
bobbrandy · bobbrandy/city-audit. Сборка через Blender Python tools/mudroho4.py создаёт models/mudroho4-95928819.blend и maps/assets/mudroho4Site.js. Подключение в center.html, district.js и castle-hill.js. Обновлены survey и tools/city-inventory.py. Повторить sh tools/check-js.sh и на свежей сборке CITY_CHECK_URL=http://127.0.0.1:18858/ python tools/city-check.py --facades --osm 95928819.

### Ярослава Мудрого, 2 · 95928822

[Панорама площади](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.113069%2C49.792756&panorama%5Bdirection%5D=34%2C4&panorama%5Bfull%5D=true), [боковое крыло](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.113136%2C49.793324&panorama%5Bdirection%5D=140%2C25&panorama%5Bfull%5D=true) и [фото LB.ua](https://lb.ua/society/2016/08/25/343514_zdanii_belotserkovskoy_rga.html). Уличное крыло получило четыре ряда окон, на площади сохранены три. В Blender собраны башня, крыша, решётки, входы, навес, бордюры и посадки. Двор, торцы и размеры приблизительны. Статус частичный.

В Chrome на M4 при ширине 1152 три ракурса дали 59,98–60,01 FPS. Проверены подходы к дверям, коллизии опор и куста. Кадры до и после в review/city/m20 и review/city/m22 на SSD.
bobbrandy · bobbrandy/city-audit. Запуск tools/mudroho2.py в Python с bpy сохраняет models/mudroho2-95928822.blend и maps/assets/mudroho2Site.js. Подключены center.html и district.js, обновлены survey и tools/city-inventory.py. Повторить sh tools/check-js.sh и на свежей сборке CITY_CHECK_URL=http://127.0.0.1:18858/ python tools/city-check.py --facades --osm 95928822.

### Ярослава Мудрого, 1 · ТЦ «Апельсин» · 491969493

По [панораме у входа](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.113339%2C49.793447&panorama%5Bdirection%5D=279%2C4&panorama%5Bfull%5D=true) и [фото поставщика панелей](https://barvyshvydkosti.com/catalog/details/196-sc-apelsin) в Blender восстановлены витрины, угловая терраса и белые панели с наклонными проёмами и заглублёнными стёклами. Добавлены вазоны и фонари. Сторона парка, размеры и актуальность вывесок остаются без полной проверки.

Chrome на M4, ширина 1152, три точки около 60 FPS, p95 до 17,8 мс. Проверены три подхода, столкновения с фонарями и вазонами. Кадры на SSD в review/city/m10 и review/city/m12ap.
bobbrandy · bobbrandy/city-audit. Запуск tools/apelsin.py через Python с bpy сохраняет models/apelsin-491969493.blend и maps/assets/apelsinSite.js. Изменены center.html, district.js, survey и tools/city-inventory.py. Повторить sh tools/check-js.sh и на свежей сборке CITY_CHECK_URL=http://127.0.0.1:18858/ python tools/city-check.py --facades --osm 491969493.

### Соборная площадь, 11 · 95929867

Три этажа видны с [площади](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.114145%2C49.792636&panorama%5Bdirection%5D=180%2C4&panorama%5Bfull%5D=true), [с торца](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.113702%2C49.792423&panorama%5Bdirection%5D=120%2C4&panorama%5Bfull%5D=true) и [со стороны проспекта](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.114357%2C49.791942&panorama%5Bdirection%5D=356%2C4&panorama%5Bfull%5D=true). В игре три этажа, исходные данные OSM сохраняют два. В Blender собраны крыша, балконы, витрины, ограда, дорожки и посадки. [Объявление магазина](https://robota.ua/company0/vacancy9839258) подтверждает адрес. Положение вывески, часть окон и восточный торец приблизительны. Независимую фотографию фасада ещё предстоит найти. Кадры на SSD в review/city/s110 и review/city/s114.

В Chrome на M4 при ширине 1152 проверены четыре подхода, этажность, ограда и изгородь. В трёх ракурсах около 60 FPS, p95 до 18,2 мс.
bobbrandy · bobbrandy/city-audit. Запуск tools/soborna11.py в Python с bpy сохраняет models/soborna11-95929867.blend и maps/assets/soborna11Site.js. Изменены center.html, district.js, environment.js, scale.js, survey и tools/city-inventory.py. Повторить sh tools/check-js.sh и на свежей сборке CITY_CHECK_URL=http://127.0.0.1:18858/ python tools/city-check.py --facades --osm 95929867.

### Соборная площадь, 11-А · 141950580

По панорамам [со стороны площади](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.113646%2C49.792388&panorama%5Bdirection%5D=155%2C4&panorama%5Bfull%5D=true) и [с проспекта](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.113382%2C49.792029&panorama%5Bdirection%5D=55%2C4&panorama%5Bfull%5D=true) в Blender восстановлен одноэтажный павильон с двумя арочными навесами, опорами, витринами, деревянной оградой и мощением. [Справочник](https://misto.biz.ua/bila-tserkva/company/eva-2/) подтверждает адрес EVA. Современная фотография, конфигурация крыши, положение вывески и отделка со стороны проезда требуют проверки.

Chrome на M4, ширина 1152, три точки около 60 FPS, p95 до 18,4 мс. Проверены подходы к обеим дверям, коллизии опор и ограды, проход к №11. Кадры на SSD в review/city/eva0 и review/city/eva2.
bobbrandy · bobbrandy/city-audit. Запуск tools/soborna11a.py через Python с bpy создаёт models/soborna11a-141950580.blend и maps/assets/soborna11aSite.js. Изменены center.html, district.js, scale.js, survey и tools/city-inventory.py. Повторить sh tools/check-js.sh и на свежей сборке CITY_CHECK_URL=http://127.0.0.1:18858/ python tools/city-check.py --facades --osm 141950580.

### Соборная площадь, 1 · гостиница «Соборний» · 284503441

[Панорама площади](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.111622%2C49.793019&panorama%5Bdirection%5D=260%2C4&panorama%5Bfull%5D=true) и [фото на Locator](https://locator.in.ua/bila-cerkva/hoteli/gotel-sobornyy/p/435716/) показывают отдельные входы банка и гостиницы. По фото восстановлены широкая лестница, боковое крыло, вертикальная надпись и ограда. В OSM круглый корпус отмечен как №1. [Отделение банка](https://www.banksonline.com.ua/ukr/office/383) указано по адресу 1/1. Положение вывески по старому снимку, точные размеры крыла, задний фасад и крыша требуют проверки.

Chrome на M4, ширина 1152, три точки около 60 FPS, p95 до 17,9 мс. Проверены обе лестницы, перила, ограда, западный проход и общая сетка 65 отражающих окон. Кадры на SSD в review/city/hs0 и review/city/hs2.
bobbrandy · bobbrandy/city-audit. Запуск tools/sobornyi.py через Python с bpy создаёт models/sobornyi-284503441.blend и maps/assets/sobornyiSite.js. Изменены center.html, district.js, hotel.js, scale.js, survey и tools/city-inventory.py. В east-square.js восстановлена регистрация дворового и четырёх торговых входов Торговой площади 18. В tools/route-check.py проверяются все шесть входов восточной стороны площади. Прошли sh tools/check-js.sh, python tools/route-check.py и на браузерной сборке CITY_CHECK_URL=http://127.0.0.1:18858/ python tools/city-check.py --facades --osm 284503441.

### Соборная площадь, 1/1 · Будинок соціалізму · 132151376

В Blender восстановлены центральный фронтон и выступ, балконы, витрины, угловой козырёк, дворовые выступы, трубы, подходы и ограждения. [Панорама главного фасада](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.111607%2C49.792446&panorama%5Bdirection%5D=277%2C4&panorama%5Bfull%5D=true), [западный угол](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.110891%2C49.792073&panorama%5Bdirection%5D=12%2C4&panorama%5Bfull%5D=true), [фото Pihs-58 от 31.10.2011](https://commons.wikimedia.org/wiki/File:Будинок_соціалізму,м.Біла_Церква.JPG) ([CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/)). Современные вывески унаследованы из игры. Требуют проверки двор, точные размеры, актуальная отделка и вывески.

Chrome на M4, ширина 1152, три точки около 60 FPS, p95 до 17,8 мс. Проверены восемь подходов, ограждения и три позиции камеры. Кадры на SSD в review/city/s10 и review/city/s12new. В первом наборе позиция дворовой камеры попала в стену. Для проверки и замеров использована свободная точка (425, 549).
bobbrandy · bobbrandy/city-audit. Запуск tools/social-house.py через Python с bpy создаёт models/soborna-one-132151376.blend и maps/assets/sobornaOneSite.js. Изменены center.html, district.js, hotel.js, scale.js, survey и tools/city-inventory.py. Прошли sh tools/check-js.sh, python tools/route-check.py и на браузерной сборке CITY_CHECK_URL=http://127.0.0.1:18858/ python tools/city-check.py --facades --osm 132151376.

### Соборная площадь, 4 · краеведческий музей · 98649867

[Вид с улицы](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.110513%2C49.791881&panorama%5Bdirection%5D=259%2C4&panorama%5Bfull%5D=true), [вид с другой стороны дороги](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.110135%2C49.791597&panorama%5Bdirection%5D=320%2C4&panorama%5Bfull%5D=true) и [фото на IGotoWorld](https://ua.igotoworld.com/ua/poi_object/1863_belocerkovskiy-kraevedcheskiy-muzey.htm). В Blender собраны объёмы залов, скаты, кирпичный пояс, выступы фасада, остекление входа, фонари и ограды. Заменены сплошные секции на двух сторонах дороги, устранено пересечение дерева с балюстрадой. Сохранилась привязка ступеней к игровому рельефу. Двор, тыльные окна и высоты требуют уточнения.

Chrome на M4, ширина 1152, три точки около 60 FPS, p95 до 17,9 мс. Проверены подходы, балюстрада, лестница и проход у дороги. Кадры на SSD в review/city/mus0 и review/city/mus2.
bobbrandy · bobbrandy/city-audit. Запуск tools/hill-museum.py через Python с bpy создаёт models/hill-museum-98649867.blend и maps/assets/hillMuseumSite.js. Изменены center.html, castle-hill.js, district-models.js, environment.js, survey и tools/city-inventory.py. Прошли sh tools/check-js.sh, python tools/route-check.py и на браузерной сборке CITY_CHECK_URL=http://127.0.0.1:18858/ python tools/city-check.py --facades --osm 98649867.

### Дом у краеведческого музея · 98649872

[Панорама со стороны улицы](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.110682%2C49.791967&panorama%5Bdirection%5D=324%2C4&panorama%5Bfull%5D=true). В Blender собраны два подъезда с ребристыми навесами, разные балконы, слуховое окно, дорожки и ограда. Тыльные окна и план двора приблизительные. Независимое фото именно этого дома пока не подтверждено. Статус частичный.

Проверены проходы к обоим входам, проём в ограде и коллизии секций. Chrome на M4 при ширине 1152, три ракурса, 59,99–60,02 FPS, p95 до 18,3 мс. Сравнение на SSD в review/city/s50 и review/city/s52.
bobbrandy · bobbrandy/city-audit. Запуск tools/museum-home.py с bpy создаёт models/museum-home-98649872.blend и maps/assets/museumHomeSite.js. Подключение в maps/center.html и maps/district.js. Проверка через tools/city-check.py --facades --osm 98649872 на свежей сборке. Обновлены реестр survey и tools/city-inventory.py.

### Гаражные ряды у музея · 1058023685 и 1058023684

Две отдельные сцены Blender по контурам OSM. У западного ряда 9 расчётных боксов, у восточного 13. Сохранены стороны въездов, добавлены бетонные площадки, швы, решётки и водостоки. Панорамы с улицы Дружбы не показывают дворовые ворота. Число боксов, цвета и отделка остаются оценочными, к частично сверенным зданиям их не прибавляем.

В Chrome проверены подходы и коллизии всех 22 ворот. На M4 при ширине 1152 в трёх точках 59,99–60 FPS, p95 до 18,2 мс. Сравнение на SSD в review/city/gar0 и review/city/gar1.
bobbrandy · bobbrandy/city-audit. Запуск tools/museum-garages.py с bpy по одному разу с аргументами 1058023685 и 1058023684. Файлы models/garage-*.blend и maps/assets/*BaysSite.js подключены через maps/center.html и maps/district.js. Проверка tools/city-check.py --facades --osm 1058023684,1058023685 и tools/route-check.py. В tools/sector-progress.py и survey добавлен учёт проверенных экспортов.

### Зимний дворец Браницких · Героев 72-й Бригады, 7 · 132151437

[Панорама с бульвара](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.111153%2C49.793566&panorama%5Bdirection%5D=232%2C4&panorama%5Bfull%5D=true) показывает подход через сквер. Деревья закрывают детали. По [фото главного фасада](https://travels.in.ua/uk-UA/object/21) уточнены переплёты, водостоки и карниз. В Blender перенесены корпус, четырёхколонный портик с лирой и входная площадка с ограждениями. Существующие фонари, деревья и живая изгородь остаются в игровом окружении. Боковые фасады, цоколь со стороны Роси и участок требуют независимой сверки.

Кадры на SSD в review/city/pal0 и review/city/pal2. Chrome на M4, ширина 1152, три точки около 60 FPS, p95 до 18,4 мс. После повторного экспорта закрыт просвет под карнизом.
bobbrandy · bobbrandy/city-audit. Запуск tools/winter-palace.py с bpy создаёт models/winter-palace-132151437.blend и maps/assets/winterPalaceSite.js. Загрузка через maps/center.html и maps/palace.js. Обновлены tools/city-inventory.py и survey. Проверка на свежей сборке через tools/city-check.py --facades --osm 132151437 и tools/route-check.py.

### Зимний дворец · сверка четырёх фасадов · 132151437

Сопоставлены 12 игровых ракурсов на SSD в review/city/pal4 и семь дополнительных снимков из [реестра](survey/photo-references.csv). Виды 2015 и 2018 годов показывают по два окна на этаж на каждом торце. На снимках 2017 года со стороны Роси видны три входа в цоколь, боковая дверь, отлив и два кондиционера. Убраны неподтверждённые трубы на тыльной стене.

На [снимке 2020 года](https://commons.wikimedia.org/wiki/File:Зимовий_палац_Браницьких3.jpg) видны белые рамы в тёмном обрамлении, которого нет на ранних снимках. Сохранена лира на фронтоне из другой версии фасада. Уточнены основания колонн, таблички без вымышленного текста и бордюры. По [виду из сквера](https://commons.wikimedia.org/wiki/File:Зимовий_палац_Браницьких2.jpg) добавлены наклонный стенд и резная скульптура. Их расположение, посадки и границы мощения оценочные. Стороны сверены, участок остаётся на проверке.

В Chrome проверены подходы, колонны, изгороди, лестница, четыре двери цоколя и коллизии трёх новых объектов. M4, ширина 1152, три точки 60–60,02 FPS, p95 до 18,5 мс.
bobbrandy · bobbrandy/city-audit. Генератор tools/winter-palace.py с bpy, сцена models/winter-palace-132151437.blend, экспорт maps/assets/winterPalaceSite.js, подключение maps/palace.js. Проверки tools/route-check.py, tools/city-check.py --facades --osm 132151437, tools/centre-audit.py и tools/sector-progress.py. Результаты в survey.

### Пешеходные дорожки центра · 284 линии OSM

[Замеры](survey/centre-walks.csv) охватывают 18,79 км. В Chrome проверены 94 806 точек с интервалом до 20 см по осям OSM. У 282 линий вся ось внутри допуска 12 см от осей игровых дорожек. Это проверка расположения, ширина и фактическое покрытие требуют сверки. Остаются две несовпадающие линии 1080793145 и 109201739. На 31 линии есть точки с коллизией, на 14 перепад между соседними точками превышает 16 см. Это поводы для осмотра, встречаются ступени и намеренные ограждения.

У дворца 490705275 и 490705276 свободны по оси. В центре до правок стволы встречались ближе 85 см к оси на 12 линиях. После корректировки [22 оценочных позиций](survey/walk-trees.csv) два повторных прохода дали одинаковый результат без таких точек. Виды с уровня пешехода на SSD в review/city/walks0 и walks2. Проверен повторный импорт 22 позиций в models/centre-green.blend. Изгороди 1091934578 и 1091934579 требуют отдельной сверки. В свежей выборке посадок на 33 куста меньше, прежняя разметка в Blender сохранена.
bobbrandy · bobbrandy/city-audit. Изменены maps/environment.js, сцена озеленения и реестры survey. После сборки и запуска сайта указать CITY_CHECK_URL и выполнить tools/centre-walks.py review/osm-tiles, tools/centre-green-check.py URL --walks-only, tools/centre-green-blender.py с bpy, tools/centre-audit.py review/osm-tiles и tools/sector-progress.py. Проверены tools/check-js.sh и tools/route-check.py.

### Переход у Старой мельницы и юго-восточная дорожка · 109201739 и 1080793145

[Панорама Яндекса 2011 года](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.114892%2C49.788973&panorama%5Bdirection%5D=174%2C4&panorama%5Bfull%5D=true) и [линия OSM](https://www.openstreetmap.org/way/109201739). В Blender собраны настил до противоположного берега, стыки плит и ограждения. Сохранена игровая ширина 2,66 м с учётом радиуса коллизии и поручней. В OSM указано 1,5 м. Уклон подогнан под игровой рельеф, размеры оценочные. Восстановлен пропущенный проход 1080793145 между тротуарами. Кадры на SSD в review/city/paths0 и paths2.

В Chrome проверены оба конца, центр и две параллельные линии в 44 см от оси. Тест движения с отключённым в тестовой вкладке боем прошёл по 132,6 м в обе стороны. Убрано пересечение настила с автоматически размещённым деревом. Из 284 осей теперь все покрыты игровыми линиями с допуском 12 см, включая настилы. На 30 остались коллизии, в том числе у БРУМа. Это проверка расположения, полная сверка окружения продолжается.
bobbrandy · bobbrandy/city-audit. Генератор tools/mill-crossing.py с bpy создаёт models/mill-crossing-109201739.blend и maps/assets/millCrossingSite.js. Подключение maps/center.html, maps/mill.js и maps/avenue.js. Проверены sh tools/check-js.sh, сборка, tools/route-check.py, tools/centre-walks.py review/osm-tiles на локальной сборке, tools/centre-audit.py review/osm-tiles и tools/sector-progress.py. Результаты в survey.

### Галереи БРУМа · 95850098 · линия 500507314

[Панорама Яндекса 2011 года](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.116282%2C49.796661&panorama%5Bdirection%5D=316%2C4&panorama%5Bfull%5D=true), [галерея с наружными перилами](https://commons.wikimedia.org/wiki/File:BRUM_inside_6.jpg), [фонтан во дворе](https://commons.wikimedia.org/wiki/File:BRUM_inside_3.jpg). В Blender собраны участки плиточного пола и повороты галерей, ограждения у перепада, ящики с цветами и чаша фонтана. Размеры орнамента и позиции ящиков оценочные. В сцене только часть здания и участка, в счётчик полных экспортов она не включена.

Убраны поперечные решётки, столкновения перенесены к наружным перилам. Восемь участков галереи соединены попарно на углах. Каменная кладка у центральных арок закрывает проход поперёк портала. В проверке исходной оси OSM осталось 558 из 1299 точек с коллизиями вместо 841. Скачок 2,22 м в замере проходит через недоступную кладку. Геометрию маршрута у всех четырёх порталов предстоит уточнить.

В Chrome с отключённым в тесте боем персонаж преодолел четыре угловых маршрута по 53,72 м в обоих направлениях без перепада высоты. Проверены перила, простенки и входы со стороны тротуара. Кадры на SSD в review/city/br0 и br2. На M4 при ширине 1152 в трёх точках около 60 FPS, p95 до 18 мс.
bobbrandy · bobbrandy/city-audit. Запуск tools/brum-gallery.py с bpy создаёт models/brum-gallery-95850098.blend и maps/assets/brumGallerySite.js. Загрузка через maps/center.html и maps/arcade.js. Проверены sh tools/check-js.sh, сборка, tools/route-check.py, tools/centre-walks.py review/osm-tiles и tools/city-check.py --facades --osm 95850098. Замеры в survey.

### БРУМ · проходы под сводами

На [фотографии Visem](https://commons.wikimedia.org/wiki/File:BRUM_inside_4.jpg) видны форма прохода, проводка и дверь. [Панорама Яндекса](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.116416%2C49.796861&panorama%5Bdirection%5D=295%2C4&panorama%5Bfull%5D=true) показывает наружную сторону. В Blender добавлены боковые арки, простенки, проводка и светильники. Одинаковая планировка четырёх порталов и возможность полного обхода в реальности пока не подтверждены. Здание остаётся в работе.

В Chrome по оси игровой галереи пройдены два круга по 258,4 м в противоположных направлениях. Максимальный перепад за шаг 10,9 см. На исходной линии OSM 500507314 остаются 489 из 1299 точек с коллизиями против прежних 558. Кадры до и после в review/city/brp0 и brp1. В трёх точках при ширине 1152 пикселя около 60 FPS, p95 до 18,4 мс.

bobbrandy · bobbrandy/city-audit. Сборка через tools/brum-gallery.py с bpy обновляет models/brum-gallery-95850098.blend и maps/assets/brumGallerySite.js. В maps/arcade.js скорректированы коллизии и площадка над лестницей. Проверки через sh tools/check-js.sh, tools/route-check.py, tools/centre-walks.py review/osm-tiles и tools/city-check.py --facades --osm 95850098. Результаты замеров в survey.

### БРУМ · кровля четырёх крыльев

По [виду из двора](https://commons.wikimedia.org/wiki/File:BRUM_inside_1.jpg) сверены скаты, диагональный стык и слуховые окна. В Blender собрана секция brumRoofWing с фальцами, коньками, желобами, трубами и хомутами. Игра поворачивает её четырежды. Шаг швов и размеры приблизительные. Различия износа листов и асимметрия крыльев требуют дальнейшей сверки.

Кадры Chrome на SSD в review/city/rf0 и rf2. Вид из двора выявил просвет над лавками в промежуточной версии rf1. После добавления подшивки и толщины листа просвет закрыт. В трёх точках на M4 при ширине 1152 пикселя около 60 FPS, p95 до 18,5 мс. По сравнению с 42d6998 в этих кадрах отрисовано на 11 450–17 082 треугольника меньше. Число вызовов отрисовки изменилось на +4, +2 и −1. Полная приёмка здания остаётся открытой.

bobbrandy · bobbrandy/city-audit. tools/brum-gallery.py через bpy сохраняет и заново открывает models/brum-gallery-95850098.blend, сверяет геометрию и материалы с экспортом maps/assets/brumGallerySite.js. Подключение в maps/arcade.js. Проверены sh tools/check-js.sh, сборка и tools/city-check.py --facades --osm 95850098. Замеры в survey/facade-performance.csv.

### БРУМ · летние террасы во дворе

На [общем виде](https://commons.wikimedia.org/wiki/File:BRUM_inside_1.jpg) и [снимке с фонтаном](https://commons.wikimedia.org/wiki/File:BRUM_inside_3.jpg) видны светлые зонты и группы стульев. В Blender добавлены два варианта мебели, зонты с рёбрами и настил. В игре десять столов, четыре из них на настиле. Число столов, ориентация террас и размеры оценочные. В реестре записана частичная готовность. Для полной приёмки ещё нужны остальные части здания и сверка сторон.

В Chrome проверены два прохода через настил по 101 точке, перепад на краю 7,6 см. Проверка 284 линий OSM не выявила изменений относительно прошлого замера. В трёх точках на M4 при ширине 1152 пикселя около 60 FPS, p95 до 18,9 мс. Число треугольников выросло на 6,6–11 тысяч. Кадры на SSD в review/city/tc0 и tc2.

bobbrandy · bobbrandy/city-audit. Запуск tools/brum-gallery.py с bpy собирает models/brum-gallery-95850098.blend и maps/assets/brumGallerySite.js. В tools/site_export.py повторная запись в секцию использует существующую коллекцию. После открытия сцены проверены 3 объекта здания и 5 окружения, контрольная сумма игрового файла после группировки совпала. Размещение и коллизии в maps/arcade.js. Проверить из двора у фонтана. Выполнены sh tools/check-js.sh, сборка, tools/route-check.py, tools/centre-walks.py review/osm-tiles, tools/city-check.py --facades --osm 95850098 и tools/sector-progress.py. В survey обновлены building-review.csv и facade-performance.csv.

### БРУМ · сборка четырёх крыльев

В сцене Blender расположены четыре крыла со сводами, стенами, внутренними портиками и крышами, галереи, фонтан и террасы. По [фото портала из двора](https://commons.wikimedia.org/wiki/File:BRUM_inside_2.jpg) добавлены круглые колонны на квадратном основании. Размеры и повторение деталей на всех четырёх входах оценочные. Наружные аркады, лестница и витрины ещё частично формируются в браузере.

После повторного открытия Blender проверены 32 объекта на девяти общих сетках, координаты и повороты 29 размещённых экземпляров. При повторной сборке контрольная сумма игрового экспорта совпала. В Chrome проверены входы, галерея, двор и тоннель. Кадры на SSD в review/city/asm1. Два обхода по 258,4 м, проходы между столиками свободны. На M4 при ширине 1152 пикселя в трёх точках около 60 FPS, p95 до 18,2 мс.

bobbrandy · bobbrandy/city-audit. Запуск tools/brum-gallery.py с bpy собирает models/brum-gallery-95850098.blend. В tools/site_export.py режим layout добавляет расположение связанных объектов в maps/assets/brumGallerySite.js. В maps/arcade.js координаты берутся из этого файла. Коллизии по-прежнему задаются отдельно, при изменении планировки проверить маршруты. Выполнены sh tools/check-js.sh, сборка, tools/route-check.py, tools/sector-progress.py и tools/city-check.py --facades --osm 95850098. Замеры в survey/facade-performance.csv.

### БРУМ · наружные аркады

Сверены [угол галереи](https://commons.wikimedia.org/wiki/File:BRUM.jpg), [крыло с цоколем](https://commons.wikimedia.org/wiki/File:БРУМ_восени.jpg) и [окна кафе](https://commons.wikimedia.org/wiki/File:BRUM_inside_6.jpg). В Blender собраны 40 основных и 8 узких проёмов с непрерывной светлой отделкой. На уровне галереи 23 закрытые пары ставен, 13 застеклённых дверей и 4 окна с открытыми ставнями. На цоколе восемь дощатых дверей. Эти числа описывают игровую модель. Точное распределение по фасадам, оттенки и размеры остаются оценочными.

В сцене 188 объектов. Шесть общих моделей взяты из models/city-kit.blend. В игру переданы их позиции без повторной загрузки геометрии. После повторной сборки контрольная сумма экспорта совпала. В Chrome проверены входы и углы, два обхода по 258,4 м и проходы между столиками. Кадры на SSD в review/city/arc0 и arc2. Основной наружный портал, лестница и часть цоколя ещё формируются в браузере.

На M4 при ширине 1152 пикселя в трёх точках около 60 FPS, p95 до 17,9 мс.

bobbrandy · bobbrandy/city-audit. Запуск tools/brum-gallery.py с bpy собирает models/brum-gallery-95850098.blend и maps/assets/brumGallerySite.js. В tools/site_export.py добавлены ссылки на общие модели. При обновлении city-kit.blend сверять с maps/assets/cityKit.js перед сборкой. В maps/arcade.js оставлены коллизии и убрана повторная генерация арок. Выполнены sh tools/check-js.sh, сборка, tools/route-check.py, tools/sector-progress.py и tools/city-check.py --facades --osm 95850098. Замеры в survey/facade-performance.csv.

### БРУМ · порталы, лестница и проверка экспорта

В модели 95850098 четыре наружных портала с фронтонами и колоннами, лестничная площадка и пандус, цоколь с фонарями и решётками, витрины и основания вывесок. Убраны лишние рамы на площадке. Скос боковых стен лестницы повторяет контур way 95850098. На стороне лестницы оставлена сплошная штукатурка между дверями слева, как на [осеннем снимке](https://commons.wikimedia.org/wiki/File:БРУМ_восени.jpg). В браузере по-прежнему формируются надписи, следы износа, коллизии и посадки за границей здания.

Экспорт проверен для 190 объектов здания и 26 объектов участка. После открытия сцены сверены координаты 115 814 вершин с учётом поворотов и переносов. Максимальное расхождение менее 0,01 мм. Повторный экспорт идентичен. В Chrome высоты 13 ступеней совпали с игровой поверхностью на трёх линиях с допуском 1 мм. Персонаж прошёл по 34 м в обе стороны через лестницу и пандус. Снимки в review/city/gate2. Экспорт учтён в счётчике. Для полной приёмки нужны сверка сторон, высот и подходов, уточнение различий между крыльями и проверка окружающих построек.

На M4 при ширине 1152 пикселя в трёх точках около 60 FPS, p95 до 19,1 мс.

bobbrandy · bobbrandy/city-audit. Запуск tools/brum-gallery.py с bpy собирает models/brum-gallery-95850098.blend и maps/assets/brumGallerySite.js. После изменения контура в maps/center.html или списка магазинов в maps/district.js пересобрать сцену. В maps/arcade.js положение вывесок привязано к основаниям в Blender. Выполнены sh tools/check-js.sh, сборка, tools/route-check.py, tools/sector-progress.py и tools/city-check.py --facades --osm 95850098. В survey обновлены building-review.csv, district-progress.csv и facade-performance.csv.

### БРУМ · сквер у северо-западного входа

Вместо прямоугольных блоков по [линии OSM 1071092612](https://www.openstreetmap.org/way/1071092612) установлены 70 секций живой изгороди из Blender. Две формы кроны и листья из общей текстуры. Три узких хвойных дерева рядом со входом размещены по [фотографии сквера 2025 года](https://commons.wikimedia.org/wiki/File:БРУМ_22.07.25.jpg). Привязка снимка к этой стороне, вид растений, их количество и высота оценочные. В сцене участок задан в плане, в игре посадки следуют рельефу по обе стороны границы сектора.

В Chrome проверены два боковых прохода по 161 точке. На каждом расстояние до центра ближайшей новой посадки больше 1,2 м. Кадры на SSD в review/city/hdg0 и hdg2. Повторный экспорт идентичен. Добавлена контрольная точка (722, 12) на дорожке.

На M4 при ширине 1152 пикселя в четырёх точках около 60 FPS, p95 до 18,5 мс. С новой точки видны 2,15 млн треугольников всей сцены. Производительность на более слабых устройствах не проверена.

bobbrandy · bobbrandy/city-audit. Запуск tools/brum-gallery.py с bpy собирает models/brum-gallery-95850098.blend и maps/assets/brumGallerySite.js с привязкой к districtSurvey.js. В maps/arcade.js исключена повторная отрисовка посадок на высоте здания, в maps/district-models.js их размещение выполняется после загрузки рельефа. Выполнены sh tools/check-js.sh, сборка, tools/route-check.py, tools/sector-progress.py и tools/city-check.py --facades --osm 95850098. В survey обновлены facade-views.csv и facade-performance.csv.

### Сквер БРУМа · отрисовка короткой травы

В контрольном кадре на дорожке (722, 12) короткая трава занимала 231 764 треугольника. После отсечения ячеек за пределами плавного перехода осталось 147 628. В последнем метре перехода травинки сужаются до основания. Учитывается расстояние по горизонтали от игрока. Кадры и замеры отдельных объектов на SSD в review/city/prof0 и prof1.

В Chrome на M4 при ширине 1152 пикселя по 180 кадрам с дорожки среднее число треугольников всей сцены уменьшилось с 2 152 201 до 2 073 351 (3,7 %). На четырёх ракурсах около 60 FPS. Прирост FPS на более слабых устройствах не проверен. Контроль покрытия на 32 м пути проверяет 65 положений игрока без отсечения камерой. В пределах 17,5 м пропусков среди наблюдавшихся пучков не найдено.

bobbrandy · bobbrandy/city-audit. В maps/environment.js граница отсечения связана с шейдером короткой травы. Остальные группы используют прежнюю проверку видимости. В tools/city-check.py добавлен режим --grass. Проверены sh tools/check-js.sh, сборка и tools/city-check.py --grass --facades --osm 95850098. Замеры в survey/facade-performance.csv. При изменении размера ячеек пересмотреть запас в тесте.

## Гостиница «Київ» на Торговой площади, 3

bobbrandy · bobbrandy/city-audit · центр 0/0 · 107843310

В Blender собраны вход с четырьмя колоннами, галерея, фронтон, окна, ступени, боковые козырьки и стенка. Основа — [вид с площади](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.114515%2C49.796694&panorama%5Bdirection%5D=226%2C4&panorama%5Bfull%5D=true), [улица Леся Курбаса](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.114764%2C49.796355&panorama%5Bdirection%5D=293%2C4&panorama%5Bfull%5D=true) и [фото входа](https://snap.com.ua/rests/kiyiv-bila-tserkva). Панорамы 2011 года. Задний фасад, размеры, вазоны и оттенки приблизительны. Проверить двор и актуальные вывески до полной приёмки.

Исходник models/kyiv-hotel-107843310.blend и экспорт maps/assets/kyivHotelSite.js пересобираются через tools/kyiv-hotel.py с bpy. В maps/trade-square.js заменена прежняя модель, поправлены проходы и высоты. При слиянии сохранить порядок генерации в maps/city.js. Проверены check-js.sh, route-check.py, centre-walks.py и city-check.py --facades --osm 107843310. В Chrome при ширине 1152 px на трёх точках около 60 FPS, p95 17,9–18,2 мс. Проходы у колонн и вдоль стенки свободны.

## Торговая площадь, 2/1 · 108642983

bobbrandy · bobbrandy/city-audit · центр 0/0

По [виду с площади](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.115288%2C49.796166&panorama%5Bdirection%5D=229%2C4&panorama%5Bfull%5D=true) и [боковой панораме](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.115089%2C49.796304&panorama%5Bdirection%5D=185%2C4&panorama%5Bfull%5D=true) в Blender собраны четырёхэтажный корпус, разные балконы, арочные витрины, козырёк, терраса с оградой и хвойные. Панорамы 2011 года. [Справочник](https://misto.biz.ua/bila-tserkva/company/grand-coffee/) подтверждает адрес Grand Coffee. Современный вид витрин, точное расположение вывесок и двор требуют отдельной фотосверки. Статус фасада остаётся оценочным.

tools/square-two.py с bpy создаёт models/square-two-108642983.blend и maps/assets/squareTwoSite.js. При объединении сохранить вызов squareTwoFront в maps/center.html до общей генерации, привязку коллизий в maps/trade-square.js и пропуск окон в maps/city.js. Проверены повторное открытие сцены, check-js.sh, route-check.py (три входа, парапет, ограда и тротуар), centre-walks.py (284 линии, 94 806 проб) и city-check.py --facades --osm 108642983. Chrome на Apple M4 при ширине 1152 px показал около 60 FPS на трёх точках, p95 17,4–17,7 мс.

## Торговая площадь, 1/13 · 96713005

bobbrandy · bobbrandy/city-audit · центр 0/0

На [панораме площади](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.116117%2C49.795703&panorama%5Bdirection%5D=225%2C4&panorama%5Bfull%5D=true) и [со стороны Ярослава Мудрого](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.116244%2C49.795207&panorama%5Bdirection%5D=284%2C4&panorama%5Bfull%5D=true) видны четыре этажа. Исходные два этажа сохранены в реестре OSM. Для игры в maps/district.js и maps/scale.js задано четыре, карниз на высоте около 14 м. Панорамы 2011 года. [Книгарня Є](https://book-ye.com.ua/contacts/bila-tserkva/) подтверждает адрес. Отдельная фотография, точные размеры, актуальные вывески и двор ещё требуют сверки.

В models/square-one-96713005.blend отдельно собраны дом с арочными витринами, балконами и решётками и участок со скамейкой и оградой. Генератор tools/square-one.py с bpy экспортирует maps/assets/squareOneSite.js. После вынесения общих элементов в tools/square_kit.py проверена побайтовая идентичность повторного экспорта дома 2/1. При слиянии сохранить вызов squareOneFront перед типовыми домами в maps/center.html и прежнее число случайных выборок окон в maps/city.js.

Проверены check-js.sh, route-check.py, centre-walks.py и city-check.py --facades --osm 96713005. После смещения скамейки на 59 см к стене на линии 147565159 свободны все 1 639 точек. Повторный обход 284 линий центра дал прежние результаты. На Apple M4 в Chrome при ширине 1152 px на трёх точках около 60 FPS, p95 17,3–17,8 мс.

## Торговая площадь, 4/27 · 107843246

bobbrandy · bobbrandy/city-audit · центр 0/0

[Панорама 2011 года](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.114041%2C49.797069&panorama%5Bdirection%5D=227%2C4&panorama%5Bfull%5D=true) показывает пять этажей. Отделка и витрины уточнены по [общему виду DIM.RIA](https://dom.ria.com/uk/realty-prodaja-kvartira-belaya-tserkov-torgovaya-ploschad-35069968.html) и [фото у My Space](https://beauty-sfera.com.ua/company/my-space/). В survey/photo-references.csv исправлена ссылка на комнату, теперь она ведёт к наружному кадру 347337641. Восемь рядов балконов, светлая и бордовая обшивка, козырёк, велопарковка и ограничительные столбики смоделированы в Blender. Четыре дворовых входа, вентиляция, размеры и расположение отдельных рам приблизительны.

Сборка через tools/square-four.py с bpy сохраняет models/square-four-107843246.blend и maps/assets/squareFourKit.js. При объединении веток сохранить вызов tradeFlats до типовой генерации и привязку коллизий в maps/trade-square.js. В tools/check-js.sh добавлена проверка совместных объявлений обычных скриптов. На контрольном повторе fourAngle она находит конфликт. Реальная сборка прошла проверку и загрузилась в Chrome.

Проверки route-check.py охватывают четыре подъезда, витрины, оба тротуара, стойки и велопарковку. В centre-walks.py все 94 806 проб на 284 линиях без изменений относительно предыдущей версии. В city-check.py --facades --osm 107843246 на Apple M4 в Chrome при ширине 1152 px на трёх точках около 60 FPS, p95 17,6–17,8 мс.

## Торговая площадь, 5 · 146485666

bobbrandy · bobbrandy/city-audit · центр 0/0

По [фото дома № 5](https://commons.wikimedia.org/wiki/File:Будинок,_Біла_Церква,_Торгова_площа_5.JPG), [панораме площади](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.114130%2C49.796953&panorama%5Bdirection%5D=315%2C4&panorama%5Bfull%5D=true) и [виду у ворот](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.114259%2C49.797225&panorama%5Bdirection%5D=313%2C4&panorama%5Bfull%5D=true) в Blender собраны рельеф, остекление, балкон с кольцами, ставни, лунки деревьев и ограда «Рибальське подвір’я». Синий фасад и красные вывески выбраны по общему фото. Панорамы 2011 года. В игре створки открыты для проезда, на панораме закрыты. Положение левого дерева скорректировано на 41 см для прохода. Задняя стена, часть боковых окон, глубина двора и размеры ограды требуют сверки.

tools/square-five.py с bpy создаёт models/square-five-146485666.blend и maps/assets/squareFiveKit.js. При объединении веток сохранить вызов squareFiveFront в maps/center.html и отдельную функцию northSquareSix для соседнего здания. Проверены check-js.sh, route-check.py, centre-walks.py и city-check.py --facades --osm 146485666. Входы, тротуар и три линии прохода через ворота свободны. На 284 линиях центра результат обхода 94 806 точек не изменился. Chrome на Apple M4 при ширине 1152 px на трёх точках показал около 60 FPS, p95 17,4–17,9 мс.

## Торговая площадь, 6 · 223250924

bobbrandy · bobbrandy/city-audit · центр 0/0

На [снимке дома](https://commons.wikimedia.org/wiki/File:Будинок,_Біла_Церква,_Торгова_площа_6.JPG) и [панораме площади](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.114417%2C49.797324&panorama%5Bdirection%5D=318%2C4&panorama%5Bfull%5D=true) виден один ряд окон. Сохранена одноэтажная уличная часть. В OSM два этажа, поэтому статус расхождения остаётся до проверки двора. В Blender собраны арочный карниз, решётки, портал с козырьком, три ступени, бордюр и урна. Второе дерево использует систему растительности игры. Высоты, боковые и дворовые окна приблизительны. У табличек переданы цвет и расположение, текст не воспроизведён.

Воспроизведение через tools/square-six.py с bpy, исходник models/square-six-223250924.blend, экспорт maps/assets/squareSixKit.js. При объединении веток сохранить вызов northSquareSix в maps/center.html и высоты ступеней в maps/castle-hill.js. Проверены check-js.sh, route-check.py, centre-walks.py и city-check.py --facades --osm 223250924. Подъём и спуск по трём линиям и проход по тротуару свободны. Обход 94 806 точек на 284 линиях центра дал прежние результаты. Chrome на Apple M4 при ширине 1152 px на трёх точках показал около 60 FPS, p95 18,3–18,4 мс.

## Кафе «Дача» у гостиницы «Київ» · 1058002879

bobbrandy · bobbrandy/city-audit · центр 0/0

[Панорама 2011 года](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.114130%2C49.796953&panorama%5Bdirection%5D=195%2C4&panorama%5Bfull%5D=true) показывает светлый фасад и белую ограду между гостиницей и домом 4/27. [Адрес кафе](https://tomato.ua/ua/belaya-tserkov/restaurants/dachabc) и [фото террасы](https://ru.restaurantguru.com/Dacha-Bila-Tserkva) использованы для сверки. В Blender собраны основное здание, деревянный навес, оконные рамы, светильники, кашпо и четыре столика. Деревья у входа используют игровые модели. Размеры, количество мебели, задний вход и боковые стены приблизительны.

tools/dacha.py с bpy создаёт models/dacha-1058002879.blend и maps/assets/dachaKit.js. При объединении веток сохранить отдельную загрузку в maps/center.html, высоту настила в maps/castle-hill.js и границы мебели в maps/trade-square.js. Проверены check-js.sh, route-check.py, centre-walks.py и city-check.py --facades --osm 1058002879. Вдоль окон проверены по две траектории в каждом направлении до дальних столиков. На тротуаре 1522985033 число заблокированных проб снизилось с 66 до 0 из 769. На остальных 283 линиях без изменений. Chrome на Apple M4 при ширине 1152 px на трёх точках показал около 60 FPS, p95 17,9–18,7 мс.

## Леся Курбаса, 3 · 108639482

bobbrandy · bobbrandy/city-audit · центр 0/0

По [виду с улицы](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.114178%2C49.795987&panorama%5Bdirection%5D=137%2C4&panorama%5Bfull%5D=true) и [верхнему ракурсу](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.114178%2C49.795987&panorama%5Bdirection%5D=137%2C25&panorama%5Bfull%5D=true) в Blender собраны восемь оконных осей, витрины, синий козырёк, ступени, перила и озеленение. [Объявление Prozorro.Sale](https://prozorro.sale/auction/LLP001-UA-20220203-57449/) подтверждает четыре этажа и технический уровень. Панорамы 2011 года. Надписи стилизованы по ним, действующие арендаторы не проверены. Отдельная фотосверка не завершена. Высота технического яруса, боковой вход, двор и вазоны оценочные.

Пересборка через tools/kurbasa-three.py с bpy сохраняет models/kurbasa-three-108639482.blend и maps/assets/kurbasaThreeKit.js. При объединении веток сохранить загрузку kurbasaThree в maps/center.html и привязку шести ступеней в maps/castle-hill.js. Проверены check-js.sh, route-check.py, centre-walks.py и city-check.py --facades --osm 108639482. Подъём, спуск, границы перил, боковой вход и тротуар прошли тесты. Обход 94 806 точек на 284 линиях центра дал прежние результаты. Chrome на Apple M4 при ширине 1152 px на трёх точках показал около 60 FPS, p95 17,8–18,4 мс.

## Леся Курбаса, 4 · уличный корпус 108639477

bobbrandy · bobbrandy/city-audit · центр 0/0

Сверены [широкие окна](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.114178%2C49.795987&panorama%5Bdirection%5D=315%2C4&panorama%5Bfull%5D=true), [вход](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.113970%2C49.795857&panorama%5Bdirection%5D=315%2C4&panorama%5Bfull%5D=true) и [торец](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.113577%2C49.795610&panorama%5Bdirection%5D=313%2C4&panorama%5Bfull%5D=true). В модели три этажа, два ритма окон, глухой край, водостоки, кондиционеры, крыльцо и кусты. [Фабрика](https://bc-book.com.ua/index.php/kontakty) подтверждает адрес. Отдельное актуальное фото пока не найдено. Размеры, двор и посадки приблизительные. Корпус 223252124 учитывается отдельно.

Пересборка через tools/kurbasa-four.py с bpy даёт models/kurbasa-four-108639477.blend и maps/assets/kurbasaFourKit.js. При объединении сохранить вызов printFront в maps/center.html и привязку крыльца в maps/castle-hill.js.

Проверены check-js.sh, route-check.py, centre-walks.py и city-check.py --facades --osm 108639477. Три линии прохода вверх и вниз, ограждения и 72 м тротуара прошли тесты. Обход 94 806 точек без изменений. Chrome на Apple M4 при ширине 1152 px дал 60 FPS на трёх точках, p95 17,5–18 мс, самый долгий кадр 41,5 мс.

## Леся Курбаса, 5 · 108639479

bobbrandy · bobbrandy/city-audit · центр 0/0

Сверены [фронтон и балкон](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.113577%2C49.795610&panorama%5Bdirection%5D=128%2C25&panorama%5Bfull%5D=true) и [торец у дома № 3](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.113970%2C49.795857&panorama%5Bdirection%5D=146%2C4&panorama%5Bfull%5D=true). В Blender собраны три арочных проёма под навесом, открытые и закрытые балконы, витрины, четыре ступени, поручни и клумбы. [Карточка кафе](https://mesta.com.ua/ua/place/motsart-bila-tserkva-bilotserkivskyi/) подтверждает адрес. Актуального снимка вывески нет. Витрины, размеры, двор и озеленение приблизительные. Пристройка 1058021521 остаётся отдельной.

Запуск tools/kurbasa-five.py с bpy сохраняет models/kurbasa-five-108639479.blend и maps/assets/kurbasaFiveKit.js. При объединении сохранить вызов cityWall перед kurbasaFive в maps/center.html для последовательности окон и привязку крыльца в maps/castle-hill.js.

Проверены check-js.sh, route-check.py, centre-walks.py и city-check.py --facades --osm 108639479. Три линии прохода вверх и вниз, ограждения и 54 м тротуара прошли тесты. После смещения дерева результаты обхода 94 806 точек совпали с предыдущей версией. Chrome на Apple M4 при ширине 1152 px дал около 60 FPS на трёх точках, p95 17,7–18,1 мс.

## Леся Курбаса, 7/1 · 108639481

bobbrandy · bobbrandy/city-audit · центр 0/0

Сверены [угол и подъезд](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.113037%2C49.795188&panorama%5Bdirection%5D=87%2C4&panorama%5Bfull%5D=true), [короткий фасад](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.113367%2C49.795478&panorama%5Bdirection%5D=175%2C4&panorama%5Bfull%5D=true) и [витрина на Преображенской](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.113520%2C49.794832&panorama%5Bdirection%5D=36%2C4&panorama%5Bfull%5D=true). [Проект решения № 949](https://vykonkom.bc-rada.gov.ua/?id=174&p=khronolohiya_zasidan&sp=single) упоминает встроенный магазин по этому адресу. Независимую фотографию фасада ещё ищем. Цвета, двор, размеры и озеленение приблизительные. Вывеска отражает старую панораму.

В Blender собраны оба крыла, угловая крыша, открытые и застеклённые балконы, оконные решётки, водостоки, четыре крыльца с ограждениями. Вылет витрины и лестниц уменьшен для сохранения прохода по оси 1571745910. При объединении веток сохранить cityWall перед kurbasaSeven в maps/center.html и вызов kurbasaSevenSteps в maps/castle-hill.js. Для пересборки models/kurbasa-seven-108639481.blend и maps/assets/kurbasaSevenKit.js запустить tools/kurbasa-seven.py с bpy.

Проверены check-js.sh, route-check.py, centre-walks.py и city-check.py --facades --osm 108639481. Все четыре лестницы, ограждения, витрина и тротуар прошли тесты. Из 734 точек на 1571745910 заблокировано 0. Все 94 806 точек центра дали прежние результаты. Chrome на Apple M4 при ширине 1152 px показал 60 FPS, p95 17,7–18 мс. По кадрам исправлен контраст номера, обувной вывески и таблички «Моцарт» у дома № 5.

## Пристройка между Курбаса, 5 и 7/1 · 1058021521

bobbrandy · bobbrandy/city-audit · центр 0/0

На [уличном ракурсе](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.113367%2C49.795478&panorama%5Bdirection%5D=159%2C4&panorama%5Bfull%5D=true) видны два яруса, широкий нижний проём и деревянная крестовина. На [боковом](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.113218%2C49.795389&panorama%5Bdirection%5D=105%2C4&panorama%5Bfull%5D=true) видны проём наверху и ограждение у дворового прохода. Модель воспроизводит стадию строительства со старой панорамы. Свежего фото нет, задние стены, высоты, ступени и положение ограждения приблизительны.

Пересборка через tools/kurbasa-annex.py с bpy создаёт models/kurbasa-annex-1058021521.blend и maps/assets/kurbasaAnnexKit.js. При объединении сохранить вызов kurbasaAnnex в maps/center.html и привязку двух ступеней в maps/castle-hill.js.

Проверены check-js.sh, route-check.py, centre-walks.py и city-check.py --facades --osm 1058021521. Проход во двор проверен по трём линиям длиной 21 м, ограждение и обе ступени прошли тесты. Обход 94 806 точек дал прежние результаты. Chrome на Apple M4 при ширине 1152 px на трёх точках показал около 60 FPS, p95 17,8–18,1 мс.

## Леся Курбаса, 6 · 223289438

bobbrandy · bobbrandy/city-audit · центр 0/0

На [Курбаса](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.113367%2C49.795478&panorama%5Bdirection%5D=320%2C4&panorama%5Bfull%5D=true) и [в Клубном переулке](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.113021%2C49.795543&panorama%5Bdirection%5D=48%2C4&panorama%5Bfull%5D=true) виден один этаж. [Ещё один ракурс](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.112918%2C49.795614&panorama%5Bdirection%5D=44%2C4&panorama%5Bfull%5D=true) уточняет решётки, входы и козырёк. [Справочник](https://ukraine-streets.openalfa.com/streets/klubnyi-lane-bila-tserkva-kyiv-oblast) подтверждает адрес кафе. Положение вывески оценочное. Современное фото, вид со двора и размеры требуют проверки.

Модель включает оба крыла, скатную кровлю, водостоки, наличники, четыре лестницы, мощение и фонарь. При объединении сохранить вызов cityWall перед kurbasaSix для прежней последовательности окон и регистрацию kurbasaSixSteps в maps/castle-hill.js. Для пересборки models/kurbasa-six-223289438.blend и maps/assets/kurbasaSixKit.js запустить tools/kurbasa-six.py с bpy.

Проверены check-js.sh, route-check.py, centre-walks.py и city-check.py --facades --osm 223289438. Проверены старый маршрут, четыре лестницы, ограждения, фонарь и 25 м вдоль каждой стороны. Обход 94 806 точек дал прежние результаты. Chrome на Apple M4 при ширине 1152 px на трёх точках показал около 60 FPS, p95 17,4–17,6 мс.

## Клубный переулок, 3 · 288092137

bobbrandy · bobbrandy/city-audit · центр 0/0

На [панораме у входа](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.112781%2C49.795708&panorama%5Bdirection%5D=25%2C4&panorama%5Bfull%5D=true) видны застеклённая веранда, металлический навес и высокий цоколь. [С другого конца](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.112596%2C49.795835&panorama%5Bdirection%5D=51%2C4&panorama%5Bfull%5D=true) видны кирпичная стена, решётки и карниз. [Справочник](https://guide.in.ua/kyiv/flowers-у-білій-церкві) подтверждает адрес мастерской. Независимой фотографии фасада пока нет. Размеры, двор и посадки приблизительные.

Пересборка через tools/club-three.py с bpy создаёт models/club-three-288092137.blend и maps/assets/clubThreeKit.js. При объединении сохранить вызов clubThree в maps/center.html и привязку семи ступеней и площадки в maps/castle-hill.js.

Проверены check-js.sh, route-check.py, centre-walks.py и city-check.py --facades --osm 288092137. Подъём и спуск по трём линиям, ограждения, граница веранды и 24 м тротуара прошли тесты. Обход 94 806 точек дал прежние результаты. Chrome на Apple M4 при ширине 1152 px на трёх точках показал около 60 FPS, p95 17,9–18,4 мс.

## Театр имени Саксаганского · Клубный переулок, 1 · 108637774

bobbrandy · bobbrandy/city-audit · центр 0/0

[Вид со стороны площади](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.111962%2C49.796273&panorama%5Bdirection%5D=94%2C4&panorama%5Bfull%5D=true), [окна и служебная дверь](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.112456%2C49.795932&panorama%5Bdirection%5D=32%2C4&panorama%5Bfull%5D=true) и [фото SkyBooking](https://skybooking.ua/storage/files/Cities/Europe/Bila-Tserkva/teatr-belaya-tserkov.jpg) подтверждают положение стеклянного вестибюля на длинном фасаде, цвет рам и боковой подход. В Blender собраны зал, сценическая часть, вестибюль, две лестницы, пандус, афиши, скамьи, фонари и кашпо. Надпись оставлена для узнаваемости в игре. Двор, высоты и размеры подходов оценочные. Для свободного прохода перед лестницами скорректирована ось переулка при сохранении узлов перекрёстков.

Для пересборки models/saksahansky-108637774.blend и maps/assets/saksahanskyKit.js запустить tools/saksahansky.py с bpy. При объединении веток сохранить привязку theatreGround в maps/castle-hill.js, участок Клубного переулка в maps/center.html и вызов theatre из maps/theatre.js.

Проверены check-js.sh, route-check.py, centre-walks.py и city-check.py --facades --osm 108637774. Обе лестницы и пандус пройдены в двух направлениях, проверены площадки у дверей и 25 м вдоль вестибюля. На 94 806 точках пешеходных маршрутов центра результаты прежние. Chrome на Apple M4 при ширине 1152 px на трёх точках показал около 60 FPS, p95 17,5–17,8 мс.

## Общежитие № 2 · Клубный переулок, 2/35 · 108637779

bobbrandy · bobbrandy/city-audit · центр 0/0

В реестре номер 32 исправлен на 2/35 по [странице БНАУ](https://btnau.edu.ua/g2/). Исходные данные OSM сохранены. [Верх фасада](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.111962%2C49.796273&panorama%5Bdirection%5D=251%2C25&panorama%5Bfull%5D=true), [цоколь](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.111962%2C49.796273&panorama%5Bdirection%5D=225%2C4&panorama%5Bfull%5D=true) и [торец](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.112264%2C49.796065&panorama%5Bdirection%5D=246%2C4&panorama%5Bfull%5D=true) показывают три этажа, кирпичную кладку, балконы над двумя входами и двускатный козырёк. Независимое фото фасада пока не найдено. Двор, размеры и озеленение оценочные.

Пересборка через tools/club-dorm.py с bpy создаёт models/club-dorm-108637779.blend и maps/assets/clubDormKit.js. При объединении сохранить вызов cityWall перед clubDorm для прежней последовательности окон и привязку крылец к dormTwoSteps в maps/castle-hill.js.

Проверены check-js.sh, route-check.py, centre-walks.py и city-check.py --facades --osm 108637779. Обе лестницы пройдены в двух направлениях, проверены боковые ограничители и тротуары. На 94 806 точках пешеходных маршрутов центра результаты прежние. Chrome на Apple M4 при ширине 1152 px на трёх точках показал около 60 FPS, p95 17,6–18 мс.

## Героев Небесной Сотни, 31/2 · 288092138

bobbrandy · bobbrandy/city-audit · центр 0/0

На [прямом ракурсе](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.112153%2C49.796811&panorama%5Bdirection%5D=150%2C4&panorama%5Bfull%5D=true) видны низкие окна цоколя с решётками и тёмный навес. [Вид на угол](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.112362%2C49.796924&panorama%5Bdirection%5D=178%2C4&panorama%5Bfull%5D=true) и [другой конец фасада](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.111932%2C49.796723&panorama%5Bdirection%5D=107%2C4&panorama%5Bfull%5D=true) уточняют голубой участок, фронтоны и кровлю. Независимой фотографии не найдено. Боковая дверь, двор, размеры и озеленение оценочные.

Пересборка через tools/sotni-31.py с bpy создаёт models/sotni-31-288092138.blend и maps/assets/sotni31Kit.js. При объединении сохранить вызов sotni31 в maps/center.html и высоты в maps/scale.js. Там же исправлена высота верхних этажей общежития № 2 для согласования с экспортом Blender.

Проверены check-js.sh, route-check.py, centre-walks.py и city-check.py --facades --osm 288092138. Проверены подходы к двум дверям, опоры навеса и 29 м тротуара. На 94 806 точках пешеходных маршрутов центра результаты прежние. Chrome на Apple M4 при ширине 1152 px на трёх точках показал около 60 FPS, p95 17,4–17,9 мс.

## Героев Небесной Сотни, 29/1 · 223287531

bobbrandy · bobbrandy/city-audit · центр 0/0

По [виду с улицы](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.112561%2C49.797045&panorama%5Bdirection%5D=140%2C4&panorama%5Bfull%5D=true) и [с угла](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.112362%2C49.796924&panorama%5Bdirection%5D=100%2C4&panorama%5Bfull%5D=true) собраны синие и белые панели, оконные решётки, навес, ступени и мощение. [Страница магазина](https://bazaelectriki.prom.ua/ua/contacts) подтверждает адрес. Задний фасад и участок требуют проверки, независимого фото нет.

Для пересборки models/sotni-29-223287531.blend и maps/assets/sotni29Kit.js запустить tools/sotni-29.py с bpy. При слиянии сохранить подключение в maps/center.html и обработку входа в maps/club-lane.js. Проверены check-js.sh, route-check.py, centre-walks.py и city-check.py --facades --osm 223287531. Три точки дали 59,99–60,01 FPS при ширине 1152 пикселя.

## Героев Небесной Сотни, 54 · 288154266

bobbrandy · bobbrandy/city-audit · центр 0/0

На [панораме с противоположной стороны](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.112362%2C49.796924&panorama%5Bdirection%5D=345%2C4&panorama%5Bfull%5D=true) виден одноэтажный дом с фигурным карнизом, белыми наличниками, тёмным цоколем и фронтоном над входом. [Клиника Святой Моники](https://www.medmonica.com/our-centers) указывает адрес 54/6. Старая вывеска магазина убрана до уточнения. Боковые стены, задний фасад и число проёмов остаются оценочными.

Для пересборки models/sotni-54-288154266.blend и maps/assets/sotni54Kit.js запустить tools/sotni-54.py с bpy. При слиянии сохранить отдельный вызов в maps/center.html и положение деревьев в maps/club-lane.js. Перенос деревьев и лунок на 1,1 м к дому устранил 16 сближений на пути 500530019. Проверки через tools/check-js.sh, route-check.py, centre-walks.py и city-check.py --facades --osm 288154266.

## Героев Небесной Сотни, 56 и 58 · 288204932 и 288154265

bobbrandy · bobbrandy/city-audit · центр 0/0

[№56 на панораме](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.112153%2C49.796811&panorama%5Bdirection%5D=345%2C4&panorama%5Bfull%5D=true) имеет двускатную крышу, смещённую дверь, светлые колонны и витрину с переплётом. Добавлены мощение, урна, решётчатая калитка и сплошной забор у №54. [Карточка магазина](https://list.in.ua/%D0%9F%D1%80%D0%BE%D0%B4%D1%83%D0%BA%D1%82%D0%BE%D0%B2%D1%96-%D0%BC%D0%B0%D0%B3%D0%B0%D0%B7%D0%B8%D0%BD%D0%B8/517520/%D0%9C%27%D1%8F%D1%81%D0%BD%D0%B0-%D0%9A%D1%80%D0%B0%D1%97%D0%BD%D0%B0-%D0%91%D1%96%D0%BB%D0%B0-%D0%A6%D0%B5%D1%80%D0%BA%D0%B2%D0%B0) подтверждает адрес.

[№58 на панораме](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.111932%2C49.796723&panorama%5Bdirection%5D=320%2C4&panorama%5Bfull%5D=true) имеет светлый фасад с тёмными наличниками, длинный навес и центральное крыльцо с деревянными перилами. У входа добавлены посадки и два дерева. [Пункт выдачи](https://delengine.com/uk/bila-tserkva-10476/novaposhta/129723) подтверждает почтомат №39974 у магазина. Его положение приблизительное. Для обоих домов остаются неподтверждёнными задние фасады, дворы и современное оформление витрин.

Для пересборки запустить tools/sotni-shops.py с bpy по отдельности с аргументами 56 и 58. При объединении сохранить оба подключения в maps/center.html, обработку ступеней в maps/castle-hill.js и коллизии в maps/club-lane.js. Проверки через check-js.sh, route-check.py, centre-walks.py и city-check.py --facades --osm 288204932,288154265.

## Героев Небесной Сотни, 50 и 52 · 288204933 и 288154267

bobbrandy · bobbrandy/city-audit · центр 0/0

[Вид на №50](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.112970%2C49.797296&panorama%5Bdirection%5D=320%2C4&panorama%5Bfull%5D=true) показывает второй этаж под синей двускатной крышей, треугольное остекление и округлое крыльцо с перилами. [Справочник парикмахерских](https://dovidka.city/bila-tserkva/perukarni/) подтверждает адрес. У [№52](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.112761%2C49.797166&panorama%5Bdirection%5D=4.683020%2C4&panorama%5Bfull%5D=true) восстановлены белая стена с кирпичной вставкой, две пристройки, зелёная ограда и киоск. [Карточка организации](https://asbek.com.ua/kompaniia/519938-mahazyn-helevykh-kulok-vitold-studio/) указывает на другой бизнес по этому адресу. Старую рекламу не переносили. Дворы, боковые фасады и современный вид витрин требуют дополнительных фото.

Для пересборки запустить tools/sotni-crossing.py с bpy по отдельности с аргументами 50 и 52. При объединении сохранить подключения в maps/center.html, этажность в maps/district.js, высоты в maps/scale.js и обработку ступеней в maps/castle-hill.js. Проверки через check-js.sh, route-check.py, centre-walks.py и city-check.py --facades --osm 288154267,288204933.

## Героев Небесной Сотни, 62, 64 и 66

bobbrandy · bobbrandy/city-audit · центр 0/0

У [№62](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.110914%2C49.796584&panorama%5Bdirection%5D=355%2C4&panorama%5Bfull%5D=true) восстановлены жёлтый фасад с решётками и боковой вход со стороны улицы. У [№64](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.110664%2C49.796562&panorama%5Bdirection%5D=355%2C4&panorama%5Bfull%5D=true) деревянный фронтон, навес, зелёный штакетник и дорожка к двери. У [№66](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.110391%2C49.796538&panorama%5Bdirection%5D=32.67%2C4&panorama%5Bfull%5D=true) кирпичный фасад, ограда и деревья. Положение проёмов №66 оценено по видимым участкам стены. Независимые фото фасадов не найдены, дворы и современное состояние требуют сверки.

Для пересборки трёх отдельных файлов запустить tools/sotni-west.py с bpy по очереди с аргументами 62, 64 и 66. При слиянии сохранить вызов sotniWest в maps/center.html и исключение из шаблонов maps/east-houses.js и maps/club-lane.js. Проверить через check-js.sh, route-check.py, centre-walks.py и city-check.py --facades --osm 288204931,288204929,288204928.

Все три входа включены в yardApproaches. Проверены 11 подходов без препятствий и девять ракурсов в Chrome при ширине 1152 пикселя, 59,98–60,01 FPS.

## Героев Небесной Сотни, 68/8 · 108637079

bobbrandy · bobbrandy/city-audit · центр 0/0

В реестре OSM дом №68. [Панорама главного фасада](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.110143%2C49.796515&panorama%5Bdirection%5D=355%2C4&panorama%5Bfull%5D=true) и [объявление](https://www.olx.ua/d/obyavlenie/termnovo-prodatsya-nezhitlova-dvopoverhova-budvlya-v-m-bla-tserkva-IDVsWts.html?reason=hp%7Cpromoted) дают адрес 68/8. Сохранены круглое окно, три оконные оси с каждой стороны и арочный фриз. На [западной стене](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.109873%2C49.796664&panorama%5Bdirection%5D=68.414507%2C21.798576&panorama%5Bfull%5D=true) второй фигурный фронтон и парные окна. На [северной стороне](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.109851%2C49.797002&panorama%5Bdirection%5D=156.459061%2C4&panorama%5Bfull%5D=true) видны балкон, две колонны, вход и пристройка с четырьмя окнами. Восточный фасад, глубина пристройки и параметры ступеней оценочные. Независимую фотографию проверить не удалось.

Для пересборки models/sotni-68-108637079.blend и maps/assets/sotni68Kit.js запустить tools/sotni-68.py с bpy. При слиянии сохранить подключение в maps/center.html и регистрацию двух лестниц в maps/boulevard.js. Проверки через check-js.sh, route-check.py, centre-walks.py и city-check.py --facades --osm 108637079.

## Героев 72-й Бригады · 288204930 и 287906999

bobbrandy · bobbrandy/city-audit · центр 0/0

[Вид со стороны улицы](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.109851%2C49.797002&panorama%5Bdirection%5D=122.951009%2C4&panorama%5Bfull%5D=true) подтверждает три этажа у здания между банком и №68/8. Рабочий номер 8 взят из OSM. У [городского совета](https://bc-rada.gov.ua/uk/5527) в перечне есть 8/68 и 8-А, адрес отдельного здания №8 требует уточнения. [Панорама банка](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.109840%2C49.797171&panorama%5Bdirection%5D=105%2C4&panorama%5Bfull%5D=true) и [карточка отделения](https://minfin.com.ua/ua/company/pumb/branches/27551/) подтверждают расположение ПУМБ. Дворы и скрытые фасады оценочные.

[Три арки остановки](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.109840%2C49.797171&panorama%5Bdirection%5D=144.338310%2C4&panorama%5Bfull%5D=true) и скамьи помещены в сцену №8-А. Центр навеса смещён от точки остановки OSM примерно на 13 м вдоль улицы по видимому положению между домами. Координаты приблизительные. Проверены подходы к обоим входам, свободный проход вдоль скамей и столкновения с опорами.

Устранено смещение крыши №68/8 из-за повторного использования переменной угла для лепнины. Проверка check_eaves сравнивает углы стен и кровли с допуском 5 см. Семь экспортов улицы Героев Небесной Сотни пересобраны в отдельном каталоге и сверены побайтно.

Запустить tools/brigade-eight.py с bpy по отдельности с аргументами 8 и 8a. При слиянии сохранить подключение в maps/center.html и регистрацию двух лестниц в maps/boulevard.js. Проверки через check-js.sh, route-check.py, centre-walks.py и city-check.py --facades --osm 288204930,287906999,108637079.

## Перекрёсток Героев Небесной Сотни и Героев 72-й Бригады

bobbrandy · bobbrandy/city-audit · центр 0/0

На [№70/25](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.109862%2C49.796835&panorama%5Bdirection%5D=270%2C4&panorama%5Bfull%5D=true) магазин занимает два пролёта. Восстановлены жилые окна, карниз, трубы, [южный тамбур](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.109387%2C49.796469&panorama%5Bdirection%5D=50.72%2C4&panorama%5Bfull%5D=true) и полосы кустарника. У [№27](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.109840%2C49.797171&panorama%5Bdirection%5D=270%2C4&panorama%5Bfull%5D=true) два портика и тёмная ограда. У [№27-А](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.109828%2C49.797348&panorama%5Bdirection%5D=270%2C4&panorama%5Bfull%5D=true) синяя крыша и белая ограда с разрывом перед крыльцом. Деревья используют общие модели игры.

Панорамы архивные, год отдельных кадров не подтверждён. Независимые фотографии именно этих фасадов пока не найдены. Задние стены, дворы, высоты, кровли и посадки оценочные. Геометрия крылец адаптирована к игровому рельефу. Все три объекта остаются на проверке.

Для пересборки запустить tools/brigade-row.py через Python с bpy по очереди с аргументами 70, 27 и 27a. Сцены models/brigade-*.blend и экспорты maps/assets/row*Kit.js связаны через maps/center.html, district.js и boulevard.js. При слиянии сохранить обход прежней генерации в city.js и mudroho.js, высоты в scale.js и адреса в tools/city-inventory.py. Проверки через sh tools/check-js.sh, tools/route-check.py, tools/centre-walks.py и tools/city-check.py --facades --osm 284135121,284139288,284139289. Координаты и результаты хранятся в survey/facade-views.csv и survey/facade-performance.csv.

## Героев Небесной Сотни, 72 · 284135116

bobbrandy · bobbrandy/city-audit · центр 0/0

[Вид с востока](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.109387%2C49.796469&panorama%5Bdirection%5D=300%2C4&panorama%5Bfull%5D=true) и [со стороны переулка](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.108844%2C49.796456&panorama%5Bdirection%5D=79.724206%2C4&panorama%5Bfull%5D=true) показывают одноэтажное здание с бордовой кровлей, светлыми стенами, решётками и оградой на кирпичных столбах. Надпись на синем щите не читается. Год кадров не подтверждён. Двор, тыльная стена и размеры оценочные. Для приёмки нужны независимые фото и сверка границ участка.

Исходник models/sotni-72-284135116.blend и maps/assets/sotni72Kit.js пересобираются запуском tools/sotni72.py с bpy. В maps/center.html, district.js, city.js и scale.js выделена отдельная модель. При слиянии сохранить регистрацию ступени и ограды в boulevard.js. Проверить через sh tools/check-js.sh, tools/route-check.py, tools/centre-walks.py и tools/city-check.py --facades --osm 284135116. Источник зарегистрирован в tools/city-inventory.py и survey, три ракурса замера записаны в facade-views.csv.

В Chrome на M4 при ширине 1152 пикселей получено 59,98–60,00 FPS. Три линии прохода к двери и четыре точки у ограды прошли проверку. По 94 806 пробам пешеходных путей изменений нет.

## Гетманская, 8 и угловой дом на Героев Небесной Сотни

bobbrandy · bobbrandy/city-audit · центр 0/0

У [№8](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.108089%2C49.796637&panorama%5Bdirection%5D=44%2C4&panorama%5Bfull%5D=true) смоделированы мансарда с парным окном, низкое крыло гаража, рольставни и красные секции между каменными столбами. У [углового дома](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.108320%2C49.796462&panorama%5Bdirection%5D=87.804878%2C4&panorama%5Bfull%5D=true) видны светлая обшивка, кирпич, две трубы и зелёное ограждение. [Вид с переулка](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.108844%2C49.796456&panorama%5Bdirection%5D=300%2C4&panorama%5Bfull%5D=true) показывает глухой серый забор. В OSM дом обозначен №74, на панораме рядом есть метка 6. Адрес оставлен по OSM до уточнения.

Год панорам и независимые фотографии не подтверждены. Задние стены, вход углового дома, глубина участков и высоты оценочные. Постройки дальше по переулку закрыты домом №72 и деревьями. Переход на панораму у 284135120 вернул точку на перекрёстке. С этих кадров нельзя подтвердить детали 284135118, 284135119 и 284135120.

Пересборка через tools/hetman-corner.py с bpy по очереди для 284255046 и 284255050. Исходники models/sotni74-284255046.blend и models/hetman8-284255050.blend, экспорты в maps/assets. При слиянии сохранить ранний вызов в maps/center.html и district.js перед eastHouse, регистрацию в scale.js и границы в boulevard.js. Реестр обновляется через tools/city-inventory.py и survey. Проверки через sh tools/check-js.sh, tools/route-check.py, tools/centre-walks.py и tools/city-check.py --facades --osm 284255046,284255050.

После расширения калитки №8 проверены по 11 линий подхода к обоим входам, столкновения с оградами и 284 пешеходных маршрута. На M4 при ширине 1152 пикселей в шести точках получено 59,97–60,02 FPS.

## Гетманская, 10 и 14

bobbrandy · bobbrandy/city-audit · центр 0/0

На [панораме №10](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.107787%2C49.796871&panorama%5Bdirection%5D=43%2C4&panorama%5Bfull%5D=true) видны сдвоенные окна, треугольный фронтон и деревянный штакетник. Убраны прежние балконы и подъезд со стороны улицы. [Северный торец](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.107413%2C49.797188&panorama%5Bdirection%5D=110.253984%2C4&panorama%5Bfull%5D=true) имеет закрытый проём. [Объявление АСНУ](https://zp.asnu.net/objects/83704/) подтверждает два этажа и кирпичные стены. Дворовый вход размещён предположительно.

У [№14](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.107413%2C49.797188&panorama%5Bdirection%5D=59%2C4&panorama%5Bfull%5D=true) добавлены второй этаж, светлый узор на серой штукатурке, боковой вход и кусты. [Вид с юга](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.107787%2C49.796871&panorama%5Bdirection%5D=346.851087%2C4&panorama%5Bfull%5D=true) помогает проверить двускатную крышу. Положение входа и размеры орнамента приблизительные. Год съёмки панорам и независимые фотографии фасадов пока не подтверждены. Скрытые дворы и №12 остаются на сверке.

Пересборка через tools/hetman-north.py с bpy по очереди для 284255048 и 284255054. Исходники models/hetman10-284255048.blend и models/hetman14-284255054.blend. Экспорты в maps/assets. При слиянии сохранить ранний вызов в maps/center.html и district.js, высоты в scale.js, регистрацию подхода №14 в boulevard.js и обход прежней генерации в city.js, mudroho.js и east-houses.js. Реестр обновлён в tools/city-inventory.py и survey. Проверки через sh tools/check-js.sh, tools/route-check.py, tools/centre-walks.py и tools/city-check.py --facades --osm 284255048,284255054.

Штакетник сдвинут к дому после обнаружения 16 заблокированных проб на way/500530017. Повторный обход 94 806 точек совпал с исходным. Проверены 57 западных подходов, включая новую дорожку №14. В Chrome на M4 при ширине 1152 пикселей получено 59,97–60,00 FPS в шести точках.

## Гетманская, 7, 9 и 11

bobbrandy · bobbrandy/city-audit · центр 0/0

На [углу у №7](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.107787%2C49.796871&panorama%5Bdirection%5D=277.595814%2C4&panorama%5Bfull%5D=true) видны красные ворота со стороны переулка, серые секции ограды, белые столбы и слуховое окно. Рядом есть метка 2, поэтому привязка к №7 по OSM предварительная. У [№9](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.107413%2C49.797188&panorama%5Bdirection%5D=233%2C4&panorama%5Bfull%5D=true) показаны синие рамы, деревянный штакетник и [серая часть фасада](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.107413%2C49.797188&panorama%5Bdirection%5D=181%2C4&panorama%5Bfull%5D=true). Для [№11](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.107413%2C49.797188&panorama%5Bdirection%5D=293.809309%2C4&panorama%5Bfull%5D=true) уточнены ограда с кирпичными опорами, решётки, зелёная крыша и [вход под двускатным козырьком](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.106992%2C49.797538&panorama%5Bdirection%5D=169.873968%2C4&panorama%5Bfull%5D=true). Год кадров не подтверждён. Независимые фотографии этих домов не найдены. Границы, высоты и дворовые фасады оценочные.

Пересборка через tools/hetman-odd.py с bpy по очереди для 284275894, 284275892 и 284275893. Сцены models/hetman7-284275894.blend, models/hetman9-284275892.blend и models/hetman11-284275893.blend экспортируются в maps/assets. При слиянии сохранить вызов в maps/center.html и district.js, высоты в scale.js, регистрацию трёх дорожек в boulevard.js и исходные индексы сторон в east-houses.js. Реестр обновлён в tools/city-inventory.py и survey. Проверки через sh tools/check-js.sh, tools/route-check.py, tools/centre-walks.py и tools/city-check.py --facades --osm 284275894,284275892,284275893.

Проверены проходы к трём дверям, коллизии девяти секций и 94 806 точек на 284 пешеходных маршрутах. Результат обхода совпал с предыдущей версией. Chrome на M4 при ширине 1152 пикселей показал 59,99–60,04 FPS в девяти точках.

## Гетманская, 13, 16 и 18 у границы сектора

bobbrandy · bobbrandy/city-audit · центр 0/0

У [№13](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.106992%2C49.797538&panorama%5Bdirection%5D=248%2C4&panorama%5Bfull%5D=true) уличная сторона перенесена с короткой дворовой стены на северо-восточный фасад. Добавлены светлая кладка, живая изгородь и синие ворота. У [№16](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.107413%2C49.797188&panorama%5Bdirection%5D=19.780146%2C4&panorama%5Bfull%5D=true) изменены фронтон и скаты, добавлена зелёная решётка с лозой. На [северном ракурсе](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.106992%2C49.797538&panorama%5Bdirection%5D=118%2C4&panorama%5Bfull%5D=true) виден гараж с серыми створками. Положение гаража на участке №18 предварительное, на панораме с юга рядом видна метка 20. Точные границы участков, дворовые фасады, высоты и места входов не установлены. Независимые фотографии и год панорам пока не подтверждены.

Исходники models/hetman13-284275891.blend, models/hetman16-431573713.blend и models/hetman18-284255056.blend пересобираются через tools/hetman-edge.py с bpy по очереди для 284275891, 431573713 и 284255056. Экспорты в maps/assets. При слиянии сохранить вызов в maps/center.html и district.js, высоты в scale.js, сторону №13 в east-houses.js и коллизии в boulevard.js. Реестры в tools/city-inventory.py и survey. Проверки через sh tools/check-js.sh, tools/route-check.py, tools/centre-walks.py и tools/city-check.py --facades --osm 431573713,284255056,284275891.

Проверены проходы к трём входам, коллизии оград, гараж и проход вдоль его створок. Результат обхода 94 806 точек на 284 маршрутах совпал с предыдущей версией. Chrome на M4 при ширине 1152 пикселей показал 59,98–60,01 FPS в девяти точках.

## Героев Небесной Сотни, 47 · угол Гетманской

bobbrandy · bobbrandy/city-audit · центр 0/0

На месте прежней двухэтажной модели собран одноэтажный дом по трём ракурсам. Видны [кирпичная стена с застеклённой верандой](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.108089%2C49.796637&panorama%5Bdirection%5D=218%2C4&panorama%5Bfull%5D=true), [обшитая сайдингом половина](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.108089%2C49.796637&panorama%5Bdirection%5D=292.133862%2C4&panorama%5Bfull%5D=true) и [стык штакетника и бетонного забора](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.108320%2C49.796462&panorama%5Bdirection%5D=282%2C4&panorama%5Bfull%5D=true). В реестре сохранён №47 по OSM. На панораме рядом видна метка 5. Привязка, год съёмки и нынешняя этажность требуют проверки. Независимая фотография не найдена. Тыльная сторона, границы участка и высоты оценочные.

Пересборка через tools/sotni47.py с bpy. Сцена models/sotni47-284275895.blend и экспорт maps/assets/sotni47Kit.js. При слиянии сохранить регистрацию в maps/center.html и district.js, высоту в scale.js, обработку старого числа этажей для последовательности случайных чисел в city.js, исключение из типовой отделки в mudroho.js и коллизии в boulevard.js. Реестры в tools/city-inventory.py и survey. Проверки через sh tools/check-js.sh, tools/route-check.py, tools/centre-walks.py и tools/city-check.py --facades --osm 284275895.

Проверены оба входа, столкновения с верандой и четырьмя участками ограды и проход вдоль 33 метров фасада. Обход 94 806 точек на 284 маршрутах совпал с предыдущей версией. Chrome на M4 при ширине 1152 пикселей показал 60,00–60,01 FPS в трёх точках.

## Академиков Гродзинских, 3 и 8

bobbrandy · bobbrandy/city-audit · центр 0/0

У № 3 сверены [левое крыло](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.107146%2C49.796640&panorama%5Bdirection%5D=149%2C4&panorama%5Bfull%5D=true) и [вход с лестничным окном](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.107146%2C49.796640&panorama%5Bdirection%5D=199.240348%2C4&panorama%5Bfull%5D=true). В каждом крыле пять осей окон. [Перечень ЖЭК](https://bczhek1.com.ua/perelik-neobhidnyh-kapitalnyh-robit-po-budynkah/) подтверждает адрес. У [дома напротив](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.107146%2C49.796640&panorama%5Bdirection%5D=322.693645%2C4&panorama%5Bfull%5D=true) видны красные стены, белый карниз, светлая пристройка и зелёный штакетник. Привязка к № 8 по контуру, положение двери и калитки примерные. Год съёмки не подтверждён. Для обоих домов нужны независимые фото, уточнение высот, дворов, торцов и посадок. Метка № 5 попадает на правое крыло № 3, поэтому отдельный контур № 5 оставлен на проверке.

Пересборка через tools/hrodzynsky.py с bpy по ID 284464250 и 284275897. Исходники models/gro*.blend, экспорт maps/assets/gro*Kit.js. При слиянии сохранить подключение в maps/center.html, выбор фасада в district.js, высоты в scale.js и коллизии в boulevard.js. Реестры в tools/city-inventory.py и survey.

Пройдены sh tools/check-js.sh и tools/route-check.py, включая проход через обе ограды и проверку ступеней. tools/centre-walks.py дал прежний результат по 94 806 точкам на 284 путях. В шести точках tools/city-check.py --facades --osm 284464250,284275897 показал 59,98–60,03 FPS в Chrome на M4 при ширине 1152 пикселей.

## Академиков Гродзинских, 5 и 12/1 · перекрёсток

bobbrandy · bobbrandy/city-audit · центр 0/0

[Вид с перекрёстка](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.106579%2C49.796392&panorama%5Bdirection%5D=111.298490%2C4&panorama%5Bfull%5D=true) уточняет привязку № 5 из предыдущей записи. Это отдельный одноэтажный дом с четырьмя окнами и арочным декором. [Гараж между № 5 и № 7](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.106579%2C49.796392&panorama%5Bdirection%5D=150%2C4&panorama%5Bfull%5D=true) входит в сцену участка № 5 без отдельного зачёта. Принадлежность участка неизвестна. [На углу напротив](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.106579%2C49.796392&panorama%5Bdirection%5D=312.077941%2C4&panorama%5Bfull%5D=true) видны светлые стены, зелёная крыша и штакетник с кирпичными опорами. На панораме метка 12, в OSM 12/1. Положение калиток, боковые и дворовые стены, размеры гаража и размещение дверей оценочные. Независимые снимки, год панорамы и расположение насаждений требуют проверки.

Пересборка через tools/hrodzynsky-cottages.py с bpy по ID 284464251 и 284291884. Сцены models/gro5-284464251.blend и models/gro12-284291884.blend. При слиянии сохранить загрузку gro5Kit и gro12Kit в maps/center.html, обработчики в district.js и boulevard.js, высоты в scale.js, привязки в tools/city-inventory.py и survey.

Пройдены sh tools/check-js.sh, tools/route-check.py и tools/centre-walks.py. После смещения гаража и ограды проверены проход вдоль гаража и три траектории у каждой двери. Результат по 94 806 точкам на 284 путях не изменился. В шести точках tools/city-check.py --facades --osm 284464251,284291884 показал 60 FPS в Chrome на M4 при ширине 1152 пикселей.

## Академиков Гродзинских, 7 и 9

bobbrandy · bobbrandy/city-audit · центр 0/0

На [виде от гаража](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.106579%2C49.796392&panorama%5Bdirection%5D=198.514798%2C4&panorama%5Bfull%5D=true) у светлого дома видны ступенчатое остекление, арочный вход, встроенные ворота и тёмная металлическая ограда. Высота изменена с одного до двух этажей. Дальше [с другого перекрёстка](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.106066%2C49.796137&panorama%5Bdirection%5D=101.918483%2C4&panorama%5Bfull%5D=true) видна зелёная ограда и примыкание светлой пристройки к [одноэтажной кирпичной части](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.106066%2C49.796137&panorama%5Bdirection%5D=143%2C4&panorama%5Bfull%5D=true). Вдоль сетки добавлены посадки. Разделение на адреса 7 и 9 принято по контурам OSM. Подписи панорамы смещены относительно контуров. Границы секций, открытая мансарда между домами, окна со двора, размещение входа № 9 и высоты требуют уточнения. Независимые фото и год съёмки не подтверждены.

Исходники models/gro7-284464253.blend и models/gro9-284464254.blend. Пересборка через tools/hrodzynsky-row.py с bpy по ID. Проверка при экспорте исключает разворот корпуса на улицу, обнаруженный при сравнении игровых кадров. При слиянии сохранить загрузку gro7Kit и gro9Kit в maps/center.html, этажность в district.js и scale.js, обработчик groRow в boulevard.js, привязки в tools/city-inventory.py и survey.

Пройдены sh tools/check-js.sh и tools/route-check.py. Проверены подходы к входам, ограды, пристройка и проезд перед воротами. После добавления кустов tools/centre-walks.py дал прежний результат по 94 806 точкам на 284 путях. В шести точках tools/city-check.py --facades --osm 284464253,284464254 показал 59,98–60,01 FPS в Chrome на M4 при ширине 1152 пикселей.

## Академиков Гродзинских, 11 и 14/2

bobbrandy · bobbrandy/city-audit · центр 0/0

У [углового дома](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.106066%2C49.796137&panorama%5Bdirection%5D=32.157284%2C4&panorama%5Bfull%5D=true) по двум ракурсам восстановлены ломаные скаты, торец из блоков, пятисекционное остекление и деревянная ограда. [Вид с улицы](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.105950%2C49.796080&panorama%5Bdirection%5D=51.696730%2C4&panorama%5Bfull%5D=true) показывает красноватую боковую стену. Расположение двух ворот и входа на ней предположительное. В OSM указан № 14/2, на панораме № 14. У [дома № 11](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.105950%2C49.796080&panorama%5Bdirection%5D=182.409442%2C4&panorama%5Bfull%5D=true) видны тёмная крыша с трубой, навес, зелёное ограждение и дерево. Дворы, расположение входов, граница с № 9, год съёмки и независимые фото требуют проверки.

Сцены models/gro11-284464255.blend и models/gro14-284291885.blend собираются через tools/hrodzynsky-bend.py с bpy по ID. При слиянии сохранить gro11Kit и gro14Kit в maps/center.html, обработчики в district.js, boulevard.js и scale.js, мощение и дерево в west-bank.js, привязки в tools/city-inventory.py и survey.

Пройдены sh tools/check-js.sh и tools/route-check.py, включая проходы у двух дверей, вдоль оград и проверку опоры навеса. tools/centre-walks.py дал прежний результат по 94 806 точкам на 284 путях. В шести точках tools/city-check.py --facades --osm 284291885,284464255 показал 59,99–60,02 FPS в Chrome на M4 при ширине 1152 пикселей.

## Академиков Гродзинских, 16/1 и 18

bobbrandy · bobbrandy/city-audit · центр 0/0

У [углового участка](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.105950%2C49.796080&panorama%5Bdirection%5D=317.068664%2C4&panorama%5Bfull%5D=true) видны красная кладка, ограда из досок и густые посадки. [Постройка с ломаной крышей](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.105950%2C49.796080&panorama%5Bdirection%5D=276.004803%2C4&panorama%5Bfull%5D=true) в промежутке между контурами включена в участок 16/1 без отдельного зачёта. У [соседнего дома](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.105410%2C49.795781&panorama%5Bdirection%5D=32.411381%2C4&panorama%5Bfull%5D=true) восстановлены красная двускатная крыша, светлый фронтон, узорная ограда и [два гаражных въезда](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.105410%2C49.795781&panorama%5Bdirection%5D=324%2C4&panorama%5Bfull%5D=true). На панораме видны метки 5 и 18, привязка к № 18 по контуру предварительная. Размеры дополнительных построек, их принадлежность, дворы, входы, год съёмки и независимые фото требуют проверки.

Сцены models/gro16-284303712.blend и models/gro18-284303749.blend собираются через tools/hrodzynsky-west.py с bpy по ID. При слиянии сохранить gro16Kit и gro18Kit в maps/center.html, обработчики в district.js, boulevard.js и scale.js, мощение в west-bank.js, привязки в tools/city-inventory.py и survey.

Пройдены sh tools/check-js.sh, tools/route-check.py и tools/centre-walks.py. Проверены подходы к входам, ограды, проходы перед гаражами и мансардой. После упрощения швов кладки объём двух скриптов сократился с 1 081 818 до 641 484 байт, число треугольников с 37 838 до 18 638. Повторный замер tools/city-check.py --facades --osm 284303712,284303749 в шести точках показал 59,97–60,03 FPS в Chrome на M4 при ширине 1152 пикселей.

## Академиков Гродзинских, 10/2 · угол переулка

bobbrandy · bobbrandy/city-audit · центр 0/0

На [виде от перекрёстка](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.106579%2C49.796392&panorama%5Bdirection%5D=18.978160%2C4&panorama%5Bfull%5D=true) виден двухэтажный кирпичный дом с ромбами на фронтоне и низкая светлая постройка. [Со стороны № 8](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.107146%2C49.796640&panorama%5Bdirection%5D=263%2C4&panorama%5Bfull%5D=true) просматриваются обшитый выступ второго этажа, зелёная ограда и калитка. Планировка входа за прицепом, назначение и принадлежность пристройки, размеры, дворовые окна и посадки оценочные. Независимую фотографию и год съёмки установить не удалось.

Модель models/gro10-284275898.blend и maps/assets/gro10Kit.js собираются через tools/gro10.py с bpy. Код швов кладки вынесен из tools/hrodzynsky-west.py в tools/brick_courses.py. При слиянии сохранить регистрацию в maps/center.html, этажность в district.js и scale.js, обработчик groTen в boulevard.js, привязки в tools/city-inventory.py и survey.

Проверены sh tools/check-js.sh, tools/route-check.py, проход у пристройки и калитки на итоговой сборке и 94 806 точек на 284 путях через tools/centre-walks.py. Замер tools/city-check.py --facades --osm 284275898 в трёх точках дал 59,99–60,01 FPS в Chrome на M4 при ширине 1152 пикселей.

## Академиков Гродзинских, 13, 15 и 17 · длинные дворы

bobbrandy · bobbrandy/city-audit · центр 0/0

Сопоставлены [гараж с голубым фронтоном](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.105410%2C49.795781&panorama%5Bdirection%5D=167%2C4&panorama%5Bfull%5D=true), [кирпичные столбы и тёмные секции](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.105410%2C49.795781&panorama%5Bdirection%5D=197.798622%2C4&panorama%5Bfull%5D=true), [розовый и белый дома](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.104931%2C49.795516&panorama%5Bdirection%5D=107%2C4&panorama%5Bfull%5D=true) и [деревья, металлический гараж и крыша с тремя окнами](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.104931%2C49.795516&panorama%5Bdirection%5D=177.136931%2C4&panorama%5Bfull%5D=true). В игре по контурам приняты № 13 с выступающим входом, № 15 с деревянным фронтоном и № 17 с мансардными окнами. Привязка предварительная. Деревья и гаражи закрывают часть фасадов, особенно у № 17. Распределение построек по адресам, входы, размеры, независимые снимки и год панорамы требуют проверки. Гаражи входят в сцены участков без отдельного зачёта.

Пересборка через tools/hrodzynsky-gardens.py с bpy по ID 284464261, 284464256 и 284464260. Сцены models/gro13-284464261.blend, models/gro15-284464256.blend, models/gro17-284464260.blend. При слиянии сохранить загрузку gro13Kit, gro15Kit и gro17Kit в maps/center.html, обработчики в district.js, boulevard.js и scale.js, дорожки в west-bank.js, реестры в tools/city-inventory.py и survey.

Пройдены sh tools/check-js.sh, tools/route-check.py и tools/centre-walks.py. Проверены подходы к дверям, гаражи, ограждения и повороты дорожки к № 17. Результат по 94 806 точкам на 284 путях не изменился. Замер tools/city-check.py --facades --osm 284464261,284464256,284464260 в девяти точках дал 59,97–60,04 FPS в Chrome на M4 при ширине 1152 пикселей.

## Академиков Гродзинских, 4 и 6 · тупик

bobbrandy · bobbrandy/city-audit · центр 0/0

Обе модели предварительные. [Северный обзор](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.107413%2C49.797188&panorama%5Bdirection%5D=264.888025%2C4&panorama%5Bfull%5D=true) перекрыт застройкой Гетманской. [Вид с юга](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.106579%2C49.796392&panorama%5Bdirection%5D=355%2C4&panorama%5Bfull%5D=true) показывает обшитый верхний этаж с меткой 2А. Привязка этого объёма к № 6 не установлена. Светлая кладка № 4, крыши, окна и оба двора оценочные. Для приёмки нужны прямые виды, независимые фотографии, проверка года и номеров домов.

Сцены models/gro4-284275899.blend и models/gro6-284275901.blend собираются через tools/hrodzynsky-court.py с bpy по ID. При слиянии сохранить gro4Kit и gro6Kit в maps/center.html, обработчики в district.js, boulevard.js и scale.js, дорожки в west-bank.js, реестры в tools/city-inventory.py и survey.

Проверка tools/hrodzynsky-verify.py с bpy повторно открыла все 16 сцен улицы в центре, сверила две коллекции каждого дома с экспортом, координаты, материалы и индексы 90 703 треугольников. Все углы контуров карты совпали с вершинами оснований в пределах 2 см. Это допуск сопоставления игровых файлов, точность натурных размеров неизвестна.

Пройдены sh tools/check-js.sh, tools/route-check.py и tools/centre-walks.py. Обе дорожки проходимы. Результат по 94 806 точкам на 284 путях не изменился. Замер tools/city-check.py --facades --osm 284275899,284275901 в шести точках дал 59,96–60,04 FPS в Chrome на M4 при ширине 1152 пикселей.

## Гродзинских · оптимизация кладки домов 3, 5, 7, 8 и 9

bobbrandy · bobbrandy/city-audit · центр 0/0

В tools/brick_courses.py добавлена плоская лицевая поверхность шва. В tools/hrodzynsky.py, hrodzynsky-cottages.py и hrodzynsky-row.py заменены 209 объёмных полос. Пересобраны соответствующие models/gro*.blend и maps/assets/gro*Kit.js. Для повторной сборки передать скриптам Blender ID из имён сцен (3 и 8, 5, 7 и 9 соответственно). При слиянии сохранить общий модуль вместе с генераторами.

Сравнение с 37bc5f2 даёт 26 468 → 24 378 треугольников для пяти участков и 735 997 → 690 842 байта JS до сжатия. Геометрия дворов идентична. Вершины лицевых полос совпадают с прежними до округления 0,0001 м. В Chrome проверены 16 пар кадров 1152 × 720 с улицы, со двора и сверху. Кадры не идентичны, визуальных разрывов кладки не замечено. Пройдены sh tools/check-js.sh и tools/hrodzynsky-verify.py (16 домов, 88 613 треугольников). Прирост FPS не измерен. Статус сверки с натурой не менялся.

## Виктора Миняйла, 3 и 2А · начало улицы

bobbrandy · bobbrandy/city-audit · центр 0/0

[Нечётная сторона](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.106066%2C49.796137&panorama%5Bdirection%5D=318%2C4&panorama%5Bfull%5D=true) и [чётная сторона](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.106066%2C49.796137&panorama%5Bdirection%5D=357.793167%2C4&panorama%5Bfull%5D=true) видны с одного перекрёстка. Видны тёмные дощатые ограды, красные и светло-зелёные стены. Дома переднего плана могут относиться к соседним участкам. Год, привязка цвета, формы крыш, окна, входы, клумбы и дворы требуют прямых видов и независимых фотографий. Обе модели оценочные.

Запустить tools/miniaila.py в Python с bpy поочерёдно с 284303713 и 284291887. При слиянии сохранить models/min3-284303713.blend и models/min2a-284291887.blend, min3Kit и min2aKit в maps/assets и их подключение в center.html, boulevard.js, district.js и scale.js вместе с tools/city-inventory.py и реестрами survey. Проверять проход к крыльцу слева от ограды с улицы.

Пройдены sh tools/check-js.sh, tools/route-check.py и tools/centre-walks.py (94 806 точек на 284 путях без изменений). tools/hrodzynsky-verify.py сверил 18 сцен с экспортом, 96 435 треугольников. В Chrome на M4 tools/city-check.py --facades --osm 284303713,284291887 дал 59,97–60 FPS в шести точках при ширине 1152, без кадров дольше 50 мс.

## Миняйла · дома 4–9

bobbrandy · bobbrandy/city-audit · центр 0/0

На [панораме 2011 года](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.105312%2C49.796840&panorama%5Bdirection%5D=145%2C4&panorama%5Bfull%5D=true) улица обозначена старым названием. [Горсовет](https://bc-rada.gov.ua/uk/5527?draftKey=260d385a0a) подтверждает переименование Чернышевского в Миняйла. У № 6 видны белая кладка, второй этаж и белая ограда с диагоналями. У № 9 видны тёмный дощатый фронтон, белый карниз с зубцами, решётки и кирпичные столбы. В сторону № 7 видны зелёная ограда и высокая вальмовая крыша, в сторону № 8 — зелёный фронтон и персиковая стена. Привязка этих деталей к участкам требует уточнения. № 4 и 5 видны фрагментарно. Входы, задние стены и посадки оценочные. Независимые фото не найдены. Зелёная хозяйственная постройка между № 7 и 9, боковые ограды, провода и покрытие дороги ещё требуют работы.

Для воспроизведения запустить tools/miniaila-north.py с bpy по ID 284291888–284291890 и 284303714–284303716. Хранить таблицу minNorth в maps/boulevard.js вместе с генератором, моделями models/min4–9, экспортами maps/assets/min4Kit–min9Kit и подключением в maps/center.html, district.js и scale.js. При слиянии сохранить реестры survey и tools/city-inventory.py.

Пройдены sh tools/check-js.sh, tools/route-check.py (включая калитки, проходы вдоль оград и 53 лестницы), tools/centre-walks.py (94 806 точек на 284 путях без изменений). tools/hrodzynsky-verify.py открыл 24 сцены двух улиц и сверил 117 055 треугольников. В Chrome на M4 при ширине 1152 в 18 ракурсах tools/city-check.py --facades получено 59,97–60,04 FPS без кадров дольше 50 мс. Все восемь домов Миняйла в секторе 0/0 экспортированы, итоговая сверка ещё открыта.

## Миняйла · зелёная постройка между № 7 и 9

bobbrandy · bobbrandy/city-audit · центр 0/0

С [панорамы 2011 года](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.105312%2C49.796840&panorama%5Bdirection%5D=203.087121%2C4&panorama%5Bfull%5D=true) видна зелёная хозяйственная постройка с серой двухскатной крышей вдоль улицы. Добавлены профилированная обшивка, конёк, зелёные ворота на светлых столбах и вход со двора. Габариты, дверь, границы участка и принадлежность к № 7 оценочные. Отдельный адрес и современное состояние не подтверждены. Объект входит в окружение дома, счётчик зданий сохранён.

Для сборки запустить tools/miniaila-north.py 284303715 с bpy. Сохранить вместе models/min7-284303715.blend, maps/assets/min7Kit.js, коллизии в maps/boulevard.js и проверки в tools/route-check.py. Проверить вид с улицы и задний фасад из двора, проход вдоль тротуара, перекрытие ворот и подход к дому. В Chrome осмотрено пять ракурсов. tools/hrodzynsky-verify.py проверил 24 сцены и 118 417 треугольников.

Пройдены sh tools/check-js.sh и tools/route-check.py. Проверка tools/centre-walks.py не выявила изменений на 94 806 точках 284 путей. В survey/facade-performance.csv обновлены шесть замеров для № 7 и 9, Chrome на M4 при ширине 1152 показал 59,98–60,03 FPS.

## Миняйла · узкая дорога и восемь подходов

bobbrandy · bobbrandy/city-audit · центр 0/0

На [панораме с севера](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.105312%2C49.796840&panorama%5Bdirection%5D=145%2C4&panorama%5Bfull%5D=true) и [со стороны перекрёстка](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.106066%2C49.796137&panorama%5Bdirection%5D=318%2C4&panorama%5Bfull%5D=true) видна узкая улица без осевой разметки. В центральной сцене maps/center.html заложены оценочные 4,8 м асфальта, неровные края, травяные обочины и две дорожки по 1,12 м. Убраны типовые бордюры и осевая линия в maps/city.js, изменена маска износа в maps/roadside.js. Фонари и ось движения сохранены. Снимки 2011 года не подтверждают сегодняшнее покрытие, материал дорожек и ширина требуют уточнения.

При слиянии сохранить miniailaPath вместе с вызовами miniailaWalk в maps/boulevard.js. При смене данных карты перепроверить координаты поворота у № 8 и перекрёстка. tools/route-check.py проверяет восемь выходов на дорожки и свободное место перед воротами. В Chrome осмотрены шесть видов, включая проезд в обе стороны и вид сверху.

Пройдены sh tools/check-js.sh и tools/route-check.py. Результат tools/centre-walks.py не изменился на 94 806 точках 284 путей. В survey/facade-performance.csv обновлены шесть замеров у № 7 и 9, Chrome на M4 при ширине 1152 показал 59,98–60,01 FPS.

## Миняйла · опоры освещения, провода и деревья

bobbrandy · bobbrandy/city-audit · центр 0/0

На [обзоре с севера](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.105312%2C49.796840&panorama%5Bdirection%5D=182.350797%2C4&panorama%5Bfull%5D=true) виден ряд лиственных деревьев со стороны № 7 и 9. На [виде с юга](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.106066%2C49.796137&panorama%5Bdirection%5D=357.793167%2C4&panorama%5Bfull%5D=true) видны провода и опора. Число, высоты, позиции, породы и арматура оценочные по панорамам 2011 года. Летняя листва соответствует сезону игры. Статус way/284266510 в survey/centre-surroundings.csv — estimated.

Выполнить tools/miniaila-lighting.py с bpy. Сохранить models/miniaila-lighting.blend, общий экспорт maps/assets/minLightingKit.js и подключение в maps/center.html. В maps/city.js убрать типовые фонари только на miniailaPath. В maps/roadside.js четыре экземпляра модели и два провода на каждом из трёх пролётов, одиннадцать деревьев используют общие LOD. tools/route-check.py проверяет позиции посадок и опор, интервалы и подходы к восьми домам. Для визуальной проверки смотреть от поворота у № 8 в сторону южного перекрёстка и обратно.

Пройдены sh tools/check-js.sh, tools/route-check.py и tools/centre-walks.py (94 806 точек на 284 путях без изменений). В survey/facade-performance.csv обновлены шесть замеров у № 7 и 9, Chrome на M4 при ширине 1152 показал 60–60,05 FPS без кадров дольше 50 мс.

## Андрея Гальчуса, 9 · вид со стороны Миняйла

bobbrandy · bobbrandy/city-audit · центр 0/0

[Панорама 2011 года](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.105312%2C49.796840&panorama%5Bdirection%5D=50.982798%2C4&panorama%5Bfull%5D=true) и [обзор соседних участков](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.105312%2C49.796840&panorama%5Bdirection%5D=30.982092%2C4&panorama%5Bfull%5D=true) показывают дворовую сторону с меткой 9. Два этажа, светлая кладка, узкий высокий проём, небольшие нижние окна, вентиляция под коньком, дымоход слева, серая ограда с красным верхом и светлыми столбами. Уличный фасад, ворота, посадки и высоты оценочные. Для подтверждения адреса, текущего состояния и боковых стен нужны независимые фото. Типовой одноэтажный объём заменён в игре без правки исходной этажности OSM.

Сборка tools/halchusa9.py с bpy. Сохранить models/hal9-284291879.blend вместе с maps/assets/hal9Kit.js, подключением в maps/center.html, district.js, boulevard.js и scale.js и записями tools/city-inventory.py и survey. Проверять из точки (18, 73) в сторону (43, 56), затем из двора и со стороны улицы. При сравнении кадров исправлены сторона дымохода и смещение окна.

Проверены sh tools/check-js.sh, tools/route-check.py (вход, задний проход, ограды и высота), tools/centre-walks.py (94 806 точек на 284 путях без изменений) и tools/hrodzynsky-verify.py (25 сцен, 125 303 треугольника). В трёх точках Chrome на M4 при ширине 1152 показал 59,99–60,02 FPS.

## Гальчуса · северные участки № 11, 13 и 15

bobbrandy · bobbrandy/city-audit · центр 0/0

На [виде в сторону № 11](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.105312%2C49.796840&panorama%5Bdirection%5D=30.982092%2C4&panorama%5Bfull%5D=true) и [в сторону № 13 и 15](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.104836%2C49.797097&panorama%5Bdirection%5D=70.942262%2C4&panorama%5Bfull%5D=true) видны участки за соседней застройкой и деревьями. Оба обзора 2011 года с Миняйла. Прямых видов с Гальчуса и независимых фотографий нет. Не переносить на № 15 белый дом с рыжей крышей на переднем плане, он отмечен № 12 на соседней улице. Очертания оснований взяты из карты. Высота, материалы, окна, кровля и оформление участков предварительные.

Для воспроизведения запустить tools/halchusa-north.py с bpy по ID 284291877, 284291878 и 284291875. В maps/boulevard.js таблица halNorth нужна генератору и игре. Сохранить модели models/hal11, hal13, hal15, их экспорты в maps/assets, подключение в maps/center.html, district.js и scale.js вместе с tools/city-inventory.py и реестрами survey. Сравнить каждое здание с улицы, с угла и со двора по survey/facade-views.csv.

Пройдены sh tools/check-js.sh, tools/route-check.py и tools/centre-walks.py (94 806 точек на 284 путях без изменений). tools/hrodzynsky-verify.py сверил 28 сцен и 134 321 треугольник. В девяти точках Chrome на M4 при ширине 1152 показал 59,97–60,01 FPS без кадров дольше 50 мс.

## Миняйла, 2А · исправление адресной привязки

bobbrandy · bobbrandy/city-audit · центр 0/0

На [прямом виде 2011 года](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.105695%2C49.796500&panorama%5Bdirection%5D=86.241888%2C4&panorama%5Bfull%5D=true) видна табличка 2А. На [соседнем ракурсе](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.105695%2C49.796500&panorama%5Bdirection%5D=116.737514%2C4&panorama%5Bfull%5D=true) зелёный дом отмечен номером 2. Предыдущая оценка цвета и этажности 2А была ошибочной. Метка 5 за входом относится к другому плану, этот вид не подтверждает фасад Гальчуса, 5.

У № 2А сделаны светлая штукатурка, полувальмовая крыша, две мансардные рамы, четыре нижних окна с кольцами на решётках, вход под навесом и секционная ограда. Высота 6,37 м до верхней кромки фронтона оценочная. Табличка передана цветом и формой. Независимая фотография, торцы и задний двор ещё требуют сверки. Число экспортов не изменилось.

Для сборки запустить tools/miniaila.py 284291887 с bpy и модулем tools/miniaila_attic.py. При слиянии сохранить models/min2a-284291887.blend, maps/assets/min2aKit.js, колонну в maps/boulevard.js, высоты в district.js и scale.js и источники в tools/city-inventory.py и survey. Проверять со стороны Миняйла из (46,111) и с дорожки у двери. Экспорт соседнего № 3 при повторной сборке совпал побайтно. Пройдены sh tools/check-js.sh, tools/route-check.py, tools/centre-walks.py (94 806 точек на 284 путях без изменений) и tools/hrodzynsky-verify.py (28 сцен, 136 405 треугольников).

В трёх точках Chrome на M4 при ширине 1152 показал 59,95–60,01 FPS без кадров дольше 50 мс.

## Гальчуса 3, 5 и 7 · публикация центра

bobbrandy · bobbrandy/city-audit

Добавлены три предварительные модели и участки в models и maps/assets, подключение в center.html, boulevard.js, district.js и scale.js, обновлены survey и инструменты проверки. Виды 2011 года под углом, без независимой фотографии. Не засчитывать фасады как подтверждённые. Для проверки запустить tools/halchusa-north.py с bpy по ID 284291882, 284291881 и 284291880, затем tools/hrodzynsky-verify.py и tools/route-check.py. При слиянии сохранить общий мир из main.

Слияние с main проверено через sh tools/check-js.sh и python3 tools/build-web.py. При публикации сохранить поддержку гитары на действующем сервере.
