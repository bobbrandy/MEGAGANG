"""Common joinery on Torhova Square."""
from mesh_kit import bm,bar,slot_for,Matrix,Vector
cream='efe8d7'
ochre='d9b677'
blue='465460'
base='756f69'
def face(points,c):
    bm.faces.new([bm.verts.new(p) for p in points]).material_index=slot_for(c)

def rotate(prior,angle,x,y):
    matrix=Matrix.Rotation(angle,3,'Z')
    for v in set(bm.verts)-prior:v.co=matrix@v.co+Vector((x,y,0))

def window(x,z,w=1.38,h=1.91):
    bar(x,.046,z,w+.19,.11,h+.16,cream)
    bar(x,.111,z,w,.051,h,('51616b','4a5861','617078')[round(x*4+z)%3])
    bar(x,.151,z,.061,.05,h,cream)
    bar(x,.152,z+h*.22,w,.05,.065,cream)
    bar(x,.13,z-h/2-.078,w+.34,.33,.109,cream)

iron='39383b'
stone='897e73'
def balcony(x,z,closed):
    bar(x,.6,z,2.4,1.26,.15,stone)
    if closed:
        bar(x,.61,z+.52,2.31,1.2,.95,'d5d4cb')
        bar(x,.61,z+1.83,2.29,1.16,1.67,'63727c')
        for d in (-1.11,-.37,.37,1.11):bar(x+d,1.2,z+1.83,.07,.09,1.72,cream)
        bar(x,.6,z+2.7,2.52,1.37,.1,'64656a')
    else:
        for h in (.18,.94):bar(x,1.17,z+h,2.27,.066,.07,iron)
        for k in range(-6,7):bar(x+k*.182,1.17,z+.52,.034,.036,.89,iron)
        for s in (-1,1):
            bar(x+s*1.12,.6,z+.94,.06,1.18,.06,iron)
            for k in range(1,6):bar(x+s*1.12,k*.19,z+.52,.035,.038,.9,iron)
