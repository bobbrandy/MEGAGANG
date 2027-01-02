# Максима Железняка, центр 0/0

Автор bobbrandy, ветка `bobbrandy/centre-zalizniaka`.

## Улица и переулок, первые 13 из 35

Собраны отдельные Blender-сцены для восьми домов на улице и пяти в переулке. У [№10](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.105740%2C49.789795&panorama%5Bdirection%5D=248%2C2&panorama%5Bfull%5D=true) добавлены ломаные скаты, светлая ограда с кирпичными столбами и труба. У [№8](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.105135%2C49.789605&panorama%5Bdirection%5D=129%2C2&panorama%5Bfull%5D=true) виден кирпичный торец, у [№13/27](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.105740%2C49.789795&panorama%5Bdirection%5D=315%2C2&panorama%5Bfull%5D=true) застеклённая пристройка. [№62](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.104842%2C49.790884&panorama%5Bdirection%5D=47%2C2&panorama%5Bfull%5D=true) частично виден с края квартала за зелёным штакетником.

Год панорам не установлен. Для №9 и 11 в переулке и №64, 66, 79, 81, 83, 85 и 87 на улице фасады оценочные. Вид с перекрёстка не позволяет надёжно различить дальние дома и сопоставить все метки с контурами. Для четырёх частично сверенных домов также нужны независимые фото, задние фасады и уточнение границ участков. В счётчик полностью принятых зданий эти объекты не входят.

Запустить tools/nechuy.py через Blender Python с OSM ID из survey/building-review.csv для моделей zal*. Отделка и участки в tools/zalizniaka.py, сцены models/zal*.blend, игровые комплекты maps/assets/zal*Kit.js, подключение maps/center.html и maps/club-lane.js. Реестры survey, tools/city-inventory.py и CITY_PROGRESS.md. В Chrome из (26,870) смотреть на (33,878), из (52,849) на (48,843). У №81, 83 и 87 укорочены дорожки, чтобы они не выходили на проезжую часть. В tools/route-check.py проверяются три точки внутри веранды и пять точек прохода к входу.

Прошли повторное открытие и сверка геометрии 13 Blender-сцен, 52 ракурса Chrome, check-js, route-check с проверкой веранды, пересборка инвентаря, sector-progress и centre-audit.

## Дружбы и магазин у перекрёстка, 17 из 35

Автор bobbrandy, ветка `bobbrandy/centre-zalizniaka`. На [панораме у перекрёстка](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.106088%2C49.789508&panorama%5Bdirection%5D=315%2C2&panorama%5Bfull%5D=true) виден магазин под синей арочной кровлей. Смоделированы торцы, перекрытие, витрины с веерными решётками, козырёк, вывески и площадка. Привязка магазина к контуру 280631133 без адреса предварительная. [Дома №3 и №5](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.106088%2C49.789508&panorama%5Bdirection%5D=201%2C2&panorama%5Bfull%5D=true) видны частично за транспортом, деревьями и забором. [У №7А](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.105018%2C49.788908&panorama%5Bdirection%5D=216%2C2&panorama%5Bfull%5D=true) соседняя метка 7/30. Все четыре объекта оценочные, дата панорамы неизвестна. Нужны независимые фотографии, сверка адресов, дворов и скрытых стен.

Для повтора запустить Blender Python с tools/nechuy.py по очереди для 279441865, 279441867, 280631133 и 1450768120. Витрины, буквы и кровля в tools/druzhby.py. Сцены models/dru*.blend и экспорт maps/assets/dru*Kit.js подключены через maps/center.html и maps/club-lane.js. Реестры survey, tools/city-inventory.py и CITY_PROGRESS.md. В Chrome из (78,892) смотреть на (72,883). В tools/route-check.py проверяются обе опоры и подход к двери.

Прошли повторное открытие и сверка геометрии 17 сцен Blender, 68 ракурсов Chrome для текущей партии, check-js, route-check с проверкой опор магазина, пересборка инвентаря, sector-progress и centre-audit. В повторной съёмке проверены торцы кровли и дорожка у №5.

## Замковая и три переулка · 35 из 35

Автор bobbrandy, ветка `bobbrandy/centre-zalizniaka`. Добавлены 18 участков. Для дома 2/2 в первом переулке сверены светлая кладка, узкие окна, зубчатый карниз и смещённый навес по [фотографии от 26 сентября 2015 года](https://commons.wikimedia.org/wiki/File:Житловий_будинок,_Біла_Церква-1.JPG). [С перекрёстка](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.111188%2C49.790334&panorama%5Bdirection%5D=332%2C2&panorama%5Bfull%5D=true) виден в основном передний ряд построек. Расстояния между окнами и точное положение входа оценочные.

Во втором переулке у [10А](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.111047%2C49.789363&panorama%5Bdirection%5D=332%2C2&panorama%5Bfull%5D=true) выделены красная кладка, белый портал и решётки, у [№12](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.111047%2C49.789363&panorama%5Bdirection%5D=250%2C2&panorama%5Bfull%5D=true) синий козырёк. Источники с привязкой к участкам в survey/building-review.csv. Год панорам не установлен, ряд адресов перекрыт соседними строениями. Задние стены, границы посадок, заборы и дворы требуют сверки. Окончательно принятых зданий нет.

Для повтора передать Blender Python скрипту tools/nechuy.py ID из строк zc в survey/buildings.csv. Отделка и участки в tools/zamkovi.py, модели в models/zc*.blend, экспорт в maps/assets/zc*Kit.js. Подключение через maps/center.html и maps/club-lane.js. Реестр и проверки в survey, tools/city-inventory.py, tools/route-check.py и CITY_PROGRESS.md. В Chrome для дома 2/2 смотреть из (453,752) на (442,758). На первом проходе у №10 упирались в соседний дом, а при замене старых моделей терялись две дорожки. Вход перенесён на свободную сторону, длины дорожек передаются из Blender.

Проверены все 35 сцен, их группы и экспорт, 140 ракурсов Chrome на Apple M4 (59,95–60,05 FPS, ни одного кадра дольше 50 мс). Прошли check-js, route-check, пересборка реестра, sector-progress и centre-audit. Экспорт центра 406/504. Производительность других устройств не измерялась.
