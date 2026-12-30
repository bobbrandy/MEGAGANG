const fs=require('fs'),read=p=>fs.readFileSync(p,'utf8')
const data=JSON.parse(read('maps/center.html').split('const data=\n')[1].split('\n')[0])
eval(read('maps/east-houses.js')+'\n'+read('maps/district.js')+'\n'+read('maps/scale.js')+`
for(let [k,d,l,b,id,kind] of data){
 if(k<6)continue
 if([819827468,819827469,819827470,819827471,819827472,819827478,819827479].includes(id)||id>=1058005747&&id<=1058005752)kind='shed'
 const points=d.slice(1).split(' M')[0].split(' ').map(s=>s.split(',').map(Number))
 const n=design(id,kind,l,points)[0]
 floorSchedule(id,kind,n,l)
 Object.assign(buildingScales.at(-1),{profile:!!profiles[id]||!!eastHomes[id],area:Math.round(Math.abs(points.slice(1).reduce((a,[x,y],i)=>a+x*points[i][1]-y*points[i][0],0))/2)})
}
console.log("osm,kind,levels,model_floors,wall_m,basis");for(const r of buildingScales){const open=[491969485,284906178,98858199,1058019869,1058017111,490708061,1070812860].includes(r.id);const cathedral=[95928875,154284455,154284456,154284457,154284460].includes(r.id);const nicholas=r.id===95929666;const basis=r.id===98649867?"estimated museum street wall":r.id===284906178?"ruins, variable wall height":r.id===284913878?"construction, estimated":r.id===95928822?"photo 2016, estimated eaves":nicholas?"St Nicholas reconstruction":cathedral?"cathedral reconstruction":open?'open structure':r.id===1058021519?"carousel":[284493416,1058017112].includes(r.id)?"DIM.RIA":r.id===96712814?"estimated hotel":r.profile?"manual":r.levels?"OSM":"estimated";console.log([r.id,r.kind,r.levels,nicholas?1:cathedral||open||[1058021519,108637774,371484184,98649661].includes(r.id)?"":r.count,r.id===98649867?11.72:r.id===95928822?r.wall.toFixed(2):nicholas?7.13:cathedral?(r.id===95928875?14.3:9.6):open||r.custom||r.id===1058021519?"":r.wall.toFixed(2),basis].join(","))}`)
