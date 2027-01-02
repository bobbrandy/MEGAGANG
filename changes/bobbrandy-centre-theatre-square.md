# Театральная и окрестности

Автор bobbrandy, ветка bobbrandy/centre-theatre-square от a614096.

## Кинотеатр имени Довженко · 1/35

По [панораме 2011 года](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.118749%2C49.796735&panorama%5Bdirection%5D=315%2C5&panorama%5Bfull%5D=true) и [фото Panchenkov 2009 года](https://commons.wikimedia.org/wiki/File:Cinema_Bila_Tserkva.jpg) уточнены светлые переплёты, рёбра под козырьком, кант и каркас над ним. Вместо редких швов только над жалюзи добавлены два пояса мелкой плитки. Разделены плиты ступеней и боковых стенок. Шаг плит и устройство креплений оценочные. Для двора нужна независимая фотография. Статус частичный, см. survey/centre-panorama-notes.csv.

Запускать tools/cinema-site.py и tools/cinema-site-check.py в Python с bpy. Сцена models/cinema-108643516.blend и экспорт maps/assets/cinemaSite.js совпали по 30 размещениям. С Театральной осмотреть фасад и боковые магазины, затем пройти к лестнице за зданием и к синей двери со двора. Все пять точек survey/facade-views.csv доступны в Chrome. На Apple M4 при ширине 1152 минимум 59,98 FPS и максимум p95 19,3 мс в survey/facade-performance.csv. Счётчик sector-progress без новых принятых зданий.

Пройдены sh tools/check-js.sh и tools/route-check.py, 5016 позиций без расхождений.
