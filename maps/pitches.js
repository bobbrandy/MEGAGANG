// Bake markings into the existing terrain tiles, including across tile edges.
function indexPitches(each,at){
 for(const row of pitchLines){
  const [x,z,,l,w]=row
  each([x,z],cell=>(cell.courts??=[]).push(row),Math.hypot(l,w)/2+1)
 }
 for(const [,name,x,z,a,d] of pitchSites){
  const cell=at(x,z)
  if(cell)(cell.sports??=[]).push([name,x,z,a,d])
 }
}
function drawPitches(ctx,cell){
 for(const [x,z,a,l,w,sport,surface] of cell.courts||[]){
  const football=sport==='soccer',basket=sport==='basketball',tennis=sport==='tennis'
  ctx.save()
  ctx.translate(x,z)
  ctx.rotate(-a)
  ctx.fillStyle=surface==='sand'||sport==='beachvolleyball'?'#d8bd8b':
   surface==='asphalt'?'#555456':football?'#789854':basket?'#995748':'#426968'
  ctx.fillRect(-l/2,-w/2,l,w)
  const u=l/2-(football||basket?1.6:.4),v=w/2-.4
  // Encode line coverage in alpha without blending new material IDs into the map.
  ctx.globalCompositeOperation='destination-out'
  ctx.globalAlpha=.81
  ctx.lineWidth=.30
  ctx.strokeStyle='#faf8e9'
  ctx.strokeRect(-u,-v,u*2,v*2)
  ctx.beginPath()
  ctx.moveTo(0,-v);ctx.lineTo(0,v)
  if(football||basket){
   const radius=Math.min(football?9.15:1.8,v*.36,u*.25)
   ctx.moveTo(radius,0);ctx.arc(0,0,radius,0,Math.PI*2)
   for(const s of [-1,1]){
    const depth=Math.min(football?16.5:5.8,u*.47),width=Math.min(football?20:2.45,v*.61)
    ctx.rect(s*u,-width,-s*depth,width*2)
    if(football)ctx.rect(s*u,-width*.48,-s*depth*.36,width*.96)
    else{
     const r=Math.min(1.8,width*.8),cx=s*(u-depth)
     ctx.moveTo(cx+r,0);ctx.arc(cx,0,r,0,Math.PI*2)
    }
   }
  }else if(tennis){
   ctx.rect(-u,-v*.75,u*2,v*1.5)
   ctx.rect(-u*.54,-v*.75,u*1.08,v*1.5)
   ctx.moveTo(-u*.54,0);ctx.lineTo(u*.54,0)
  }else if(sport==='volleyball'){
   for(const s of [-1,1]){
    ctx.moveTo(s*u/3,-v);ctx.lineTo(s*u/3,v)
   }
  }
  ctx.stroke()
  ctx.restore()
 }
}
