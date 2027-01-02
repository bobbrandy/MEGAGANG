module.exports=(db,world)=>{
 db.exec(`CREATE TABLE IF NOT EXISTS settings(key TEXT PRIMARY KEY);
 CREATE TABLE IF NOT EXISTS godmode(player TEXT PRIMARY KEY);
 CREATE TABLE IF NOT EXISTS bans(player TEXT PRIMARY KEY);
 CREATE TABLE IF NOT EXISTS messages(id INTEGER PRIMARY KEY,player TEXT,staff INTEGER,body TEXT,sent INTEGER,seen INTEGER DEFAULT 0);
 CREATE INDEX IF NOT EXISTS conversation ON messages(player,id);
 CREATE INDEX IF NOT EXISTS unread ON messages(player,staff,seen);`)
 const admin=process.env.MEGAGANG_ADMIN?.toLowerCase()
 if(admin&&!/^[-_\p{L}\p{N}]{3,24}$/u.test(admin))throw Error('Invalid MEGAGANG_ADMIN')
 const closed=()=>!!db.prepare("SELECT 1 FROM settings WHERE key='closed'").get()
 const protectedPlayers=new Set(db.prepare('SELECT player FROM godmode').all().map(row=>row.player))
 world.isGod=id=>protectedPlayers.has(id)
 const present=new Map()
 const banned=id=>!!db.prepare('SELECT 1 FROM bans WHERE player=?').get(id)
 const unread=db.prepare('SELECT count(*) AS n FROM messages WHERE player=? AND staff=? AND seen=0')
 function handle(path,input,actor,send){
  const staff=path==='/api/admin'
  if(staff&&actor!==admin)return send(403)
  const {action,target,text,run}=input
  const id=staff?target:actor
  if(!staff)present.set(actor,Date.now())
  if(staff&&['open','close'].includes(action)){
   db.exec(action==='close'?"INSERT OR IGNORE INTO settings VALUES('closed')":"DELETE FROM settings WHERE key='closed'")
   return send(200)
  }
  if(staff&&action==='list'){
   const runs=world.runs()
   const players=db.prepare(`SELECT id,name,EXISTS(SELECT 1 FROM bans WHERE player=p.id) AS banned,
    (SELECT max(id) FROM messages WHERE player=p.id) AS latest FROM players p ORDER BY name`).all()
   for(const p of players){
    p.runs=runs.filter(r=>r.account===p.id)
    p.online=!!p.runs.length||present.get(p.id)>Date.now()-15000
    p.unread=unread.get(p.id,0).n
    p.godMode=world.isGod(p.id)
    p.self=p.id===actor
   }
   return send(200,{players,closed:closed()})
  }
  if(typeof id!=='string'||!db.prepare('SELECT id FROM players WHERE id=?').get(id))return send(404)
  if(staff&&action==='godMode'){
   if(typeof input.enabled!=='boolean')return send(400)
   if(input.enabled){
    db.prepare('INSERT OR IGNORE INTO godmode VALUES(?)').run(id)
    protectedPlayers.add(id)
   }else{
    db.prepare('DELETE FROM godmode WHERE player=?').run(id)
    protectedPlayers.delete(id)
   }
   return send(200)
  }
  if(staff&&['ban','unban','kill'].includes(action)){
   if(id===admin&&action==='ban')return send(403)
   if(action==='kill')return send(Number.isSafeInteger(run)&&world.stop(id,run,'kill')?200:409)
   if(action==='ban'){
    db.prepare('INSERT OR IGNORE INTO bans VALUES(?)').run(id)
    db.prepare('DELETE FROM sessions WHERE player=?').run(id)
    world.stop(id,null,'ban')
    present.delete(id)
   }else db.prepare('DELETE FROM bans WHERE player=?').run(id)
   return send(200)
  }
  if(action==='ping')return send(200,{unread:unread.get(id,1).n})
  if(action==='send'){
   if(typeof text!=='string'||!text.trim()||text.length>1000)return send(400)
   const now=Date.now()
   if(db.prepare('SELECT 1 FROM messages WHERE player=? AND staff=? AND sent>? LIMIT 1 OFFSET 9').get(id,+staff,now-30000))return send(429)
   db.prepare('INSERT INTO messages(player,staff,body,sent) VALUES(?,?,?,?)').run(id,+staff,text.trim(),now)
  }else if(action!=='read')return send(400)
  const before=Number.isSafeInteger(input.before)?input.before:Number.MAX_SAFE_INTEGER
  const messages=db.prepare('SELECT id,staff,body,sent FROM messages WHERE player=? AND id<? ORDER BY id DESC LIMIT 100').all(id,before).reverse()
  if(messages.length)db.prepare('UPDATE messages SET seen=1 WHERE player=? AND staff=? AND id BETWEEN ? AND ?').run(id,+!staff,messages[0].id,messages.at(-1).id)
  send(200,{messages})
 }
 return {admin,banned,handle,closed}
}
