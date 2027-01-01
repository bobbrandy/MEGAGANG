// For hosts serving the static build behind a private reverse proxy.
// Bind only inside a dedicated, owner-only runtime directory.
const {createServer}=require('node:http')
const {lstatSync,unlinkSync}=require('node:fs')
const {join}=require('node:path')
const exchange=require('./world.cjs')
const directory=process.argv[2]
const info=lstatSync(directory)
if(!info.isDirectory()||info.uid!==process.getuid()||(info.mode&0o077))throw Error('Expected private runtime directory')
process.umask(0o077)
require('./park-raid.cjs').persist(directory)
const socket=join(directory,'world.sock')
try{
 if(!lstatSync(socket).isSocket())throw Error('Invalid socket path')
 unlinkSync(socket)
}catch(error){if(error.code!=='ENOENT')throw error}

createServer(async(req,res)=>{
 const send=(status,body={})=>{
  res.writeHead(status,{'Content-Type':'application/json','Cache-Control':'no-store'})
  res.end(JSON.stringify(body))
 }
 if(req.method!=='POST'||req.url!=='/api/world')return send(404)
 if(req.headers['content-type']!=='application/json')return send(415)
 try{
  const chunks=[]
  let size=0
  for await(const part of req){
   size+=part.length
   if(size>16384)return send(413)
   chunks.push(part)
  }
  const input=JSON.parse(Buffer.concat(chunks).toString())
  if(!input||typeof input!=='object'||Array.isArray(input))return send(400)
  exchange(input,send)
 }catch{if(!res.headersSent)send(400)}
}).listen(socket)
