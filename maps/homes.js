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

// The open forecourt between the DNS start and the covered market entrance.
function marketPose(now){
 const a=now/12000
 return {x:-1033+12*Math.sin(a),z:-1574+6*Math.cos(a),angle:Math.atan2(-12*Math.cos(a),6*Math.sin(a))}
}
// East apron of Vega, beside the Silpo storefront.
function vegaPose(now){
 const a=now/9700
 return {x:897+4*Math.sin(a),z:-371+8*Math.cos(a),angle:Math.atan2(-4*Math.cos(a),8*Math.sin(a))}
}
function accountInventory(profile){
 const found=new Set(Array.isArray(profile?.inventory)?profile.inventory:[])
 if(Object.values(profile?.heroes||{}).some(h=>h?.peak===true))found.add('peak')
 return ['cap','chain','belt',...['peak','shades','atlantChain'].filter(id=>found.has(id))]
}
if(typeof module!=='undefined')Object.assign(module.exports,{marketPose,vegaPose,accountInventory})
