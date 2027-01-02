// Node 24. Bind only to loopback. Set PUBLIC_ORIGIN behind an HTTPS proxy.
const {createServer}=require('node:http')
const {DatabaseSync}=require('node:sqlite')
const {randomBytes,createHash,scrypt,timingSafeEqual}=require('node:crypto')
const derive=require('node:util').promisify(scrypt)
const {join}=require('node:path')
const {lstatSync,unlinkSync,writeFileSync,existsSync,readFileSync,mkdirSync,createReadStream}=require('node:fs')
const exchange=require('./world.cjs')
const {validHome,accountInventory}=require('../maps/homes.js')
const port=Number(process.env.PORT||18792)
const origin=process.env.PUBLIC_ORIGIN||'http://127.0.0.1:'+port
if(process.env.PUBLIC_ORIGIN && (new URL(origin).protocol!=='https:'||new URL(origin).origin!==origin))
 throw Error('PUBLIC_ORIGIN must be an HTTPS origin without a trailing slash')
const web=join(__dirname,'../build/web')
const page=readFileSync(join(web,'index.html'),'utf8').replace('<body','<meta name="megagang-accounts" content="1"><body')
const dir=process.env.MEGAGANG_DATA||join(require('node:os').homedir(),'.megagang')
process.umask(0o077)
mkdirSync(dir,{recursive:true})
require('./park-raid.cjs').persist(dir)
const db=new DatabaseSync(join(dir,'players.sqlite'))
db.exec(`CREATE TABLE IF NOT EXISTS players (
 id TEXT PRIMARY KEY, name TEXT, salt TEXT, hash BLOB, progress TEXT DEFAULT '{}', version INTEGER DEFAULT 0
);
CREATE TABLE IF NOT EXISTS sessions (token TEXT PRIMARY KEY, player TEXT, expires INTEGER);`)
const support=require('./support.cjs')(db,exchange)
const adminPage=readFileSync(join(web,'admin.html'))
const token=()=>randomBytes(32).toString('hex')
// Reserve the owner name before accepting any public registrations.
const invitePath=join(dir,'owner-code.txt')
let invite
if(support.admin&&!db.prepare('SELECT 1 FROM players WHERE id=?').get(support.admin)){
 if(!existsSync(invitePath))writeFileSync(invitePath,token()+'\n',{flag:'wx',mode:0o600})
 invite=readFileSync(invitePath,'utf8').trim()
 if(!/^[a-f0-9]{64}$/.test(invite))throw Error('Invalid owner code file')
}
const digest=s=>createHash('sha256').update(s).digest('hex')
const ttl=30*86400
const week=7*86400*1000
if(!db.prepare('PRAGMA table_info(players)').all().some(c=>c.name==='homeChosen')){
 db.exec('BEGIN IMMEDIATE; ALTER TABLE players ADD COLUMN homeChosen INTEGER;')
 // Old profiles have no registration date. Use the oldest surviving session if possible.
 db.prepare(`UPDATE players SET homeChosen=COALESCE(
  (SELECT min(expires)-? FROM sessions WHERE player=players.id),?)
  WHERE json_extract(progress,'$.home') IS NOT NULL`).run(ttl*1000,Date.now())
 db.exec('COMMIT')
}
const schedule=chosen=>({homeAvailable:chosen==null?0:chosen+week,serverTime:Date.now()})
const attempts=new Map()
let busy=0
setInterval(()=>{
 attempts.clear()
 db.prepare('DELETE FROM sessions WHERE expires<=?').run(Date.now())
},60000).unref()

async function handle(req,res){
 const send=(status,body={})=>{
  res.writeHead(status,{'Content-Type':'application/json','Cache-Control':'no-store'})
  res.end(JSON.stringify(body))
 }
 const path=req.url.split('?')[0]
 res.setHeader('X-Content-Type-Options','nosniff')
 res.setHeader('X-Frame-Options','DENY')
 if(req.method==='GET' && (path==='/'||path==='/index.html')){
  res.writeHead(200,{'Content-Type':'text/html; charset=utf-8','Cache-Control':'no-store'})
  return res.end(page)
 }
 if(req.method==='GET'&&path==='/admin'){
  res.writeHead(200,{'Content-Type':'text/html; charset=utf-8','Cache-Control':'no-store'})
  return res.end(adminPage)
 }
 const asset=path.match(/^\/([0-9a-f]{24}\.(js|webp))$/)
 if(req.method==='GET'&&asset){
  res.setHeader('Content-Type',asset[2]==='js'?'text/javascript':'image/webp')
  return createReadStream(join(web,asset[1])).on('error',()=>send(404)).pipe(res)
 }
 if(req.method!=='POST'||!path.startsWith('/api/'))return send(404)
 if(req.headers.origin!==origin||req.headers['content-type']!=='application/json')return send(403)
 let raw=''
 req.setEncoding('utf8')
 for await(const part of req){
  raw+=part
  if(raw.length>16384)return send(413)
 }
 let input
 try{input=JSON.parse(raw)}catch{return send(400)}
 if(!input||typeof input!=='object')return send(400)
 if(path==='/api/world'){
  // Resolve the district from the authenticated account once per run.
  let account
  if(input.runner&&!input.key){
   const player=typeof input.session==='string'&&db.prepare('SELECT id,progress FROM players JOIN sessions ON player=id WHERE token=? AND expires>?').get(digest(input.session),Date.now())
   if(!player)return send(401)
   account=player?.id
   const progress=player?JSON.parse(player.progress):{}
   input.home=progress.home??null
   input.inventory=accountInventory(progress)
   delete input.hasPeak
  }
  return exchange(input,send,account)
 }
 const profile=p=>({...schedule(p.homeChosen),name:p.name,version:p.version,progress:JSON.parse(p.progress)})
 if(path==='/api/register'||path==='/api/login'){
  const {name,password}=input
  if(typeof name!=='string'||!/^[-_\p{L}\p{N}]{3,24}$/u.test(name)||typeof password!=='string'||password.length<10||password.length>128)return send(400)
  const id=name.toLowerCase(),register=path==='/api/register'
  if(register&&!validHome(input.home))return send(400)
  const ip=process.env.PUBLIC_ORIGIN?req.headers['x-real-ip']||req.socket.remoteAddress:req.socket.remoteAddress
  const tries=attempts.get(ip)||0
  if(tries>=20||busy>=4)return send(429)
  attempts.set(ip,tries+1)
  const find=db.prepare('SELECT * FROM players WHERE id=?')
  const player=find.get(id)
  if(!register&&!player&&id===support.admin&&invite)return send(428)
  if(register&&input.admin&&id!==support.admin)return send(403)
  if(register&&!player&&id===support.admin&&(!invite||typeof input.invite!=='string'||
   !timingSafeEqual(Buffer.from(digest(input.invite)),Buffer.from(digest(invite)))))return send(412)
  const salt=player?.salt||token()
  let hash
  busy++
  try{hash=await derive(password,salt,64,{N:32768,r:8,p:3,maxmem:64*1024*1024})}
  finally{busy--}
  if(register){
   if(support.closed()&&id!==support.admin)return send(423)
   const progress=input.progress??{}
   if(typeof progress!=='object'||Array.isArray(progress)||(progress.home&&progress.home!==input.home))return send(400)
   if(!db.prepare('INSERT OR IGNORE INTO players(id,name,salt,hash,progress,homeChosen) VALUES(?,?,?,?,?,?)').run(id,name,salt,hash,JSON.stringify({...progress,home:input.home}),Date.now()).changes)return send(409)
   if(id===support.admin){invite=null;unlinkSync(invitePath)}
  }else if(!player||!timingSafeEqual(hash,player.hash))return send(401)
  if(support.banned(id)||input.admin&&support.admin!==id)return send(403)
  const value=token()
  db.prepare('INSERT INTO sessions VALUES(?,?,?)').run(digest(value),id,Date.now()+ttl*1000)
  return send(200,{...profile(find.get(id)),session:value})
 }
 if(path==='/api/support'||path==='/api/admin'){
  const session=typeof input.session==='string'&&db.prepare('SELECT player FROM sessions WHERE token=? AND expires>?').get(digest(input.session),Date.now())
  if(!session)return send(401)
  return support.handle(path,input,session.player,send)
 }
 if(path!=='/api/save'&&path!=='/api/logout')return send(404)
 if(typeof input.session!=='string')return send(401)
 const sid=digest(input.session)
 if(path==='/api/logout'){
  db.prepare('DELETE FROM sessions WHERE token=?').run(sid)
  return send(200)
 }
 const player=db.prepare('SELECT * FROM players JOIN sessions ON player=id WHERE token=? AND expires>?').get(sid,Date.now())
 if(!player||input.name!==player.name)return send(401)
 if(!Number.isSafeInteger(input.version))return send(400)
 if(player.version!==input.version)return send(409)
 const stored=JSON.parse(player.progress)
 const change=Object.hasOwn(input,'changeHome')
 let progress=input.progress,chosen=player.homeChosen
 if(change){
  if(!validHome(input.changeHome)||stored.home===input.changeHome)return send(400)
  const now=Date.now()
  if(stored.home&&now<chosen+week)return send(423,schedule(chosen))
  if(exchange.runs().some(run=>run.account===player.id))return send(412)
  progress={...stored,home:input.changeHome}
  chosen=now
 }else{
  if(!progress||Array.isArray(progress)||!validHome(progress.home)||(stored.home&&stored.home!==progress.home))return send(400)
  if(!stored.home)chosen=Date.now()
 }
 const result=db.prepare('UPDATE players SET progress=?,homeChosen=?,version=version+1 WHERE id=? AND version=?')
  .run(JSON.stringify(progress),chosen,player.id,input.version)
 return result.changes?send(200,{version:input.version+1,...schedule(chosen)}):send(409)
}
const server=createServer((req,res)=>handle(req,res).catch(()=>{
 if(!res.headersSent)res.writeHead(500)
 res.end()
}))
if(process.env.MEGAGANG_SOCKET==='1'){
 const info=lstatSync(dir)
 if(!info.isDirectory()||info.uid!==process.getuid()||(info.mode&0o077))throw Error('Expected private data directory')
 const socket=join(dir,'world.sock')
 if(existsSync(socket)){
  if(!lstatSync(socket).isSocket())throw Error('Invalid socket path')
  unlinkSync(socket)
 }
 server.listen(socket)
}else server.listen(port,'127.0.0.1',()=>console.log(origin))
