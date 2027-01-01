"""Street hardware on OSM way 284266510. Estimated dimensions in metres."""
from mesh_kit import bar,rod
from site_export import scene,finish,export
scene['osm']='284266510'
steel,iron,concrete='626763','383b38','96938b'
bar(0,0,3.98,.205,.226,8.48,concrete)
bar(0,0,.51,.22,.24,1.34,'dad6c7')
for h in (1.32,5.63,6.53,7.77):
    bar(0,0,h,.238,.246,.059,steel)
bar(0,0,7.81,.088,1.61,.086,iron)
for s in (-1,1):
    rod((0,0,7.24),(0,s*.61,7.81),.026,steel,n=5)
    y=s*.67
    rod((0,y,7.83),(0,y,8.08),.024,iron,n=6)
    for h in (7.94,8.01):
        rod((0,y,h),(0,y,h+.046),.083,'5d675e',r2=.052,n=7)
rod((0,0,6.54),(0,1.82,6.99),.047,steel)
rod((0,0,5.64),(0,1.31,6.86),.026,iron,n=6)
bar(0,1.96,6.97,.34,.126,.74,iron)
bar(0,1.98,6.88,.29,.085,.59,'e1dec8')
bar(.164,0,2.52,.144,.29,.44,'737770')
bar(.244,0,2.52,.03,.245,.384,'93958e')
rod((.13,0,2.74),(.13,0,7.74),.017,iron,n=5)
finish('miniailaPole','lighting')
export('miniaila-lighting.blend','minLightingKit')
