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

## Котляревского, чётная сторона

Автор bobbrandy, ветка `bobbrandy/centre-nadrichna`. Добавлены пять сцен с участками. По [панораме у №36 и 34](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.107363%2C49.789150&panorama%5Bdirection%5D=52%2C2&panorama%5Bfull%5D=true) сделаны высокое окно, арка и балкон у №36, открытые пролёты кирпичной стройки у №34. Это исторический вид. Год съёмки и нынешнее состояние стройки неизвестны. В игре нет спуска в подвал. [№32](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.107363%2C49.789150&panorama%5Bdirection%5D=119%2C2&panorama%5Bfull%5D=true) получил гараж с синей крышей, тёмную угловую отделку и подъезд. [№30](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.107756%2C49.788843&panorama%5Bdirection%5D=345%2C2&panorama%5Bfull%5D=true) и [№40](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.106730%2C49.789581&panorama%5Bdirection%5D=114%2C2&panorama%5Bfull%5D=true) оценочные из-за неопределённой нумерации. Остальные три сверены частично. Независимые фото, границы участков и скрытые стороны остаются на проверке.

Blender Python с tools/nechuy.py и ID от 279382368 до 279382372, детализация в tools/kotlia.py. Сцены models/kot*.blend, экспорт maps/assets/kot*Kit.js, подключение maps/center.html и maps/club-lane.js. Реестры survey, tools/city-inventory.py и CITY_PROGRESS.md. В Chrome из (175,941) смотреть на (183,934). В tools/route-check.py добавлена проверка ворот и проезда №32.

Прошли повторное открытие сцен, экспорт, проверка 20 ракурсов в Chrome, check-js, route-check с проверкой гаражного въезда, пересборка реестра, sector-progress и centre-audit. Всего 13 из 35 новых экспортов в ветке.

## Котляревского от №17 до №25/1 и №24

Автор bobbrandy, ветка `bobbrandy/centre-nadrichna`. Добавлены восемь Blender-сцен. На [повороте у №23](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.106730%2C49.789581&panorama%5Bdirection%5D=163%2C2&panorama%5Bfull%5D=true) видны кирпичные столбы и крутой фронтон. На [следующем участке](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.107363%2C49.789150&panorama%5Bdirection%5D=176%2C2&panorama%5Bfull%5D=true) у №19 светлый фасад и фигурная ограда. Привязка соседних ворот к №21 приблизительная. У [№17-А](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.107739%2C49.788689&panorama%5Bdirection%5D=307%2C2&panorama%5Bfull%5D=true) добавлены наружная лестница, балкон и козырёк, у [№24](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.107739%2C49.788689&panorama%5Bdirection%5D=78%2C2&panorama%5Bfull%5D=true) синие углы и наличники. Лестница декоративная, проход внизу ограждён. Год панорам не установлен. Для №17 в [объявлении 2022 года](https://sevrealty.asnu.net/objects/89534/) указаны два этажа, галерея содержит только интерьеры. №17, 21, 23-А, 25/1 оценочные. Остальные четыре частично сверены. Не подтверждены границы дворов, скрытые фасады и современное состояние по независимым уличным фото.

Запускать tools/nechuy.py через Blender Python с ID 279437488–279437494 и 279382363. Детали в tools/kotlia.py, исходники models/kot*.blend, экспорт maps/assets/kot*Kit.js. Подключение maps/center.html и maps/club-lane.js, деревья у №17 в maps/environment.js, реестры survey, tools/city-inventory.py и CITY_PROGRESS.md. В Chrome из (195,971) смотреть на (188,977). В tools/route-check.py проверяются свободный подъезд к воротам и проход рядом с наружной лестницей.

Прошли повторное открытие сцен, экспорт, 32 ракурса Chrome, check-js, route-check с проверкой лестницы и ворот, пересборка реестра, sector-progress и centre-audit. Сверены 21 сцена и 84 ракурса текущей партии.
