# Голубиная в центре Белой Церкви

Автор bobbrandy, ветка `bobbrandy/centre-holubyna` от `3dea67e`.

## Перекрёсток с Симиренко · 2 из 35 экспортов

На [панораме 2011 года](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.118317%2C49.790982&panorama%5Bdirection%5D=224%2C2&panorama%5Bfull%5D=true) у №15/24 видны синие рамы, старая штукатурка и зелёная ограда. После сравнения с Chrome изменены сколы и добавлено дерево у ворот. У [№26/22](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.118317%2C49.790982&panorama%5Bdirection%5D=293%2C2&panorama%5Bfull%5D=true) сделаны заложенные проёмы, ограда с каменным основанием и условный щит с погрузчиками. На панораме метки 26 и 20 рядом, принадлежность стены требует уточнения. Кровля за стеной, входы и дворы оценочные. Независимые фотографии не подтверждены. Оба участка остаются на проверке.

Для повторения запустить `tools/nechuy.py` через Python с bpy по очереди с аргументами `287953614` и `288068003`. Сцены models/holub*.blend и экспорт maps/assets/holub*Kit.js подключены через maps/center.html и maps/club-lane.js. Открыть центр в Chrome у (941,737) и (945,715), проверить калитки и подходы. Обновлены tools/city-inventory.py, tools/route-check.py, реестры survey и CITY_PROGRESS.md.

Проверены повторное открытие сцен, экспорт, check-js, route-check, пересборка реестра, sector-progress и centre-audit. В Chrome на восьми ракурсах 59,99–60,03 FPS при ширине 1152, максимальный кадр 26,4 мс.
