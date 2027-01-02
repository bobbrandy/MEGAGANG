# Восточные улицы центра

Автор bobbrandy, ветка `bobbrandy/centre-east-lanes` от `e1cd213`.

## Нечуя-Левицкого, №9–14 · 6 из 35

Сверены панорамы 2011 года со стороны [№9](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.117953%2C49.792495&panorama%5Bdirection%5D=65%2C2&panorama%5Bfull%5D=true), [№10](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.117953%2C49.792495&panorama%5Bdirection%5D=150%2C2&panorama%5Bfull%5D=true), [№11–13](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.118519%2C49.792250&panorama%5Bdirection%5D=83%2C2&panorama%5Bfull%5D=true) и [чётной стороны](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.118519%2C49.792250&panorama%5Bdirection%5D=209%2C2&panorama%5Bfull%5D=true). Воссозданы широкое окно с жалюзи, арка над входом, карниз и опоры для лозы, навесы, щипцовые стены и ограды. При проверке в Chrome исправлена ориентация обоих фронтонов №13.

У №12 и №14 видны фрагменты кровель и пристроек. Их привязка требует подтверждения. Остальные фасады сверены частично. Независимые фото не найдены. Задние стороны, расположение входов и глубина участков оценочные. Для приёмки нужно проверить и промежутки между соседними оградами.

Для воспроизведения запустить Blender Python с `tools/nechuy.py 288015058` для №13. Остальные идентификаторы приведены в houses. Исходники models/nech*.blend, экспорт maps/assets/nech*Kit.js, подключение maps/center.html и maps/club-lane.js. Изменены tools/city-inventory.py, tools/route-check.py, таблицы survey и CITY_PROGRESS.md. В Chrome смотреть от (978,593) к (983,584). Подход №14 уже учитывался до замены, поэтому у шести зданий пять дополнительных маршрутов к воротам.

Прошли повторное открытие и экспорт Blender, check-js, route-check, сверка реестра, sector-progress и centre-audit. В 24 ракурсах Chrome получено 59,98–60,03 FPS без кадров длиннее 50 мс.
