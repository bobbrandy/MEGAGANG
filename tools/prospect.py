"""Linked façades for nine-storey blocks. Pass -- --low for other residential heights.
The scene contains cladding only. Existing game shells and roofs stay in place.
"""
import csv,json,math,random,sys
from pathlib import Path
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'tools'))
from mesh_kit import bpy,bm,slot_for,kit,bar,save,rod


def plane(x,y,z,w,h,color):
    points=[(x+i*w,y,z+j*h) for i,j in [(-.5,0),(-.5,1),(.5,1),(.5,0)]]
    bm.faces.new([bm.verts.new(p) for p in points]).material_index=slot_for(color)

def window(y,z,w,h,n,k):
    plane(0,y,z,w,h,'f0eee6' if k!=2 else '625548')
    for j in range(n):
        x=w*((j+.5)/n-.5)
        plane(x,y+.014,z+.073,w/n-.068,h-.146,['475d6b','698796','526b7a','3e515e'][(k+j)%4])
        if k==2 or j==0 and k==1:
            plane(x,y+.029,z+h*.71,w/n-.06,.05,'c9c5be')
    bar(0,y,z,w+.11,.23,.06,'a4998a')

colors=['c6b8a7','baaf98','d0c3ad','dfdacf','d3ac95','b5b8af']
for k,color in enumerate(colors):
    plane(0,.028,.017,3.37,2.966,color)
    window(.064,.8,[1.55,1.94,1.52,1.82,1.31,1.77][k],1.56,2+k%2,k)
    save('pr'+str(k))

# Insulated panels with split-system units and different frame widths.
for k,color in enumerate(['e6ddcd','c4b8aa']):
    plane(0,.044,.017,3.37,2.966,color)
    window(.086,.8,1.58,1.56,2,k)
    bar(1.19,.25,.68,.72,.38,.49,'dad8cc')
    rod((1.28,.448,.68),(1.28,.47,.68),.19,'505453',n=10)
    for j in range(5):
        bar(1.16+j*.06,.48,.68,.014,.026,.29,'b7bcb8')
    save('pr'+str(6+k))
for k,color in enumerate(['c6b8a7','ebe7dd','aba394','c3b9ab','9ca698','decbb4']):
    plane(0,.035,0,3.4,3,'756f68')
    bar(0,.54,.093,3.38,1.1,.186,'8b847a')
    for sign in (-1,1):
        bar(sign*1.638,.54,1.58,.116,1.09,2.84,color)
    bar(0,1.01,.653,3.18,.13,.98,color)
    bar(0,1.049,1.157,3.21,.16,.063,'605c55')
    if k==5:
        window(.094,.76,2.37,1.71,3,2)
    else:
        window(.952,1.19,3.17,1.69,[4,3,5,4,3][k],k)
    bar(0,.53,2.952,3.24,1.09,.096,'76746f')
    save('pr'+chr(97+k))
for k,color in enumerate(['a9897f','788f94','b0a694']):
    plane(0,.046,0,3.4,3,'847e73')
    for sign in (-1,1):
        bar(sign*1.63,.47,1.5,.12,.97,3,'cfc7bc')
    bar(0,.48,.095,3.39,1.04,.19,'9a948a')
    bar(0,.89,.64,3.14,.11,.93,color)
    for j in range(-5,6):
        plane(j*.26,.96,.2,.022,.88,'686b68')
    bar(0,.93,1.12,3.16,.16,.07,'514f4b')
    window(.81,1.18,3.12,1.71,4+k%2,k)
    save('pr'+chr(103+k))
plane(0,.036,0,3.4,3,'a29787')
for sign in (-1,1):
    plane(.83*sign,.054,.03,1.62,2.94,'d0c3ad')
    plane(.83*sign,.084,1.15+.68*sign,1.23,.61,'343636')
    plane(.83*sign,.105,1.22+.68*sign,1.08,.46,'354c55')
save('prS')
plane(0,.035,0,3.4,3,'928876')
bar(0,.26,1.25,2.56,.54,2.5,'524e4b')
for sign in (-1,1):
    plane(sign*.526,.548,.02,1.01,2.29,'34464d')
    plane(sign*.148,.59,.9,.056,.38,'d6c9ac')
    bar(sign*1.34,.69,1.23,.18,1.43,2.46,'b3ab9d')
bar(0,.84,2.53,3.32,1.87,.2,'797d7d')
bar(0,1.78,2.53,3.32,.08,.23,'526b79')
for k in range(4):
    bar(0,.72+.33*k,-.8-.09*k,2.79,.65,1.68-.18*k,'999184')
save('prE')
for code in 'PV':
    plane(0,.05,0,3.37,1.14,'baaf98')
    bar(0,.09,1.13,3.4,.28,.085,'666362')
    if code=='V':
        plane(0,.092,.38,.42,.41,'454448')
        for z in (.46,.56,.66):
            plane(0,.11,z,.41,.035,'93877a')
    save('pr'+code)

# Vasylia Stusa 23 is listed as brick. Colour and window frames estimated.
plane(0,.028,.017,3.396,2.994,'cebf9e')
window(.064,.8,1.79,1.56,3,1)
save('prK')
# Zelena 25. Yellow brick, dark bands, white glazing, recessed balconies.
# Reference https://lun.ua/new/kyiv/bila-tserkva-zelenyi
gold,umber='dfb978','784533'
for code in 'JLMNQT':
    plane(0,.033,0,3.4,3,gold)
    plane(0,.045,.02,3.4,.155,umber)
    if code in 'LMN':
        bar(0,.48,.06,3.4,.98,.12,'b7aa91')
        for s in (-1,1):
            bar(1.62*s,.47,1.5,.16,.96,3,gold)
        bar(0,.91,.56,3.4,.14,.96,gold)
        bar(0,1.0,.22,3.4,.05,.22,umber)
        bar(0,1.0,1.02,3.4,.15,.09,'e4d7bf')
        if code=='N':
            window(.1,.98,2.4,1.72,3,1)
        else:
            window(.97,1.065,3.08,1.88,5 if code=='L' else 4,1)
    else:
        window(.09,.78,1.86 if code=='J' else 1.53,1.67,3 if code=='J' else 2,1)
        if code=='Q':
            bar(.59,.23,.47,.74,.38,.53,'dfded8')
            rod((.49,.42,.47),(.49,.46,.47),.17,'646d70',n=12)
        if code=='T':
            for s in (-1,1):plane(s*1.41,.054,.03,.58,2.97,umber)
    save('pr'+code)

# Pavlichenko 38 and 51. SETAM 289825, 573800.
for code in 'rstu':
    color={'r':'aaa9a1','s':'d7d2c4','t':'e1dfd3','u':'beb7a8'}[code]
    plane(0,.039,0,3.4,3,'777772')
    plane(0,.055,.032,3.356,2.939,color)
    window(.104,.77,1.52 if code in 'rt' else 1.94,1.59,2 if code in 'rt' else 3,1)
    if code=='u':
        bar(0,.14,.15,3.4,.15,.29,'387a76')
        bar(0,.17,.58,3.4,.05,.058,'d1a936')
    save('pr'+code)
for code in 'vw':
    plane(0,.04,0,3.4,3,'a6a69f')
    bar(0,.51,.08,3.4,1.05,.16,'797874')
    bar(0,.99,.645,3.38,.13,1.03,'eeeeeb' if code=='v' else '969486')
    for s in (-1,1):
        bar(s*1.63,.49,1.52,.14,1,2.84,'b0aea2')
    for j in range(9):
        plane(-1.5+.375*j,1.06,.17,.024,.98,'d2d3d0' if code=='v' else '797866')
    window(.939,1.14,3.11,1.76,4,0 if code=='v' else 2)
    bar(0,.51,2.95,3.4,1.07,.1,'757a75')
    save('pr'+code)
plane(0,.04,0,3.4,3,'a7a8a2')
window(.114,.23,1.44,1.77,2,1)
for s in (-1,1):
    bar(s*1.32,.14,1.5,.19,.23,3,'999890')
save('prx')
# Green porch and overhead pipe for no. 51, grey canopy and blue door for no. 38.
for code in 'yz':
    wall='387a76' if code=='y' else 'a7a8a2'
    plane(0,.042,0,3.4,3,wall)
    bar(0,.1,1.15,1.52,.19,2.3,'52342e' if code=='y' else '25486c')
    bar(.47,.23,1.14,.055,.06,.36,'b3b0a7')
    bar(0,.85,2.44,3.38,1.85,.19,'827f73')
    for s in (-1,1):
        bar(1.43*s,.68,1.19,.25,1.39,2.38,wall)
    for k in range(3):
        bar(0,.66+k*.39,-.73-k*.09,2.58,.72,1.52-k*.18,'928e86')
    if code=='y':
        bar(0,.22,2.79,3.4,.083,.086,'ddb746')
        bar(1.1,.24,1.42,.082,.08,2.81,'ddb746')
    save('pr'+code)
plane(0,.05,0,3.4,1.32,'999992')
bar(0,.11,1.31,3.4,.34,.11,'555853')
plane(0,.092,.52,.52,.41,'333a3f')
save('prR')

# Zelena 28, SETAM 271377. Rendered panels and ribbed balcony skirts.
for code in 'UWXYZ':
    plane(0,.04,0,3.4,3,'89867f')
    plane(0,.061,.031,3.36,2.94,'e0dcca' if code=='W' else 'bcb5a9')
    if code=='Z':
        bar(0,.15,1.14,1.53,.28,2.28,'392c28')
        bar(.25,.312,1.14,.033,.05,2.24,'211e19')
        bar(.09,.348,1.09,.04,.06,.33,'afa895')
        bar(0,.79,2.4,3.36,1.7,.18,'827e70')
        for s in (-1,1):
            bar(1.43*s,.72,1.17,.23,1.49,2.34,'aea798')
        for k in range(3):
            bar(0,.73+k*.41,-.68-.09*k,2.59,.89,1.4-.18*k,'938d83')
        bar(0,.22,2.76,3.4,.09,.09,'d6ad47')
        bar(1.22,.25,1.41,.09,.09,2.75,'d6ad47')
    elif code in 'XY':
        bar(0,.58,.09,3.39,1.18,.18,'898378')
        bar(0,1.07,.67,3.37,.17,1.04,'e6e1d1' if code=='X' else '9f9e96')
        for k in range(12):
            plane((k-5.5)*.274,1.162,.19,.018,.96,'b9b6aa' if code=='X' else '84847e')
        for s in (-1,1):
            bar(1.61*s,.56,1.49,.16,1.14,2.83,'bcb5a9')
        window(1.016,1.18,3.07,1.72,5 if code=='X' else 4,0 if code=='X' else 2)
        bar(0,.59,2.95,3.4,1.21,.1,'8d887d')
    else:
        window(.105,.78,1.56 if code=='U' else 1.94,1.56,2 if code=='U' else 3,1)
    save('pr'+code)

# Konovaltsia 5 and Shevchenka 118. SETAM 514168, 571565 and 411380.
for code in 'ABCDFGHIOlmnopq':
    ochre=code in 'ABCDFGH'
    wall='c8bda2' if ochre else 'b2b0a7'
    plane(0,.045,0,3.4,3,'858176')
    plane(0,.062,.032,3.348,2.935,{'B':'ded6c2','l':'dad6c7','m':'6d9678'}.get(code,wall))
    if code in 'Hq':
        # Recessed brown doors, broad concrete slab, painted entrance reveals.
        paint='b5b2a7' if ochre else '699676'
        plane(0,.075,0,3.39,2.5,paint)
        bar(0,.15,1.15,1.58,.26,2.3,'4d3933' if ochre else '56332c')
        bar(.25,.292,1.15,.043,.039,2.3,'302521')
        bar(.095,.34,1.12,.044,.069,.33,'b3ab95')
        bar(0,.96,2.5,3.4,2.04,.21,'989489')
        bar(0,1.97,2.61,3.4,.07,.07,'57534b')
        for side in (-1,1):
            bar(1.46*side,.71,1.22,.25,1.42,2.44,paint)
            bar(1.46*side,.73,.19,.26,1.46,.38,'76776b')
        for k in range(3):
            bar(0,.8+k*.45,-.69-.09*k,2.64,1.16,1.46-.18*k,'8d887e')
        if ochre:
            bar(-1.04,.21,1.33,.16,.12,.27,'333a3e')
            bar(0,.19,2.83,3.4,.08,.08,'cda751')
    elif code in 'CDFnop':
        # Open railings, corrugated light skirts and darker timber glazing.
        opened=code in 'Fp'
        bar(0,.6,.08,3.4,1.24,.16,'908a7c')
        for side in (-1,1):
            bar(side*1.61,.58,1.51,.18,1.17,2.91,wall)
        if opened:
            window(.13,.74,2.17,1.64,3,2)
            for k in range(15):
                bar((k-7)*.213,1.12,.65,.025,.04,1.01,'5a5148')
            bar(0,1.12,1.17,3.34,.067,.067,'51483f')
            bar(0,1.12,.35,3.34,.067,.33,'ada693')
        else:
            wood=code in 'Do'
            bar(0,1.09,.655,3.37,.16,1.02,'948575' if wood else 'e6e3d8')
            for k in range(10):
                plane((k-4.5)*.321,1.18,.19,.024,.95,'81766b' if wood else 'c5c2b9')
            window(1.03,1.16,3.04,1.76,5 if wood else 4,2 if wood else 0)
        bar(0,.6,2.945,3.4,1.26,.11,'78786e')
    elif code=='G':
        window(.117,.44,1.68,1.47,2,1)
        for side in (-1,1):
            bar(1.44*side,.15,1.5,.18,.24,3,'b9ad90')
    else:
        wide=code in 'Bl'
        window(.117,.78,2.05 if wide else 1.53,1.59,3 if wide else 2,1)
        if code=='m':
            bar(0,.11,.14,3.4,.16,.28,'526a55')
    save('pr'+code)

low='--low' in sys.argv
if low:
    import lowrise
    lowrise.modules(plane,window)
city=json.loads((root/'maps/avenue-data.js').read_text().split('const avenueData=')[1].strip().rstrip(';'))
plans=json.loads((root/'maps/neighbourhood-data.js').read_text().split('const neighbourhoods=')[1])
with (root/'survey/buildings.csv').open() as f:
    ids={int(r['osm']):r['street']+' '+r['number'] for r in csv.DictReader(f)
         if r['osm'] in plans and (len(plans[r['osm']])<=(4 if low else 3) or r['osm'] in {'107540258','107790003','110676348','292767736'}) and r['osm'] not in {'128911417','192912485'}
         and (r['levels'] in {'2','3','4','5','6','7','8','10','11','14','16'} if low else r['levels']=='9') and r['type']=='apartments' and r['status']=='game'}
if low:
    # Preserve raw inventory fields. Inferred heights are recorded separately.
    with (root/'survey/haiok-levels.csv').open() as f:
        for record in csv.DictReader(f):
            if record['model_levels']=='1':continue
            ids[int(record['osm'])]='вулиця Гайок '+record['number']
# Provisional facades follow current model heights without changing OSM fields.
with (root/'survey/outer-levels.csv').open() as f:
    provisional={int(r['osm']):r for r in csv.DictReader(f)}
for osm,r in provisional.items():
    if (r['model_levels']=='9')!=low:
        ids[osm]=r['street']+' '+r['number']
# Rank long edges by access from three points. Only consider roads on
# the exterior side, favouring courtyard drives over traffic arterials.
segments=[]
for width,foot,bridge,line in city['roads']:
    if bridge:continue
    for j in range(0,len(line)-2,2):
        a,b,u,v=line[j:j+4]
        segments.append((a,b,u-a,v-b,2 if foot else 7 if width>=7 else 0))

def access(edge):
    (x,z),(u,v)=edge
    length=math.dist(*edge)
    nx,nz=sign*(v-z)/length,sign*(x-u)/length
    costs=[]
    for f in (.2,.5,.8):
        px,pz=x+(u-x)*f,z+(v-z)*f
        best=45
        for a,b,dx,dz,penalty in nearby:
            t=max(0,min(1,((px-a)*dx+(pz-b)*dz)/max(.001,dx*dx+dz*dz)))
            rx,rz=a+dx*t-px,b+dz*t-pz
            if nx*rx+nz*rz>1.8:
                best=min(best,math.hypot(rx,rz)+penalty)
        costs.append(best)
    return sum(costs)/3

layout={}
for i,kind,n,h,q in city['homes']:
    if i not in ids:continue
    assert (2<=n<=16 and n!=9) if low else n==9
    pts=list(zip(q[::2],q[1::2]))
    edges=list(zip(pts,pts[1:]+pts[:1]))
    sign=1 if sum(x*v-z*u for (x,z),(u,v) in edges)>0 else -1
    lengths=[math.dist(*e) for e in edges]
    minimum=9.4 if n>=10 else 12 if low else 18
    if i==1232635863:minimum=7.5
    plan=plans[str(i)]
    doors=set(plan[6]) if len(plan)>6 and plan[6] else set()
    if doors or max(lengths)<minimum:minimum=8.8
    if i in provisional:
        minimum=min(minimum,max(lengths))
        assert n==int(provisional[i]['model_levels'])
    if max(lengths)<minimum:
        print('Short edges, keeping original',i)
        continue
    longest=lengths.index(max(lengths))
    nearby=[r for r in segments if math.dist(pts[0],r[:2])<max(lengths)*2+60+math.hypot(r[2],r[3])]
    candidates=[j for j,l in enumerate(lengths) if l>=max(minimum,max(lengths)*.65)]
    primary=min(candidates,key=lambda j:access(edges[j])+.18*(max(lengths)-lengths[j]))
    if i==98869835:primary=1  # Unobstructed frontage facing the service drive.
    if n==5 and max(lengths)>=18:
        primary=min((j for j in candidates if lengths[j]>=18),key=lambda j:access(edges[j])+.18*(max(lengths)-lengths[j]))
    original=ids[i].startswith(('Східна','проспект Незалежності'))
    east=ids[i].startswith('Східна') or (not original and i%3!=0)
    rng=random.Random(i)
    series=0 if i==98869835 else 1 if 'brick' in plans[str(i)] else rng.choice([1,2,3])
    if i in (283851621,283851612):series=1
    if i in provisional:
        series=(0,1,2,3,1,2)[(i+round(max(lengths)))%6]
    if not low:rng.seed(i)
    wall=rng.choice('0011235')
    collection=bpy.data.collections.new(f'{ids[i]} · {i}')
    bpy.context.scene.collection.children.link(collection)
    layout[i]={}
    for j,((x,z),(u,v)) in enumerate(edges):
        length=lengths[j]
        # Both adjoining spans retain the mapped door, landing and stair windows.
        if j in doors or (j+1)%len(edges) in doors:continue
        if length<minimum:continue
        if i in (283851612,283851621,283852118,283852120) and length<18:continue
        if n==5 and length<18 and max(lengths)>=18:continue
        count=round(length/(3.38 if original else (3.18,3.38,3.54)[i%3]))
        section=max(1,round(count/(6 if low and n<=5 else 11)))
        if n>=10 and length<16:count=max(3,round(length/3.15))
        stairs={int((t+.5)*count/section) for t in range(section)}
        if i==283851620:count,stairs=21,{3,10,17}
        if i==141835185 and j==0:stairs={5,15}
        angle=-math.atan2(v-z,u-x)+(math.pi if sign<0 else 0)
        entrance=j==primary or (j!=longest and length>35 and lengths[longest]>length*1.6 and access(edges[j])<14)
        if doors:entrance=False
        grouping=rng.choice([(2,4,5),(1,3,4),(2,3),(1,4,5)])
        if i==141835185:grouping=(2,4,5)
        if not original and i%4==0:grouping=(1,2,5)
        if not original and i%4==1:grouping=(2,3,6)
        cols=[]
        for col in range(count):
            dist=min(abs(col-s) for s in stairs)
            balcony=dist in grouping and col not in (0,count-1)
            if low:
                pattern=lowrise.pattern(i,n,j,col,dist,entrance,rng,series)
                step=(h-.68)/n
                for level in range(n+1):
                    code=pattern[2*level:2*level+2]
                    mesh=bpy.data.meshes['lr'+code]
                    obj=bpy.data.objects.new(f'{i}-{j}-{col}-{level}',mesh)
                    collection.objects.link(obj)
                    t=(col+.5)/count
                    obj.location=(x+(u-x)*t,-z-(v-z)*t,.49+level*step)
                    obj.rotation_euler.z=angle
                    obj.scale=(length/count/3.4,1,1 if level==n else step/3)
                cols.append(pattern)
                continue
            pattern=''
            for level in range(10):
                if level==9:
                    code='V' if col%3==0 else 'P'
                elif not dist and entrance:
                    code='S' if level else 'E'
                elif balcony and (level or i%2):
                    code=rng.choice('aabbcdefggghhii' if east else 'aaaabbbccdeff')
                else:
                    code=wall if rng.random()<.67 else rng.choice('0123345')
                if east and code in '012345' and level>0 and (i+37*col+17*level)%23==0:
                    code=str(6+(col+level)%2)
                if not original and code in '012345' and (col+2*i)%7 in (0,1):
                    code='3541'[i%4]
                if i==110676348 and code in '012345':code='K'
                if i==1232635863 and level<9 and code not in 'ES':
                    if col%6 in (1,2,5):
                        code='N' if (level+col+j)%11==0 else 'LM'[(j+col+level//4)%2]
                    elif (level+col*5+j)%13==0:code='Q'
                    else:code='T' if col%6==4 else 'J'
                if i in (258199827,122454638):
                    green=i==122454638
                    if level==9:code='R' if col%2==0 else 'P'
                    elif entrance and not dist:
                        code='x' if level else 'y' if green else 'z'
                    elif dist in (2,3) and (level or not green):
                        code='w' if (level+col*3+j)%7==0 else 'v'
                    elif not level and entrance and green:code='u'
                    elif (level*5+col*3+j)%11 in (3,4):code='s'
                    else:code='t' if green else 'r'
                if i==282974923:
                    if level==9:code='R' if col%3==0 else 'P'
                    elif entrance and not dist:code='x' if level else 'Z'
                    elif dist in (2,3) and (level or not entrance):
                        code='Y' if (level+col*3+j)%5==0 else 'X'
                    else:code='W' if (level//2+col*3+j)%7==1 else 'U'
                if i==132666127:
                    if level==9:code='R' if col%2==0 else 'P'
                    elif entrance and not dist:code='G' if level else 'H'
                    elif dist in (2,3) and (level or not entrance):
                        code='F' if (level+col*2+j)%8==2 else 'D' if (level+col)%3==0 else 'C'
                    else:code='B' if (level+3*col)%7==1 else 'A'
                if i==122454867:
                    if level==9:code='R' if col%3==0 else 'P'
                    elif entrance and not dist:code='x' if level else 'q'
                    elif entrance and not level and dist<=1:code='m'
                    elif dist in (1,2,4) and col not in (0,count-1):
                        code='p' if (col+2*level+j)%13==2 else 'o' if (level+col+j)%4==1 else 'n'
                    else:code='l' if (level//2+col+j)%6==0 else 'O'
                pattern+=code
                obj=bpy.data.objects.new(f'{i}-{j}-{col}-{level}',bpy.data.meshes['pr'+code])
                collection.objects.link(obj)
                t=(col+.5)/count
                obj.location=(x+(u-x)*t,-z-(v-z)*t,.54+level*(h-1.36)/9)
                obj.rotation_euler.z=angle
                obj.scale=(length/count/3.4,1,1 if level==9 else (h-1.36)/27)
            cols.append(pattern)
        layout[i][j]=cols
    assert layout[i]
assert set(layout)==set(ids)
for name in kit:
    bpy.data.objects.remove(bpy.data.objects[name],do_unlink=True)
if low:
    kit={name:mesh for name,mesh in kit.items() if name.startswith('lr')}
bpy.context.view_layer.update()
for area in bpy.context.screen.areas:
    if area.type=='VIEW_3D':
        space=area.spaces.active
        space.shading.color_type='MATERIAL'
        space.clip_end=5000
        space.region_3d.view_distance=103
        space.region_3d.view_location=(-1161,1727,5) if low else (4540,-1690,14)
stem='lowrise' if low else 'prospect'
bpy.ops.wm.save_as_mainfile(filepath=str(root/'models'/(stem+'.blend')),compress=True)
def dump(data):
    return json.dumps(data,separators=(',',':'))
(root/'maps/assets'/(stem+'.js')).write_text('// Generated by tools/prospect.py\nObject.assign(districtKit,'+dump(kit)+')\nconst '+stem+'='+dump(layout)+'\n')
print(len(layout),len(bpy.context.scene.objects))
