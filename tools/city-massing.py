"""One editable, low-detail Blender object per game footprint and a compact WebGL profile."""
import bpy
import json,math,zlib
from collections import Counter
from pathlib import Path
from mathutils import Vector

root=Path(__file__).resolve().parents[1]
src=root/'maps'
survey=root/'build/survey'
sites=json.loads((survey/'massing.json').read_text())
homes={i:q for i,_,_,_,q in json.loads((src/'avenue-data.js').read_text().split('const avenueData=')[1].strip().rstrip(';'))['homes']}
plans=json.loads((src/'neighbourhood-data.js').read_text().split('const neighbourhoods=')[1])
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.context.preferences.filepaths.save_version=0
scene=bpy.context.scene
palette={}
cells={}
profiles={}
totals=Counter()
wall_stock={
 'cottage':'e2ceaf d4b992 ceb592 b77554 e3dace bda284 e1b595 c5c6ac d7c7b1 c48f71 d1cfc7 dbd5b9',
 'brick':'b77b64 cf9973 cfab82 dab999 bca38d b69c7f c5ab93 e4d8bc',
 'panel':'bdbab1 d4d1c6 c6bbaa b7b4ae d4cbbc c6bbb5 d5cfc4 babcbb',
 'civic':'e4d7bf c6b69b dabba1 d5dbdd c2c9bc dec6ab',
 'work':'bdb7ad a89e90 9a9d98 a88674 b79c81 b1afab',
 'shop':'d1ccc1 acb6b5 d4bcab b8a996 ccc5b5'
}
roof_stock={
 'flat':'797975 696969 74716e 777c81 686961 868789',
 'pitched':'7d8283 914b3e 6c7377 815046 525d65 566959 97614b 808683 6e7676 7f4e3b 604641 566769'
}
# Profiles are estimates only where the source omits a tag.
def describe(r,ring,plan):
    i,n,h,t=r['id'],r['n'],r['h'],r['tags']
    use=r.get('use') or plan[2]
    lengths=[math.dist(a,b) for a,b in zip(ring,ring[1:]+ring[:1])]
    j=max(range(len(ring)),key=lengths.__getitem__)
    long=lengths[j]
    area=.5*abs(sum(a*v-b*u for (a,b),(u,v) in zip(ring,ring[1:]+ring[:1])))
    thickness=area/max(.1,long)
    street=zlib.crc32(t.get('addr:street','').encode())
    seed=zlib.crc32(str((round(area,1),round(long,1),i)).encode())
    def choose(values,k=1):
        return values[(seed//k)%len(values)]
    domestic=use in ('house','detached','home','bungalow','terrace') and n<=2
    garage=use in ('garage','garages')
    shop=use in ('commercial','retail','supermarket')
    shed=use in ('shed','hut','roof','service','warehouse','industrial','hangar') or garage
    shape=plan[0] if plan else ('hipped' if domestic and len(ring)==4 else 'flat')
    if shape.startswith('flat'):
        shape='flat'
    category='work' if shed else 'cottage' if domestic else 'shop' if shop else 'panel' if n>=6 else 'brick' if n>1 else 'civic'
    if t.get('building:material')=='brick':
        category='brick'
    if not r.get('center') and domestic and len(ring)==4 and 'roof:shape' not in t:
        # A long shallow house has a shorter ridge for a hip than a gable.
        elongation=long/max(1,thickness)
        if elongation>1.75 or (elongation>1.26 and (street+seed)%3==0):
            shape='gabled'
        elif area>88 and (street+seed)%5==0:
            shape='half-hipped'
    if 'roof:shape' in t:
        shape=t['roof:shape']
    if not r.get('center') and 'height' not in t and n==1 and h==4 and not shop:
        if domestic:
            h=round(min(4.35,3.04+math.sqrt(area)*.071+choose([-.12,.04,.18],13)),2)
        elif garage or use in ('shed','hut'):
            h=round(2.88+min(.52,math.sqrt(area)*.024),2)
        elif use=='yes' and area<37:
            h=round(2.61+math.sqrt(area)*.15,2)
    if i in (1070814821,223327715,294722469,660357919,95943974,108634077):
        h={1070814821:50,223327715:10.15,294722469:7.7,660357919:6.4,95943974:8,108634077:4.38}[i]
    if i==128911417:
        category='panel'
    stock=wall_stock[category].split()
    wall=r.get('wall') or '#'+stock[(street+seed//49)%len(stock)]
    cap=r.get('cap') or '#'+choose(roof_stock['flat' if shape=='flat' else 'pitched'].split(),1291)
    if i in (128911417,141835185):
        wall='#b5b4b1' if i==128911417 else '#d3cebf'
    if t.get('roof:colour')=='red':
        cap='#984336'
    # Bay pitch, window width as fraction of a bay and opening height as fraction of floor.
    if domestic:
        pitch=choose([2.77,3.08,3.36,3.71,4.02],31)
        window=choose([.42,.48,.54,.6,.65],271)
        opening=choose([.46,.51,.56,.61],74)
        style=choose([.12,.14,.8,.86,.92],15)
    elif garage:
        pitch,window,opening,style=3.65,.83,.76,.14
    elif shed:
        pitch,window,opening,style=5.94,.76,.45,.48
    elif n>=3:
        pitch=choose([3.06,3.22,3.42,3.62],7)
        window=choose([.49,.56,.63,.69],93)
        opening=choose([.51,.56,.59],137)
        style=.49 if category=='panel' else .17
    else:
        pitch,window,opening,style=3.4,.64,.59,.81
    if t.get('building:material')=='brick':
        style=.14
    slope=choose([.39,.45,.53,.6,.69,.76],101) if shape!='flat' else .0
    if not domestic and n>2:
        slope=min(slope,.39)
    return use,wall,cap,n,h,shape,pitch,window,opening,style,slope,j

def material(hexcode):
    if hexcode not in palette:
        m=bpy.data.materials.new(hexcode)
        m.diffuse_color=[(int(hexcode[j:j+2],16)/255)**2.2 for j in (1,3,5)]+[1]
        palette[hexcode]=m
    return palette[hexcode]

def build(r):
    i=r['id']
    plan=plans.get(str(i))
    if r.get('center'):
        rings=r['rings']
    else:
        q=homes[i]
        rings=[list(zip(q[::2],q[1::2]))]
    ring=rings[0]
    use,wall,cap,n,h,shape,pitch,window,opening,style,slope,longest=describe(r,ring,plan)
    entry=plan[1] if plan and plan[1]>=0 else longest
    base=r['base']
    cx=sum(x for x,z in ring)/len(ring)
    cz=sum(z for x,z in ring)/len(ring)
    verts={}
    faces=[]
    slots=[]
    colors={}
    def face(points,hexcode,roof=False):
        polygon=[]
        for x,z,y in points:
            key=(x-cx,cz-z,y)
            k=verts.setdefault(key,len(verts))
            if k not in polygon:
                polygon.append(k)
        if len(polygon)<3:
            return
        if roof:
            p=[(x,z) for x,z,y in points]
            if sum(a*v-b*u for (a,b),(u,v) in zip(p,p[1:]+p[:1]))>0:
                polygon.reverse()
        faces.append(polygon)
        slots.append(colors.setdefault(hexcode,len(colors)))
    def at(p,y=h):
        return (*p,y)
    for index,border in enumerate(rings):
        winding=sum(a*v-b*u for (a,b),(u,v) in zip(border,border[1:]+border[:1]))
        direction=1 if (winding>0)==(index==0) else -1
        for j,((x,z),(u,v)) in enumerate(zip(border,border[1:]+border[:1])):
            length=math.hypot(u-x,v-z)
            if length<.01:
                continue
            c,s=(u-x)/length,(v-z)/length
            def rect(t,width,y,head,depth,color):
                def pt(t,y):
                    return x+c*t+s*direction*depth,z+s*t-c*direction*depth,y
                face([pt(t-width*.5,y),pt(t-width*.5,head),pt(t+width*.5,head),pt(t+width*.5,y)][::direction],color)
            rect(length*.5,length,0,h,0,wall)
            if length<2.66 or use in ('roof','shed','hut','tower','chimney') or i in (1070814821,660357919):
                continue
            garage=use in ('garage','garages')
            if garage and j!=entry:
                continue
            count=max(1,math.floor(length/pitch+.5))
            bay=length/count
            for k in range(min(n,24)):
                for b in range(count):
                    door=k==0 and j==entry and index==0 and (garage or b==count//2)
                    low=.02 if door else h/n*(k+.53-.5*opening)
                    top=min(h-.09,2.4 if not garage else 2.64) if door else h/n*(k+.53+.5*opening)
                    width=min(1.63,bay*.71) if door and not garage else bay*window
                    rect(bay*(b+.5),width,low,top,.038,'#53453e' if door else '#536979')
    before=len(faces)
    if shape!='flat' and len(ring)==4 and len(rings)==1:
        spans=[math.dist(ring[j],ring[(j+1)%4]) for j in range(4)]
        start=1 if spans[0]+spans[2]>spans[1]+spans[3] else 0
        a,b,c,d=[ring[(start+j)%4] for j in range(4)]
        def mix(a,b,t):
            return tuple(x+t*(y-x) for x,y in zip(a,b))
        left,right=mix(a,b,.5),mix(d,c,.5)
        half=(math.dist(a,b)+math.dist(c,d))*.25
        rise=min(4.2,slope*half)
        inset=0 if shape=='gabled' else min(.5,half/max(.1,math.dist(left,right)))
        if shape=='half-hipped':
            inset*=.45
        p,q=at(mix(left,right,inset),h+rise),at(mix(right,left,inset),h+rise)
        face([at(b),at(c),q,p],cap,True)
        face([at(d),at(a),p,q],cap,True)
        for u,v,peak in [(a,b,p),(c,d,q)]:
            if shape=='half-hipped':
                m=at(mix(u,v,.275),h+rise*.55)
                t=at(mix(u,v,.725),h+rise*.55)
                face([at(u),at(v),t,m],wall,True)
                face([m,t,peak],cap,True)
                face([at(u),m,peak],cap,True)
                face([at(v),peak,t],cap,True)
            else:
                face([at(u),at(v),peak],wall if shape=='gabled' else cap,True)
    elif shape!='flat' and plan and len(plan)>5 and plan[5]:
        nodes,polys=plan[5]
        for poly in polys:
            face([(nodes[k][0],nodes[k][1],h+min(4.2,nodes[k][2]*slope)) for k in poly],cap,True)
    else:
        pts=[p for border in rings for p in border]
        for f in r['flat']:
            face([at(pts[k]) for k in f],cap,True)
    assert len(faces)>before and before>0,i
    mesh=bpy.data.meshes.new(str(i))
    mesh.from_pydata(list(verts),[],faces)
    for key in colors:
        mesh.materials.append(material(key))
    mesh.polygons.foreach_set('material_index',slots)
    obj=bpy.data.objects.new(str(i),mesh)
    obj.location=(cx,-cz,base)
    obj['storeys']=n
    obj['type']=use
    obj['roof']=shape
    obj['wall_height']=h
    obj['osm']=str(i)
    cell=(int(cx//400),int(cz//400))
    if cell not in cells:
        cells[cell]=bpy.data.collections.new(f'{cell[0]} {cell[1]}')
    cells[cell].objects.link(obj)
    totals[shape]+=1
    # Export material slots and dimensions from the Blender objects, indexed by map ID.
    profiles[str(i)]=[mesh.materials[colors[wall]].name,cap,round(obj['wall_height'],3),shape,pitch,window,opening,style,slope]

for j,r in enumerate(sites):
    build(r)
    if j%2500==2499:
        print(j+1,flush=True)
for cell in cells.values():
    scene.collection.children.link(cell)
assert len(bpy.data.objects)==len(sites)==len(profiles)
for a in bpy.context.screen.areas:
    if a.type=='VIEW_3D':
        view=a.spaces.active
        view.clip_end=40000
        view.region_3d.view_location=(190,-290,0)
        view.region_3d.view_distance=1800
        view.shading.color_type='MATERIAL'
        view.shading.show_cavity=True
print(totals,len(profiles),'objects',len(set(map(tuple,profiles.values()))),'profiles',flush=True)
bpy.ops.wm.save_as_mainfile(filepath=str(root/'models/city-massing.blend'),compress=True)
(src/'assets/cityMassing.js').write_text('// Blender building profiles. OSM contributors, ODbL.\nconst cityMassing='+json.dumps(profiles,separators=(',',':'))+'\n')
