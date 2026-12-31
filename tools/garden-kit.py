"""Small garden modules. Local X runs along the fence, Y points out."""
import sys,json
from math import sin,cos,pi
from pathlib import Path
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'tools'))
from mesh_kit import bpy,bm,slot_for,kit,bar,rod,save,stone,lime,brass,zinc,iron

def sheet(points,color):
    f=bm.faces.new([bm.verts.new(p) for p in points])
    f.material_index=slot_for(color)

# Recessed corrugated steel. Only the cap, rib folds and ends have thickness.
for j in range(14):
    x=-1.5+j*3/14
    for a,b,y,u,tint in [(0,.14,0,0,'dddeda'),(.14,.16,0,.026,'a8abaf'),(.16,.196,.026,.026,'ffffff'),(.196,3/14,.026,0,'bbbcbb')]:
        sheet([(x+a,y,.1),(x+b,u,.1),(x+b,u,.97),(x+a,y,.97)],tint)
bar(0,0,.98,3,.076,.04,'e1e4e6')
bar(0,0,.069,3,.117,.125,'a7a5a0')
save('fold')
for j in range(6):
    bar(0,0,.112+j*.149,3,.069,.132,'ffffff' if j%2 else 'e6e3de')
bar(0,0,.96,3,.093,.041,'c9c7bc')
save('boards')
bar(0,0,.48,.28,.28,1.08,'ad6c52')
for z in (.12,.34,.56,.78):
    bar(0,0,z,.289,.289,.012,'cfaa90')
bar(0,0,1.032,.36,.36,.05,'60584c')
save('pier')
bar(0,0,.51,.102,.107,1.08,'42443e')
bar(0,0,1.05,.125,.133,.029,'252c32')
save('stake')
# Massed broadleaf shrubs with two irregular tiers of foliage.
for j in range(5):
    x=.39*cos(j*2.4)
    y=.32*sin(j*2.4)
    h=.76+.13*cos(j*5)
    rod((x,y,.04),(x,y,h*.68),.22,'526433',.41,6)
    rod((x,y,h*.68),(x+.07,y,h),.41,'89944c' if j%2 else '6b853b',.18,6)
save('privet')
# Small hipped porch on painted steel brackets.
for s in (-1,1):
    bar(s*.92,.66,1.19,.079,.084,2.38,'495557')
    rod((s*.92,.66,1.8),(s*.92,.19,2.4),.042,'4b5151',n=5)
    bar(s*.61,.46,2.55,1.31,1.48,.105,'8e4a36',s*.34)
    bar(s*.61,1.22,2.55,1.34,.073,.12,'efe6d1',s*.34)
    bar(s*.92,.66,.29,.19,.19,.58,'b3a089')
bar(0,.52,.057,2.28,1.45,.114,'a89681')
bar(0,.41,.143,2.09,1,.077,'b9af9a')
save('porch')
# A painted timber surround for the end window of single-storey houses.
for s in (-1,1):
    bar(s*.319,0,.53,.031,.13,.588,'f5ead7')
bar(0,.04,.235,.73,.265,.042,'d6cfbf')
bar(0,.01,.838,.716,.179,.037,'f7f1e5')
bar(0,.015,.867,.753,.196,.024,'fef5e1')
save('casing')
# Folded-back pedestrian gate, letter box, latch and hinges.
for x in (-.48,.48):
    bar(x,0,.79,.047,.061,1.58,iron)
for z in (.12,.8,1.53):
    bar(0,0,z,1.005,.074,.054,iron)
for j in range(7):
    bar(-.394+j*.131,0,.815,.117,.038,1.36,'5a5147')
for z in (.29,1.37):
    rod((-.531,0,z-.075),(-.531,0,z+.075),.031,zinc,n=6)
bar(.32,.048,.87,.19,.075,.096,iron)
bar(.29,.103,.89,.142,.054,.028,brass)
bar(-.113,.079,1.134,.361,.143,.311,'345365')
bar(-.113,.091,1.306,.39,.166,.047,'557283')
bar(-.113,.158,1.211,.244,.019,.027,'242525')
bar(-.113,.158,1.087,.14,.018,.062,'c2b9a3')
save('wicket')
bm.free()
bpy.ops.wm.save_as_mainfile(filepath=str(root/'models/gardens.blend'),compress=True)
(root/'maps/assets/gardenKit.js').write_text('Object.assign(districtKit,'+json.dumps(kit,separators=(',',':'))+')\n')
