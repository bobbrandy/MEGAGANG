// Home is an account attribute, independent of the current spawn point.
const homeDistricts=Object.freeze({
 center:'Центр',vokzalna:'Вокзальна',dns:'ДНС',levan:'Леван',rotok:'Роток',
 alex:'Олександрійський',selection:'Селекція',
 sand:'Піщаний',river:'Заріччя',grove:'Гайок',farm:'Хуторок',yarm:'Ярмоли',
 tar:'Таращанський',letra:'Летра',royal:'Царське Село',train:'Залізничний',
 four:'4-й мікрорайон',fish:'Рибгосп'
})
const validHome=id=>typeof id==='string'&&Object.hasOwn(homeDistricts,id)
const rivals=(a,b)=>validHome(a)&&validHome(b)&&a!==b
if(typeof module!=='undefined')module.exports={validHome,rivals}

// One circuit around the park lawn. All distances in metres.
function parkPose(now){
 const a=now/14000
 return {x:511+17*Math.sin(a),z:420+13*Math.cos(a),angle:Math.atan2(-17*Math.cos(a),13*Math.sin(a))}
}
if(typeof module!=='undefined')module.exports.parkPose=parkPose
