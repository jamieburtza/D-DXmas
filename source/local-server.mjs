import {PGlite} from '@electric-sql/pglite';import {pgcrypto} from '@electric-sql/pglite/contrib/pgcrypto';import fs from 'fs';import http from 'http';
const db=new PGlite({extensions:{pgcrypto}});await db.exec("create schema extensions;create extension pgcrypto schema extensions;create role anon;create role authenticated;");
await db.exec(fs.readFileSync('schema.sql','utf8'));const key=fs.existsSync('dm-key.txt')?fs.readFileSync('dm-key.txt','utf8'):'k';
await db.query("update oath_game set dm_key=$1",[key]);
if(process.env.LEGACY){await db.query('update oath_game set doc=$1::jsonb,v=127',[fs.readFileSync('legacy.json','utf8')]);await db.exec('update oath_members set chips=3,gold=0 where id=0;update oath_members set chips=4 where id in(1,2)');await db.exec("update oath_members set items='{\"coin\":2}' where id=0")}
const call=async(a,t=null,p={})=>(await db.query('select public.oath($1,$2,$3) r',[a,t,p])).rows[0].r;
if(process.argv[2]==='test'){const o=(n,x)=>console.log(n,JSON.stringify(x).slice(0,230));
const dm=(await call('login',null,{name:'jamie'})).token;o('unknown',await call('login',null,{name:'Bob'}));const l=await call('login',null,{name:'navi'});o('navi',{role:l.role});o('p get',await call('get',l.token));o('p key',await call('key',l.token));o('p save',await call('save',l.token,{doc:{}}));
o('p chip other',(await call('chip',l.token,{i:2,n:-5})).c);o('save',(await call('save',dm,{doc:{s:1},pub:{n:'x'},dc:[0,-1,0,0]})).c);o('whisper',(await call('whisper',dm,{i:0,text:'psst'})).members);o('p sees',await call('get',l.token));o('bad token',await call('get','nope'));o('dm',await call('get',dm));
await db.exec('set role anon');try{await db.query('select * from oath_members');console.log('LEAK')}catch(e){console.log('anon blocked:',e.message)}process.exit()}
const T={'.js':'text/javascript','.html':'text/html','.jpg':'image/jpeg','.bin':'application/octet-stream'};
http.createServer(async(q,r)=>{if(q.url.startsWith('/rest/')){let b='';for await(const c of q)b+=c;const j=JSON.parse(b||'{}');const x=await call(j.a,j.t,j.p||{});r.setHeader('content-type','application/json');return r.end(JSON.stringify(x))}
const f='../site'+(q.url==='/'?'/index.html':q.url.split('?')[0]);if(!fs.existsSync(f)){r.statusCode=404;return r.end()}r.setHeader('content-type',T[f.slice(f.lastIndexOf('.'))]||'text/plain');r.end(fs.readFileSync(f))}).listen(+process.env.PORT||8099);
