# Северо-западная часть центра

Автор bobbrandy, ветка `bobbrandy/centre-northwest`.

## Два дворовых корпуса

В tools/northwest-courts.py перенесены в Blender Г-образный корпус 284493410 и П-образный корпус 284493418. Для повторного экспорта выполнить генератор с bpy и одним из этих номеров. Сцены в models, ресурсы в maps/assets, подключение в maps/center.html и maps/east-houses.js. Реестр, контрольные точки и измерения в survey, генерация через tools/city-inventory.py и tools/sector-progress.py.

На панорамах 2011 года [северный обзор](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.107146%2C49.796640&panorama%5Bdirection%5D=176%2C3&panorama%5Bfull%5D=true) и [западный обзор](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.105950%2C49.796080&panorama%5Bdirection%5D=126%2C3&panorama%5Bfull%5D=true) закрыты домами первого ряда. Оба корпуса оценочные. Сохранены контуры OSM, планы скатов и положение входов из предыдущей сцены. Для приёмки нужны независимые фото фасадов и участка.

В Chrome из (156,201) смотреть на (164,196), пройти к соседнему проезду по боковой дорожке. Из (89,215) смотреть на (82,207). В tools/route-check.py проверяются три полосы подхода к обоим входам и боковое соединение.

Прошли sh tools/check-js.sh, tools/route-check.py и сверка реестра. Проверены 17 видов Chrome и шесть замеров на M4 при ширине 1152, от 59,94 до 60,05 FPS. В партии 2 из 35.

## Корпуса 132151445 и 132151676

Автор bobbrandy, ветка `bobbrandy/centre-northwest`. Виды 2011 года [за домом № 13](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.106644%2C49.794825&panorama%5Bdirection%5D=166%2C5&panorama%5Bfull%5D=true) и [к северу от улицы](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.106644%2C49.794825&panorama%5Bdirection%5D=22%2C5&panorama%5Bfull%5D=true) закрыты крышами и деревьями. Независимые снимки не найдены. Габариты в плане по OSM. Входы и типы проёмов взяты из прежних моделей, положение подъезда и все фасады оценочные.

Запустить tools/northwest-courts.py с bpy по очереди для обоих номеров. В models сохранены исходники, в maps/assets экспортированы корпуса и участки. Подключение в maps/center.html и maps/east-houses.js, исключение травы на проезде в maps/environment.js. Реестр и точки измерений в survey и tools/city-inventory.py. От (106,340) пройти к воротам у (120,358) вдоль дерева, у второго корпуса проверить торец от (115,259). В tools/route-check.py добавлены пять траекторий по подъезду и контроль входов.

Прошли sh tools/check-js.sh, tools/route-check.py, сравнение реестра, 12 ракурсов Chrome и шесть замеров tools/city-check.py --facades. При ширине 1152 получено 59,99–60,03 FPS. В партии 4 из 35.

## Дворы Гетманской и Героев Небесной Сотни

bobbrandy, ветка bobbrandy/centre-northwest. По контурам OSM собраны 8 предварительных сцен. tools/hetman-yards.py принимает один OSM ID и через bpy сохраняет модели в models и наборы в maps/assets. Подключены через maps/center.html и maps/east-houses.js, учтены в survey, CITY_PROGRESS.md и tools/city-inventory.py. У ворот есть площадки и дренажные полосы.

Панорама Яндекса 2011 года от 30.108320, 49.796462 в сторону 153° показывает светлый кирпич с вентиляцией, ограду и гараж. Точная привязка гаража не подтверждена. В направлении 10° северные участки закрыты первым рядом. Независимого фото именно этих фасадов нет. Высоты, материалы, ворота и площадки оценочные. Для приёмки нужны повторная съёмка дворов, проверка ограждений, проездов и посадок. В полную готовность не включены.

В Chrome проверить участки у (250,132) и (284,43), для узкого прохода использовать (250,148). В tools/route-check.py проверяются три траектории у основного входа каждого корпуса.

Прошли sh tools/check-js.sh, tools/route-check.py, сравнение реестра, 40 видов Chrome и 24 точки tools/city-check.py --facades (59,95–60,06 FPS при ширине 1152). В партии 12 из 35.

## Героев 72-й Бригады, 23/1 · Укртелеком

bobbrandy, ветка bobbrandy/centre-northwest. На [панораме 2011 года](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.109914%2C49.795502&panorama%5Bdirection%5D=0%2C9&panorama%5Bfull%5D=true) видны ряды проёмов, техническая надстройка и синие козырьки. [Фотографии и описание оператора, стр. 1](https://procedure.prozorro.sale/api/documents/public/42d37aea68c64efeada6a71bc725c322#page=1) подтверждают четыре этажа вместо пяти в прежней модели. Год снимков оператора не указан.

Запустить tools/brigade23.py через bpy. Исходник models/exchange-95930361.blend и экспорт maps/assets/exchangeKit.js включают корпус, витражи, навес, остановку и подходы. В maps/center.html, district.js и boulevard.js подключена модель с коллизиями, в environment.js исключена трава на мощении. В tools/route-check.py проверяются обходы и опоры. В survey, tools/city-inventory.py и CITY_PROGRESS.md отмечена частичная сверка. Из (359,169) смотреть на запад, пройти по сторонам остановки к дверям. Оценочные размеры, задний двор, точное расположение ограды, бокового въезда и деревьев требуют проверки. В полной приёмке объект не учтён.

Прошли сравнение реестра, sh tools/check-js.sh, tools/route-check.py, восемь видов Chrome. После проверки обходов удлинена последняя плита до тротуара, стык проверен сверху. Три замера tools/city-check.py --facades при ширине 1152 дали 60,00–60,02 FPS. В партии 13 из 35.
