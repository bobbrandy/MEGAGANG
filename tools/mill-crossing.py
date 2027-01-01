"""Pedestrian crossing 109201739. Slab and railings share the game height profile."""
from math import hypot
from mesh_kit import bm,bar
from site_export import scene,finish,export

scene['osm']='109201739'
length=hypot(718.49-704.10,1080.43-952.1)
width=2.66
count=round(length/2.48)

def rise(t):
    return .68*max(0,t-48)/(length-48)

def save_part(name,collection):
    for v in bm.verts:
        v.co.z+=rise(v.co.x)
    finish(name,collection)

# Panel joints follow the railing bays. Keep their edges coincident at the grade change.
for i in range(count):
    pitch=length/count
    t=(i+.5)*pitch
    bar(t,0,-.18,pitch,width,.36,['938b7f','91897c','908779','8d8478'][i%4])
    bar(i*pitch,0,.002,.023,width,.009,'534f49')
    if i%2==0:
        bar(t,0,-1.7,.65,width-.32,3.05,'68645d')
        bar(t,0,-.39,.94,width+.18,.26,'79746c')
    for s in (-1,1):
        bar(t,s*(width/2-.075),.034,pitch,.17,.073,'71685b')
save_part('millCrossing','building')
for s in (-1,1):
    y=s*(width/2-.075)
    for i in range(count+1):
        t=i*length/count
        bar(t,y,.56,.074,.078,1.1,'574f43')
        bar(t,y,.089,.215,.164,.043,'3d3c38')
        bar(t,y,.186,.114,.11,.153,'554a40')
        for d in (-1,1):bar(t+d*.084,y,.121,.023,.025,.023,'9b9285')
    for h,b in ((.37,.043),(.71,.043),(1.11,.073)):
        for start,end in ((0,48),(48,length)):
            bar((start+end)/2,y,h,end-start,b,b,'dddcd2' if h>1 else 'a7a69d')
save_part('millHandrails','site')
export('mill-crossing-109201739.blend','millCrossingSite')
