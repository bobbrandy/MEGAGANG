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
