// Number, front edge, eaves, levels, wall, roof, entry, setback, fence.
const sholomRow={
"287358223":[4,3,2,6.51,2,"d6d1c5","434347",9.4,9.3,"4a4240"],
"287358224":[6,0,3,3.55,1,"b07656","6c7983",15.95,2.38,"867763"],
"287129647":[7,2,1,3.42,1,"edece1","82725e",7.6,2.04,"493b34"],
"287358227":[8,0,3,7.92,2,"b46146","5e5956",10.77,1.58,"79837b"],
"287358235":[10,0,3,3.32,1,"ac694d","808887",1.58,0,"365c58"]
}
function sholomRowHome(id,points){
 const [num,i,j,,,,,door,d]=sholomRow[id]
 const [x,z]=points[i],[u,v]=points[j],A=-Math.atan2(v-z,u-x),l=Math.hypot(u-x,v-z)
 const f=parkFrame(x,z,A),key='sholomRow'+num
 for(const part of ['House','Site']){
  const name=key+part
  cityKit[name]=sholomRowKits[num][name]
  if(part==='House')facadePart(name,x,0,z,A)
  else cityAdditions.push([name,x,0,z,A,1,1,true])
 }

 if(num===4){
  f.solid(19.8,-1,5.6,6)
  f.solid((-4+door-1.11)/2,-d,door-1.11+4,.4)
  f.solid((door+1.11+22.6)/2,-d,22.6-door-1.11,.4)
  return // Conflicting address labels in the two panoramas.
 }
 if(num===10)f.solid(4.29,-.49,2.96,.15)
 if(d)for(const [a,b] of [[0,door-1.11],[door+1.11,l]]){
  if(b-a>.31)f.solid((a+b)/2,-d,b-a,.24)
 }
 const [X,Z]=f.at(door>4?door-1.23:door+1.23,-.33)
 letters(String(num),.46,.3,'#33465a',X,2.41,Z,A+Math.PI)
}
const sholomRowKits={4:sholomRow4Kit,6:sholomRow6Kit,7:sholomRow7Kit,8:sholomRow8Kit,10:sholomRow10Kit}
