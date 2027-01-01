# Гальчуса, чётная сторона в центре

Автор bobbrandy, ветка `bobbrandy/centre-houses`.

На участке улицы в секторе 0/0 базовые дома № 4, 6 и 8 заменены моделями с отдельными участками. У № 4 сохранён Г-образный план, у № 6 широкая сторона выходит к дороге, у № 8 отдельное чердачное окно. Сделаны входы, навесы, клумбы, ограды и проходы. В `maps/center.html` также убраны два лишних закрывающих тега рядом с подключением № 9.

[Панорама с Миняйла](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.105312%2C49.796840&panorama%5Bdirection%5D=30%2C4&panorama%5Bfull%5D=true) показывает первый ряд домов, который заслоняет нужные фасады. Не переносить номер 8 с переднего плана на Гальчуса. Отдельных подтверждающих фотографий пока нет. Контуры и отступы взяты из карты проекта. Окраска, окна, высоты, кровля и обустройство дворов предварительные. Для полной сверки нужны прямые виды с Гальчуса и дворов.

## Воспроизведение

1. В окружении Blender с bpy запустить `tools/halchusa-north.py` отдельно для 284275903, 284275904 и 284275905. Сохранять `models/hal*.blend` и `maps/assets/hal*Kit.js` вместе с таблицей в `maps/boulevard.js` и регистрацией в `maps/scale.js`.
2. Выполнить `tools/hrodzynsky-verify.py` с bpy, затем `sh tools/check-js.sh` и `python3 tools/route-check.py`. Проверить расположение оград и проход к дверям.
3. Собрать браузерную версию через `tools/build-web.py`. В Chrome проверить по три ракурса из `survey/facade-views.csv` на каждый дом. Результаты замеров и реестры находятся в `survey`, правила учёта в `tools/city-inventory.py`, сводка в `CITY_PROGRESS.md`.

Проверены 34 пары исходников и экспортов, пройдены проверка JS, маршрут с 5016 позициями без расхождений и 94 806 проб на 284 путях центра. На M4 при ширине 1152 в Chrome девять ракурсов дали 60,00–60,02 FPS без кадров дольше 50 мс. По кадрам исправлена высота чердачного окна № 8.

## Гетьманська, 14

bobbrandy · `bobbrandy/centre-houses`

Сверены [вход с запада](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.107413%2C49.797188&panorama%5Bdirection%5D=344%2C4&panorama%5Bfull%5D=true), [решётки](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.107413%2C49.797188&panorama%5Bdirection%5D=86%2C4&panorama%5Bfull%5D=true) и [торец с юга](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.107787%2C49.796871&panorama%5Bdirection%5D=344%2C4&panorama%5Bfull%5D=true). Вход с одной филёнчатой дверью и боковым остеклением, светлый козырёк с опорами, вентиляционные решётки, два нижних окна на торце. Виды 2011 года. Размеры оценочные, двор и современное состояние требуют независимой фотографии. Не использовать тот же серый фасад для № 12.

Запустить `tools/hetman-north.py 284255054` с bpy. Сверены координаты и индексы треугольников в `models/hetman14-284255054.blend` и `maps/assets/hetman14Kit.js`. Проверены JS и четыре ракурса в Chrome, в том числе крупный план от (162, 29) к (167, 23). Три замера в `survey/facade-performance.csv`. Дом уже учтён в экспорте.

## Гетьманська, 12

bobbrandy · `bobbrandy/centre-houses`

[Вид с юга](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.107787%2C49.796871&panorama%5Bdirection%5D=349%2C2&panorama%5Bfull%5D=true) показывает соседние дома, штакетник и дерево. Границы участка, этажность, материалы и проёмы № 12 требуют проверки. Прямой фотографии дома не найдено. Пока использованы контур и форма кровли из данных проекта. В реестре сохранена оценка estimated.

Запустить `tools/hetman-twelve.py` с bpy, проверить `models/hetman12-284255053.blend` и `maps/assets/hetman12Kit.js`. Дом и участок дают 1586 и 684 треугольника. Сверены вершины и индексы экспорта. Подключены center.html, boulevard.js, district.js и scale.js в maps. Обновлены tools/city-inventory.py, реестры survey и CITY_PROGRESS.md.

Пройдены sh tools/check-js.sh, tools/route-check.py с пробами прохода и ограды, tools/centre-walks.py на 94 806 точках. Chrome на M4 в трёх ракурсах по survey/facade-views.csv показал 59,99–60 FPS при ширине 1152, без кадров дольше 50 мс.

## Участок 284275902 у Гальчуса

bobbrandy · `bobbrandy/centre-houses`

[Обзор с Гродзинских](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.106579%2C49.796392&panorama%5Bdirection%5D=339%2C3&panorama%5Bfull%5D=true) перекрыт деревьями. Номер 2А с соседнего участка не перенесён. Контур по карте, фасад и ограда предварительные.

Для сборки запустить tools/halchusa-north.py 284275902 с bpy. Подключены models/halCourt-284275902.blend и maps/assets/halCourtKit.js через center.html, boulevard.js и scale.js. Обновлены tools/city-inventory.py, survey и CITY_PROGRESS.md. Пройдены tools/hrodzynsky-verify.py для 35 домов, sh tools/check-js.sh, tools/route-check.py и tools/centre-walks.py. В Chrome на M4 при ширине 1152 в трёх ракурсах 60–60,04 FPS, без кадров дольше 50 мс.

## Гермес и Сільпо · обследование двух участков

bobbrandy · `bobbrandy/centre-houses`

В CITY_PROGRESS.md закреплены оба адреса и требования к окружению. Запустить `python3 tools/retail-survey.py review/osm-tiles` с Shapely 2. Сверены две точки супермаркетов внутри соответствующих контуров. В survey/retail-surroundings.csv 84 и 34 записи соответственно, включая сами здания. Это кандидаты для проверки по снимкам, не готовые игровые объекты. Выборка не учитывает отношения OSM, объекты без тегов и неполные линии. Базовые корпуса остаются в maps/avenue-data.js до моделирования.

## Гермес · фасад и подход

bobbrandy · `bobbrandy/centre-houses`

Базовое здание заменено моделью из 23 точек плана. По [фото владельца](https://www.trcgermes.com.ua/images/2021/12/04/germes.jpg) выполнены округлый угол, ленты облицовки, остекление и башня. Добавлены вывески и два входа. Прямо перед главным входом убраны три расчётных места с упорами на площадке 287137744. Новое число 34 относится только к части разметки, а не ко всей парковке комплекса.

Для сборки запустить tools/germes.py с bpy. Исходник models/germes-91230519.blend и maps/assets/germesKit.js проверены после повторного открытия. Подключение в maps/center.html и district-models.js. Подход в maps/avenue.js, разметка в maps/assets/parkingSites.js, tools/parking-survey.py и survey/parking.csv. Обновлены реестры survey, tools/city-inventory.py и CITY_PROGRESS.md.

Пройдены sh tools/check-js.sh и tools/parking-check.py для 7798 мест. Собрать браузерную версию, проверить tools/city-check.py --facades --osm 91230519. В Chrome на M4 при ширине 1152 в трёх ракурсах 59,99–60 FPS без кадров дольше 50 мс. По кадрам исправлены перекрытия облицовки и граница покрытия между секторами.

Высота, торцы, тыл и крыша оценочные. Таблички арендаторов переданы цветными панелями. Требуются проверка служебной части, входа в цоколь, остальных парковок, благоустройства, коллизий и дальних планов. Не считать комплекс завершённым.

## Гермес · подходы и велопарковка

bobbrandy · `bobbrandy/centre-houses`

Перенесены двери на вершины 11 и 7 корпуса 91230519 по [главному](https://www.openstreetmap.org/node/5228885942) и [боковому](https://www.openstreetmap.org/node/5228885943) входам. У [велопарковки](https://www.openstreetmap.org/node/5228877861) указаны девять мест без навеса. Форма, шаг и направление стоек приблизительные. Координаты в игре (1184, −62,7). Сохранять стойки в коллекции участка и отдельно привязывать к рельефу. Вторую копию из общего набора уличных объектов не добавлять.

Запустить tools/germes.py с bpy. В models/germes-91230519.blend и maps/assets/germesKit.js три объекта. Экспорт теперь содержит также расположение объектов и координаты опор. В maps/district-models.js используется раскладка из Blender, в maps/avenue.js добавлены препятствия у навесов и стоек. Проверять sh tools/check-js.sh, tools/route-check.py (germesAccess) и tools/city-check.py --facades --osm 91230519. Замеры Chrome в survey/facade-performance.csv. Для визуальной проверки посмотреть от (1179, −69) на стойки и от (1197, −81) на двери. Доступ внутрь здания не реализован.

Пройдены проверки JavaScript и маршрута, включая четыре опоры, велопарковку и три линии подхода к каждой двери. Chrome на M4 при ширине 1152 показал 60–60,02 FPS без кадров дольше 50 мс.

## Гермес · служебный въезд

bobbrandy · `bobbrandy/centre-houses`

[Шлагбаум](https://www.openstreetmap.org/node/7598656637) на [проезде](https://www.openstreetmap.org/way/813469753) добавлен в коллекцию участка. Точка карты задаёт ось проезда. Стойка смещена на 2,08 м от оси к краю полосы. Стрела статическая, поднята для свободного прохода. Ориентация следует направлению дороги. Сторона установки, отделка и вид считывателя оценочные, нужна фотография. Не дублировать четыре стены 813469759, 813469760, 813469764 и 813469765, их участки уже есть в districtSurvey.js. Полное совпадение стен с местностью не проверено.

Повторить сборку через tools/germes.py с bpy. В models/germes-91230519.blend и maps/assets/germesKit.js теперь четыре объекта. maps/district-models.js ставит стойку на рельеф, maps/avenue.js регистрирует препятствие. В tools/route-check.py проверяются основание и три траектории вдоль дороги. В survey/facade-views.csv и survey/facade-performance.csv добавлены виды в обе стороны. Проверять в Chrome от (1224, −105) и (1245, −97) к (1235, −101).

Пройдены sh tools/check-js.sh и маршрут Chrome. В пяти ракурсах на M4 при ширине 1152 получено 59,99–60,01 FPS без кадров дольше 50 мс.

## Вега · Героїв Небесної Сотні, 2-А

bobbrandy · `bobbrandy/centre-houses`

[Адрес магазина](https://silpo.ua/stores/vul-gieroyiv-niebiesnoyi-sotni-2a), [панорама 2011 года](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.118252%2C49.800710&panorama%5Bdirection%5D=270%2C4&panorama%5Bfull%5D=true), [вход](https://commons.wikimedia.org/wiki/File:ТРЦ_Вега_%28Біла_Церква%291.jpg) и [крыло Сільпо](https://commons.wikimedia.org/wiki/File:ТРЦ_Вега_%28Біла_Церква%292.jpg). Учтены 31 вершина контура, выступы, остекление, экран, две охристые башни, вывески, козырёк и двери. После сравнения с фотографиями исправлена ориентация панелей. Высоты, тыл и кровля приблизительные. Экран выключен, рекламные поля условные. Нужны более свежие виды, проверка боковых входов, озеленения и парковок. Не объединять корпус с высоткой 223584623.

Запустить tools/vega.py в окружении bpy. Вершины и индексы models/vega-223584625.blend сверены с maps/assets/vegaKit.js. Корпус содержит 6509 треугольников, участок 372. Модель подключена в maps/center.html и district-models.js, препятствия в maps/avenue.js. Реестры survey и CITY_PROGRESS.md обновлены вместе с tools/city-inventory.py. Проверять sh tools/check-js.sh, tools/route-check.py (vegaAccess) и tools/city-check.py --facades --osm 223584625. Смотреть с парковки от (950, −358) к (883, −371).

Пройдены проверка JavaScript и маршрут до дверей. Chrome на M4 при ширине 1152 в трёх ракурсах показал 59,99–60,01 FPS без кадров дольше 50 мс.

## Вывеска «ВЕГА» без звезды

bobbrandy · `bobbrandy/centre-houses`

По просьбе игрока удалены десять треугольников красной звезды из tools/vega.py. Пересобраны models/vega-223584625.blend и maps/assets/vegaKit.js. Буквы остаются в district-models.js. Проверены sh tools/check-js.sh и вид с парковки в Chrome из точки (950, −358) в сторону главного входа. Изменение только визуальное, при повторном экспорте использовать обновлённый генератор.

## Высотка у Веги · Героїв Небесної Сотні, 2

bobbrandy · `bobbrandy/centre-houses`

По [виду с парковки](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.118252%2C49.800710&panorama%5Bdirection%5D=239%2C9&panorama%5Bfull%5D=true), [южной панораме](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.117108%2C49.799868&panorama%5Bdirection%5D=324%2C9&panorama%5Bfull%5D=true) и [краю фотографии ТРЦ](https://commons.wikimedia.org/wiki/File:ТРЦ_Вега_%28Біла_Церква%291.jpg) добавлена ступенчатая башня с наклонным остеклением и низкой пристройкой. Панорамы 2011 года. Скрытые стены, высоты и мощение приблизительные. Не объединять с ТРЦ 2-А. Требуется уточнить лестницы и благоустройство двора.

Запустить tools/vega-tower.py с bpy. Сверены вершины и индексы models/vegaTower-223584623.blend и maps/assets/vegaTowerKit.js. Корпус содержит 6158 треугольников, участок 240. Подключены maps/center.html и maps/district-models.js. Обновлены tools/city-inventory.py, реестры survey и CITY_PROGRESS.md.

В Chrome посмотреть с (950, −358) на юго-запад и с (878, −256) на северо-запад. После смены ориентации окон проверены четыре вида. На M4 при ширине 1152 в трёх замерах 59,98–60,03 FPS без кадров дольше 50 мс. Пройдена sh tools/check-js.sh. В tools/route-check.py добавлена проверка обоих проходов до тротуара.

## Площадь Шевченко · три контура

bobbrandy · `bobbrandy/centre-houses`

[Панорама площади](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.116938%2C49.794716&panorama%5Bdirection%5D=40%2C4&panorama%5Bfull%5D=true), [адрес «Крила»](https://dovidka.city/bila-tserkva/fastfud/) и [фото «Радона» в местной прессе](https://bc.espreso.tv/suspilstvo-mayzhe-za-milyon-dolariv-u-biliy-tserkvi-prodayut-restoran-radon). У № 3 восстановлены второй ярус окон, решётки, зелёная крыша и ступени. У № 5 изменены галерея, вход кафе, ограждения и ворота. У соседнего крыла пять вертикальных окон. Это отдельный контур 1058024646 без адреса. Современный вид № 3, габариты, тыл, двор и высоты крыш требуют уточнения.

Для пересборки в bpy запустить tools/shevchenko-shops.py по очереди с аргументами 96712878 и 96712879, затем tools/radon-wing.py. Генераторы сверяют вершины и индексы моделей kryla, radon и radonWing из models с maps/assets. Подключение в maps/center.html, district.js, scale.js и shevchenko.js. Обновлены tools/city-inventory.py, таблицы survey и CITY_PROGRESS.md. При слиянии сохранить подключения трёх моделей рядом с hetman8Kit.

В Chrome проверить с (855, 309) оба здания, с (869, 320) входы ресторана, с (889, 328) боковое крыло. На M4 при ширине 1152 девять замеров дали 59,99–60,01 FPS без кадров дольше 50 мс. После первой проверки исправлены ориентация кровли крыла и площадки перед дверями. В tools/route-check.py добавлены три прохода и проверка высоты каждой ступени.

Пройдены sh tools/check-js.sh и tools/route-check.py, включая все 68 лестниц в этой проверке.

## Шевченка, 7 и служебный двор

bobbrandy · `bobbrandy/centre-houses`

[Гостиница, снимок 4](https://snap.com.ua/rests/lepsza-sadyba-bila-tserkva), [стена со двора](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.118048%2C49.794564&panorama%5Bdirection%5D=318%2C5&panorama%5Bfull%5D=true) и [ограждение](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.118048%2C49.794564&panorama%5Bdirection%5D=0%2C5&panorama%5Bfull%5D=true). Для главного фасада принят вид с семью слуховыми окнами после ремонта. На старой панораме видны кирпичная стена с трубами, ворота и жёлтая труба вдоль ограды. Современный вид тыла, точная линия ограды и закрытые фасады корпуса 1058024647 требуют подтверждения. Не считать его отдельным адресом гостиницы.

Запустить tools/shevchenko-seven.py с bpy по очереди с аргументами 98662989 и 1058024647. В моделях lepsza и serviceYard сверены вершины и индексы Blender с maps/assets. Изменены maps/center.html, district.js, scale.js и shevchenko.js, реестры survey, tools/city-inventory.py и CITY_PROGRESS.md. При интеграции сохранить привязку ограды и проезда к высоте земли.

В Chrome смотреть на гостиницу из (886, 347), во двор из (936, 326). Пройдены sh tools/check-js.sh и tools/route-check.py с проверкой лестницы, оград и свободного прохода по трём линиям вдоль проезда. После проверки укорочено только покрытие проезда, повторно осмотрено сверху в Chrome. Замеры приведены в survey/facade-performance.csv.

## Смоляно-Ракитянська · восемь домов центра

bobbrandy · `bobbrandy/centre-houses`

Использованы [перекрёсток](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.118048%2C49.794564&panorama%5Bdirection%5D=94%2C3&panorama%5Bfull%5D=true), [вид на № 5](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.118566%2C49.794261&panorama%5Bdirection%5D=1%2C3&panorama%5Bfull%5D=true) и [противоположная сторона](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.118566%2C49.794261&panorama%5Bdirection%5D=193%2C3&panorama%5Bfull%5D=true). Восстановлены парапет № 3, стеклоблоки № 5, красная дверь № 7, ограды и гараж. Дома № 1, 6 и 9 видны лишь фрагментами. Номера на панораме со стороны соседних улиц неоднозначны. Нумерация взята из контуров игры. Дворы, высоты, часть дверей и границы оград оценочные. Для приёмки нужны независимые фото.

Для каждого ключа smoliana из maps/smoliana.js запустить tools/smoliana.py с идентификатором OSM в окружении bpy. Восемь моделей в models сверены по вершинам и индексам с maps/assets. Подключены maps/center.html, district.js и scale.js. При объединении сохранить порядок загрузки комплектов до smoliana.js. Обновлены tools/city-inventory.py, tools/route-check.py, реестры survey и CITY_PROGRESS.md.

Проверены sh tools/check-js.sh, маршруты, подъёмы, ограды и три линии прохода к каждой двери. Для осей 135776078 и 287358225 сверены узлы локальных OSM с путями игры. В секторе 0/0 в Chrome с шагом до 20 см свободны 668 и 313 точек соответственно. Это проверка расположения без приёмки покрытия. Повторно выполнены sector-progress.py и centre-audit.py. В 24 ракурсах на M4 при ширине 1152 получено 59,95–60,04 FPS без кадров дольше 50 мс. Для осмотра идти от (936, 326) через (973, 360) к (994, 384).

## Обе стороны улицы Шевченка от № 4 до № 17

bobbrandy · `bobbrandy/centre-houses`

Для 11 контуров добавлены отдельные модели и участки. № 7 уже был в игре. Игровые ракурсы идут от (929, 372) к (998, 445). На чётной стороне видны тамбур № 6, ограда № 8–10, треугольные окна № 12 и выступающая галерея № 16. На нечётной стороне выделяются карниз № 13, ограда № 15 и витрины № 17. Расстановка во дворах и высоты приблизительны.

Ссылки на панорамы для каждого дома сохранены в survey/building-review.csv. [Evona](https://beauty-sfera.com.ua/company/evona/) подтверждает адрес № 12. У № 9 на старой панораме низкая постройка. [Объявление о квартире](https://ua.m2bomber.com/obj/1416305813/view/flat-sell/bilocerkivskii-raion-11-11913383/prodaz-3k-kvartiri-100-kv-m-na-vul-sevcenka-9-id-35229530) указывает пять этажей, как и контур в игре. Оставлена пятиэтажная версия с условным остеклением и статусом disputed. Требуются новые снимки, особенно для № 9 и привязки фасадов № 8–10 и 13.

Запустить tools/shevchenka-row.py в Python с bpy по каждому ключу shevRow в maps/shevchenka-row.js. При повторном открытии моделей из models сверены вершины, индексы и материалы перед записью maps/assets. При объединении в maps/center.html сохранить загрузку комплектов перед shevchenka-row.js и обработку домов до общего шаблона. Также обновлены maps/district.js, maps/scale.js, tools/city-inventory.py, tools/route-check.py, таблицы survey и CITY_PROGRESS.md.

Проверены sh tools/check-js.sh и tools/route-check.py в Chrome, включая подходы к 11 дверям, высоты и ограждения.

В 33 ракурсах Chrome при ширине 1152 получено 59,96–60,05 FPS без кадров дольше 50 мс. По оси OSM 48903445 отклонение узлов менее 0,062 м, свободны все 712 точек в центре с шагом до 20 см. Повторный запуск city-inventory.py в отдельном каталоге дал те же 11 записей. Счётчики обновлены через sector-progress.py и centre-audit.py.

## Млинова, 3

bobbrandy · `bobbrandy/centre-houses`

[Вид из переулка](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.117508%2C49.793882&panorama%5Bdirection%5D=337%2C6&panorama%5Bfull%5D=true) и [торец](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.117508%2C49.793882&panorama%5Bdirection%5D=30%2C6&panorama%5Bfull%5D=true) использованы для окон, руста, тамбура и ограды. [Материалы горсовета](https://new.bc-rada.gov.ua/miska_rada/bilotserkivska_miska_rada/poimenne_holosuvannia/poimenne_holosuvannia_viii_sklykannia/poimenne_holosuvannia_56_sesii_miskoi_rady_viii_sklykannia/153902.pdf#page=57) подтверждают адрес. Точные размеры, скрытые стены, открытый проход и водоотвод оценочные. На соседних участках видна стройка. Нужны актуальные фотографии.

Для повторного экспорта выполнить python tools/mlynova.py 288011649 в окружении bpy. Модель models/mlyn3-288011649.blend сверена после открытия с геометрией maps/assets/mlyn3Kit.js. В maps/center.html сохранить подключение maps/mlynova-three.js отдельно от старого mlynova.js. Обновлены maps/district.js, maps/scale.js, tools/route-check.py, tools/city-inventory.py, таблицы survey и CITY_PROGRESS.md.

Проверены sh tools/check-js.sh, сборка, route-check.py, повторная генерация записи, sector-progress.py и centre-audit.py. В Chrome из (890, 398) смотреть на (889, 384). Три ракурса при ширине 1152 на M4 дали 59,99–60,01 FPS. В проёме свободны 15 точек, обе секции ограды блокируют движение.

## Шолом-Алейхема · четыре участка

bobbrandy · `bobbrandy/centre-houses`

[№ 6 и 8](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.118807%2C49.794942&panorama%5Bdirection%5D=222%2C3&panorama%5Bfull%5D=true), [№ 7](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.118807%2C49.794942&panorama%5Bdirection%5D=42%2C3&panorama%5Bfull%5D=true), [№ 10](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.118995%2C49.794808&panorama%5Bdirection%5D=225%2C2&panorama%5Bfull%5D=true). [Визиком](https://maps.visicom.ua/c/30.11751%2C49.7949%2C17/f/ADR3K0MY2UQEYFNSQW?lang=uk) подтверждает адрес № 8. По панораме восстановлены два этажа, светлые пояса, пилястры и зубчатый карниз. № 6 получил крыльцо и комбинированную ограду, № 7 светлый выступ и синие наличники, № 10 металлические створки. На участке № 4 видна метка другого номера, фасад отложен. Высоты, скрытые части дворов и проходы оценочные. Для приёмки нужны независимые современные фотографии.

В окружении bpy запустить tools/sholom-row.py для каждого ключа из maps/sholom-row.js. Геометрия после открытия четырёх моделей из models сверена при экспорте в maps/assets. При объединении maps/center.html сохранить загрузку комплектов перед sholom-row.js. Обновлены maps/district.js, maps/scale.js, tools/city-inventory.py, tools/route-check.py, таблицы survey и CITY_PROGRESS.md. Для осмотра пройти от (986, 274) к (998, 301).

Выполнены sh tools/check-js.sh, tools/route-check.py, повторная генерация реестра, sector-progress.py и centre-audit.py. На финальной сборке Chrome при ширине 1152 на M4 в 12 ракурсах получено 59,67–60,03 FPS без кадров дольше 50 мс. Проверены подходы к дверям и барьеры у калиток. По оси 66862285 в секторе центра свободна 401 точка с шагом до 20 см. Из трёх узлов центра первый смещён на 6,26 м для обхода округлой стены на Мудрого, 20, следующие два в пределах 0,031 м.

## Участок между Шолом-Алейхема, 6 и Ярослава Мудрого, 20

bobbrandy · `bobbrandy/centre-houses`

У контура 287358223 на [виде от № 6](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.118807%2C49.794942&panorama%5Bdirection%5D=294%2C3&panorama%5Bfull%5D=true) видна метка 4. [Со стороны перекрёстка](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.118331%2C49.795280&panorama%5Bdirection%5D=218%2C3&panorama%5Bfull%5D=true) тот же участок с каменной оградой и зелёной крышей гаража отмечен иначе. [Почтовый список](https://postcode.in.ua/ua/codes/street/563w) содержит оба номера. В реестре сохранён адрес OSM и статус disputed, на стене номер не нанесён. Нужна актуальная фотография с табличкой. Размещение гаража, высота, боковые окна и размеры двора приблизительные. Дерево из общего набора игры отличается формой кроны.

Для повторного экспорта выполнить python tools/sholom-row.py 287358223 с bpy. В models/sholomRow4-287358223.blend раздельные коллекции дома и участка. После открытия сверены вершины и индексы с maps/assets/sholomRow4Kit.js. Передняя стена определяется двумя индексами контура. При объединении maps/center.html сохранить загрузку комплекта перед maps/sholom-row.js. Изменены также maps/scale.js, tools/city-inventory.py, tools/route-check.py, реестры survey и CITY_PROGRESS.md. Осмотр с (956, 246) в сторону (939, 268).

Проверены sh tools/check-js.sh, сборка, tools/route-check.py, подходы ко всем пяти домам этой группы, повторная генерация записей, sector-progress.py и centre-audit.py. На M4 при ширине 1152 три ракурса показали 60,01–60,02 FPS без кадров дольше 50 мс.

## Ярослава Мудрого, 16/2 и 18/1 · углы площади

bobbrandy · `bobbrandy/centre-houses`

Сверены [арки № 16/2](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.116697%2C49.794891&panorama%5Bdirection%5D=228%2C11&panorama%5Bfull%5D=true), [торец № 18/1](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.116697%2C49.794891&panorama%5Bdirection%5D=42%2C11&panorama%5Bfull%5D=true) и [фото улицы](https://commons.wikimedia.org/wiki/File:Вулиця_Ярослава_Мудрого_(Біла_Церква)2.jpg). Для № 7 и 9-А ближайшие панорамы показывают соседнюю застройку. Их модели не менялись.

В окружении bpy выполнить tools/mudroho-corners.py с аргументами 96712815 и 96712880 по очереди. Модели square16 и square18 в models содержат стены, оконные рамы, кровлю по maps/roof-data.js, карнизы, перила и отдельные участки с дорожками или оградой. При повторном открытии сравнены вершины и индексы с maps/assets. Существующие балконы, банкомат, фронтон № 18/1 и озеленение добавляются в игре отдельно. В maps/center.html сохранить загрузку обоих комплектов, в maps/city.js и maps/roofs.js исключены дубли. В maps/scale.js сохранены этажи 3,95 и 3 м. Обновлены tools/city-inventory.py, tools/route-check.py, таблицы survey и CITY_PROGRESS.md.

Из (838, 290) смотреть поочерёдно на оба дома. Арочные входы согласованы с проходами между клумбами. Точное число арок, размещение дверей, окон и форма ограды оценочные. Для приёмки нужны дополнительные виды со двора.

Проверены sh tools/check-js.sh, сборка сайта, tools/route-check.py, повторная генерация записей в отдельной папке, sector-progress.py и centre-audit.py. На M4 при ширине 1152 восемь ракурсов в Chrome показали 59,97–60 FPS без кадров дольше 50 мс. Автотест проверяет высоты стен 12,95 и 9,95 м, три подхода к аркам, проход во двор и препятствия по обе стороны от него.

## Ярослава Мудрого · кофейня, пристройка и дом № 7

bobbrandy · `bobbrandy/centre-houses`

[Вид на 11-А](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.115712%2C49.794883&panorama%5Bdirection%5D=315%2C4&panorama%5Bfull%5D=true) и [вид сбоку](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.115919%2C49.795009&panorama%5Bdirection%5D=268%2C4&panorama%5Bfull%5D=true) показывают двухэтажный фасад, три входа, выступ по центру, низкое крыло и ажурную стенку. [Tomato](https://tomato.ua/ua/belaya-tserkov/restaurants/filizhankayaroslavamudroho) подтверждает привязку названия «Філіжанка» к адресу. Положение вывески оценочное. Привязка пристройки к контуру 1058021526 основана на положении рядом с торцом. Двор скрыт.

На [панораме у № 7](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.115155%2C49.794547&panorama%5Bdirection%5D=325%2C11&panorama%5Bfull%5D=true) видны три этажа с длинным балконом и треугольным фронтоном. С другой точки у кофейни видно номер 7. У исходного контура пять этажей. Сохранены исходное значение в survey/buildings.csv и статус disputed. Модель использует видимые три этажа. Нужна проверка по современной фотографии. Окна дворовых стен, высоты и озеленение оценочные.

Сборка в окружении bpy через tools/coffee-row.py с идентификаторами 223289437, 1058021526 и 98662830 по очереди. После открытия файлов models проверены вершины и индексы экспортов maps/assets. При объединении maps/center.html сохранить загрузку трёх комплектов перед maps/coffee-row.js и обработку перед типовыми фасадами. Обновлены maps/district.js, maps/scale.js, tools/city-inventory.py, tools/route-check.py, таблицы survey и CITY_PROGRESS.md. В игре осмотреть с (767, 291), (782, 277), (727, 328).

Проверены sh tools/check-js.sh, сборка сайта, tools/route-check.py, подходы к семи дверям, ограда, высоты, повторная генерация записей, sector-progress.py и centre-audit.py. В Chrome на M4 под нагрузкой девять ракурсов дали 34,63–60,09 FPS при ширине 634–720, отдельные кадры до 295,5 мс. После паузы на той же сборке при ширине 1152 получено 59,95–60,16 FPS без кадров дольше 50 мс. Повторный тест не исключает просадок при нагрузке.

## Два гаражных ряда у Торговой площади

Автор bobbrandy, ветка `bobbrandy/centre-houses`. В maps/center.html, district.js и scale.js заменена прежняя генерация двух рядов. Для повторного экспорта выполнить tools/market-garages.py в Python с bpy по очереди с аргументами 1058021525 и 1058021527. Исходники marketLong и marketShort в models, веб-геометрия в maps/assets. В отдельных коллекциях участка сделаны плиты въездов и водоотвод. В survey обновлены карточки, ракурсы и счётчик районов, в tools/city-inventory.py сохранены ключи моделей.

[Панорама с улицы](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.115712%2C49.794883&panorama%5Bdirection%5D=318%2C3&panorama%5Bfull%5D=true) закрыта уличным фасадом. Нужна съёмка со двора. Высота 3,1 м, отделка и разбивка на 52 ворот оценочные. Вдоль корпуса 1058021526 три крайних секции оставлены глухими. В центре 142 экспорта из 504, полных сверок пока нет.

Из точки (743,260) смотреть вдоль проезда на (714,232). У стыка с крылом смотреть из (740,259) на (746,268). В tools/route-check.py проверяются точки в метре и 1,8 м от каждой секции, отдельно проверяется продольный проход.

Пройдены повторное открытие обеих сцен, сборка web, sh tools/check-js.sh, route-check.py, аудит центра и сверка строк после регенерации. В Chrome на M4 при ширине 1152 в шести точках 59,98–60,01 FPS, максимум 19,3 мс за кадр. Замеры в survey/facade-performance.csv.

## Ярослава Мудрого, 9-А

Автор bobbrandy, ветка `bobbrandy/centre-houses`. Для повторного экспорта выполнить tools/yard-nine.py в Python с bpy. Исходник models/yardNine-108639469.blend, подключение maps/assets/yardNineKit.js через maps/center.html и maps/coffee-row.js. Пять этажей по реестру, открытые и остеклённые балконы, две входные группы, дорожки с бордюрами. В tools/city-inventory.py и survey модель учитывается отдельно от фотосверки. Обновлены счётчики и проверки маршрутов в tools/route-check.py.

[Северо-западная точка](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.113779%2C49.795737&panorama%5Bdirection%5D=132%2C7&panorama%5Bfull%5D=true) и [вид от № 7](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.115155%2C49.794547&panorama%5Bdirection%5D=333%2C7&panorama%5Bfull%5D=true) закрыты соседними домами. Нужны фотографии из двора для проверки отделки, крыши, числа входов, балконов и дорожек. В игре смотреть из (669,270) на (684,251), с тыла из (699,243) на (690,249). Прежняя точка (704,236) попадала внутрь гаража.

Пройдены повторное открытие сцены, сборка web, sh tools/check-js.sh, route-check.py, аудит центра и сверка реестра. В Chrome на M4 при ширине 1152 в трёх точках 60–60,01 FPS, максимальный кадр 18,9 мс.

## Ярослава Мудрого · 5/13 и 3

Автор bobbrandy, ветка `bobbrandy/centre-houses`. Выполнить tools/clinic-passage.py в Python с bpy по очереди с 108639471 и 108639473. В models и maps/assets сохранены clinic513 и crystal3. В maps/center.html, maps/district.js и maps/mudroho.js старые оболочки заменены моделями с отдельными участками. Прозрачный портал и надписи рисует движок. В tools/city-inventory.py и survey добавлены источники, карточки и камеры.

* Угол с клиникой. [Архив с улицы и двора](https://domik.ua/uk/korysne/photoalbum/m-bila-cerkva-yaroslava-mudrogo-vul-5-13-85299.html) и [панорама](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.114586%2C49.794198&panorama%5Bdirection%5D=349%2C11&panorama%5Bfull%5D=true) показывают четыре группы балконов, витрины и разную отделку стен. Для вывески использован [адрес клиники 5/13](https://onclinic.ua/child-belaya-cerkov), в исходной карте 5/3. Смотреть из (686,368) на (680,350).
* [Фото АТБ в 2019 году](https://gazeta.ua/articles/region-common-news/_vidkrili-atb-u-centri-mista/899718) подтверждает № 3, в карте № 5. Старая панорама предшествует открытию. Стеклянный свод, арка, витражи, площадка и поручни видны из (662,390) в сторону (647,373). Сырой адрес в survey/buildings.csv сохранён у обоих объектов.

Нужны свежие кадры боковых стен, кровель и подходов. Отделка, тыльные входы и размеры галереи приблизительные. В tools/route-check.py добавлены проверки четырёх подходов к дому и прохода между поручнями.

Обе сцены открыты повторно. Пройдены сборка web, sh tools/check-js.sh, route-check.py, аудит центра и сверка реестра. В Chrome на M4 при ширине 1152 в шести точках 59,99–60,04 FPS, максимальный кадр 25,3 мс.

## Два корпуса между парком и АТБ

Автор bobbrandy, ветка `bobbrandy/centre-houses`. Выполнить tools/park-pair.py в Python с bpy по очереди с 1571745906 и 1571745905. В models и maps/assets сохранены parkDiner и parkWest с отдельными участками. В maps/center.html, maps/district.js и maps/scale.js заменена прежняя генерация, продлено мощение, предусмотрены поручни и свободные подходы. В tools/city-inventory.py и survey обновлены карточки и камеры. В tools/route-check.py проверяются высота и подходы к обоим входам, сохранена проверка 12 столов и прохода.

[Панорама Яндекса](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.113893%2C49.793779&panorama%5Bdirection%5D=315%2C4&panorama%5Bfull%5D=true) показывает старую застройку. [Сообщение об открытии](https://www.ucsc.org.ua/kfc-vidkryv-pershyj-restoran-u-bilij-czerkvi/) подтверждает адрес № 1, панорамное остекление и 48 мест на террасе, [The Village](https://www.village.com.ua/village/food/food-news/356347-u-biliy-tserkvi-vidkrili-nbsp-pershiy-restoran-nbsp-kfc) упоминает широкий вход. [Репортаж со стройки](https://bc.espreso.tv/news-u-tsentri-biloi-tserkvi-zbuduyut-noviy-3-kh-poverkhoviy-tsentr) указывает на новый проект между рестораном и магазином. Поэтому привязка KFC к восточному контуру из прежней сцены спорная. Нужна актуальная съёмка с привязкой к входам, прежде чем менять местами здания или добавлять проектируемые этажи. Западный корпус, конфигурация крыш, цвет и расстановка мебели оценочные.

Просмотр из (642,404) на (631,390), для террасы из (630,414) на (615,401), для второго входа из (615,423) на (607,414).

Обе сцены открыты повторно. Пройдены сборка web, sh tools/check-js.sh, route-check.py, аудит центра и сверка реестра. В Chrome на M4 при ширине 1152 в шести точках 60–60,01 FPS, максимальный кадр 23,3 мс.

## Вход в парк Шевченко и навесы

Автор bobbrandy, ветка `bobbrandy/centre-houses`. Выполнить tools/park-openings.py в Python с bpy по очереди с 1058019869, 1058017111 и 490708061. В models и maps/assets сохранены parkArches, parkTent и parkTrack с коллекциями участков. В maps/center.html и maps/park-north.js оставлены открытые проходы, опоры и ограждения привязаны к тем же координатам, что геометрия Blender. В tools/city-inventory.py и survey обновлены карточки, счётчики и точки обзора. В tools/route-check.py проверяются три арочных прохода, опоры, урны, обход круглого навеса и входы автодрома.

[Фото входа](https://commons.wikimedia.org/wiki/File:Парк_імені_Тараса_Шевченка_%28Біла_Церква%29._Вхід.jpg) и [вид сбоку](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.112356%2C49.794973&panorama%5Bdirection%5D=155%2C10&panorama%5Bfull%5D=true) использованы для пропорций арок, каменных шаров, поясов, цоколей и мощения. Высота оценочная. Из (516,305) смотреть на (533,295), из (530,298) вверх на свод. Круглый навес из (474,270) на (491,272), автодром из (474,306) на (475,289). У обоих навесов цвета, светильники и конструкции основаны на прежней сцене, нужны актуальные фотографии изнутри парка.

Все три сцены открыты повторно. Пройдены сборка web, sh tools/check-js.sh, route-check.py, аудит центра и сверка реестра. В Chrome на M4 при ширине 1152 в девяти точках 59,97–60,07 FPS, максимальный кадр 23,4 мс.

## Два павильона в парке Шевченко

Автор bobbrandy, ветка `bobbrandy/centre-houses`. Выполнить tools/park-cafes.py в Python с bpy по очереди с 1058017110 и 132563008. В models и maps/assets сохранены whiteCat и pathCafe с участками. Подключение в maps/center.html, maps/district.js и maps/park-north.js. В maps/roadside.js исключена установка скамейки и урны перед входом. Обновлены tools/city-inventory.py и survey. В tools/route-check.py проверяются проход перед кафе и граница ограды, сохранена проверка обеих дорожек другого павильона.

[Контур «Білий кіт»](https://www.openstreetmap.org/way/1058017110) сопоставлен с [входом](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.112171%2C49.794887&panorama%5Bdirection%5D=345%2C4&panorama%5Bfull%5D=true) и [террасой](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.112171%2C49.794887&panorama%5Bdirection%5D=308%2C4&panorama%5Bfull%5D=true). В игре из (512,290) смотреть на (505,285). Восстановлены четыре окна, белая решётка, персиковая стена и арочный фронтон. Нужна актуальная сверка вывески и тыльных сторон. [Вид в сторону второго павильона](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.112047%2C49.794836&panorama%5Bdirection%5D=164%2C3&panorama%5Bfull%5D=true) перекрыт деревьями. Его трёхчастная крыша и окна остаются оценочными. Проверять из (510,378) на (525,377).

Обе сцены открыты повторно. Восстановлены дорожки в маске озеленения, чтобы деревья не перекрывали входы. Пройдены сборка web, sh tools/check-js.sh, route-check.py, аудит центра и сверка реестра. В Chrome на M4 при ширине 1152 в шести точках 59,99–60 FPS, максимальный кадр 19,8 мс.

## ЖК Central Park, Леся Курбаса, 8

Автор bobbrandy, ветка `bobbrandy/centre-houses`. Выполнить tools/central-park-eight.py в Python с bpy. Исходник models/central8-1058017112.blend содержит корпус, окна, балконы, корзины, площадки входов и два вазона. Связанные копии используют восемь сеток в maps/assets/central8Kit.js. Интеграция в maps/center.html, maps/park-north.js и maps/district.js. В tools/city-inventory.py и survey обновлены карточка, замеры и счётчик. В tools/route-check.py проверяются высота, подходы к пяти входам, обход вазонов и соединение с аллеей.

[DIM.RIA](https://dom.ria.com/uk/novostroyka-zhk-central-park-10987/) и [ЛУН](https://lun.ua/new/kyiv/bila-tserkva-central-park) подтверждают три секции и шесть этажей. Сырой тег OSM с пятью этажами сохранён. [Уличная панорама](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.112781%2C49.795708&panorama%5Bdirection%5D=225%2C10&panorama%5Bfull%5D=true) предшествует строительству. По [фото секций](https://lun-images.lunstatic.net/bd-ua-01/t.0.1.0/440/440/construction/700540.jpg) и [крупному плану](https://cdn.riastatic.com/photosnewr/dom/newbuild_photo/photo__937902-1920x1080x80.webp) уточнены светлые и графитовые плиты, вертикали остекления, ограждения и цвета облицовки. Распределение по сторонам, надстройки крыши, входы, благоустройство и итоговое состояние двора требуют новых фото. Проверять из (583,248) на (555,240), из (485,236) на (510,232) и с аллеи (499,231).

Сцена повторно открыта в Blender, проверены координаты и треугольники. Пройдены сборка web, sh tools/check-js.sh, route-check.py, аудит центра и сверка реестра. В Chrome на M4 при ширине 1152 в четырёх точках 60–60,01 FPS, максимальный кадр 18,1 мс.

## Парк Шевченко · тоннель детской железной дороги и карусель

Автор bobbrandy, ветка `bobbrandy/centre-houses`. Запустить `tools/park-rides.py` в Python с bpy по очереди с аргументами 491969485 и 1058021519. В models сохранены railStop и roundRide, в maps/assets их игровые сетки. Подключены через maps/center.html и maps/park-rides.js. Сохранены рельсовый путь и фигурки лошадей в JS. Изменены tools/city-inventory.py, реестры survey и CITY_PROGRESS.md.

[Северная сторона тоннеля](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.111269%2C49.794728&panorama%5Bdirection%5D=187%2C-5&panorama%5Bfull%5D=true) видна между деревьями. Уточнены цвет обшивки, тонкие стыки, жёлтые щиты и ограда. Рисунки на щитах условные. Нужны фото торцов и обратной стороны. [Вид со стороны улицы](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.112812%2C49.793133&panorama%5Bdirection%5D=313%2C0&panorama%5Bfull%5D=true) не позволяет подтвердить детали карусели. Палитра и форма навеса взяты из прежней сцены, кольцо мощения приблизительное. Для сравнения открыть виды из (447,308), (434,326) и (542,460).

Пройдены повторное открытие сцен Blender, веб-сборка, sh tools/check-js.sh, tools/route-check.py (215 точек пути, проход свободен), аудит центра и сверка реестра. Chrome на M4, ширина 1152, шесть видов, 59,98–60,01 FPS, максимум 19,8 мс на кадр.

## Героїв 72-ї Бригади · 2 и 4

Автор bobbrandy, ветка `bobbrandy/centre-houses`. Выполнить `tools/brigade24.py` в Python с bpy по очереди с аргументами 288092135 и 288092136. В models и maps/assets сохранены казка (kazkaTwo) и дом с парапетом (brigadeFour). В maps/center.html заменена типовая отделка, добавлена коллизия зелёного забора. Обновлены tools/city-inventory.py, реестры survey, CITY_PROGRESS.md и tools/route-check.py.

[Панорама № 2](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.109961%2C49.795024&panorama%5Bdirection%5D=79%2C5&panorama%5Bfull%5D=true) показывает ступенчатые проёмы, башенку и зелёную ограду. [Справочник](https://list.in.ua/Ресторани/517339/Казка) связывает адрес с рестораном. [Панорама № 4](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.109924%2C49.795329&panorama%5Bdirection%5D=90%2C5&panorama%5Bfull%5D=true) показывает пять высоких проёмов и выступающий правый участок. Материалы, дворы и кровли приблизительные, нужны современные фото. Проверять с (364,266) и (363,241). Сцены повторно открыты в Blender. Пройдены сборка web, sh tools/check-js.sh, аудит центра и route-check.py, включая проход между зданиями и подход к ограде.

Реестр воспроизводится. На M4 при ширине 1152 шесть ракурсов в Chrome дали 59,97–60,02 FPS, максимальный кадр 21,4 мс.
