# Центр, дома у границы сектора и берег

Автор bobbrandy, ветка `bobbrandy/centre-border-homes`.

## Три участка

Бандеры, 26 и 30а, третий Замковый переулок, 1. В tools/nechuy.py и tools/court_yards.py добавлены фронтон, карниз, угловая кладка, водостоки, ограды и клумбы. Сцены models/cy26*, cy30a* и cyLane1* подключены из maps/assets через maps/center.html и maps/club-lane.js. Реестр survey, CITY_PROGRESS.md, tools/city-inventory.py и tools/route-check.py обновлены. Проверить южную границу у x=80, z=979. Сохранить исключение этих домов из повторной отрисовки соседним сектором.

Панорамы из survey/building-review.csv показывают фрагменты за оградой и соседними домами. Номера на Бандеры расходятся с геометрией участков, не подтверждены дальние стены и год съёмки. Все три оценки требуют фото. Проверены Blender, экспорт, check-js, route-check, инвентаризация, sector-progress, centre-audit и 12 ракурсов Chrome, 59,98–60,04 FPS.

## Навес на пляже

По [виду с дорожки](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.106219%2C49.793921&panorama%5Bdirection%5D=249%2C2&panorama%5Bfull%5D=true) добавлен наклонный экран под пологой крышей. tools/river_shelter.py собирает models/rosShade-1070812860.blend и maps/assets/rosShadeKit.js. maps/west-bank.js и maps/center.html загружают комплект и закрывают проход под низкой кромкой. Стойки и фундаменты разделены по коллекциям. Год, размеры и дальняя сторона требуют независимой проверки. Обновлены реестры survey, tools/city-inventory.py и CITY_PROGRESS.md.

Проверить x=58, z=427 вдоль берега. tools/route-check.py проверяет 61 точку внутри и у низкой кромки. Пройдены check-js, route-check, сверка Blender, повторная инвентаризация, sector-progress и centre-audit. Проверены четыре игровых вида, сквозной проход сохранён.

## Автостанция и клиника на Млиновой

tools/mlynova_station.py экспортирует models/mlStation* и models/mlClinic* в maps/assets. В maps/center.html, maps/district.js и maps/mlynova.js сохранены точки прохода и высота четырёх ступеней. Обновлены survey, tools/city-inventory.py и CITY_PROGRESS.md. Проверить посадочные места 2–4 у x=743, z=684 и лестницу у x=769, z=718. Вывеска станции поднята над номерами платформ.

[Вид на клинику](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.115209%2C49.790985&panorama%5Bdirection%5D=76%2C2&panorama%5Bfull%5D=true) показывает белый фасад, закругление и красную крышу. [Клиника](https://beladent.com.ua/stomat/kontaktyi/) подтверждает адрес. У автостанции часть стен закрыта транспортом. Годы, актуальная кровля и тыл требуют независимых снимков. Обе записи частичные.

Проверены check-js, route-check, исходники и сетки, инвентаризация, sector-progress и centre-audit. После переноса вывески и доработки кровли повторены восемь камер Chrome. Всего по шести участкам 24 замера, 59,98–60,04 FPS.
