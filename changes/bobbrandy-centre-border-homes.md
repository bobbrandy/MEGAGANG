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

## Пять участков возле плотины

tools/weir_lots.py генерирует models/weir* и maps/assets/weir*Kit.js. В maps/center.html, maps/district.js и maps/mill.js сохранены мост, плющ, материалы и проходы. Обновлены tools/city-inventory.py, survey и CITY_PROGRESS.md. Осмотр с моста у x=717, z=958. У мельницы три верхних проёма на торце, кирпичное обрамление и заложенный низ по [снимку сентября 2021](https://commons.wikimedia.org/wiki/File:Біла_Церква_водяний_млин_вересень_2021_%281%29.jpg). На [панораме у дороги](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.114851%2C49.789187&panorama%5Bdirection%5D=106%2C2&panorama%5Bfull%5D=true) видны бетонное ограждение и повреждения кирпича. Детали крыши и задней стены требуют проверки. У дома 28 сверены кирпич и решётки. Видимость 35 и 37а ограничена, оставлена прежняя трактовка по OSM. Дата панорам не установлена.

После переноса камер в узкие проходы проверены 20 видов Chrome. Проверены check-js, route-check с настилами плотины, сцены и сетки, инвентаризация, sector-progress и centre-audit. В этой ветке 11 экспортов и 44 замера, 59,96–60,04 FPS.

## Семь жилых и административных корпусов

В tools/centre_flats.py отдельные профили остекления, угловых лоджий, откосов, входов, клумб и кровель. models/ct*, maps/assets/ct*Kit.js, maps/center.html и maps/mlynova.js заменяют прежнюю отрисовку, survey и tools/city-inventory.py сохраняют статусы. Для проверки открыть в Chrome x=738, z=790, пройти на север к Млиновой, 24. На [панораме у №26](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.115354%2C49.790294&panorama%5Bdirection%5D=270%2C2&panorama%5Bfull%5D=true) видны светлый кирпич, роллеты, сплошное остекление и красная угловая секция. На №24 видны открытые балконы и розовый кирпич.

У Ярослава Мудрого, 8 и Млиновой, 19 видимая этажность расходится с OSM. До подтверждения сохранены уровни реестра, обе записи спорные. Северный угловой корпус и Замковая, 5 оценочные. Независимые фото, год и тыл остаются на проверке. Проверены 28 видов, check-js, route-check, сетки Blender, инвентаризация, sector-progress и centre-audit. По 18 участкам 72 замера, 59,94–60,08 FPS.

## Университет, 23 из 35

Пять корпусов с участками в models/uni*, maps/assets/uni*Kit.js, tools/academic_lots.py, maps/campus.js, district.js и center.html. Обновлены реестр survey, CITY_PROGRESS.md и проверки в tools. У главного входа (419, 692) проверьте лестницу у стены и свободную часть прохода. По [фото 2010 года](https://commons.wikimedia.org/wiki/File:Bila_Tserkva_Agrarian_University_DSC_0694_32-103-0055.jpg) и панораме уточнены опоры. Фронтон, надпись, тылы и три соседних корпуса требуют сверки. Год панорамы неизвестен.

Проверены check-js, route-check, сцены и экспорт 23 зданий, 92 вида Chrome с замерами. Худший p95 19,3 мс. Полной приёмки пока нет.

## Замковая гора и жилые комплексы, 28 из 35

Перенёс прежнюю геометрию в пять редактируемых сцен models/hill*.blend. Разделил участки и здания, уточнил вход спортзала и цвет стен, швы площадки органного зала, кладку храма и освещение входа «Ривьеры». Экспорт из сохранённой сцены командой `python tools/landmark_export.py models/hillSport-135739158.blend` в среде с bpy. В maps/center.html, castle-hill.js, district.js, roofs.js, shevchenko.js подключены maps/assets/hill*Kit.js вместо прежних построителей. Сохранены игровые проходы и отдельное окружение. Обновлены survey, tools/city-inventory.py и CITY_PROGRESS.md.

Проверить органный зал (346, 698), храм (280, 687), спортзал (241, 635), «Ривьеру» (160, 270), «Династию» (986, 220). Виды с улицы в реестре без подтверждённых дат. На панорамах у двух ЖК старая застройка, у храма забор. Нужна дополнительная сверка по [Ривьере](https://nerukhomi.ua/ukr/n-zhk-riviera-m-bila-tserkva/stroitelstvo/) и [Династии](https://dom.ria.com/uk/novostroyka-zhk-dynastia-bc-6918/hod-stroitelstva/), дворам, боковым стенам и отделке. Прорисовка швов кладки упрощена.

Повторный экспорт совпал по контрольным суммам. Прошли check-js, route-check, сверка реестра, sector-progress, centre-audit и сравнение 28 сцен. В 112 замерах Chrome худший p95 19,6 мс, один кадр более 50 мс. Спортзал дополнительно осмотрен со стороны входа выше склона. Центр 504/504 экспортов и 0/504 полностью принятых.
