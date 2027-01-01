// Number, front start/end, eaves, floor count, wall, roof, door, fence depth, finish.
const smoliana={
"287358226":[1,3,2,3.21,1,"cfb88e","817967",8.6,2.1,"35734a"],
"287358265":[2,0,3,6.42,2,"a45d43","665b55",8.2,2.35,"482f29"],
"287358257":[3,2,1,3.47,1,"b8805d","756e63",7.4,0.87,"297571"],
"287358268":[4,0,3,3.46,1,"ae674e","868e94",3.1,2.56,"a9a092"],
"287358262":[5,2,1,6.72,2,"ce7340","774632",9.15,0,"275941"],
"287358267":[6,0,3,3.08,1,"e4d7ba","68665e",5.04,3.15,"3e6453"],
"287358263":[7,2,1,3.25,1,"cda885","686662",8.01,2.21,"696972"],
"287358264":[9,2,3,5.89,2,"ae8872","5e5b55",3.33,1.14,"746f78"]
}
function smolianaHome(id,points){
 const [num,i,j,,,,,door,d]=smoliana[id]
 const [x,z]=points[i],[u,v]=points[j],A=-Math.atan2(v-z,u-x),l=Math.hypot(u-x,v-z)
 const f=parkFrame(x,z,A),key='smoliana'+num
 for(const part of ['House','Site']){
  const name=key+part
  cityKit[name]=smolianaKits[num][name]
  if(part==='House')facadePart(name,x,0,z,A)
  else cityAdditions.push([name,x,0,z,A,1,1,true])
 }
 const [low,high]=({2:[-2.7,l+2.44],3:[-4.1,l],7:[-2.85,l],9:[0,l+2.36]})[num]||[0,l]
 if(num===1){
  f.solid(l+.94,-d,1.88,.11)
  f.solid(l+1.85,6.02-d,.12,12.04)
 }
 if(num===2)f.solid(-5.32,.86,4.82,5.86)
 if(d)for(const [a,b] of [[low,door-1.08],[door+1.08,high]]){
  if(b-a>.24)f.solid((a+b)/2,-d,b-a,num===2?.35:.15)
 }
 const [X,Z]=f.at(.46,-.19)
 letters(String(num),.46,.33,'#36516b',X,2.42,Z,A+Math.PI)
}
const smolianaKits=[null,smoliana1Kit,smoliana2Kit,smoliana3Kit,smoliana4Kit,smoliana5Kit,smoliana6Kit,smoliana7Kit,null,smoliana9Kit]
