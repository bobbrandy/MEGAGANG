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
