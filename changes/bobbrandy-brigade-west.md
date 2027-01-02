# Героїв 72-ї Бригади · сторона сквера

Автор bobbrandy, ветка `bobbrandy/brigade-west`.

## Дом 3

По [панораме сквера](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.111306%2C49.793411&panorama%5Bdirection%5D=225%2C5&panorama%5Bfull%5D=true) добавлены светлая одноэтажная стена, тёмный цоколь, синяя дверь и разнесённые группы окон. Кроны закрывают часть проёмов. Двор, торцы, высота, уклон кровли и точные позиции деревьев и дорожек оценочные. Для приёмки нужны свежие виды обеих длинных сторон и торцов.

Запустить `tools/brigade-three.py` в Python с bpy. Сцена `models/brigadeThree-132151223.blend` содержит раздельные коллекции здания и окружения. Экспорт в `maps/assets/brigadeThreeKit.js`, подключение и размещение деревьев в `maps/center.html`. Виды со стороны сквера из (450,454) и (432,476). В `tools/route-check.py` проверяются три линии движения к двери и расстояние до стволов. Карточка объекта и счётчики обновлены в `tools/city-inventory.py`, survey и CITY_PROGRESS.md.

Пройдены повторное открытие сцены Blender, веб-сборка, sh tools/check-js.sh, tools/route-check.py, аудит центра и повторная генерация карточки. 126 точек подхода свободны. Chrome на M4, ширина 1152, три ракурса, 59,98–60,01 FPS. Максимальный кадр 21,3 мс.

## Дом 11 · танцплощадка

Автор bobbrandy, ветка `bobbrandy/brigade-west`. Запустить `tools/dance-stage.py` в Python с bpy. Сцена `models/danceStage-98858199.blend` использует общие сетки для 24 секций сцены, опор, рёбер навеса, проёмов, двух площадок у дверей и 32 секций ограды. В `maps/center.html` подключён `maps/assets/danceStageKit.js`. В `maps/park-north.js` сохранены роспись, пол и свободные проходы на север и восток. Для проверки смотреть от центра (326,387) на сцену и снаружи от (291,390) на дверь. В `tools/route-check.py` добавлены проверки выходов. Обновлены `tools/city-inventory.py`, survey и CITY_PROGRESS.md.

[Панорама через сквер](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.110439%2C49.794316&panorama%5Bdirection%5D=240%2C3&panorama%5Bfull%5D=true) позволяет различить длинную линию навеса и светлую стену. Детали за деревьями неразличимы. Форму дуги и роспись сохранили по предыдущей игровой реконструкции. Задние окна, двери, мощение и точные размеры требуют близких фотографий.

Пройдены повторное открытие сцены Blender, сборка web, sh tools/check-js.sh, tools/route-check.py, аудит центра и сверка реестра. Chrome на M4, ширина 1152, три точки по 60 FPS, максимальный кадр 24,4 мс.

## Дом 17 и западный двор

Автор bobbrandy, ветка `bobbrandy/brigade-west`. Запустить `tools/parkWest.py` в Python с bpy по очереди с аргументами 147741369 и 1070812859. Результат в models и maps/assets под именами brigadeSeventeen и parkTwin. Подключение в maps/center.html, maps/district.js и maps/park-north.js. Для пристройки сохранены отдельная коллизия и три линии подхода к дверям. tools/route-check.py проверяет также ширину подхода к № 17. Обновлены tools/city-inventory.py, survey и CITY_PROGRESS.md.

[Адрес № 17](https://maps.visicom.ua/i/ADR3K0MY2VDEHN3W4N) и [панорама с севера](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.108732%2C49.794850&panorama%5Bdirection%5D=149%2C5&panorama%5Bfull%5D=true) дают ориентир и цвет стен с тёмным цоколем. Сквозь ветви плохо видны проёмы. Этажность и вход со стороны сквера приняты по предыдущей сборке. [Соседний двор](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.108526%2C49.794809&panorama%5Bdirection%5D=180%2C3&panorama%5Bfull%5D=true) полностью закрыт уличной застройкой. Пропорции основной крыши, плоской пристройки и расположение дверей сохранены по прежней сцене. Детали фасадов и дорожек оценочные. Проверять из (305,368), (277,366) и сверху из (262,342).

Пройдены повторное открытие сцен Blender, сборка web, sh tools/check-js.sh, tools/route-check.py, аудит центра и сверка реестра. Chrome на M4, ширина 1152, шесть точек 59,36–60,04 FPS. На первом замере из (277,366) один кадр 62 мс. При повторе на всех трёх точках двора максимум 22,6 мс. В CSV сохранён первый замер.

## У пляжа · 13 и 13-А

Автор bobbrandy, ветка `bobbrandy/brigade-west`. В Python с bpy выполнить `tools/shore.py` по очереди с аргументами 284503435 и 284503439. В models и maps/assets сохранены shoreHall и shoreDeck, подключены в maps/center.html вместо типовых фасадов. tools/route-check.py проверяет два подхода по трём линиям каждый. Обновлены tools/city-inventory.py, survey и CITY_PROGRESS.md.

[Северо-западная сторона № 13](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.107706%2C49.793190&panorama%5Bdirection%5D=110%2C2&panorama%5Bfull%5D=true) видна от парковки. Воссозданы белая веранда, тёмные переплёты, треугольный фронтон и каменный цоколь с небольшими елями. [Со стороны пляжа](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.107860%2C49.792691&panorama%5Bdirection%5D=73%2C5&panorama%5Bfull%5D=true) видны терракотовые стены № 13 и открытая галерея [№ 13-А](https://tudysudy.app/place/traktyr-bila-tserkva). Проверять из (191,479), (210,472) и (247,534). Точные входы, план кровель, тыльные окна, мощение и современное состояние требуют сверки. Коммерческие названия не наносились.

Пройдены повторное открытие сцен Blender, сборка web, sh tools/check-js.sh, tools/route-check.py, аудит центра и сверка реестра. Chrome на M4, ширина 1152, шесть точек 60–60,03 FPS, максимальный кадр 22,9 мс.

## Семь построек за парковкой

Автор bobbrandy, ветка `bobbrandy/brigade-west`. В Python с bpy запускать `tools/shore-yard.py` с идентификаторами 819827468–819827472, 819827478 и 819827479 по одному. В models и maps/assets семь пар shoreYard с отдельными участками и координатами дверей. В maps/center.html и maps/west-bank.js старые процедурные фасады заменены экспортами Blender. Начало ограды смещено к углу, чтобы освободить проход к обеим дверям. tools/route-check.py проверяет восемь входов и ширину проходов. Обновлены tools/city-inventory.py, survey и CITY_PROGRESS.md.

[Панорама от парковки](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.107706%2C49.793190&panorama%5Bdirection%5D=4%2C0&panorama%5Bfull%5D=true) показывает белый павильон с двумя зелёными дверями, тёмным цоколем, двумя вентиляционными окнами и серой кровлей. Привязка к 819827479 по форме и положению относительно ограды предварительная. Вид двора перекрыт, для шести остальных построек использованы контуры OSM и предположительный характер отделки из прошлой сцены. Все семь остаются в категории estimated. Проверять от (191,479), сверху из (213,463) и с востока от (256,404).

Пройдены повторное открытие сцен Blender, сборка web, sh tools/check-js.sh, tools/route-check.py, аудит центра и сверка реестра. Chrome на M4, ширина 1152, 21 ракурс, 59.31–60.03 FPS, максимальный кадр 49.0 мс.

## Chalet · гостиница у пляжа

Автор bobbrandy, ветка `bobbrandy/brigade-west`. В Python с bpy выполнить `tools/river-chalet.py`. В `models/riverChalet-303381768.blend` сохранены корпус и участок, в `maps/assets/riverChaletKit.js` экспорт. В maps/center.html, maps/district.js и maps/west-bank.js старый генератор заменён моделью с широкой крышей, балконами, террасой и цветочницами. Изменены tools/city-inventory.py, survey, CITY_PROGRESS.md и tools/route-check.py.

На [фотографии гостиницы](https://zruchno.travel/ObjectEntity/ObjectEntity?idCrm=c1c99162-1ea9-2c84-4bd9-592eb6c05030&lang=ua) видны два торцевых балкона с перекрёстными перилами, терраса и жёлтая штукатурка над тёмным цоколем. [Панорама от парковки](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.107706%2C49.793190&panorama%5Bdirection%5D=39%2C5&panorama%5Bfull%5D=true) показывает кирпичную отделку. Для моделирования выбран вариант с фотографии. В справочнике указана Росьова, 17, в реестре OSM стоит Героїв 72-ї Бригади без номера. Идентификатор оставлен прежним, адрес не менялся. Тыльные фасады и точные размеры требуют проверки. Терраса и боковая лестница декоративные, вход на них закрыт. Виды из (191,479), (243,451), (208,448) и (214,461).

Пройдены повторное открытие сцены Blender, сборка web, sh tools/check-js.sh, tools/route-check.py, аудит центра и сверка реестра. После переноса цветочниц к стене свободны оба маршрута через двор. Chrome на M4, ширина 1152, четыре точки 59,96–60,04 FPS, максимальный кадр 25,6 мс.

## Двор за Росевой

Автор bobbrandy, ветка `bobbrandy/brigade-west`. В maps/center.html, district.js и park-north.js заменены прежние постройки двора на два экспорта Blender из models и maps/assets. Гараж с 11 воротами и отдельная хозяйственная постройка получили площадки перед входами. Контуры OSM, расположение ворот по прежней сцене. [Панорама](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.107757%2C49.794692&panorama%5Bdirection%5D=160%2C5&panorama%5Bfull%5D=true) показывает только первый ряд. Для сверки нужны фотографии со двора.

Запустить tools/rose-court.py с bpy по очереди для 284496272 и 284496271. В Chrome проверить ворота из точки 210,385 и малое здание из 191,390. Прошли check-js.sh, route-check.py и сверка реестра city-inventory.py. Шесть замеров city-check.py --facades в survey при ширине 1152 дали 59,99–60,04 FPS, максимум 23 мс. Счётчик обновлён без полной приёмки.

## Росевая, 3 и 5

Автор bobbrandy, ветка `bobbrandy/brigade-west`. В maps/center.html и maps/east-houses.js подключены модели roseFive и roseThree из maps/assets. Для повторного экспорта из Blender запустить tools/rose-street.py с bpy по очереди для 284496634 и 284496632. Сцены в models включают корпуса и мощение. Пристройки, ограждения и коллизии сохранены в игре.

По [панораме](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.107757%2C49.794692&panorama%5Bdirection%5D=160%2C5&panorama%5Bfull%5D=true) у № 5 воспроизведены кирпичный фасад, белая дверь справа, бордовые панели, карниз и две трубы. Привязка витрины, число окон и задняя часть требуют сверки. Для № 3 использованы контур OSM и прежние цвета игры. Подтверждающего фото нет.

Проверены проходы к входам и боковым пристройкам через tools/route-check.py. В Chrome смотреть от (208,311) и (239,300) в сторону дверей, проверить стыки плит и тротуара. Замеры tools/city-check.py --facades и точки обзора сохранены в survey. Проверка реестра через tools/city-inventory.py, проверка JS через sh tools/check-js.sh.

## Росевая, 6

Автор bobbrandy, ветка `bobbrandy/brigade-west`. [Панорама Яндекса](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.108526%2C49.794809&panorama%5Bdirection%5D=320%2C19&panorama%5Bfull%5D=true) показывает три ряда окон, белую плитку, два кондиционера, старую зелёную вывеску и арочное крыльцо слева. [Объявление](https://www.olx.ua/d/uk/obyavlenie/prodam-ofisne-primschennya-300-m-belaya-tserkov-IDYfd7j.html) указывает адрес и назначение, но площадь не позволяет установить этажность. Текущее использование, боковые фасады и кровля не подтверждены.

Выполнить tools/rose-bank.py с bpy для восстановления models/roseBank-284493402.blend и maps/assets/roseBankKit.js. Подключение в maps/center.html, district.js и east-houses.js. Подъём в castle-hill.js учитывает площадку. Из (245,306) посмотреть на (239,296), затем от (238,305) пройти к левой двери. В tools/route-check.py проверяются три полосы прохода, высота площадки и обе стенки. Точки замеров и реестр в survey, генерация через tools/city-inventory.py.

После расширения лестницы обе стенки блокируют движение, три прохода свободны, перепад за шаг не более 4,31 см. Chrome на M4 при ширине 1152 дал 59,96–60,03 FPS. Проверены check-js.sh и повторная генерация реестра. Дата панорамы не подтверждена. В партии 19 из 35 новых экспортов относительно 160 в main.

## Росевая, 4

Автор bobbrandy, ветка `bobbrandy/brigade-west`. У [дома № 4](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.108526%2C49.794809&panorama%5Bdirection%5D=13%2C4&panorama%5Bfull%5D=true) видны серая кровля, тёмно-красные рёбра, фрагмент кирпичной кладки и ограждения. Год съёмки не подтверждён. Поиск по улице дал [объявление без номера](https://domik.ua/uk/nedvizhimost/g-belaya-cerkov-prodam-dom-rosevaya-ul-id20857880.html), привязывать его к этому дому нельзя. Окна, вход и участок оценочные, нужна независимая фотография и сверка двора.

Запуск tools/rose-street.py с bpy и аргументом 284493404 сохраняет модели в models и maps/assets. Корпус, дорожка, секции забора и почтовый ящик экспортируются из Blender, две боковые пристройки и контроль проходов сохранены в игре. Подключение в maps/center.html и maps/east-houses.js. Реестр в survey и tools/city-inventory.py. Смотреть из (257,295) на (253,285), затем пройти вдоль пристроек к (267,273).

Прошли sh tools/check-js.sh, tools/route-check.py, сравнение реестра и три ракурса Chrome в tools/city-check.py --facades. На M4 при ширине 1152 получено 60–60,01 FPS. В партии 20 из 35 новых экспортов, порог для PR — 195 по городу при неизменной базе 160. Полная приёмка учитывается отдельно.

## Росевая, 8 и 16

Автор bobbrandy, ветка `bobbrandy/brigade-west`. На панораме Яндекса 2011 года [№ 16](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.107335%2C49.794819&panorama%5Bdirection%5D=103%2C3&panorama%5Bfull%5D=true) имеет два этажа, светлые стены, две разные закрытые лоджии, наружные блоки кондиционеров и секционную ограду с арками. Вход и задняя часть требуют уточнения. [Проезд к № 8](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.107335%2C49.794819&panorama%5Bdirection%5D=43%2C0&panorama%5Bfull%5D=true) виден между гаражами. Основной корпус закрыт, раскладка окон и ограда оценочные. Независимые фото обоих адресов не найдены.

Для экспорта запустить tools/rose-pair.py с bpy по очереди для 284493409 и 284493413. Сцены в models, наборы в maps/assets. Подключение и привязка ограждений в maps/center.html, maps/district.js и maps/east-houses.js. Реестр и точки замеров в survey, генерация через tools/city-inventory.py. В Chrome смотреть из (168,298) на (183,300), из (186,260) на (196,263), пройти через оба разрыва ограждений.

Прошли sh tools/check-js.sh, tools/route-check.py, повторная генерация записей и шесть видов Chrome через tools/city-check.py --facades. На M4 при ширине 1152 замеры дали 59,98–60,03 FPS. В партии 22 из 35.

## Росевая, 9, 11, 13 и 15

Автор bobbrandy, ветка `bobbrandy/brigade-west`. В tools/rose-odd.py собраны четыре отдельных сцены с группами корпусов и участков. Вызвать через bpy с аргументом 284493451, 284493447, 284493445 или 284493442. Сцены в models, экспорты в maps/assets, подключение в maps/center.html и maps/east-houses.js. Привязка к контурам, точки обзора и данные проверки в survey и tools/city-inventory.py.

Панорамы Яндекса 2011 года. У [№ 9](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.107757%2C49.794692&panorama%5Bdirection%5D=202%2C3&panorama%5Bfull%5D=true) видна светлая стена, высокие проёмы и синяя решётка, часть закрыта деревьями. У [№ 11](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.107335%2C49.794819&panorama%5Bdirection%5D=210%2C3&panorama%5Bfull%5D=true) кирпичный фасад и зелёный штакетник. У [№ 13](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.106644%2C49.794825&panorama%5Bdirection%5D=155%2C3&panorama%5Bfull%5D=true) отличаются цвет кладки и обрамление окон. У [№ 15](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.106233%2C49.794724&panorama%5Bdirection%5D=164%2C3&panorama%5Bfull%5D=true) тёмные секции между столбами с колпаками. Независимые фотографии с подтверждёнными номерами не найдены. Задние стены, входы, положение ограждений и высоты предварительные.

Для проверки пройти от (194,312) к (66,314) вдоль улицы. В tools/route-check.py добавлены проверки трёх траекторий у каждого входа и прохода вдоль № 15.

Прошли sh tools/check-js.sh, tools/route-check.py, сравнение реестра и 12 ракурсов Chrome в tools/city-check.py --facades. Партия 26 из 35.

## Чётная сторона Росевой и хозяйственные корпуса

Автор bobbrandy, ветка `bobbrandy/brigade-west`. Инвентарные номера OSM 284493420, 284493423, 284493426, 284493428, 284493430, 284493436, 284493438, 284493411, 284493412. Передать номер в tools/rose-even.py через bpy, проверить повторное открытие сцены в models и экспорт в maps/assets. Привязка в maps/center.html, maps/district.js, maps/east-houses.js. Реестр и точки замеров в survey и tools/city-inventory.py. tools/route-check.py проверяет три подхода у каждого корпуса.

На панорамах 2011 года видны [№ 20 с берёзами и штакетником](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.106644%2C49.794825&panorama%5Bdirection%5D=340%2C3&panorama%5Bfull%5D=true) и [№ 26 с деревянной верандой](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.106233%2C49.794724&panorama%5Bdirection%5D=351%2C3&panorama%5Bfull%5D=true). В реестре ещё один № 26. На [панораме у западной границы](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.105643%2C49.794510&panorama%5Bdirection%5D=357%2C3&panorama%5Bfull%5D=true) метка № 28, поэтому 284493430 и 284493436 отмечены спорными. Для остальных пяти корпусов нет прямого обзора, фасады и дворы оценочные. Независимые фотографии с адресами не подтверждены. В Chrome для проверки пройти от (121,285) к (91,308) и сверить калитки с дорожками.

Партия включает 35 новых экспортов относительно 160 в main. Полная приёмка по всем сторонам и окружению остаётся открытой. Слияние не означает, что все фасады проверены.

Проверены sh tools/check-js.sh, tools/route-check.py, повторная генерация реестра, 47 видов и 27 замеров Chrome на M4 при ширине 1152. Получено 59.97–60.04 FPS. Все 35 новых моделей имеют исходники и подключённые игровые ресурсы.
