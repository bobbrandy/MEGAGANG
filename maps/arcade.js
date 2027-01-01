// Four wings around the existing market courtyard, in metres.
const marketWalls=[]
let marketBase
function marketFloor(x,z){
 const t=(x-776+z-56)*Math.SQRT1_2,d=(776-x+z-56)*Math.SQRT1_2
 // The two high corners and the covered walks share a continuous slab.
 const outside=Math.max(Math.abs(t),Math.abs(d)),along=Math.min(Math.abs(t),Math.abs(d))
 if(outside>=30.85&&outside<=34.27&&along>=4.5&&d<9.86)return marketBase+2.22
 if(d<16||d>42.1||Math.abs(t)>(d>37?2.15:2.45))return null
 return marketBase+(d<=36?(d-16)*.1105:Math.min(13,1+Math.floor((42.1-d)/.34))*.17)
}
function marketHall(outline){
 const plaster='#f3efe4',trim='#fffaf1',tin='#9ba6ac',seam='#748087',pine='#305b43',iron='#414840'
 // Circular stone basin and turned pedestal visible in BRUM_inside_3.
 marketBase=pad
 const pool=new Path2D()
 pool.arc(776,56,2.18,0,Math.PI*2)
 indexWall(pool,[[776,56]],2.2);marketWalls.push(pool)
 function turned(points,color,segments=40){
  batch(new T.LatheGeometry(points.map(([r,y])=>new T.Vector2(r,y)),segments),color,776,0,56)
 }
 turned([[2.12,-.15],[2.12,.51],[1.94,.51],[1.94,.22]],'#514941')
 turned([[2.18,.48],[2.18,.56],[1.91,.56],[1.91,.47]],'#403c38')
 for(let row=0;row<3;row++)for(let j=0;j<36;j++){
  const a=(j+.5*(row%2))*Math.PI/18
  batch(new T.BoxGeometry(.355,.147,.072),['#786d64','#72655a','#5a554e','#938478'][(j*7+row+Math.floor(j/4))%4],
   776+2.123*Math.sin(a),.079+row*.16,56+2.123*Math.cos(a),a)
 }
 batch(new T.CylinderGeometry(1.95,1.95,.11,48),'#576d6b',776,.325,56)
 turned([[.46,.36],[.48,.46],[.34,.51],[.3,.57],[.21,.61],[.16,.83],[.27,.91],
  [.29,1.01],[.17,1.12],[.2,1.19],[.41,1.24],[.62,1.38],[.64,1.46],[.55,1.47],[.34,1.33],[0,1.32]],'#996448',28)
 turned([[.33,.55],[.33,.6],[.26,.61]],'#bb8d63',28)
 batch(new T.CylinderGeometry(.51,.51,.025,32),'#566b6b',776,1.4,56)
 const W=34.1,finish=limePlinth()
 for(let side=0;side<4;side++){
  const a=Math.PI/4+side*Math.PI/2,c=Math.cos(a),s=Math.sin(a)
  function ornament(name,x,y,z){
   facadePart(name,776+x*c+z*s,y,56-x*s+z*c,a)
  }
  ornament('pediment',0,9.16,36.5)
  ornament('arch',0,5.84,36.09)
  function put(geo,col,x,y,z){
   batch(geo,col,776+x*c+z*s,y,56-x*s+z*c,a)
  }
  function box(x,y,z,w,h,d,col){put(new T.BoxGeometry(w,h,d),col,x,y,z)}
  function bar(x,y,z,u,v,b,r,col){
   const start=new T.Vector3(x,y,z),end=new T.Vector3(u,v,b),delta=end.sub(start)
   const geo=new T.CylinderGeometry(r,r,delta.length(),6)
   geo.applyQuaternion(new T.Quaternion().setFromUnitVectors(new T.Vector3(0,1,0),delta.normalize()))
   put(geo,col,(x+u)/2,(y+v)/2,(z+b)/2)
  }
  function face(vertices,col){
   const geo=new T.BufferGeometry()
   geo.setAttribute('position',new T.Float32BufferAttribute(vertices.flat(),3))
   geo.setIndex([0,1,2,2,3,0,2,1,0,0,3,2]);put(geo,col,0,0,0)
  }
  // Projecting limestone surround, with radial joints and a deeper keystone.
  function archTrim(x,r,base,rise){
   const count=r<1?11:19
   for(let k=0;k<count;k++){
    const key=k===(count-1)/2
    const a=k*Math.PI/count+.003,b=(k+1)*Math.PI/count-.003
    const outer=key?.29:.174,inner=key?-.06:.012
    const shape=new T.Shape();shape.moveTo((r+inner)*Math.cos(a),(rise+inner)*Math.sin(a))
    for(const [t,h] of [[a,inner],[a,outer],[(a+b)/2,outer],[b,outer],[b,inner],[(a+b)/2,inner]])
     shape.lineTo((r+h)*Math.cos(t),(rise+h)*Math.sin(t))
    shape.closePath()
    put(new T.ExtrudeGeometry(shape,{depth:key?.164:.073,bevelEnabled:false}),
     key?trim:['#dcd3bd','#dfd5bc','#d7cdb5'][(k+side)%3],x,base,34.065)
   }
   for(const d of [-1,1]){
    const u=x+d*(r+.18)
    box(u,4.015,34.093,.439,.061,.16,'#b3a995')
    box(u,2.553,34.094,.436,.079,.157,'#dfd5bc')
    box(u,3.291,34.077,.29,1.359,.044,'#d7cdb5')
    box(u,3.291,34.102,.239,1.299,.022,trim)
   }
  }
  function sconce(u,y,z){
   box(u,y+.12,z,.114,.35,.08,iron)
   bar(u,y+.28,z,u,y+.28,z+.335,.024,iron)
   bar(u,y+.049,z,u,y+.28,z+.262,.016,iron)
   put(new T.CylinderGeometry(.163,.107,.323,6),'#dfd5bc',u,y,z+.335)
   put(new T.CylinderGeometry(.052,.209,.113,6),iron,u,y+.212,z+.335)
   put(new T.CylinderGeometry(.122,.061,.084,6),iron,u,y-.199,z+.335)
   for(let j=0;j<6;j++){
    const x=Math.sin(j*Math.PI/3),v=Math.cos(j*Math.PI/3)
    bar(u+.164*x,y+.16,z+.335+.164*v,u+.11*x,y-.16,z+.335+.11*v,.012,iron)
   }
  }
  const stair=side===3
  const gap=2.45
  function segment(radius,y,h,depth,z,col){
   for(const dir of [-1,1])box(dir*(radius+gap)/2,y,z,radius-gap,h,depth,col)
  }
  // The same oriented rectangles define masonry, projectile occlusion and navigation.
  function barrier(left,right,near,far){
   const path=new Path2D(),corners=[]
   for(const [u,v] of [[left,near],[right,near],[right,far],[left,far]]){
    const corner=[776+u*c+v*s,56-u*s+v*c]
    corners.push(corner);path.lineTo(...corner)
   }
   path.closePath();indexWall(path,corners);marketWalls.push(path)
  }
  // Split the rear shop wall from the outer piers. The upper gallery
  // is accessible where the pavement reaches its floor.
  for(const dir of [-1,1])barrier(dir*gap,dir*30.88,16,31.12)
  segment(W,.01,4.24,18,25.1,plaster)
  segment(30.88,4.36,4.6,14.7,23.49,'#938776')
  segment(W+.12,2.14,.16,18.55,25,'#acaa99')
  // Narrow cross joints in the stone floor and an end rail at the drop.
  for(const sign of [-1,1]){
   const short=side===0&&sign<0||side===2&&sign>0
   // White barrel vault and a limewashed shop wall behind the open arcade.
   const end=30.88
   box(sign*(4.5+end)/2,4.23,30.863,end-4.5,4.07,.041,plaster)
   for(let j=0;j<14;j++){
    const vault=(k,t)=>[sign*t,5.27+.98*Math.sin(k*Math.PI/14),32.18+1.34*Math.cos(k*Math.PI/14)]
    face([vault(j,4.5),vault(j+1,4.5),vault(j+1,end),vault(j,end)],trim)
   }
   if(stair)continue
   const limit=short?9.86:30.88
   for(let x=5;x<limit;x+=1.17)box(sign*x,2.224,32.59,.015,.008,2.97,'#847d72')
   if(short){
    box(sign*limit,3.14,32.43,.045,.055,2.78,iron)
    for(let k=0;k<14;k++)box(sign*limit,2.69,31.12+k*.2,.04,.94,.04,iron)
   }
  }
  {

   for(const dir of [-1,1]){
    box(dir*2.52,3.24,26,.17,6.48,20.3,'#b3a995')
    box(dir*2.5,.25,26,.28,.5,20.3,'#736c61')
   }
   // Intrados from the courtyard arch to the lower tunnel.
   for(let k=0;k<18;k++){
    const u=Math.PI*k/18,v=Math.PI*(k+1)/18
    const arc=(t,z)=>[2.45*Math.cos(t),4.1+2.22*Math.sin(t),z]
    face([arc(u,16),arc(v,16),arc(v,22.08),arc(u,22.08)],'#d6cbb7')
   }
   {
    const vault=(t,d)=>[2.45*Math.cos(t),4.1+2.22*Math.sin(t)+1.72*Math.min(1,(d-22)/7.65),d]
    for(let i=0;i<18;i++){
     const u=i*Math.PI/18,v=u+Math.PI/18
     face([vault(u,22),vault(v,22),vault(v,29.65),vault(u,29.65)],'#d6cbb7')
    }
   }
  }
  // Inner portico and the deep, vaulted entrance behind it.
  const gate=new T.Shape()
  gate.moveTo(-5.4,0);gate.lineTo(-2.45,0);gate.lineTo(-2.45,4.1)
  gate.absellipse(0,4.1,2.45,2.22,Math.PI,0,true,0)
  gate.lineTo(2.45,0);gate.lineTo(5.4,0);gate.lineTo(5.4,7.52)
  gate.lineTo(-5.4,7.52);gate.closePath()
  put(new T.ExtrudeGeometry(gate,{depth:2.22,curveSegments:14,bevelEnabled:false}),plaster,0,0,13.89)
  for(const d of [-1,1]){
   barrier(d*2.45,d*5.4,13.89,16.1)
   box(d*2.58,3.54,13.74,.48,7.04,.52,trim)
   box(d*2.58,.27,13.68,.74,.54,.69,'#a39484')
   box(d*2.58,6.99,13.65,.83,.3,.76,trim)
   for(const y of [4.67,6.19])box(d*4.12,y,13.81,1.98,.14,.19,trim)
   for(const t of [3.19,5.06])box(d*t,5.43,13.81,.12,1.5,.19,trim)
   box(d*4.1,4.25,13.77,2.56,.21,.26,'#d7cdb5')
   // Small pedestrian doors on the flanks of the portal.
   box(d*4.06,1.14,13.8,1.32,2.32,.2,'#352f29')
   for(let j=0;j<7;j++)box(d*4.06+(j-3)*.17,1.1,13.68,.161,2.19,.07,'#4b4037')
   box(d*4.06+.39,1.1,13.6,.062,.27,.11,'#aa8552')
   box(d*10.66,3.15,16,10.52,6.3,.24,plaster)
   box(d*10.66,5.98,15.78,10.52,.23,.49,trim)
   box(d*10.66,6.33,15.65,10.52,.16,.29,seam)
   // Sheet-metal dormer and hood on each inward-facing roof slope.
   box(d*10,8.35,19.5,1.1,1.24,.81,seam)
   box(d*10,8.54,19.07,.75,.73,.11,'#292e31')
   for(const k of [-1,1])put(new T.BoxGeometry(.94,.1,1.97).rotateZ(-k*.52),tin,d*10+k*.36,9.12,19.79)
  }
  box(0,7.38,14.74,11.31,.41,2.85,trim)
  box(0,7.68,14.74,11.57,.14,2.99,'#cabfae')
  const gable=new T.Shape()
  gable.moveTo(-5.68,0);gable.lineTo(5.68,0);gable.lineTo(0,3.38);gable.closePath()
  put(new T.ExtrudeGeometry(gable,{depth:9.75,bevelEnabled:false}),plaster,0,7.74,13.76)
  for(const d of [-1,1]){
   put(new T.BoxGeometry(6.91,.16,10.42).rotateZ(-d*.537),tin,d*2.91,9.5,18.57)
   put(new T.BoxGeometry(6.62,.24,.39).rotateZ(-d*.537),trim,d*2.78,9.26,13.71)
  }
  segment(W,6.53,.24,18,25,'#87796a')
  for(const [y,d] of [[6.37,.78],[6.58,1],[6.78,1.3]])segment(W,y,.19,d,33.75,trim)
  for(const sign of [-1,1]){
   const z=sign>0?34.62:15.73
   if(sign>0){
    for(const dir of [-1,1])face([[dir*3,6.86,z],[dir*z,6.86,z],[dir*25,10.43,25],[dir*3,10.43,25]],tin)
   }else face([[-z,6.86,z],[z,6.86,z],[25,10.43,25],[-25,10.43,25]],tin)
   for(let j=-34.4;j<34.6;j+=.8){
    if(sign>0&&Math.abs(j)<3)continue
    const from=sign>0?z:Math.max(z,Math.abs(j)),to=sign>0?Math.max(25,Math.abs(j)):25
    if(Math.abs(from-to)<.05||sign<0&&Math.abs(j)>=25)continue
    const roofY=d=>6.89+3.57*(z-d)/(z-25)
    bar(j,roofY(from),from,j,roofY(to),to,.022,seam)
   }
  }
  bar(-34.62,6.91,34.62,-25,10.47,25,.077,seam)
  // Rolled lip, gutter body and straps directly above each downpipe.
  for(const dir of [-1,1]){
   bar(dir*4.55,6.775,34.53,dir*34.54,6.775,34.53,.102,seam)
   bar(dir*4.55,6.83,34.626,dir*34.54,6.83,34.626,.024,tin)
   for(let j=0;j<20;j++)box(dir*(4.97+j*1.52),6.725,34.5,.047,.128,.26,'#474e4c')
  }
  for(const sign of [-1,1]){
   const widths=[5.36,5.36,5.36,5.36,5.36,2.8]
   const panel=new T.PlaneGeometry(W-4.5,2.54)
   const uv=panel.attributes.uv
   for(let i=0;i<uv.count;i++){
    const u=uv.getX(i)
    uv.setX(i,.293*side+(sign>0?.47:0)+.86*u)
   }
   const skin=new T.Mesh(panel,finish),mid=sign*(W+4.5)/2
   skin.rotation.y=a
   skin.position.set(776+mid*c+34.116*s,pad+.78,56-mid*s+34.116*c)
   skin.receiveShadow=true;world.add(skin)
   let start=4.5
   for(const [j,w] of widths.entries()){
    const x=sign*(start+w/2),r=(w-.88)/2,base=4.13,rise=j===5?1.32:1.88
    const downhill=side===3||side===0&&sign<0&&j>=1||side===2&&sign>0&&j>=1
    if(downhill)barrier(x-w/2,x+w/2,31,34.2)
    else{
     for(const dir of [-1,1]){
      const pillar=x+dir*(r+.22)
      barrier(pillar-.22,pillar+.22,33.34,34.14)
     }
    }
    archTrim(x,r,base,rise)
    if((stair||downhill&&j>=4)&&j<5){
     // Stone skirt with staggered joints and a narrow drip course.
     if(!stair||sign>0)for(let row=0;row<2;row++)for(let k=0;k<6+row;k++){
      const n=6+row
      let left=w*(k/n-.5),right=left+w/n
      if(j%2===0){
       if(left<0)right=Math.min(right,-.818)
       else left=Math.max(left,.818)
      }
      if(right-left<.05)continue
      box(x+(left+right)/2,.107+row*.185,34.132,right-left-.018,.175,.057,
       ['#857e73','#928879','#acaa99'][(j+k+side+row)%3])
     }
     box(x,2.053,34.156,w-.012,.067,.135,'#b3a995')
     // The photographed left wing has uninterrupted plaster between cellar doors.
     const plain=stair&&sign<0
     if(!plain&&j%2){
      box(x,.98,34.141,1.38,.83,.078,'#b3a995')
      box(x,.98,34.187,1.22,.66,.056,'#273b32')
      for(let k=-4;k<=4;k++)box(x+k*.132,.98,34.23,.023,.69,.031,iron)
      box(x,.98,34.248,1.25,.04,.027,iron)
      box(x,.564,34.222,1.49,.09,.26,'#857e73')
     }else if(!plain){
      sconce(x+sign*1.17,1.69,34.156)
      for(const d of [-1,1])box(x+d*.881,1.01,34.148,.132,2.02,.108,'#dcd3bd')
     }
    }
    // Extrude the masonry around a real opening, leaving a deep shaded walkway.
    const arch=new T.Shape()
    arch.moveTo(-w/2,2.21);arch.lineTo(-r,2.21);arch.lineTo(-r,base)
    arch.absellipse(0,base,r,rise,Math.PI,0,true,0)
    arch.lineTo(r,2.21);arch.lineTo(w/2,2.21);arch.lineTo(w/2,6.45);arch.lineTo(-w/2,6.45);arch.closePath()
    put(new T.ExtrudeGeometry(arch,{depth:.67,bevelEnabled:false,curveSegments:12}),plaster,x,0,33.4)
    for(const dir of [-1,1]){
     box(x+dir*(r+.18),base,33.74,.47,.16,.85,trim)
     box(x+dir*(r+.18),2.37,33.74,.44,.28,.8,'#dcd3bd')
    }
    if(j<5&&!downhill)ornament('brLamp',x,6.26,32.18)
    if(side===0&&sign===1&&j<4)ornament('brCafe',x,2.222,33.21)
    if(downhill)for(let k=0;k<2;k++)box(x,2.33+k*.79,33.92,r*2,.04,.04,iron)
    if(downhill)for(let k=-r+.1;k<r;k+=.2)box(x+k,2.72,33.92,.023,.8,.025,iron)
    if(j<5){
     if(side===0&&sign===1&&j<4){
      ornament('brOpen',x,2.22,30.99)
     }else{
     const shutter=stair&&sign<0
     if(!shutter)box(x,3.54,30.9,1.58,2.7,.14,'#32332b')
     box(x,3.49,30.99,1.4,2.53,.08,pine)
     box(x,3.54,31.05,.036,2.53,.05,iron)
     // Recessed painted panels, transom glazing, brass pulls and stone sills.
     function doorDetail(y,z,h){
      box(x,y-h/2+.03,z,1.66,.08,.28,'#857e73')
      box(x,y+h/2,z,1.63,.085,.16,'#44483e')
      for(const d of [-1,1]){
       const t=x+d*.355
       box(t,y+.17*h,z,.57,.51*h,.04,'#465e61')
       box(t,y+.17*h,z+.03,.032,.51*h,.04,pine)
       box(t,y+.23*h,z+.03,.58,.046,.04,pine)
       box(t,y-.3*h,z,.54,.27*h,.04,'#243b33')
       box(t,y-.3*h,z+.024,.47,.23*h,.024,'#365441')
       box(x+d*.069,y-.06,z+.058,.035,.23,.054,'#af9464')
       box(x+d*.76,y,z,.076,h,.12,'#44483e')
      }
     }
     if(downhill&&!shutter)doorDetail(3.49,31.05,2.52)
     else{
      const leaf=new T.Shape()
      leaf.moveTo(-.77,0);leaf.lineTo(.77,0);leaf.lineTo(.77,2.36)
      leaf.absellipse(0,2.36,.77,.34,0,Math.PI,false,0)
      leaf.closePath()
      put(new T.ExtrudeGeometry(leaf,{depth:.052,bevelEnabled:false,curveSegments:8}),shutter?'#336046':pine,x,2.22,31.04)
      box(x,3.54,31.103,.026,2.64,.036,'#23392c')
      for(const d of [-1,1]){
       for(let row=0;row<2;row++){
        const y=2.84+row*1.16
        box(x+d*.38,y-.57,31.117,.73,.041,.045,'#284533')
        for(const slope of [-1,1])bar(x+d*.052,y-slope*.54,31.12,x+d*.71,y+slope*.54,31.12,.017,'#264232')
        for(const u of [.09,.68])for(const v of [-.49,.49])
         box(x+d*u,y+v,31.143,.044,.044,.036,'#736c54')
       }
       box(x+d*.081,3.37,31.18,.042,.26,.092,'#aa8c59')
      }
     }
     }
     if((stair||downhill&&j>=4)&&j%2===0){
      // Painted timber basement leaves, with the jambs in front of the boards.
      box(x,.98,34.14,1.52,2.08,.04,'#273b32')
      for(let k=0;k<10;k++)box(x+(k-4.5)*.143,.98,34.17,.138,2.01,.035,
       ['#355e47','#3a614a','#365943','#3e634b'][(k+j+side)%4])
      for(const d of [-1,1]){
       box(x+d*.77,1,34.2,.09,2.1,.14,'#53604c')
       for(const y of [.29,1.69])box(x+d*.59,y,34.21,.26,.05,.035,iron)
      }
      box(x,.96,34.21,.27,.078,.045,'#4e4c40')
      box(x,.88,34.25,.075,.11,.06,'#968460')
     }
    }
    start+=w
   }
   for(const t of [15.22,33.77]){
    put(new T.CylinderGeometry(.156,.085,.19,10),seam,sign*t,6.64,34.39)
    bar(sign*t,.27,34.31,sign*t,6.66,34.31,.078,seam)
    bar(sign*t,6.66,34.31,sign*t,6.83,34.6,.083,seam)
    for(const y of [.57,2.1,4.14,6.22]){
     put(new T.CylinderGeometry(.092,.092,.057,12),iron,sign*t,y,34.31)
     box(sign*t,y,34.21,.074,.08,.19,iron)
    }
    bar(sign*t,.27,34.31,sign*t,.12,34.52,.083,seam)
    for(const y of [.48,2.26,4.32,6.21])box(sign*t,y,34.29,.21,.057,.24,'#464e4b')
   }
  }
  segment(4.5,2.2,4.4,6.4,32.85,plaster)
  for(const dir of [-1,1])barrier(dir*gap,dir*4.55,34,37)
  {
   const arch=new T.Shape()
   arch.moveTo(-4.5,4.4);arch.lineTo(-2.39,4.4);arch.lineTo(-2.39,5.84)
   arch.absellipse(0,5.84,2.39,2.2,Math.PI,0,true,0)
   arch.lineTo(2.39,4.4);arch.lineTo(4.5,4.4);arch.lineTo(4.5,9.16);arch.lineTo(-4.5,9.16);arch.closePath()
   put(new T.ExtrudeGeometry(arch,{depth:6.4,bevelEnabled:false}),plaster,0,0,29.65)
  }
  for(const t of [-4,4])box(t,5.14,36.19,.81,6.61,.39,trim)
  for(const dir of [-1,1]){
   box(dir*4,8.39,36.23,1.05,.26,.63,trim)
   box(dir*4,3.04,36.33,.96,.2,.65,trim)
   box(dir*4,7.99,36.21,.9,.09,.47,'#d7cdb5')
  }
  box(0,8.85,36.17,9.58,.48,.8,trim)
  box(0,9.14,36.24,9.73,.11,.86,'#dfd5bc')
  const pediment=new T.Shape()
  pediment.moveTo(-4.65,0);pediment.lineTo(4.65,0);pediment.lineTo(0,3.27);pediment.closePath()
  put(new T.ExtrudeGeometry(pediment,{depth:12,bevelEnabled:false}),plaster,0,9.09,24.26)
  for(const t of [-1,1]){
   put(new T.BoxGeometry(6.14,.18,12.7).rotateZ(-t*.615),tin,t*2.39,10.76,30.24)
   box(t*3.54,1.19,36.4,2.4,3.54,1.1,plaster)
  }
  if(!stair){
   for(const d of [-1,1]){
    put(new T.CylinderGeometry(.28,.28,5.51,16),trim,d*2.58,5.47,36.48)
    box(d*2.58,8.29,36.48,.78,.2,.77,trim)
    box(d*2.58,2.52,36.48,.78,.65,.77,'#cfc4aa')
    ornament('shutter',d*3.54,2.2,37.105)
    box(d*3.54,3.37,36.97,1.29,2.34,.1,'#39362e')
    for(let j=-3;j<=3;j++)box(d*3.54+j*.16,3.34,37.04,.15,2.26,.06,pine)
    box(d*3.54,4.61,37.05,1.54,.12,.25,trim)
    box(d*3.54,3.3,37.1,.24,.08,.08,'#a38756')
    sconce(d*3.47,5.15,36.18)
    put(new T.BoxGeometry(5.52,.146,.19).rotateZ(-d*.615),trim,d*2.28,10.64,36.313)
   }
  }else{
   // Southwest projection of way 95850098. Keep its slight skew on the map.
   const wing=outline.filter(([x,z])=>x<755&&z>75&&z<89)
   const local=wing.map(([x,z])=>[(x-776)*c-(z-56)*s,(x-776)*s+(z-56)*c])
   const [u,v]=local[2],[U,V]=local[3],angle=Math.atan2(V-v,U-u),span=Math.hypot(U-u,V-v)
   const slope=(V-v)/(U-u),edge=t=>v+(t-u)*slope
   for(const dir of [-1,1]){
    const inner=dir*2.15
    const points=dir<0?[...local.slice(0,3),[inner,edge(inner)],[inner,34.2]]:
                       [[inner,34.2],[inner,edge(inner)],...local.slice(3)]
    const path=new Path2D(),corners=[]
    for(const [t,d] of points){
     const q=[776+t*c+d*s,56-t*s+d*c];corners.push(q);path.lineTo(...q)
    }
    path.closePath();indexWall(path,corners);marketWalls.push(path)
    const plan=new T.Shape(points.map(([x,z])=>new T.Vector2(x,-z)))
    for(const [y,h,col] of [[-1,3.83,plaster],[2.83,.13,'#b3a995'],[2.96,.14,seam]]){
     const shell=new T.ExtrudeGeometry(plan,{depth:h,bevelEnabled:false})
     put(shell.rotateX(-Math.PI/2),col,0,y,0)
    }
    put(new T.CylinderGeometry(.28,.28,5.51,16),trim,dir*2.58,5.47,36.48)
    box(dir*2.58,8.29,36.48,.78,.2,.77,trim)
    box(dir*2.58,2.52,36.48,.78,.65,.77,'#cfc4aa')
   }
   // Recess on the photographed end of the stair terrace. The exterior
   // remains solid. Align the frame to the slight skew of the outer wall.
   const [tx,tz]=local[0],turn=Math.atan2(u-tx,v-tz)
   const recess=(t,y,d,w,h,b,col)=>{
    put(new T.BoxGeometry(b,h,w).rotateY(turn),col,tx+t*Math.sin(turn)-d*Math.cos(turn),y,tz+t*Math.cos(turn)+d*Math.sin(turn))
   }
   recess(4.44,1.05,.034,2.96,2.14,.083,'#b3a995')
   recess(4.44,1.01,.094,2.73,1.94,.054,'#232a24')
   recess(4.44,2.16,.11,3.2,.11,.31,trim)
   recess(4.44,.09,.19,2.87,.14,.42,'#827c71')
   for(let j=0;j<9;j++)recess(4.48+.155*j,1.04,.148,.148,1.81,.062,j%2?'#325842':'#395c46')
   for(const y of [.34,1.73])recess(5.1,y,.193,1.35,.065,.037,'#274835')
   recess(4.59,1.04,.21,.076,.25,.056,iron)
   for(let j=0;j<13;j++){
    const d=42.1-(j+.5)*.34,y=(j+1)*.17
    box(0,y/2-.15,d,4.32,y+.3,.34,'#9b8a76')
    box(0,y-.027,d+.012,4.31,.054,.36,'#bbad98')
   }
   box(0,1.005,36.84,4.83,2.41,1.68,'#b0a390')
   const pitch=Math.atan(2.21/20)
   put(new T.BoxGeometry(4.9,.18,Math.hypot(20,2.21)).rotateX(-pitch),'#b2a898',0,1.015,26)
   function front(t,y,d,w,h,b,col){
    const X=u+t*Math.cos(angle)-d*Math.sin(angle),Z=v+t*Math.sin(angle)+d*Math.cos(angle)
    put(new T.BoxGeometry(w,h,b).rotateY(-angle),col,X,y,Z)
   }
   for(const [t,w] of [[span-.92,1.12],[1.38,1.38],[3.56,1.35]]){
    front(t,1.04,.074,w+.32,2.26,.15,trim)
    front(t,1.01,.16,w+.12,2.11,.07,'#26322c')
    const n=w>2?16:7
    for(let k=0;k<n;k++)front(t+w*((k+.5)/n-.5),1,.21,w/n-.012,2,.047,k%3?pine:'#386349')
    for(const y of [.29,1.72])front(t,y,.24,w,.056,.04,'#274835')
    front(t,1,.28,.19,.09,.055,iron)
    front(t,2.2,.13,w+.45,.12,.33,'#b3a995')
   }
   const awning=new T.BoxGeometry(1.96,.11,1.36).rotateX(.29).rotateY(-angle)
   put(awning,'#376354',U-.92,2.57,V+.68-.92*Math.sin(angle))
   for(const t of [.15,1.7])bar(U-t,2.04,V+.12,U-t,2.42,V+1.06,.035,iron)
  }
  // Tables on one side of each wing keep the corners and all entrance axes clear.
  for(const x of [7.95,12.28]){
   const cloth=side===3?'#8f3730':'#efe2c7'
   put(new T.ConeGeometry(2.18,.78,10),cloth,x,3.04,11.64)
   put(new T.CylinderGeometry(2.18,2.18,.14,10),cloth,x,2.59,11.64)
   bar(x,0,11.64,x,3.54,11.64,.046,'#584937')
   put(new T.CylinderGeometry(.7,.7,.089,18),'#996541',x,.76,11.64)
   for(const d of [-1,1]){
    const seat=side%2?'#694028':'#30466a'
    box(x+d*1.04,.48,11.64,.49,.11,.5,seat)
    box(x+d*1.28,.75,11.64,.073,.58,.5,seat)
    for(const k of [-1,1])for(const l of [-1,1])
     box(x+d*1.04+k*.19,.22,11.64+l*.19,.041,.44,.041,iron)
   }
   barrier(x-1.32,x+1.32,10.97,12.31)
  }
  const stores=businesses.filter(b=>b[0]===95850098&&b[1]!=='Б Р У М'&&Math.round(Math.atan2(b[2]-776,b[3]-56)*2/Math.PI+3.5)%4===side)
  stores.forEach(([,name,,,color],i)=>{
   const dx=(i%2===0?-1:1)*(9.97+Math.floor(i/2)*4.2)
   box(dx,4.28,15.76,6.2,.83,.15,color)
   letters(name,6.15,.8,color,776+dx*c+15.66*s,4.28,56-dx*s+15.66*c,a+Math.PI)
  })
  for(let j=-14;j<=14;j+=3.5)if(Math.abs(j)>=7){
   box(j,1.65,15.8,2.8,3.3,.18,pine)
   box(j,1.92,15.65,2.51,2.34,.09,'#465e61')
   box(j,1.7,15.57,.08,3.16,.08,trim)
   box(j,2.6,15.57,2.54,.08,.08,trim)
  }
 }
}

// Exposed undercoat and rain marks below the gallery. Use one shared strip,
// sampling different sections on each wing. No external texture requests.
function limePlinth(){
 const w=2048,h=192,data=new Uint8Array(w*h*4)
 let seed=7834
 const grid=Float32Array.from({length:65536},()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296))
 const at=(x,y)=>grid[(x&255)+256*(y&255)]
 function noise(x,y){
  const i=Math.floor(x),j=Math.floor(y),u=x-i,v=y-j
  return (at(i,j)*(1-u)+at(i+1,j)*u)*(1-v)+(at(i,j+1)*(1-u)+at(i+1,j+1)*u)*v
 }
 for(let y=0;y<h;y++)for(let x=0;x<w;x++){
  const i=(y*w+x)*4,v=y/h
  const grain=noise(x,y),patch=.39*noise(x/80,y/62)+.26*noise(x/23,y/20)+.2*noise(x/9,y/8)+.1*noise(x/3,y/3)+.05*grain
  const wet=Math.max(0,1-v*6+patch-.5),run=Math.max(0,noise(x/8,y/112)-.52)*v**4
  // Salt damage concentrates at the foot and beneath the coping.
  const wear=patch+.08*(noise(x/2,y/2)-.5)+run*.28+wet*.14+.06*v**6
  const chip=T.MathUtils.smoothstep(wear,.608,.654)
  const lip=T.MathUtils.smoothstep(wear,.563,.611)-chip
  const exposed=chip*(.8+grain*.38)

  const light=1.04+.17*(grain-.5)-.38*wet-.4*run-.23*v**12-.13*patch
  for(let k=0;k<3;k++)data[i+k]=Math.min(255,([246,239,218][k]-exposed*[73,85,96][k]-lip*[18,23,30][k])*light)
  data[i+3]=255
 }
 const map=new T.DataTexture(data,w,h)
 map.wrapS=T.MirroredRepeatWrapping
 map.colorSpace=T.SRGBColorSpace;map.generateMipmaps=true
 map.minFilter=T.LinearMipmapLinearFilter;map.magFilter=T.LinearFilter;map.anisotropy=4;map.needsUpdate=true
 return new T.MeshStandardMaterial({map,roughness:.97,bumpMap:map,bumpScale:.018})
}

// Low planting beds along the southwest approach. The coping follows the
// ground in short sections so it stays walkable even on the sloping path.
function marketWalk(){
 const {at,box}=parkFrame(776,56,-Math.PI/4)
 // Two groups beside the central promenade. Keep the angled desire line
 // across the western lawn and the approach to the steps unobstructed.
 for(const [t,d,h,type] of [
  [-20.4,53.8,5.9,1],[-19.6,59.1,7.4,1],[-19.2,64.5,6.6,1],[-18.4,69.9,6.2,1],
  [-9.7,56.5,4.7,0],[-10.6,66.1,5.4,0],[8.6,53.8,7.2,0],[13.2,55.6,8.4,1],
  [19.9,55.3,9.3,0],[26.8,56.8,10.8,1],[32.5,55.3,9.1,0],[11.3,62.6,7.6,0],
  [18.7,64.7,10.1,1],[28.5,63.4,8.7,0],[8.7,70.2,8.2,1],[24,71.8,9.8,0]
 ]){
  const [x,z]=at(t,d)
  if(!free(x,z)||treeSites.some(([u,v])=>Math.hypot(u-x,v-z)<4))continue
  plantTree(x,z,type,h,t*.71)
  for(const s of [-1,1]){
   const [u,v]=at(t+s*1.17,d+.93*Math.sin(t*s))
   bush(u,v,.58+.21*Math.cos(d+s),1.43)
  }
 }
 for(const d of [56.4,64.1,71.8]){
  const t=-1.45
  for(let j=-3;j<=3;j++){
   const v=d+j*.88
   box(t,.015,v,3.98,.14,.898,'#655038')
   for(const s of [-1,1])box(t+s*2,.055,v,.19,.22,.883,'#b7ad9e')
   for(let k=-2;k<=2;k++){
    const [x,z]=at(t+k*.72+.1*Math.sin(j+k),v)
    bush(x,z,.31+.12*Math.sin(v+2*k),1.09)
   }
  }
  for(const s of [-1,1])for(let k=-2;k<=2;k++)
   box(t+k*.83,.055,d+s*3.16,.825,.22,.18,'#b7ad9e')
 }
}
