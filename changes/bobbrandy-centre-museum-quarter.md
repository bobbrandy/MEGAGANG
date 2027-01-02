# Квартал у краеведческого музея

Автор bobbrandy, ветка bobbrandy/centre-museum-quarter от ffc06af.

## Дружбы и два ряда гаражей · 3/35

По панораме 2011 года уточнены кладка дома под меткой 5, решётки, водостоки и посадки за забором. В генераторе отделён поворот скатов слухового окна от преобразования всей стены. Для восточного и западного гаражных рядов добавлены оценочные вентиляционные решётки со двора, отливы и светильники. С улицы гаражи не различимы. В survey/building-review.csv сохранены проверенные точки наблюдения, в centre-sightlines.csv и centre-panorama-notes.csv отмечены перекрытия. Нужны независимые фотографии двора и торцов.

Повторить через Blender Python с tools/museum-home.py и tools/museum-garages.py с аргументами 1058023684 и 1058023685 по очереди. Исходники models/museum-home-98649872.blend и models/garage-1058023684.blend, models/garage-1058023685.blend. Экспорт maps/assets/museumHomeSite.js, eastBaysSite.js и westBaysSite.js. Проверить со стороны музея и со двора за домом. Повторно открыты три сцены, выполнены check-js, route-check, centre-audit и sector-progress. В Chrome проверены 6 контрольных видов, 9 ракурсов по точкам наблюдения и 5 дополнительных видов задних стен, кровли и ограды. В survey/facade-performance.csv 6 замеров при ширине 1152, от 59,96 FPS.

## Торговая площадь и Курбаса · 8/35

По панорамам Яндекса 2011 года и [фото гостиницы](https://snap.com.ua/rests/kiyiv-bila-tserkva) уточнил табличку на колонне, крепления и капители. У 4/27 сохранил мятную отделку с [фото салона](https://beauty-sfera.com.ua/company/my-space/), добавил швы по двум плоскостям стены, рифление части балконов и связи козырька. По снимкам [дома 5](https://commons.wikimedia.org/wiki/File:Будинок,_Біла_Церква,_Торгова_площа_5.JPG) и [дома 6](https://commons.wikimedia.org/wiki/File:Будинок,_Біла_Церква,_Торгова_площа_6.JPG) от 26 сентября 2015 года уточнил трубы, крепления кондиционеров, обрамления посадок, подвес под козырьком и кронштейны. У пристройки возле 7/1 добавлены видимая часть лестницы и раскрепление проёма. Глубина марша оценочная. Нет подтверждения современного состояния и всех дворов.

Повторить через Blender Python с tools/kyiv-hotel.py, square-four.py, square-five.py, square-six.py и kurbasa-annex.py. Сцены в models под теми же именами с OSM, экспорт в maps/assets/kyivHotelSite.js, squareFourKit.js, squareFiveKit.js, squareSixKit.js и kurbasaAnnexKit.js. Проверить с площади и боковых улиц. В survey/centre-panorama-notes.csv отражены расхождения, в survey/facade-performance.csv обновлены 15 замеров. Повторно открыты сцены, сняты 15 контрольных видов Chrome и 15 видов по ракурсам панорам, у 4/27 и 5 после корректировки швов и решёток повторены замеры.

Пройдены check-js, sector-progress, centre-audit и route-check. В 5 016 позициях маршрутов расхождений нет.
