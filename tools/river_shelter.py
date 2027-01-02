"""Ros beach. Local +Y points inland. Estimated clearances match the existing park paths."""
from mesh_kit import bar,rod
from square_kit import face
from site_export import scene,finish,export

scene['osm']='1070812860'
frame='484c49'
for x in (-8,-4,0,4,8):
    for sign in (-1,1):
        y=sign*3.68
        rod((x,y,-1),(x,y,3.54),.086,frame,n=8)
        rod((x,y,2.88),(x,y-sign*.73,3.55),.046,frame,n=6)
        rod((x,y,2.7),(x+(-1 if x>0 else 1)*.84,y,3.46),.044,frame,n=6)
    bar(x,0,3.48,.13,7.88,.15,frame)
for y in (-3.68,0,3.68):
    bar(0,y,3.51,17.41,.13,.16,'52534a')
# A shallow top sheet and a separate, steep screen facing the path.
for x0,x1,y0,y1,z0,z1,col in [
    (-8.81,8.81,-4.06,4.06,3.68,3.58,'606659'),
    (-8,8,2.08,3.68,3.45,1.71,'767c82')]:
    for j in range(16):
        a=x0+j*(x1-x0)/16
        b=x0+(j+1)*(x1-x0)/16
        panel='594e45' if y0>0 and j in (1,2,10,11,12) else col
        pts=[(a,y0,z0),(b,y0,z0),(b,y1,z1),(a,y1,z1)]
        face(pts,panel)
        face([(x,y,z-.035) for x,y,z in reversed(pts)],'4e504b')
        for k in range(4):
            t=a+k*(b-a)/4
            rod((t,y0,z0),(t,y1,z1),.033,panel,n=5)
    for y,z in ((y0,z0),(y1,z1)):
        bar(0,y,z-.03,x1-x0,.076,.097,frame)
finish('rosShadeHouse','building')
for x in (-8,-4,0,4,8):
    for y in (-3.68,3.68):
        bar(x,y,.012,.39,.39,.094,'988f81')
        bar(x,y,.086,.24,.24,.062,'5a5450')
finish('rosShadeSite','site')
export('rosShade-1070812860.blend','rosShadeKit')
