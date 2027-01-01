// Floor schedules in metres. These are estimates, not measured roof elevations.
// Hand-modelled landmarks use their own roofs and vertical modules.
const buildingScales=[]
function floorSchedule(id,kind,count,levels){
 const custom=[108637079,288204931,288204929,288204928,288204933,288154267,288204932,288154265,223287531,288092138,108637779,288092137,223289438,1058021521,108639481,108639479,108639482,1058002879,107843246,96713005,132151376,141950580,95929867,98649867,108637774,95850098,284503441,96712957,108643516,95928822,491969493,95928875,98649661,95929666,371484184,132151437,107843310].includes(id)
 const service=['garages','toilets','shed','roof','ruins'].includes(kind)
 const publicUse=['civic','university','college','office','public'].includes(kind)
 const retail=id===154283274||id===288048004||id===1058017112||frontages.has(id)||['commercial','retail'].includes(kind)
 const dwelling=['apartments','dormitory','residential'].includes(kind)
 const upper=id===288204933?2.38:id===288092138?3.61:id===108637779?3.65:id===1058021521?3.12:id===108639481?3.235:id===108639479?3.47:id===108639482?3.48:id===107843246?2.94:id===96713005?3.24:id===284503441?3.4:id===141950580?4.06:id===95929867?3.4:id===95928821?3.55:id===284493400?3.12:id===132151667?3.92:id===223259307?3.42:id===681590079?4.7:id===223250925?4.5:id===146485666?4.7:id===108642984?3.82:id===287358269?5.86:id===96712970?4.03:id===132197979?3.92:id===132197980?3.55:id===284909396?4.12:id===132151445?7.04:id===284493412?4.5:id===1057999255?4.35:id===108637079?5.1:id===95930361?3.56:id===108637777?3.34:id===98645515?3.96:id===98662989?4.12:id===108639471?2.91:id===108639473?4.65:id===95928822?4.1:custom?3.1:service?2.65:publicUse?3.85:dwelling?(count>6?3.05:count<3?3.55:3):kind==='industrial'?4.8:3.25
 const first=id===108637079?5.32:id===288204931?3.47:id===288204929?3.34:id===288204928?3.59:id===288204933?3.53:id===288154267?3.84:id===288204932?3.48:id===288154265?3.95:id===223287531?4.76:id===288092138?1.98:id===108637779?4.14:id===288092137?5.25:id===223289438?4.35:id===1058021521?3.3:id===108639481?4.28:id===108639479?4:id===108639482?4.5:id===1058002879?3.92:id===107843246?3.64:id===96713005?4.36:id===135739158?7.47:id===223259307?4.5:id===681590079?5.86:id===223250925?4.6:id===223250924?5.25:id===146485666?4.03:id===108642984?4.498:zamWorks[id]?.[1]??([288154266].includes(id)?4.08:id===95929873?4.84:[154283269,288074903,1075662281].includes(id)?4.08:id===132154153?4.1:id===676054240?3.48:id===95930361?4.25:id===108637777?4.36:id===1576361010?4.05:custom?upper:retail?Math.max(3.95,upper):service?upper:upper+.24)
 const y=[0,first]
 for(let j=1;j<count;j++)y.push(first+j*upper)
 buildingScales.push({id,kind,levels:levels||null,count,first,upper,wall:y[count],custom})
 return y
}
