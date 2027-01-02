# Повторная сверка центра с улицы

Автор bobbrandy, ветка `bobbrandy/centre-facade-review`, основа bc39223.

## Ярослава Мудрого, 8 и Млиновая, 19

На [панораме дома № 8](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.114986%2C49.793761&panorama%5Bdirection%5D=220%2C12&panorama%5Bfull%5D=true) два ряда окон, рядом отдельный высокий дом № 10. Уточнены высота, уклон кровли, цоколь и два дерева. На [Млиновой, 19](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.115688%2C49.792055&panorama%5Bdirection%5D=90%2C12&panorama%5Bfull%5D=true) виден нижний ярус с рельефной кладкой и мансарда с зелёной облицовкой. Добавлены откосы, рёбра, кондиционеры и ограда. Даты панорам не установлены. По OSM этажей пять и четыре. Исходные данные сохранены. Обе записи спорные до независимой проверки. Положение входов, тыл, длина забора, проём, размеры и дальние стены оценочные.

Пересобрать в окружении с bpy командой `python tools/centre_flats.py 95928944` и повторить с 98616297. Исходники models/ctEight* и ctNineteen*, игровые ресурсы maps/assets/ctEightKit.js и ctNineteenKit.js. Высоты, размещение и препятствия в maps/district.js и center.html. Обновлены ракурсы в survey/building-review.csv и замеры в survey/facade-performance.csv.

Смотреть от (715, 415) к (708, 440) и от (765.6, 605) к (781, 605). Проверены две сцены и их экспорт, 10 видов Chrome, sh tools/check-js.sh, tools/route-check.py с тестом обеих секций и прохода, centre-audit и sector-progress. В восьми замерах на ширине 1152 средние 59,99–60,01 FPS, худший p95 18,4 мс.

Обновлён survey/centre-walks.csv. Прежняя таблица от 8fcf705 отличается на семи линиях. Запустил tools/centre-walks.py с review/osm-tiles для предыдущей веб-сборки 200a4f52c864df3f9ad22226.js и новой 3404f452b69b37fb32f5690c.js. Все 284 строки отчёта после 94 806 проб совпали побайтно. Прежние пересечения требуют разбора, в частности way/820435714.

## Млиновая, 9. Третий участок

[Уличный вид](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.116477%2C49.793677&panorama%5Bdirection%5D=136%2C12&panorama%5Bfull%5D=true) показывает побелку, два рельефных вазона и опоры козырька. В tools/mill-shops.py, models/millNine-154283274.blend и maps/assets/millNineKit.js обновлены детали. В maps/club-lane.js дерево перенесено к вазону, восемь проб ближе 85 см к стволу на way/820435714 устранены. В survey обновлены centre-walks и facade-performance. Историческая вывеска отличается, точная дата и двор не проверены.

Воспроизвести через bpy с аргументом 154283274, смотреть с (822, 425). Проверены четыре вида, повторное открытие сцены, check-js, route-check, centre-walks, три замера Chrome с p95 до 19,3 мс.
