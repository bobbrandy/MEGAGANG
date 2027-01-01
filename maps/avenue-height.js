// Sample the same height before and after the outer district renderer starts.
const avenueHeight=(()=>{
 const dem=new Int16Array(Uint8Array.from(atob(avenueData.dem),c=>c.charCodeAt(0)).buffer)
 const [west,north,east,south]=avenueData.bounds
 const stride=(east-west)/10+1,rows=(south-north)/10+1
 function height(x,z){
  const u=Math.max(0,Math.min(stride-1.001,(x-west)/10)),v=Math.max(0,Math.min(rows-1.001,(z-north)/10))
  const j=Math.floor(u)+stride*Math.floor(v),a=u%1,b=v%1
  const h=((1-b)*((1-a)*dem[j]+a*dem[j+1])+b*((1-a)*dem[j+stride]+a*dem[j+stride+1]))*.01
  const cx=Math.max(0,Math.min(1000,x)),cz=Math.max(0,Math.min(1000,z))
  const dist=Math.hypot(cx-x,cz-z)
  if(dist>=70)return h
  const mapped=T.MathUtils.lerp(terrainHeight(cx,cz),h,T.MathUtils.smoothstep(dist,10,70))
  // Continue the central 10.55 m building pads over the eastern DEM seam.
  if(x>1000&&x<1069&&z>65&&z<178){
   const a=x-998.24,b=z-105.17,c=x-1028.47,d=z-137.61
   const gap26=Math.hypot(Math.max(0,Math.abs(.738*a-.675*b)-34.3),Math.max(0,Math.abs(.675*a+.738*b)-6.9))
   const gap28=Math.hypot(Math.max(0,Math.abs(.724*c-.69*d)-34.25),Math.max(0,Math.abs(.69*c+.724*d)-7.47))
   const apron=1-T.MathUtils.smoothstep(Math.min(gap26,gap28),3.7,10)
   return T.MathUtils.lerp(mapped,10.55,apron*T.MathUtils.smoothstep(x,1000,1004))
  }
  return mapped
 }
 return height
})()
