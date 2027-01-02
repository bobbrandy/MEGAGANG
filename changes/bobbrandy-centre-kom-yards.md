# Дворы Комендантской

Автор bobbrandy, ветка `bobbrandy/centre-kom-yards`.

## Пять построек у театра

Предварительная реконструкция по контурам OSM. Уличный [вид 2011 года](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.112362%2C49.796924&panorama%5Bdirection%5D=141%2C2&panorama%5Bfull%5D=true) не показывает внутренние фасады. Независимой фотографии не найдено. Проверить на месте назначение, скаты крыш, двери, облицовку и участки. В зачёт полной приёмки не включать.

Для повторного экспорта выполнить tools/kom-courts.py в окружении bpy с одним аргументом OSM за запуск для 1058015870, 1058015872, 1058015873, 1058015874, 1058015878. Сцены в models, игровые данные в maps/assets. Привязка в maps/center.html, maps/district.js и maps/club-lane.js использует первую точку контура независимо от направления обхода. У сарая пропускается отрезок короче метра при нумерации игровых стен. Обновлены tools/city-inventory.py, tools/route-check.py, survey и CITY_PROGRESS.md.

В Chrome осмотреть двор из (541,169), (551,148), (538,129), (529,103) и (550,94). После обнаружения трёх перекрытых подходов перенесены двери, сокращено число ворот, проверены повторно 20 зданий. Пройдены sh tools/check-js.sh, tools/route-check.py, повторное открытие пяти сцен с проверкой обеих коллекций, tools/sector-progress.py и tools/centre-audit.py. Проверены виды с земли и сверху. Пять экспортов из 35 в партии.

Регенерация реестра совпала для пяти объектов. В 15 замерах Chrome при ширине 1152 получено 59.93–60.03 FPS.

## Книжная фабрика, Леся Курбаса, 4 · 6 из 35

Автор bobbrandy, ветка `bobbrandy/centre-kom-yards`. [Панорама 2011 года](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.113779%2C49.795737&panorama%5Bdirection%5D=348%2C0&panorama%5Bfull%5D=true) и [контакты предприятия](https://bc-book.com.ua/index.php/kontakty). На сайте схема проезда. Независимую фотографию фасада найти не удалось. На панораме виден передний корпус 108639477. В сравнении из (628,195) уточнены кирпич, решётки, перемычки, небольшая табличка, вылет козырька. Текст таблички не читается. Остались расхождения в рисунке кладки, форме и расположении деревьев, нет побелки стволов. Второй раз этот корпус не засчитывать.

Новая сцена 223252124 относится к задней части комплекса. Убран дублирующий парадный вход в зазоре между корпусами. Восстановлены скаты по плану крыши, смоделированы двор и подъезд со стороны открытой площадки. Расположение служебных дверей, окон и назначение помещений оценочные. Для экспорта через bpy запустить tools/press-yard.py и tools/kurbasa-four.py. Обновлены models, maps/assets, maps/club-lane.js и maps/center.html, реестр survey, tools/city-inventory.py, tools/route-check.py и CITY_PROGRESS.md.

В Chrome из (580,146) осмотреть площадку, из (622,147) боковую стену, у (625,193) пройти ступени. По результатам сравнения разделено покрытие на малые плиты, чтобы грунт не закрывал проезд. Повторный кадр подтверждает исправление. Шесть замеров при ширине 1152 дали 59,97–60,01 FPS. Воспроизведение реестра для обоих контуров прошло.

Прошли sh tools/check-js.sh и tools/route-check.py, включая проходы к обоим входам, ограничители, ступени и тротуар.

## Хозяйственные дворы фабрики и гостиницы · 15 из 35

Автор bobbrandy, ветка `bobbrandy/centre-kom-yards`. Девять участков по OSM. У фабрики перенесены в Blender гаражный ряд и сарай, севернее Комендантской добавлен длинный хозяйственный корпус. В шести дворовых постройках возле гостиницы сохранены ранее заданные стороны входа, ширина и цвет дверей. [Панорама 2011 года](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.114515%2C49.796694&panorama%5Bdirection%5D=226%2C4&panorama%5Bfull%5D=true) показывает фасад гостиницы и не открывает двор. [Описание гостиницы](https://stejka.com/ukr/kievskaja/belaja_cerkov/gostinica/kiev2/) упоминает стоянку. Два места и упоры размещены ориентировочно. Для всех девяти объектов нужны независимые фото и сверка на месте.

Для повторного экспорта выполнить tools/kom-courts.py через bpy отдельно для 1058013869, 1058015868, 1058015881 и 1058005747–1058005752. Модели в models, экспорт в maps/assets. Подключены в maps/center.html и maps/club-lane.js, удалена старая генерация из maps/district.js и maps/trade-square.js. В maps/environment.js перенесены два дерева на свободный газон и исключены кусты на подъездах. Обновлены tools/city-inventory.py, tools/route-check.py, survey и CITY_PROGRESS.md.

В Chrome из (563,162) пройти вдоль шести ворот, из (573,198) проверить сарай, из (620,127) проверить въезд между парковкой и соседним зданием. По результатам проверки крайние столбики гаражей перенесены на 19 см к углам. Просмотрены 37 ракурсов, проверены непустые коллекции девяти сцен. По контурам участки мощения не пересекают соседние здания.

Прошли sh tools/check-js.sh, tools/route-check.py, аудит центра и сверка реестра. Для девяти объектов в 27 замерах Chrome при ширине 1152 получено 59,97–60,03 FPS.

## Преображенская, 9 и 11 · 17 из 35

Автор bobbrandy, ветка `bobbrandy/centre-kom-yards`. В прежней сцене два одинаковых двухэтажных фасада с парадными дверями на улицу. На панорамах 2011 года видны окна на первом этаже, палисадники, разные балконы и третий этаж № 11.

- [№ 9](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.115253%2C49.793684&panorama%5Bdirection%5D=17%2C5&panorama%5Bfull%5D=true) и [западный угол](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.114986%2C49.793761&panorama%5Bdirection%5D=65%2C5&panorama%5Bfull%5D=true). Воссозданы балконы разной ширины, двухцветные рамы, слуховые окна, дымоходы и бетонная ограда. [Визиком](https://maps.visicom.ua/c/30.11517%2C49.7938%2C17/f/ADR3K0MY2UMMCHN7UR?lang=uk) подтверждает адрес.
- [№ 11](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.115697%2C49.793606&panorama%5Bdirection%5D=38%2C24&panorama%5Bfull%5D=true) и [восточный торец](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.115957%2C49.793561&panorama%5Bdirection%5D=320%2C10&panorama%5Bfull%5D=true). Уточнены высота, расположение фиолетовых и зелёных рам, решётка открытого балкона и ограждение кровли.

В tools/preob-houses.py запускать через bpy по очереди с 96712813 и 96712810. Сцены в models, экспорт в maps/assets. Подключены maps/center.html, maps/club-lane.js и maps/district.js. Обновлены survey, tools/city-inventory.py, tools/route-check.py и CITY_PROGRESS.md. В Chrome из (734,424) и (766,433) сравнить с панорамами, затем отойти к (726,434) и (764,441). При повторном просмотре скорректированы посадки, добавлены слуховые окна и открытая секция под навесом. В игре летняя листва частично закрывает балконы. Независимые фото не найдены, расположение дворовых дверей, размеры и не видимые на снимках стены требуют сверки.

Прошли sh tools/check-js.sh, tools/route-check.py, аудит центра, открытие обеих сцен, сверка реестра, 13 ракурсов в Chrome. Проверены тротуары, ограда и проходы к дверям. Шесть замеров при ширине 1152 дали 59,99–60,01 FPS.

## Млинова, 4 и 4-А

Автор bobbrandy, ветка bobbrandy/centre-kom-yards. По [панораме 2011 года](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.116987%2C49.794070&panorama%5Bdirection%5D=285%2C8&panorama%5Bfull%5D=true) заменены прямоугольные витрины № 4 на пять арок, проработаны кирпичные стены, торцы, открытые и застеклённые балконы, ступени и посадки. Названия заведений оставлены из игры, вывески 2011 года отличаются. Со [стороны двора](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.116674%2C49.793883&panorama%5Bdirection%5D=286%2C7&panorama%5Bfull%5D=true) добавлена зелёная ограда с проёмом. № 4-А закрыт деревьями, окна и балконы оценочные. Для обоих домов нужны независимые фотографии, сверка двора, ограды и входов.

Запускать tools/mill-four.py в окружении bpy с 96712812 и 96712811 отдельно. Общие окна и балконы из tools/preob-houses.py вынесены в tools/flats_joinery.py. Сцены models, ресурсы maps/assets, подключение maps/center.html и maps/club-lane.js. Обновлены survey, tools/city-inventory.py, tools/route-check.py и CITY_PROGRESS.md. В Chrome проверить фасад из (859,381), двери из (834,362), ограду из (837,402) и проход к № 4-А из (807,387). Сцены повторно открыты в Blender, проверена геометрия экспорта, повторная сборка реестра и виды в Chrome.

Прошли sh tools/check-js.sh, tools/route-check.py (34 двора и 71 лестница), аудит центра и шесть замеров tools/city-check.py при ширине 1152 на Apple M4. Получено 59,94–60,01 FPS. После просмотра затемнена подложка вывески и добавлены два дерева.

## Млинова, 6, 7 и 9

Автор bobbrandy, ветка bobbrandy/centre-kom-yards. Панорамы Яндекса 2011 года подписаны старым названием улицы Гагарина.

- [№ 6](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.116477%2C49.793677&panorama%5Bdirection%5D=288%2C4&panorama%5Bfull%5D=true) и [южная сторона](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.116322%2C49.793390&panorama%5Bdirection%5D=318%2C4&panorama%5Bfull%5D=true). В игре четыре этажа, шесть арок, синий козырёк, четыре пары балконов и киоск. [Справочник](https://misto.biz.ua/bila-tserkva/company/item-9-2/) подтверждает адрес «Спортек».
- [№ 7](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.116674%2C49.793883&panorama%5Bdirection%5D=156%2C4&panorama%5Bfull%5D=true). Один этаж со стороны улицы, решётки, спутниковые антенны, две клумбы, исторические названия магазинов. У № 6 и 7 исходный атрибут OSM в survey/buildings.csv остаётся равным двум этажам. В игре использована видимая этажность. Перепроверить при наличии новых фото.
- [№ 9](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.116477%2C49.793677&panorama%5Bdirection%5D=136%2C4&panorama%5Bfull%5D=true). Два крыльца, вазоны, дерево и ворота с круглыми вставками до стены № 7. Название «Кіт і пес» оставлено из игры, на снимке видна другая вывеска. Независимые фото не подтверждены. Во всех трёх сценах дворы, крыши и невидимые стены оценочные.

Запустить tools/mill-shops.py через bpy отдельно с 96712817, 154283273 и 154283274. Общий профиль арки из tools/mill-four.py вынесен в tools/mill_arch.py. Сцены в models, ресурсы в maps/assets. Подключены maps/center.html, maps/club-lane.js и maps/district.js. Обновлены tools/city-inventory.py, tools/route-check.py, survey и CITY_PROGRESS.md. Точки обзора в Chrome (822,425), (837,402), (816,430). Повторно проверен вид из прохода за магазином (846,430). Прошли повторное открытие и сравнение сеток в Blender, sh tools/check-js.sh, 37 проверок подходов, 78 лестниц и обе новые преграды в tools/route-check.py.

## Млинова, 8

Автор bobbrandy, ветка bobbrandy/centre-kom-yards. По панорамам 2011 года со стороны [Млиновой](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.116322%2C49.793390&panorama%5Bdirection%5D=249%2C4&panorama%5Bfull%5D=true), [Преображенской](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.116058%2C49.793543&panorama%5Bdirection%5D=177%2C4&panorama%5Bfull%5D=true) и [южной стороны](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.116146%2C49.793011&panorama%5Bdirection%5D=345%2C4&panorama%5Bfull%5D=true) уточнены кирпичный карниз, пять осей окон, козырьки балконов, тамбуры и посадки. По [фото 14 и 15 DIM.RIA](https://dom.ria.com/uk/realty-prodaja-kvartira-belaya-tserkov-tsentr-melnichnaya-gagarina-ulitsa-33449105.html) выбраны серая облицовка и вывеска ПриватБанка вместо старой вывески другого банка. Год фотографий неизвестен. «Буквоїд» оставлен по игре и старой панораме. Задняя стена видна лишь сквозь деревья, дворовая дверь, расположение посадок и кровля требуют проверки.

Запустить tools/mill-eight.py в окружении bpy. В models/millEight-95929665.blend разделены дом и участок, ступени имеют отдельную сетку. Экспорт maps/assets/millEightKit.js подключён в maps/center.html и maps/club-lane.js. Изменены tools/city-inventory.py, tools/route-check.py, реестры survey и CITY_PROGRESS.md. В Chrome осмотреть фасад из (815,468), входы из (792,440) и (799,488), двор из (769,454). При первом тесте верхние ступени оказались слишком близко к стенкам тамбуров для радиуса персонажа 0,6 м. Удлинены все три площадки, отдельно проверяются препятствия и три траектории к каждому входу.

После исправления прошли повторное открытие и сравнение сеток в Blender, sh tools/check-js.sh, tools/route-check.py (81 лестница и 38 объектов с подходами), сверка реестра, аудит центра и просмотр восьми ракурсов в Chrome. На Apple M4 в четырёх замерах при ширине 1152 получено 59,99–60,02 FPS.

## Млинова, 10 · Никольская церковь

Автор bobbrandy, ветка bobbrandy/centre-kom-yards. Перенесена в Blender малая церковь OSM 95929666. У соседнего собора тот же адрес и другая геометрия, его модель здесь не менялась. Снято прежнее построение геометрии в maps/castle-hill.js, в maps/center.html подключён maps/assets/nicholasKit.js. Запуск tools/nicholas.py с bpy собирает models/nicholas-95929666.blend по точкам OSM. Корпус и участок в отдельных коллекциях. Обновлены survey, tools/city-inventory.py, tools/route-check.py и CITY_PROGRESS.md.

- [Панорама Яндекса, 2011](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.116146%2C49.793011&panorama%5Bdirection%5D=295%2C4&panorama%5Bfull%5D=true) показывает соседство с собором и оградой. Часть здания за деревьями.
- [Южная стена, 2009](https://commons.wikimedia.org/wiki/File:Микільська_церква_%28Біла_Церква%29_001.JPG) и [общий вид, 2015](https://commons.wikimedia.org/wiki/File:7._Біла_Церква_Микільська_церква.jpg) использованы для трёх окон, пилястр, серого цоколя, мощения и двухрожкового фонаря.
- [Входы, 2014](https://commons.wikimedia.org/wiki/File:Bila_Tserkva_Gagarina_10_Mykil%27s%27ka_Tserkva_...02...2_%28YDS_6128%29.JPG) и [вид с улицы, 2021](https://commons.wikimedia.org/wiki/File:Біла_Церква_P1930063_Микільська_церква.jpg) уточняют разные козырьки, форму фронтонов, светлые барабаны и позолоту куполов. Фотографии в игру не включались.

В Chrome осмотреть из (740,483), (768,500), (775,466) и (746,459). Три линии прохода к каждой двери проверяются в nicholasEntries. Сохранены существующие ограждения участка. Размеры барабанов, стыки кровель, северная стена и посадки требуют дополнительной сверки. Положение фонаря оценочное.

Прошли повторное открытие и сверка сеток в Blender, sh tools/check-js.sh, tools/route-check.py, аудит центра и повторная генерация реестра. Просмотрены восемь ракурсов в Chrome. На Apple M4 четыре замера шириной 1152 дали 60,00–60,02 FPS.

## Млинова, 10 · Спасо-Преображенский собор

Автор bobbrandy, ветка bobbrandy/centre-kom-yards. Собор занимает пять контуров OSM. У всех частей одна точка привязки и общая отметка пола. Это один собор, отдельно от соседней Никольской церкви. Пояснение добавлено в tools/sector-progress.py и CITY_PROGRESS.md. Статус частичный. Четыре из пяти контуров описывают закруглённые участки на стыках крыльев.

Выполнить tools/transfiguration.py через bpy отдельно с 95928875, 154284455, 154284456, 154284457, 154284460. В models сохранены transfiguration и soborSW, soborSE, soborNE, soborNW с группами корпуса и участка, в maps/assets лежат соответствующие Kit.js. Подключение и препятствия в maps/center.html и maps/castle-hill.js заменяют прежнее построение в maps/district.js. Высоты площадок и расположение колонн берутся из экспорта. Обновлены tools/city-inventory.py, tools/route-check.py, реестры survey и журнал замеров.

- [Вид от ворот 2011 года](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.114425%2C49.792745&panorama%5Bdirection%5D=60%2C6&panorama%5Bfull%5D=true), [главный вход 2015 года](https://commons.wikimedia.org/wiki/File:7._Біла_Церква_%28Спасо-Преображенський_собор%29.jpg) и [фото 2022 года](https://commons.wikimedia.org/wiki/File:Bila_cerkva_transfiguration_church.jpg) показывают шесть колонн, треугольный фронтон и позолоченный купол. Воссозданы открытый проход, фрагмент ограды, фонари и посадки. Иконография и надпись на фризе не воспроизведены, медальон упрощён.
- [Со стороны Млиновой](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.116146%2C49.793011&panorama%5Bdirection%5D=270%2C6&panorama%5Bfull%5D=true), [восточная дверь в 2010 году](https://commons.wikimedia.org/wiki/File:32-103-0004_DSC_0654.jpg) и [угловая часть в 2014 году](https://commons.wikimedia.org/wiki/File:Bila_Tserkva_Gagarina_10_Spaso-Preobrazhens%27kiy_Sobor_...06...2_%28YDS_6121%29.JPG) помогли исключить лишние колонны у церкви, заменить высокие арки прямоугольными окнами и добавить полукруглые окна под крышей.
- [С севера](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.115253%2C49.793684&panorama%5Bdirection%5D=171%2C6&panorama%5Bfull%5D=true) часть стены закрыта гаражами. Северные окна, высоты, кровельные стыки, точное расположение ограды и клумб требуют проверки.

В Chrome осмотреть из (675,528), (748,536), (761,502), (707,457), затем поднять камеру над северным и южным скатами. После первого прогона расширен центральный проход между колоннами, исправлены нормали скатов и положение окон на северной стене.

Прошли повторное открытие и сверка сеток в Blender, sh tools/check-js.sh, tools/route-check.py, аудит центра и повторная генерация реестра. Проверены ворота, колонны, подходы и высоты всех семи ступеней каждой лестницы. На Apple M4 в Chrome при ширине 1152 в 20 точках получено 59.97–60.01 FPS.

## Млинова 11/2

bobbrandy, ветка `bobbrandy/centre-kom-yards`. По [панораме 2011 года](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.116146%2C49.793011&panorama%5Bdirection%5D=77%2C5&panorama%5Bfull%5D=true) добавлены три пролёта, белая башня, мансарда и две лестницы с подходами. Двор, угловая галерея, высоты и актуальные вывески требуют независимой фотографии. Приёмка открыта.

Повторить через Blender Python с tools/mill-eleven.py. Сцена models/millEleven-288048004.blend, ресурс maps/assets/millElevenKit.js, подключение maps/center.html и maps/club-lane.js. Изменены tools/city-inventory.py, tools/route-check.py, реестры survey и CITY_PROGRESS.md. В Chrome смотреть из (799,499) на (820,493). После исправления ориентации прошли повторное открытие сцены, check-js, route-check, сверка реестра, sector-progress, centre-audit и четыре замера Chrome 59,99–60,04 FPS.

## Млинова 15

bobbrandy, ветка `bobbrandy/centre-kom-yards`. По двум ракурсам [панорамы 2011 года](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.116064%2C49.792836&panorama%5Bdirection%5D=90%2C4&panorama%5Bfull%5D=true) заменён типовой фасад. Добавлены два разных балкона, поперечный фронтон, палисадник и подход. Двор, ограда, высота и положение входа требуют проверки. Независимую фотографию подтвердить не удалось.

Blender Python запускает tools/mill-fifteen.py и сохраняет models/millFifteen-154283268.blend и maps/assets/millFifteenKit.js. Изменены maps/center.html, maps/club-lane.js, tools/city-inventory.py, tools/route-check.py, реестры survey и CITY_PROGRESS.md. Проверены открытие сцены, экспорт, check-js, route-check, повторная сборка реестра, sector-progress, centre-audit и четыре вида Chrome 59,99–60,01 FPS. Смотреть с (799,499) на (821,521).

## Нечуя-Левицкого · 35 из 35 построек

Автор bobbrandy, ветка `bobbrandy/centre-kom-yards`. Добавлены №1, 2-А, 3, 4, 5, 6, 7 и 8. Всего в ветке 39 контуров OSM для 35 отдельных построек с учётом пяти частей собора. Это промежуточный экспорт центра.

По панорамам 2011 года сверены [промышленная стена](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.116582%2C49.793254&panorama%5Bdirection%5D=80%2C2&panorama%5Bfull%5D=true), [кирпичный дом с балконами](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.117091%2C49.792968&panorama%5Bdirection%5D=275%2C2&panorama%5Bfull%5D=true) и [частные дома](https://yandex.com/maps/10369/bila-tserkva/?panorama%5Bpoint%5D=30.117497%2C49.792736&panorama%5Bdirection%5D=34%2C2&panorama%5Bfull%5D=true). Воссозданы навес у №3, двухцветный фасад №5, печные трубы и ограды. У №4 деревья закрывают фасад. Адресные метки панорамы местами расходятся с контурами. Границы дворов, высоты, часть входов и дальние стены оценочные. Независимые фото не подтверждены, полной приёмки нет.

Повторить через Blender Python командой `python tools/nechuy.py 288015062` для №5 или подставить другой OSM из houses. Сцены models/nech*.blend, экспорт maps/assets/nech*Kit.js, подключение maps/center.html и maps/club-lane.js. Реестр и проверки в survey, CITY_PROGRESS.md, tools/city-inventory.py и tools/route-check.py. В Chrome смотреть от (893,520) к (901,512). При проверке отодвинули дерево от прохода №3 и перенесли боковую камеру №2-А из соседней стены. Семь новых жилых подходов увеличили число проверяемых ворот с 11 до 18.

Прошли повторное открытие сцен, экспорт, check-js, route-check, сверка реестра, sector-progress и centre-audit. Проверены 32 ракурса в Chrome.
