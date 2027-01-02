// House, street edge, eaves, levels, walls, roof, entrance, boundary depth and finish.
const shevRow={
"288011657":[4,0,3,3.47,1,"e6dcca","573d37",6.14,0,"573d37"],
"288011654":[6,0,3,3.32,1,"e9e9df","89939b",2.02,0,"8aab79"],
"288011658":[8,0,3,3.57,1,"a6a199","67615e",2.19,0.68,"5d443c"],
"287358256":[9,2,1,15.95,5,"c5bca9","686463",6.22,0,"76665a"],
"287358255":[11,2,1,3.51,1,"dfdfd5","8a887d",6.32,1.79,"388967"],
"288011659":[12,0,3,4.01,1,"d4ad91","8d4649",11.92,0,"773a40"],
"287358253":[13,2,1,5.51,1,"e9dfce","975543",1.24,0,"b3896a"],
"288011642":[14,0,3,3.89,1,"979d81","747878",10.54,2.11,"65403b"],
"287358254":[15,2,1,3.37,1,"e6e1d6","96513b",2.54,1.52,"665146"],
"288011643":[16,0,5,6.98,2,"a65240","555355",9.72,1.23,"495f50"],
"287358252":[17,1,7,3.51,1,"de9b41","923b29",18.65,0,"804330"]
}
function shevRowHome(id,points){
 const [num,i,j,,,,,door,d]=shevRow[id]
 const [x,z]=points[i],[u,v]=points[j],A=-Math.atan2(v-z,u-x),l=Math.hypot(u-x,v-z)
 const f=parkFrame(x,z,A),key='shevRow'+num
 for(const part of ['House','Site']){
  const name=key+part
  cityKit[name]=shevRowKits[num][name]
  if(part==='House')facadePart(name,x,0,z,A)
  else cityAdditions.push([name,x,0,z,A,1,1,true])
 }
 if(num===6)f.solid(l+1.51,-.03,2.98,.18)
 if(d)for(const [a,b] of [[0,door-1.11],[door+1.11,num===8?door+3.05:l]]){
  if(b-a>.31)f.solid((a+b)/2,-d,b-a,.24)
 }
 function sign(t,y,b,w,h,bg,label){
  const [X,Z]=f.at(t,-b)
  letters(label,w,h,bg,X,y,Z,A+Math.PI)
 }
 sign(.48,2.37,.32,.54,.32,'#33465a',houseNumbers[id]||String(num))
 if(num===17)sign(15.15,3.31,.43,6.75,.61,'#954435','ОБРАЗ')
 if(num===15)sign(door,2.87,.93,1.77,.35,'#684534','ЕСКІЗ')
 if(num===12)sign(6.7,3.41,.4,3.72,.59,'#792e33','evona')
}
const shevRowKits={4:shevRow4Kit,6:shevRow6Kit,8:shevRow8Kit,9:shevRow9Kit,11:shevRow11Kit,12:shevRow12Kit,13:shevRow13Kit,14:shevRow14Kit,15:shevRow15Kit,16:shevRow16Kit,17:shevRow17Kit}
