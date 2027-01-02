"""Ярослава Мудрого 24. Origin at the main door, -Y towards the terrace."""
from mesh_kit import bar,rod,bm,slot_for
from site_export import scene,finish,export
from math import hypot,sin,cos,tau
scene['osm']='287358269'
cream,amber,metal,glass='f7efcf','d7ab64','5d4537','4c5956'
left=-hypot(20.1,22.71)/2-7.65
right=-left-15.3
depth=hypot(15.3,13.5)
def box(t,h,d,w,height,b,c,a=0):
    bar(t,-d,h,w,b,height,c,a)
def panel(points,c):
    bm.faces.new([bm.verts.new(p) for p in points]).material_index=slot_for(c)
def ring(y,r,z,c):
    p=[(r*cos(tau*j/32),-y,z+r*sin(tau*j/32)) for j in range(32)]
    for a,b in zip(p,p[1:]+p[:1]):
        rod(a,b,.042,c,n=5)
# The rear and service elevations remain estimates.
for h,height,extra,c in [(3.12,6.24,0,'e1c385'),(.42,.94,.13,'b38956'),(6.31,.16,.3,metal)]:
    box(-7.65,h,-depth/2,right-left+extra,height,depth+extra,c)
for side,t in [(-1,left),(1,right)]:
    for j in range(4):
        d=-1-j*5.4
        box(t,3.35,d,.3,5.75,.27,amber)
        for k in range(6):
            box(t+side*.12,4.76+.088*k,d-1.12,.1,.051,1.26,metal)
    box(t+side*.1,1.34,-depth/2,.15,2.7,1.76,'504b46')
    box(t+side*.44,2.86,-depth/2,1.05,.11,2.14,metal)
for j in range(6):
    t=left+1+j*5.4
    box(t,3.35,-depth,.27,5.75,.3,amber)
    for k in range(6):
        box(t+1.12,4.76+.088*k,-depth-.13,1.26,.051,.095,metal)
for j in range(-3,4):
    t=j*2.068
    box(t,3,.18,2.04,3.77,.16,metal)
    box(t,3,.285,1.97,3.6,.083,glass)
    box(t,4.53,.34,2.01,.058,.06,metal)
    if j:
        box(t,1.18,.28,2.068,.43,.63,cream)
        box(t,.52,.24,2.068,.99,.56,amber)
for j in range(8):
    t=(j-3.5)*2.068
    box(t,3,.43,.34,3.95,.64,amber)
    box(t,4.67,.46,.48,.21,.76,'c48e54')
    box(t,4.49,.46,.39,.09,.69,cream)
box(0,5.59,.32,14.94,1.57,1.01,cream)
box(0,4.9,.67,15,.13,.48,amber)
box(0,6.43,.44,15.1,.12,1.22,metal)
box(0,2.82,.45,1.87,4,.22,amber)
for s in (-1,1):
    box(s*.423,1.95,.589,.77,2.26,.085,glass)
    box(s*.095,1.89,.68,.054,.62,.096,'cbab65')
    box(s*.99,2.99,.64,.19,3.81,.22,cream)
    box(s*1.35,5.97,.64,.39,1.78,.41,cream)
    box(s*.78,7.19,.61,1.69,.16,1.11,cream,s*.29)
    box(s*.423,1.08,.646,.77,.52,.056,'be9357')
    box(s*.54,3.96,.666,.055,1.42,.061,amber)
box(0,3.97,.589,1.63,1.39,.085,glass)
box(0,6.42,.62,3.03,1.32,.49,cream)
for d in (-.87,-.37):
    tri=[(-1.5,d,7),(1.5,d,7),(0,d,7.43)]
    panel(tri if d<-.5 else tri[::-1],cream)
rod((0,-.84,6.12),(0,-1.03,6.12),.96,'874720',n=32)
for r in (.91,.79):
    ring(1.05,r,6.12,'f1c475')
# The door faces along the shopfront. Width is estimated from the photo.
# Keep the entire lean-to short of the registry wing (d ~ 5.6).
edge=-5.19
centre=edge-3.32
box(centre,1.91,1.68,6.64,3.88,3.46,'e3ca95')
box(centre,.18,3.43,6.64,.36,.13,'8f7562')
box(edge,.18,1.68,.13,.36,3.46,'8f7562')
# Pitched sheet and closed triangular ends.
for t in (edge-6.64,edge):
    tri=[(t,-3.41,3.85),(t,0,3.85),(t,0,4.87)]
    panel(tri if t==edge else tri[::-1],'d9b976')
for j in range(2):
    a,b=-.15,3.66
    z=4.88-j*.105
    pts=[(x,-d,z-.285*d) for x,d in
         [(edge-6.82,b),(edge+.16,b),(edge+.16,a),(edge-6.82,a)]]
    panel(pts if not j else pts[::-1],metal)
for j in range(12):
    t=edge+.16-j*6.98/11
    rod((t,.15,4.93),(t,-3.66,3.85),.028,'785d49',n=5)
box(centre,3.81,3.65,7,.16,.13,metal)
rod((edge+.16,.15,4.87),(edge+.16,-3.66,3.79),.072,metal)
rod((edge+.07,-3.56,0),(edge+.07,-3.56,3.86),.073,metal)
box(edge+.08,1.29,2.1,.19,2.58,1.32,'493729')
box(edge+.196,1.57,2.1,.052,1.84,1.06,'35433f')
box(edge+.2,.34,2.1,.047,.5,1.06,'705139')
box(edge+.24,1.19,2.5,.072,.44,.049,'c6a470')
box(edge+.21,1.87,2.1,.06,.22,.33,'dfdbca')
# Flue, bracket and condenser on the upper wall.
rod((-7.56,-2.62,4.03),(-7.56,-2.62,8.08),.109,'93928b')
rod((-7.56,-2.62,8.08),(-7.56,-2.62,8.18),.14,metal)
box(-7.56,5.17,1.35,.067,.067,2.63,metal)
box(-6.51,5.37,1.04,1.12,.66,.55,'bdb9ac')
rod((-6.68,-1.31,5.37),(-6.68,-1.36,5.37),.254,'595951',n=14)
for j in range(5):
    box(-6.68,5.19+.09*j,1.38,.42,.019,.02,'b8b2a1')
finish('calypsoHall','building')
for j in range(5):
    d=3.32-j*.36
    box(0,j*.155+.0775,d/2,6.23,.155,d,'ccb997')
    box(0,j*.155+.132,d,6.248,.043,.081,cream)
    for s in (-1,1):
        box(s*3.054,j*.155+.115,d-.18,.12,.1,.36,'a47348')
# Stone wall and slatted rails along the terrace. Keep the stair approach clear.
for j in range(4):
    for k in range(10):
        box(-1.42,.095+.19*j,6.55+.53*k,.24,.186,.525,
            ['85796a','918574','786d60','a39a88'][(k*3+j+k//3)%4])
for j in range(4):
    d=6.32+j*1.74
    box(-1.42,.68,d,.32,1.41,.32,'756b5a')
    box(-1.42,1.41,d,.4,.09,.4,metal)
    rod((-1.42,-d,1.46),(-1.42,-d,1.73),.061,'3d3b35',.14)
    box(-1.42,1.76,d,.34,.05,.34,metal)
    rod((-1.42,-d,1.54),(-1.42,-d,1.72),.09,'f2d795',.146,n=8)
    for s in (-1,1):
        rod((-1.42+s*.065,-d,1.48),(-1.42+s*.15,-d,1.74),.015,metal,n=5)
for h in (.89,1.1,1.31):
    box(-1.42,h,8.93,.11,.117,5.24,metal)
x,y=-2.67,-8.93
rod((x,y,0),(x,y,3.24),.047,metal)
# Clearance from the registry wall and projecting sills at t = -4.1.
assert x-1.31 > -4.1
rod((x,y,.72),(x,y,.79),.53,metal,n=16)
rod((x,y,0),(x,y,.09),.34,'52483f',n=12)
for side in (-1,1):
    box(x,.46,-y+side*.76,.48,.06,.42,metal)
    for dx in (-.19,.19):
        for dz in (-.16,.16):
            box(x+dx,.23,-y+side*.76+dz,.04,.46,.04,metal)
        box(x+dx,.73,-y+side*.94,.04,.55,.04,metal)
    box(x,.91,-y+side*.94,.47,.16,.04,metal)
for j in range(8):
    a,b=tau*j/8,tau*(j+1)/8
    color='b63431' if j%2 else 'fff7e2'
    p,q=[(x+1.31*cos(t),y+1.31*sin(t),2.68) for t in (a,b)]
    panel([(x,y,3.24),p,q],color)
    panel([(x,y,3.21),q,p],'78564a' if j%2 else 'dfcfaf')
    rod((x,y,2.52),((x+p[0])/2,(y+p[1])/2,2.94),.014,metal,n=4)
    panel([q,p,(*p[:2],2.51),(*q[:2],2.51)],color)
    rod((x,y,3.21),p,.018,metal,n=4)
finish('calypsoTerrace','site')
export('calypso-287358269.blend','calypsoSite')
