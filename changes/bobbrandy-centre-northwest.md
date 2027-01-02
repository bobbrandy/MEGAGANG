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

## Два жилых корпуса за Укртелекомом

bobbrandy, ветка bobbrandy/centre-northwest. tools/brigade-flats.py принимает ID 132151666 или 132151672 и сохраняет отдельные группы дома и участка в models, экспортирует их и границы дорожек в maps/assets. В maps/center.html и district.js подключены модели и коллизии клумб, в city.js и mudroho.js удалены прежние ветки генерации этих фасадов. maps/environment.js исключает траву на плитах. Реестр, контрольные точки и счётчик обновлены в survey, CITY_PROGRESS.md и tools/city-inventory.py.

Панорама Яндекса 2011 с Гетманской в направлении 186° показывает за гаражом кирпичный торец с пятью рядами окон. У ID 132151666 в OSM два этажа, в игре приняты пять. Сохраняется спор по нумерации 25 и 25/2. У №21 на панораме Росевой 2011 в направлении 346° видна только часть крыши за первым рядом. Независимые фото с подтверждённым адресом не найдены. Муниципальный перечень и список ЖЭК не подтверждают отделку. Балконы, входы, кровли и дворы оценочные. Для приёмки нужны дополнительные виды. У №25 проверить северный торец от (215,140), у №21 пройти от (228,235) между подъездами к северному торцу.

Прошли sh tools/check-js.sh, tools/route-check.py с проверкой проходов у четырёх подъездов, сверка реестра, 11 ракурсов Chrome. В партии 15 из 35.

Шесть замеров tools/city-check.py --facades при ширине 1152 дали 59,97–60,01 FPS.

## Угловой дом с банком, Росевая 2/17

Автор bobbrandy, ветка bobbrandy/centre-northwest. На [панораме 2011 года](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.109961%2C49.795024&panorama%5Bdirection%5D=289%2C5&panorama%5Bfull%5D=true) отмечен №19. Фотографии Posterrr P1920927 и P1920928 за 2021 год из survey/photo-references.csv показывают изменённые вывески. За основу уличной части взяты поздние снимки. В OSM общий контур с крылом Росевой 2/17. Оставлен статус disputed до уточнения адреса, дворовых окон, кровли и озеленения. Названия компаний относятся к моменту съёмки.

Запустить tools/brigade-corner.py через bpy для генерации models/round19-132151667.blend и maps/assets/round19Kit.js. Фасады, угловой балкон, таблички, лестницы, ограждения и цветники перенесены в Blender. В maps/center.html, maps/district.js и maps/mudroho.js убрана прежняя генерация, сохранены привязка высоты ступеней и данные магазина. В tools/route-check.py добавлена проверка коллизий четырёх цветников. Реестр обновлён в tools/city-inventory.py, survey и CITY_PROGRESS.md.

Проверить балкон от (333,269), двери от (334,251) и (331,235), пройти от (329,233) на запад между домом и гостиницей. Прошли проверка экспорта после открытия сцены, сверка реестра, sh tools/check-js.sh, tools/route-check.py и просмотр в Chrome с обеих сторон прохода. В партии 16 из 35.

Три замера tools/city-check.py --facades при ширине 1152 дали 59,99–60,00 FPS.

## Гостиница «Центральний» на Героев 72-й Бригады, 15

bobbrandy, ветка bobbrandy/centre-northwest. По [фотографии в публикации 2008 года](https://hotelcentralua.blogspot.com/) сверены оконные оси кирпичного фасада, вывески, кондиционеры, балкон над проходом и посадки. Дата самой фотографии неизвестна. [Панорама Яндекса 2011 года](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.109914%2C49.795502&panorama%5Bdirection%5D=266%2C11&panorama%5Bfull%5D=true) показывает стеклянный фронтон и ProCredit Bank. Сохранена игровая вывеска OTP Bank до уточнения актуального арендатора. Двор, глубина перехода, размеры кровли и отделка со стороны банка частично оценочные.

Запустить tools/central15.py через bpy, результат в models/central15-284493400.blend и maps/assets/central15Kit.js. Подключение и коллизии в maps/center.html, maps/district.js и maps/mudroho.js. Проверить от (352,222) оба крыла, от (338,212) вход между деревьями, от (329,233) проход к двору. Подоконники скорректированы по уклону земли. В tools/route-check.py проверяются оба входа и две клумбы, сохранена проверка сквозного прохода бегом в обе стороны. Обновлены tools/city-inventory.py, survey и CITY_PROGRESS.md. В партии 17 из 35.

Прошли sh tools/check-js.sh, tools/route-check.py, сравнение реестра, 9 ракурсов Chrome и три замера tools/city-check.py --facades при ширине 1152, от 59,98 до 60,00 FPS.

## Общежитие №1 БНАУ и гаражный корпус

bobbrandy, ветка bobbrandy/centre-northwest. На [панораме 2011 года](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.109895%2C49.796044&panorama%5Bdirection%5D=90%2C7&panorama%5Bfull%5D=true) и снимках 2014 над дверью арочный козырёк. На [фото 2021 и 2022 годов](https://commons.wikimedia.org/wiki/Category:6_Oleksandriiskyi_Boulevard,_Bila_Tserkva) уже два балкона. За основу взят поздний вариант. С [юга](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.109914%2C49.795502&panorama%5Bdirection%5D=31%2C6&panorama%5Bfull%5D=true) видны узкие окна лестницы, белый торец гаража и серые ворота. Независимого фото склада нет. Дворы, восточная сторона и число ворот оценочные.

Запустить tools/brigade-six.py через bpy с аргументом 108637777 или 1057999255. Исходники models/dormSix и sixStore с ID в имени, наборы в maps/assets. Подключены в maps/center.html, maps/district.js и maps/boulevard.js. Для травы в maps/environment.js используются границы экспортированных площадок. В tools/route-check.py проверяются высоты ступеней, подходы и въезд, в Blender отдельно проверена поверхность каждой ступени. Из (363,161) проверить лестницу у улицы, из (391,151) дворовую, из (374,215) ворота. Обновлены tools/city-inventory.py, survey и CITY_PROGRESS.md. В партии 19 из 35.

Прошли sh tools/check-js.sh, tools/route-check.py, сравнение реестра, 13 ракурсов Chrome и шесть замеров tools/city-check.py --facades при ширине 1152, от 59,98 до 60,02 FPS.

## Три арки на Героев Небесной Сотни

bobbrandy, ветка bobbrandy/centre-northwest. На [панораме Яндекса 2011 года](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.110914%2C49.796584&panorama%5Bdirection%5D=173%2C0&panorama%5Bfull%5D=true) у дома между общежитием №6 и проездом к Клубному переулку видна метка 35. У контура 108637775 в OSM указан №32. Адрес оставлен спорным. По панораме восстановлены пять окон второго этажа, три арочных входа и историческая вывеска «Комод». Актуальный арендатор не подтверждён, независимое фото фасада не найдено. Двор, скаты и боковые стены оценочные.

Запустить tools/sotni-arches.py через bpy для получения models/sotniArches-108637775.blend и maps/assets/sotniArchesKit.js. Подключение в maps/center.html, maps/district.js и maps/club-lane.js. Перенос деревьев и исключение травы на плитах в maps/environment.js. В tools/route-check.py проверяются три подхода по всей ширине, ограды и новая общая ступень. Обновлены реестр в survey, tools/city-inventory.py и CITY_PROGRESS.md. В Chrome из (422,99) подойти между оградами к каждому входу. В партии 20 из 35.

Прошли sh tools/check-js.sh, tools/route-check.py, сравнение реестра, 7 ракурсов Chrome и три замера tools/city-check.py --facades при ширине 1152, от 60,00 до 60,03 FPS.

## Небесной Сотни, 60 и двор · 23 из 35

bobbrandy, ветка `bobbrandy/centre-northwest`. В tools/sotni60.py добавлены три отдельные сцены с оградами, лестницей и подходами. Запустить через bpy с аргументом 288204927, 288204934 и 288204935 по очереди. В tools/sotni-arches.py добавлен боковой вход «Паладіум» без повторного зачёта здания. Исходники в models, экспорт в maps/assets. Подключение в maps/center.html, club-lane.js и district.js, убран старый декор mudroho.js, обновлена маска травы environment.js. Обновлены survey, tools/city-inventory.py, tools/route-check.py и CITY_PROGRESS.md.

[Панорама 2011 года](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.111176%2C49.796607&panorama%5Bdirection%5D=355%2C6&panorama%5Bfull%5D=true) показывает вывеску «Бояриня» и смещённый вход. Актуальность вывесок и нумерация 58/60 требуют проверки. Независимого снимка нет. Боковые стены и задний фасад оценочные. Внутренние строения смоделированы как гаражи по контурам, назначение не подтверждено.

В Chrome из (447,103) осмотреть вход слева, пройти во двор, у (446,128) проверить боковые ступени. Проверены 14 ракурсов, sh tools/check-js.sh, маршруты, регенерация реестра, счётчик и аудит центра. Девять замеров tools/city-check.py при ширине 1152 дали 59,96–60,01 FPS.

## Банковая · 29 из 35

bobbrandy, ветка `bobbrandy/centre-northwest`. Заменены базовые дома № 3, 5, 6, 8, 10/2 и 12. Для каждого OSM из таблицы в tools/bankova.py запустить скрипт через bpy с ID. В models и maps/assets сохранены участки и здания с воротами для прохода, посадками и входами. Изменены maps/center.html, club-lane.js и district.js, tools/city-inventory.py и route-check.py, реестр survey и CITY_PROGRESS.md. [Реестр Минюста](https://centraljust.gov.ua/m/derjavni-notarialni-kontori-kiivskoi-oblasti) подтверждает контору № 5. Камера панорамы ушла на соседнюю улицу, фото фасадов не найдены. Все шесть оценочные.

Пройти в Chrome вдоль z=25 от x=420 до x=490. Проверены 24 вида и скорректирован задний ракурс № 12. Пройдены проверка JS, сверка реестра, аудит центра и тест маршрутов после восстановления четырёх связей с тротуаром. 11 проходов свободны. 18 замеров при ширине 1152 дали 59,97–60,04 FPS до восстановления связей.
