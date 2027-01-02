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
