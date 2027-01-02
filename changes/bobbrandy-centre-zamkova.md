# Замковая, центр 0/0

Автор bobbrandy, ветка `bobbrandy/centre-zamkova`.

## Первые восемь участков

Восемь отдельных сцен домов 16, 20, 24, 26, 30, 32, 34, 36 с участками, подходами и разными оградами. У [№26](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.112226%2C49.789574&panorama%5Bdirection%5D=66%2C2&panorama%5Bfull%5D=true) видны вытянутые окна и светлые углы, у [№32](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.113441%2C49.790161&panorama%5Bdirection%5D=236%2C2&panorama%5Bfull%5D=true) охристые простенки и белые наличники. Год съёмки панорам не установлен.

Номер 24 спорный. [Фото от 1 марта 2012 года](https://domik.ua/uk/korysne/photoalbum/m-bila-cerkva-zamkova-vul-24-85294.html) и [панорама с меткой 22](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.112245%2C49.789131&panorama%5Bdirection%5D=62%2C2&panorama%5Bfull%5D=true) показывают близкие по виду верхние окна и синий навес. Координаты карточки расходятся с центром контура примерно на 42 м. С обратной стороны видны два этажа и отдельный светлый фронтон с меткой 24. Пока воспроизведён уличный фасад без вывески. Проверить границы корпусов и адреса до приёмки. Не подтверждены все дворы, ограждения и обратные стороны.

Для воспроизведения запустить tools/nechuy.py через Blender Python с ID из строк zcM16–zcM36 в survey/buildings.csv. Отделка в tools/zamkovi.py, модели в models/zcM*.blend, экспорт в maps/assets/zcM*Kit.js. Подключение maps/center.html и maps/club-lane.js, проверки tools/route-check.py, учёт tools/city-inventory.py, survey и CITY_PROGRESS.md. В Chrome из (517,913) смотреть на (527,912).

Проверены восемь Blender-сцен, 32 ракурса Chrome, check-js, route-check, пересборка инвентаря, sector-progress и centre-audit. Два дополнительных подхода №34 и №36 включены в проверку 72 проходов юго-востока. На Apple M4 в этом тесте 59,97–60,04 FPS, без кадров дольше 50 мс.

## Складские корпуса, гаражи и двор №25 · 14 из 35

Автор bobbrandy, ветка `bobbrandy/centre-zamkova`. В Blender заменены шесть старых процедурных построек. У двух смежных корпусов убраны окна на общей стене. На [западной части](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.112772%2C49.790117&panorama%5Bdirection%5D=305%2C2&panorama%5Bfull%5D=true) видны ниши с кирпичным обрамлением, [восточнее](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.113441%2C49.790161&panorama%5Bdirection%5D=341%2C2&panorama%5Bfull%5D=true) высокие окна. У [кирпичного здания](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.113001%2C49.789177&panorama%5Bdirection%5D=122%2C2&panorama%5Bfull%5D=true) добавлены диагональные решётки. Год панорам и независимые фото не установлены. Склад, гаражи, задние проходы и небольшая пристройка оценочные.

Запустить tools/nechuy.py для 131542633, 131542632, 284906147, 284906157, 284906160 и 284906158. Обновлены tools/zamkovi.py, models/zc*.blend и maps/assets/zc*Kit.js, подключение maps/center.html, maps/club-lane.js и maps/district.js, реестры survey, tools/city-inventory.py, tools/route-check.py и CITY_PROGRESS.md. Из (556,823) смотреть на (555,811). Прошли сверка 14 сцен и экспортов, 56 ракурсов Chrome, check-js, route-check, пересборка инвентаря, sector-progress и centre-audit.

## Дворы Замковых переулков · 29 из 35

Автор bobbrandy, ветка `bobbrandy/centre-zamkova`. В 15 сценах разделены жилые дома, гаражи и хозяйственные постройки. [Западный конец первого переулка](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.109716%2C49.790182&panorama%5Bdirection%5D=188%2C2&panorama%5Bfull%5D=true) дал ориентир для синей рамы и светлого фасада. У [развилки](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.110764%2C49.790106&panorama%5Bdirection%5D=119%2C2&panorama%5Bfull%5D=true) виден глухой кирпичный торец. На [втором переулке](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.111288%2C49.789767&panorama%5Bdirection%5D=294%2C2&panorama%5Bfull%5D=true) видны фрагменты заборов, гараж и фронтон. Год съёмки неизвестен. Четыре частичные сверки, остальные участки оценочные. Для приёмки нужны независимые фото и виды за ограждениями.

Для воспроизведения запустить tools/nechuy.py для идентификаторов zcY из survey/buildings.csv. Отделка в tools/zamkovi.py, исходники models/zcY*.blend, экспорт maps/assets/zcY*Kit.js. Изменены maps/center.html, maps/club-lane.js, tools/city-inventory.py, tools/route-check.py, survey и CITY_PROGRESS.md. Первоначальный подход к пристройке 284906134 перекрывала стена. Перенесён на свободную сторону, для проверки смотреть из (438,798) на (444,802).

Прошли повторная сверка 29 сцен с экспортом, 116 измерений Chrome, check-js, route-check, пересборка реестра, sector-progress и centre-audit. После переноса двери повторно проверены маршруты и сняты обновлённые ракурсы двух участков.

## Поворот у Млиновой и проспекта · 35 из 35

Автор bobbrandy, ветка `bobbrandy/centre-zamkova`. Шесть сцен замыкают партию. У [округлого корпуса](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.115818%2C49.790590&panorama%5Bdirection%5D=136%2C2&panorama%5Bfull%5D=true) воссозданы пояса облицовки, остекление и вентиляционные решётки, у [двухэтажного дома](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.115818%2C49.790590&panorama%5Bdirection%5D=213%2C2&panorama%5Bfull%5D=true) открытый балкон, дымоходы и светлая штукатурка. У мельницы с улицы видна кирпичная ограда, конфигурация постройки за ней неизвестна. Два участка частично сопоставлены, четыре оценочные. Независимые фото и даты панорам для этих шести участков не подтверждены.

Повторить через tools/nechuy.py для 287953621, 288074904, 288074905, 288074895, 1080793138 и 1080793143. Геометрия в tools/zamkovi.py, модели в models/zc*.blend и maps/assets/zc*Kit.js. Изменены maps/center.html и maps/club-lane.js, tools/city-inventory.py, tools/route-check.py, survey и CITY_PROGRESS.md. Из (836,767) смотреть на (845,777). Контрольный ракурс двора 287953621 приближен из-за листвы.

Все 35 сцен сверены с экспортами. Подтверждены 140 измерений Chrome на Apple M4, 59,94–60,04 FPS, без кадров дольше 50 мс. Прошли check-js, route-check, пересборка инвентаря, sector-progress и centre-audit. Экспорт центра 441/504, полная приёмка 0/504.
