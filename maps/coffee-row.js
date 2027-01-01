// Street edge, height, storeys, entrance centres, colour and Blender export.
const coffeeRow={
"108639469":[1,0,15,5,[8.49,59.37],"d2bc9e","yardNine"],
"223289437":[2,3,7.92,2,[3.64,7.78,12.12],"ded7c9","cup11"],
"1058021526":[2,3,4.51,1,[2.61],"e9e6d9","cupWing"],
"98662830":[3,2,10.36,3,[4.9,22.4,41.5],"c6dbb4","mint7"]
}
function coffeeHome(id,points){
 const [i,j,,,doors,,key]=coffeeRow[id]
 const [x,z]=points[i],[u,v]=points[j],A=-Math.atan2(v-z,u-x),f=parkFrame(x,z,A)
 Object.assign(cityKit,{yardNine:yardNineKit,cup11:cup11Kit,cupWing:cupWingKit,mint7:mint7Kit}[key])
 facadePart(key+'House',x,0,z,A)
 cityAdditions.push([key+'Site',x,0,z,A,1,1,true])
 if(key==='cupWing')f.solid(-5.4,-.23,10.8,.34)
 if(key==='cup11'){
  const [X,Z]=f.at(doors[0],-.59)
  letters('Філіжанка',3.24,.5,'#49362d',X,3.04,Z,A+Math.PI)
 }
 const [X,Z]=f.at(1.01,-.34)
 if(key!=='cupWing')letters(houseNumbers[id],.68,.37,'#29415b',X,2.38,Z,A+Math.PI)
}
