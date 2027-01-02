# Замковая, центр 0/0

Автор bobbrandy, ветка `bobbrandy/centre-zamkova`.

## Первые восемь участков

Восемь отдельных сцен домов 16, 20, 24, 26, 30, 32, 34, 36 с участками, подходами и разными оградами. У [№26](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.112226%2C49.789574&panorama%5Bdirection%5D=66%2C2&panorama%5Bfull%5D=true) видны вытянутые окна и светлые углы, у [№32](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.113441%2C49.790161&panorama%5Bdirection%5D=236%2C2&panorama%5Bfull%5D=true) охристые простенки и белые наличники. Год съёмки панорам не установлен.

Номер 24 спорный. [Фото от 1 марта 2012 года](https://domik.ua/uk/korysne/photoalbum/m-bila-cerkva-zamkova-vul-24-85294.html) и [панорама с меткой 22](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.112245%2C49.789131&panorama%5Bdirection%5D=62%2C2&panorama%5Bfull%5D=true) показывают близкие по виду верхние окна и синий навес. Координаты карточки расходятся с центром контура примерно на 42 м. С обратной стороны видны два этажа и отдельный светлый фронтон с меткой 24. Пока воспроизведён уличный фасад без вывески. Проверить границы корпусов и адреса до приёмки. Не подтверждены все дворы, ограждения и обратные стороны.

Для воспроизведения запустить tools/nechuy.py через Blender Python с ID из строк zcM16–zcM36 в survey/buildings.csv. Отделка в tools/zamkovi.py, модели в models/zcM*.blend, экспорт в maps/assets/zcM*Kit.js. Подключение maps/center.html и maps/club-lane.js, проверки tools/route-check.py, учёт tools/city-inventory.py, survey и CITY_PROGRESS.md. В Chrome из (517,913) смотреть на (527,912).

Проверены восемь Blender-сцен, 32 ракурса Chrome, check-js, route-check, пересборка инвентаря, sector-progress и centre-audit. Два дополнительных подхода №34 и №36 включены в проверку 72 проходов юго-востока. На Apple M4 в этом тесте 59,97–60,04 FPS, без кадров дольше 50 мс.
