const mlynova={"288011649":[3,2,1,7.23,2,"d7cdbf","524946",15.6,0,"8a9297"]}
function mlynHome(id,points){
 const [,i,j]=mlynova[id]
 const [x,z]=points[i],[u,v]=points[j],A=-Math.atan2(v-z,u-x)
 const f=parkFrame(x,z,A)
 Object.assign(cityKit,mlyn3Kit)
 facadePart('mlyn3House',x,0,z,A)
 cityAdditions.push(['mlyn3Site',x,0,z,A,1,1,true])
 f.solid(-1,0,2,.15)
 f.solid(-5.3,0,2.4,.15)
 const [X,Z]=f.at(14.23,-.27)
 letters('3',.51,.35,'#32455a',X,2.45,Z,A+Math.PI)
}
