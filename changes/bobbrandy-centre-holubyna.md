# Голубиная в центре Белой Церкви

Автор bobbrandy, ветка `bobbrandy/centre-holubyna` от `3dea67e`.

## Перекрёсток с Симиренко · 2 из 35 экспортов

На [панораме 2011 года](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.118317%2C49.790982&panorama%5Bdirection%5D=224%2C2&panorama%5Bfull%5D=true) у №15/24 видны синие рамы, старая штукатурка и зелёная ограда. После сравнения с Chrome изменены сколы и добавлено дерево у ворот. У [№26/22](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.118317%2C49.790982&panorama%5Bdirection%5D=293%2C2&panorama%5Bfull%5D=true) сделаны заложенные проёмы, ограда с каменным основанием и условный щит с погрузчиками. На панораме метки 26 и 20 рядом, принадлежность стены требует уточнения. Кровля за стеной, входы и дворы оценочные. Независимые фотографии не подтверждены. Оба участка остаются на проверке.

Для повторения запустить `tools/nechuy.py` через Python с bpy по очереди с аргументами `287953614` и `288068003`. Сцены models/holub*.blend и экспорт maps/assets/holub*Kit.js подключены через maps/center.html и maps/club-lane.js. Открыть центр в Chrome у (941,737) и (945,715), проверить калитки и подходы. Обновлены tools/city-inventory.py, tools/route-check.py, реестры survey и CITY_PROGRESS.md.

Проверены повторное открытие сцен, экспорт, check-js, route-check, пересборка реестра, sector-progress и centre-audit. В Chrome на восьми ракурсах 59,99–60,03 FPS при ширине 1152, максимальный кадр 26,4 мс.

## Голубиная, №17 · 3 из 35 экспортов

Автор bobbrandy, ветка `bobbrandy/centre-holubyna`. По [ракурсу 2011 года от перекрёстка](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.118317%2C49.790982&panorama%5Bdirection%5D=224%2C2&panorama%5Bfull%5D=true) добавлены красный кирпичный фронтон с верхним окном, решётка нижнего окна, тёмный цоколь и ворота с кирпичными опорами. После первого сравнения в Chrome вход и козырёк перенесены на дворовую сторону. Их точное положение, тыл и размеры участка оценочные. Независимую фотографию подтвердить не удалось.

Повторить через Blender Python командой `python tools/nechuy.py 287953615`. Исходник models/holub17-287953615.blend, экспорт maps/assets/holub17Kit.js. Подключение в maps/center.html и maps/club-lane.js, проверки в tools/route-check.py, учёт в tools/city-inventory.py, survey и CITY_PROGRESS.md. В центре смотреть от (915,766) в сторону (921,773), затем обойти ворота и проверить боковое крыльцо.

Прошли повторное открытие сцены, экспорт, check-js, route-check, сверка реестра, sector-progress и centre-audit. В Chrome при ширине 1152 четыре ракурса показали 59,97–60,01 FPS, максимум 22,8 мс на кадр.

## Голубиная, №19, 25, 28 и 30 · 7 из 35 экспортов

Автор bobbrandy, ветка `bobbrandy/centre-holubyna`. [Справочник общины 2018 года](https://www.chve.org.ua/addresses/m-bila-tserkva-vul-holubyna-19/) подтверждает адрес №19. На [панораме с улицы](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.117303%2C49.790358&panorama%5Bdirection%5D=140%2C2&panorama%5Bfull%5D=true) видны два объёма с разными крышами, ромбовидное окно, синие двери, ряд окон и бетонная балюстрада. Пропорции крыла оценочные, дальняя синяя пристройка требует отдельной привязки. Боковой кадр после экспорта выявил вывернутый фронтон. Нормали исправлены, добавлены коньки. В maps/west-bank.js убрана условная группа деревьев, закрывавшая газон перед входом.

У [светлого дома](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.117303%2C49.790358&panorama%5Bdirection%5D=203%2C2&panorama%5Bfull%5D=true) метка 23 вместо 25. У [кирпичного и белого домов](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.117854%2C49.790677&panorama%5Bdirection%5D=260%2C2&panorama%5Bfull%5D=true) метка 32. Модели 25, 28 и 30 оценочные до уточнения нумерации. [Боковой вид №17](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.117854%2C49.790677&panorama%5Bdirection%5D=153%2C2&panorama%5Bfull%5D=true) использован для осветления стены. Год этих кадров отдельно не подтверждён. Независимых фотографий, подтверждающих все стороны и дворы, нет.

Запустить через Blender Python `tools/nechuy.py` с каждым OSM ID из survey/building-review.csv для holub17, holub19, holub25, holub28, holub30. Геометрия №19 в tools/holubyna.py. Сцены models/holub*.blend и экспорт maps/assets/holub*Kit.js подключены в maps/center.html и maps/club-lane.js. В Chrome из (882,794) смотреть к (930,823), обойти крыло и пройти между секциями ограды. Реестры survey, CITY_PROGRESS.md и tools/city-inventory.py. В tools/route-check.py отдельная проверка ограды и прохода.

Прошли повторное открытие сцен, экспорт, check-js, route-check, сверка реестра, sector-progress и centre-audit. В Chrome на 20 ракурсах при ширине 1152 получено 59,98–60,02 FPS без кадров дольше 50 мс. Дополнительно между №28 и 30 проверены три линии по 121 точке вдоль отрезка (890.72,753.86) — (900.42,764.46) со смещением до 0,38 м, препятствий нет.

## Северная часть Голубиной · 12 из 35 экспортов

Автор bobbrandy, ветка `bobbrandy/centre-holubyna`. У [проходной №13/19](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.118530%2C49.791241&panorama%5Bdirection%5D=84%2C2&panorama%5Bfull%5D=true) три ряда окон, выступающие пилоны, лестница с поручнями и закрытые ворота. [Цветные панели](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.118530%2C49.791241&panorama%5Bdirection%5D=141%2C2&panorama%5Bfull%5D=true) переданы упрощённым орнаментом. Высота и покрытие дальних крыльев оценочные. В [Г-образном здании](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.119080%2C49.792054&panorama%5Bdirection%5D=268%2C2&panorama%5Bfull%5D=true) без номера в реестре добавлены выступающее остекление и колонны. На панораме рядом видны номера 14 и 12, номер в реестре оставлен пустым.

У [№16](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.118814%2C49.791661&panorama%5Bdirection%5D=10%2C2&panorama%5Bfull%5D=true) красная двускатная крыша, окно в торце и ограда на кирпичных опорах. Привязка [красного дома](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.118814%2C49.791661&panorama%5Bdirection%5D=203%2C2&panorama%5Bfull%5D=true) к №18 и [светлой кладки с бордовыми рамами](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.118530%2C49.791241&panorama%5Bdirection%5D=312%2C2&panorama%5Bfull%5D=true) к №22 предварительная. Рядом отображаются метки 24 и 15. Год съёмки и независимые фото не подтверждены. Тыльные стороны и границы участков остаются на проверке.

Воспроизведение через Blender Python с tools/nechuy.py и tools/holubyna.py для OSM 132197980, 288048007, 288048011, 288048021 и 288048022. Сцены models/holub*.blend и экспорт maps/assets/holub*Kit.js подключены в maps/center.html и maps/club-lane.js. Реестры survey, CITY_PROGRESS.md и tools/city-inventory.py. В Chrome из (956,706) смотреть к (969,712). В tools/route-check.py проверяются пилоны, ворота и три линии прохода по лестнице.

Фонарь перед лестницей смещён на 5 м вдоль тротуара в maps/city.js. Проверены открытие сцен, экспорт, check-js, route-check, сверка реестра, sector-progress и centre-audit. На 20 ракурсах Chrome при ширине 1152 получено 59,95–60,05 FPS без кадров дольше 50 мс. После сдвига фонаря повторены проверки маршрутов и четыре замера №13/19.

## Пекарская · 23 из 35 экспортов

Автор bobbrandy, ветка `bobbrandy/centre-holubyna`. Добавлены 11 участков с отдельными сценами. На [северной стороне](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.116164%2C49.791471&panorama%5Bdirection%5D=57%2C2&panorama%5Bfull%5D=true) видны светлая обшивка и зелёная крыша. У [№7](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.116359%2C49.791251&panorama%5Bdirection%5D=76%2C2&panorama%5Bfull%5D=true) арочные окна в надстройке. У [№13](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.116545%2C49.791048&panorama%5Bdirection%5D=157%2C2&panorama%5Bfull%5D=true) голубое крыльцо. Мансарда №15 сверена со стороны [Голубиной](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.117303%2C49.790358&panorama%5Bdirection%5D=348%2C2&panorama%5Bfull%5D=true). В [объявлении 2023 года](https://flagma.ua/prodaietsia-chastyna-budynku-v-samomu-tsentri-mista-bila-tserkva-o15729209.html) указан гараж на участке №11, положение и габариты приблизительные. У №6, 8, 10 и 11 привязки оценочные. Для остальных семи есть частичная сверка. Год панорам, независимые фотографии всех сторон и расположение хозяйственных построек требуют уточнения.

Через Blender Python запустить tools/nechuy.py с ID 288074886–288074892 и 288074896–288074899. Детали в tools/pekarska.py. Сцены models/pek*.blend и экспорт maps/assets/pek*Kit.js подключены в maps/center.html и maps/club-lane.js. Изменены maps/city.js (фонарь у №11), tools/route-check.py (въезды), tools/city-inventory.py, реестры survey и CITY_PROGRESS.md. В Chrome из (823,708) смотреть к (830,704), проверить калитку и гараж. После первого сравнения освобождён въезд №10, сдвинут фонарь у №11, исправлены скаты гаража и окно мансарды.

Прошли повторное открытие сцен, экспорт, check-js, route-check, сверка реестра, sector-progress и centre-audit. На 44 ракурсах Chrome 59,96–60,04 FPS, без кадров дольше 50 мс. После последних исправлений повторно проверены №11 и №15.
