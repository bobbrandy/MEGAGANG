# Восточные улицы центра

Автор bobbrandy, ветка `bobbrandy/centre-east-lanes` от `e1cd213`.

## Нечуя-Левицкого, №9–14 · 6 из 35

Сверены панорамы 2011 года со стороны [№9](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.117953%2C49.792495&panorama%5Bdirection%5D=65%2C2&panorama%5Bfull%5D=true), [№10](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.117953%2C49.792495&panorama%5Bdirection%5D=150%2C2&panorama%5Bfull%5D=true), [№11–13](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.118519%2C49.792250&panorama%5Bdirection%5D=83%2C2&panorama%5Bfull%5D=true) и [чётной стороны](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.118519%2C49.792250&panorama%5Bdirection%5D=209%2C2&panorama%5Bfull%5D=true). Воссозданы широкое окно с жалюзи, арка над входом, карниз и опоры для лозы, навесы, щипцовые стены и ограды. При проверке в Chrome исправлена ориентация обоих фронтонов №13.

У №12 и №14 видны фрагменты кровель и пристроек. Их привязка требует подтверждения. Остальные фасады сверены частично. Независимые фото не найдены. Задние стороны, расположение входов и глубина участков оценочные. Для приёмки нужно проверить и промежутки между соседними оградами.

Для воспроизведения запустить Blender Python с `tools/nechuy.py 288015058` для №13. Остальные идентификаторы приведены в houses. Исходники models/nech*.blend, экспорт maps/assets/nech*Kit.js, подключение maps/center.html и maps/club-lane.js. Изменены tools/city-inventory.py, tools/route-check.py, таблицы survey и CITY_PROGRESS.md. В Chrome смотреть от (978,593) к (983,584). Подход №14 уже учитывался до замены, поэтому у шести зданий пять дополнительных маршрутов к воротам.

Прошли повторное открытие и экспорт Blender, check-js, route-check, сверка реестра, sector-progress и centre-audit. В 24 ракурсах Chrome получено 59,98–60,03 FPS без кадров длиннее 50 мс.

## Переулок Петра Лебединцева, №5, 7, 9 и 11 · 10 из 35

Автор bobbrandy, ветка `bobbrandy/centre-east-lanes`. Добавлены четыре дома и участки с оградами, посадками и подходами. Гараж с мансардой входит в участок, отдельного здания в счётчик не добавляет. Использованы виды 2011 года на [гараж и соседний дом](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.118648%2C49.793154&panorama%5Bdirection%5D=175%2C2&panorama%5Bfull%5D=true), [мятный фронтон](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.118233%2C49.793425&panorama%5Bdirection%5D=206%2C2&panorama%5Bfull%5D=true) и [красную ограду](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.117754%2C49.793736&panorama%5Bdirection%5D=264%2C2&panorama%5Bfull%5D=true). Номера на панорамах расходятся с OSM, особенно у №5 и №11. Границы, привязка гаража, входы и дворы требуют независимых фотографий. Состояние домов сегодня не подтверждено.

Blender Python с `tools/nechuy.py 288015049` пересобирает №5. Остальные идентификаторы 288015050–288015052. Сцены models/lebLane*.blend и экспорт maps/assets/lebLane*Kit.js подключены через maps/center.html и maps/club-lane.js. Изменены tools/city-inventory.py, tools/route-check.py, таблицы survey и CITY_PROGRESS.md. В Chrome смотреть из (992,488) в сторону (983,498). Следующему участнику стоит проверить границу с одноимённой улицей. При запросе вида её южного въезда Яндекс показывает [соседнюю улицу Нечуя-Левицкого](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.117698%2C49.792631&panorama%5Bdirection%5D=42%2C2&panorama%5Bfull%5D=true).

Прошли повторное открытие сцен, экспорт, check-js, route-check, сверка реестра, sector-progress и centre-audit. В 16 ракурсах Chrome получено 59,98–60,03 FPS без кадров длиннее 50 мс. Все 22 подхода в группе свободны.

## Улица Петра Лебединцева · 15 из 35

Автор bobbrandy, ветка `bobbrandy/centre-east-lanes`. Четыре жилых участка №4, 5, 7 и 9 и вытянутый корпус без номера получили редактируемые сцены с подходами. Все пять остаются оценочными. На [северном въезде](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.116674%2C49.793883&panorama%5Bdirection%5D=145%2C2&panorama%5Bfull%5D=true) обзор закрыт магазинами. На [южном въезде](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.117698%2C49.792631&panorama%5Bdirection%5D=47%2C2&panorama%5Bfull%5D=true) видны ограждения и часть кровель. Панорамы 2011 года использованы для общей стилистики. Отделка, окна, входы, ворота и посадки конкретных домов требуют прямой съёмки и независимых фотографий. Назначение корпуса не подтверждено.

Для №9 запустить Blender Python с `tools/nechuy.py 288015055`. См. models/lebStreet*.blend, maps/assets/lebStreet*Kit.js, maps/center.html и maps/club-lane.js. Проверить от (934,518) в сторону (941,512). Для №4 и №7 контрольные камеры перемещены из-за соседских оград. Обновлены tools/city-inventory.py, tools/route-check.py, таблицы survey и CITY_PROGRESS.md.

Исправлены 18 ссылок survey/building-review.csv для Нечуя-Левицкого и переулка Петра Лебединцева. Угол обзора отделён от координат. В tools/building_review.py добавлена проверка числовых пар, диапазона координат и повторных параметров. Проверены 284 записи и семь некорректных вариантов. Проверка формата не подтверждает соответствие адреса изображению.

Прошли повторное открытие сцен, экспорт, check-js, route-check, сверка реестра, sector-progress и centre-audit. Проверено 20 ракурсов Chrome и 26 проходов группы.

## Симиренко, №5, 7, 8, 9, 11 и корпус без номера · 21 из 35

Автор bobbrandy, ветка `bobbrandy/centre-east-lanes`. По панорамам 2011 года сверены [красный кирпич и арочный козырёк №5](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.116853%2C49.792029&panorama%5Bdirection%5D=350%2C2&panorama%5Bfull%5D=true), [деревянный фронтон №8](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.116853%2C49.792029&panorama%5Bdirection%5D=195%2C2&panorama%5Bfull%5D=true), [гараж и двор перед №7](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.116853%2C49.792029&panorama%5Bdirection%5D=86%2C2&panorama%5Bfull%5D=true), [ограды у №9 и №11](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.117371%2C49.791737&panorama%5Bdirection%5D=100%2C2&panorama%5Bfull%5D=true). Для корпуса без номера привязка ориентировочная. Гараж включён в участок и отдельно не засчитан. Нет подтверждённых независимых снимков. Тыльные стороны, дворовая застройка и фактические границы требуют повторной сверки.

Для гаража и корпуса запустить Blender Python с `tools/nechuy.py 288048019`, в Chrome смотреть от (879,624) к (885,615). Остальные идентификаторы указаны в houses. Сцены models/sim*.blend, экспорт maps/assets/sim*Kit.js, подключение maps/center.html и maps/club-lane.js. Реестры survey, CITY_PROGRESS.md, tools/city-inventory.py и tools/route-check.py. Добавлена проверка трёх точек внутри гаража и прохода сбоку.

Прошли повторное открытие сцен, экспорт, check-js, route-check, сверка реестра, sector-progress и centre-audit. Проверено 24 ракурса Chrome, проход сбоку от гаража и 67 подходов группы.

## Симиренко до перекрёстка с Голубиной · 35 из 35

Автор bobbrandy, ветка `bobbrandy/centre-east-lanes`. Ещё 14 сцен с участками. По панорамам 2011 года выделены [эркер и решётки №14](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.117371%2C49.791737&panorama%5Bdirection%5D=222%2C2&panorama%5Bfull%5D=true), [фронтон №13](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.117687%2C49.791482&panorama%5Bdirection%5D=68%2C2&panorama%5Bfull%5D=true) и [угловая ограда](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.117987%2C49.791241&panorama%5Bdirection%5D=107%2C2&panorama%5Bfull%5D=true). Для углового дома сохранён адрес OSM 17/24, на панораме 17/26. №10, 21, 26, 28, 30 и 32 оценочные. Остальные восемь сверены частично. Независимые фото, задние фасады и границы дворов требуют проверки. 35 обозначает новые экспорты, полная приёмка остаётся открытой.

Для повторения запустить в Blender Python `tools/nechuy.py 288068011` с модулем `tools/sim_details.py`, открыть центр в Chrome и подойти к №14 со стороны улицы. Проверить выступ эркера и проход у калитки. Сцены в models, комплекты в maps/assets, подключение в maps/center.html и maps/club-lane.js. Изменены tools/city-inventory.py, tools/route-check.py, реестры survey и CITY_PROGRESS.md.

Проверены открытие сцен, экспорт, check-js, route-check (83 двора, 127 входов и 67 подходов), пересборка реестра, sector-progress и centre-audit. На 56 ракурсах в Chrome на Apple M4 при ширине 1152 получено 59,97–60,05 FPS без кадров дольше 50 мс.
