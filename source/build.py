import os,base64,sys
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
s=open('dm-base.html').read()
assert s.count('/*CHAPTER2*/')==1;s=s.replace('/*CHAPTER2*/',open('chapter2.js').read())
SH=open('shop.js').read();FB=SH.split("const FIGBOX='")[1].split("';\n")[0];SHOPIN=lambda h:h.replace('/*SHOP*/',SH,1).replace('__FIGBOX__',FB,1)
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:70]); s=s.replace(a,b)
i=s.index("const save=()=>");j=s.index("\n",i)
s=s[:i]+r'''const LIVE=window.OATH;
let WH=[[2,'Osric flinched when somebody said Corin’s name. Only you noticed.'],[1,'The mark inside the gate is yours. You have no memory of making it. Tell the others, or don’t.'],[0,'The guardian knew you. Part of you knew it too.'],[1,'Whoever cut the bridge did it with care. They were afraid for someone.'],[2,'You know this handwriting. It is yours.'],[0,'You have knelt in this room before. Not in battle. In apology.'],[1,'There is something in your pocket that you do not remember taking.']];
const sy={v:0,c:[5,5,5,5],last:'',busy:0,t:0,members:[]};
const docOf=()=>{const {u,tab,c,...o}=d;return o};
const pubRoll=()=>{const k=d.s,f=d.f[k],on=f&&f.p!=='end',r=d.roll&&d.roll.i!=null?d.roll:f&&f.p==='roll'?{i:f.t,a:f.at,n:need(f),y:f.y?1:0}:f&&f.r;
 return {foe:on?[S[k].foe,k===2&&!f.n?7:6,d.hp[k],S[k].hp,f.p==='end'||f.p==='breath'||!opening(f)?'':opening(f)[0],f.t,f.g?1:0,f.h?1:0,f.p==='act'?1:0]:null,roll:r?{v:r.v??atr(r.i,r.a),i:r.i,a:r.a,n:r.n,d:r.d||0,y:r.y||0,x:(r.x||0)+(r.z||0),t:r.d?tot(r):0,ok:r.d?(r.k==='Take'||hits(r)?1:0):0,k:r.k||''}:null}};
const pubOf=()=>{const k=d.s,x=S[k];return {...pubRoll(),k:k+(d.camp-1)*7,tale:TX.tale,party:PT(),name:x.n,place:R[k].r,goal:G[k],rel:Object.keys(d.rel).map(i=>[NM[i],d.rel[i]]),push:d.push==='text'?paras(x.read):d.push==='rid'?rid(k):d.push==='hand'?(k===2?HORN:x.hand||''):''}};
const adopt=x=>{if(x.error==='signin')return LIVE.out();if(x.error||x.same)return;const f=!sy.v;sy.v=x.v;sy.c=x.c;sy.members=x.members;const gw=JSON.stringify(GEAR);if(x.g)GEAR=x.g;if(f&&!Object.keys(x.doc).length){d.c=[...x.c];return draw()}
 const was=JSON.stringify([docOf(),d.c]),{tab,u}=d;d={...fresh(),...x.doc,c:[...x.c],tab,u};sy.last=JSON.stringify(docOf());$('plog').textContent=(x.log||[]).join(' · ')||'Nothing yet.';
 if(!x.doc.camp){d.camp=1;d.sv={};toCamp(2)}
 if(f||JSON.stringify([docOf(),d.c])!==was||JSON.stringify(GEAR)!==gw)draw()};
const online=on=>{$('lv').textContent=on?'Live':'Offline: changes are kept here and will send when you reconnect';$('lv').style.background=on?'#1f2b4d':'#8c2416'};
const send=async()=>{if(!sy.v||sy.busy)return;const doc=docOf(),j=JSON.stringify(doc),c=[...d.c],dc=c.map((q,i)=>q-sy.c[i]);if(j===sy.last&&dc.every(q=>!q))return;sy.busy=1;
 try{const x=await LIVE.api('save',j===sy.last?{dc}:{doc,pub:pubOf(),dc});if(x.error)throw 0;online(1);const more=d.c.map((q,i)=>q-c[i]);sy.last=j;if(JSON.stringify(docOf())===j&&more.every(q=>!q))adopt(x);else{sy.c=x.c;d.c=x.c.map((q,i)=>Math.max(0,Math.min(5,q+more[i])));clearTimeout(sy.t);sy.t=setTimeout(send,50)}}catch{online(0);clearTimeout(sy.t);sy.t=setTimeout(send,3000)}sy.busy=0};
const pull=async()=>{if(sy.busy)return;if(sy.v&&(JSON.stringify(docOf())!==sy.last||d.c.some((q,i)=>q!==sy.c[i])))return send();sy.busy=1;try{const x=await LIVE.api('get',{v:sy.v});sy.busy=0;online(1);const same=!sy.v||(JSON.stringify(docOf())===sy.last&&d.c.every((q,i)=>q===sy.c[i]));if(same)adopt(x)}catch{sy.busy=0;online(0)}};
const save=()=>{try{localStorage.setItem('oath-dm',JSON.stringify(d))}catch{}clearTimeout(sy.t);sy.t=setTimeout(send,150)};'''+s[j:]
r("done:{},end:0","done:{},push:'',end:0")
r("scene(v){pan='';d.roll=null;d.s=+v;","scene(v){pan='';d.roll=null;d.push='';d.s=+v;")
r(" tick(v){"," phone(v){d.push=d.push===v?'':v;draw()},\n async whis(v,i){try{const x=await LIVE.api('whisper',{i,text:v});if(!x.error){sy.sent=d.s;draw()}}catch{online(0)}},\n tick(v){")
r('<div class="box"><h3>Dice at a glance</h3>','''<div class="box"><h3>Players’ phones</h3><p>Show them:</p><div class="row">${[['text','Story'],['rid','Riddle'],...(x.hand||k===2?[['hand',k===2?TX.hs:'Puzzle']]:[])].map(q=>`<button data-a="phone" data-v="${q[0]}" ${d.push===q[0]?'class="go" aria-pressed="true"':''}>${q[1]}</button>`).join('')}</div><p style="margin:12px 0 6px">${k===4?'After the message is solved, whisper':'Whisper'} to ${H[WH[k][0]][0]}:</p><p>“${WH[k][1]}”</p><button data-a="whis" data-v="${WH[k][1]}" data-i="${WH[k][0]}" ${sy.sent===k?'disabled':''}>${sy.sent===k?'Sent':'Send in secret'}</button></div>
 <div class="box"><h3>Dice at a glance</h3>''')
r('<div id="heroes"></div>','''<div id="heroes"></div>
<div class="box"><h3>Send a whisper</h3><form id="wf"><div class="row"><select id="wt" aria-label="Player" style="font:16px Inter,sans-serif;min-height:44px;border-radius:10px;padding:8px;border:1px solid #a3b5c1"><option value="0">Navi</option><option value="1">Georgie</option><option value="2">Holly</option></select><input id="wx" maxlength="1000" aria-label="Whisper" placeholder="Leave empty to clear their whisper" style="font:16px Inter,sans-serif;min-height:44px;padding:8px 12px;border:1px solid #a3b5c1;border-radius:10px;flex:1 1 220px"><button>Send</button></div></form></div>
<div class="box"><h3>What players have been doing</h3><p id="plog" style="margin:0">Nothing yet.</p></div>''')
r('<button id="reset">Start a new game</button>','<button id="reset">Start a new game</button><button id="so">Change character</button>')
r('<div id="wm" aria-hidden="true"></div>','<div id="wm" aria-hidden="true"></div><div id="lv" role="status" style="position:fixed;left:12px;top:14px;z-index:4;background:#1f2b4d;border:1px solid #c9984f;color:#fff;border-radius:20px;padding:4px 12px;font-size:14px;max-width:44vw">Connecting</div>')
i=s.index("const hot=window.claude?.hot;");j=s.index("}</script></body>",i)
s=s[:i]+'''$('wf').onsubmit=async e=>{e.preventDefault();try{await LIVE.api('whisper',{i:+$('wt').value,text:$('wx').value});$('wx').value='';$('wx').placeholder='Sent'}catch{online(0)}};
$('so').onclick=()=>LIVE.out();
draw();if(location.hash==='#backdrop')drop(true);pull();setInterval(()=>{if(!document.hidden)pull()},1500);
'''+s[j:]
TH=open('theme.css').read();FONT=lambda h:h.replace('&display=swap','&family=Alegreya:ital,wght@0,400;0,500;0,700;1,400;1,500&display=swap',1)
i=s.index('</style>',s.index('<body'));s=FONT(s[:i]+TH+s[i:])
s=SHOPIN(s)
s=s.replace('<title>','<meta name="robots" content="noindex"><title>',1)

if not os.path.exists('dm-key.txt'):open('dm-key.txt','w').write(base64.b64encode(os.urandom(32)).decode())
iv=os.urandom(12);open('../site/dm.bin','wb').write(iv+AESGCM(base64.b64decode(open('dm-key.txt').read())).encrypt(iv,s.encode(),None))
u,k=sys.argv[1:3];open('../site/index.html','w').write(SHOPIN(FONT(open('portal.html').read())).replace('</style>',TH+'</style>',1).replace('__URL__',u).replace('__KEY__',k))
open('../site/_headers','w').write('/*\n  X-Frame-Options: DENY\n  Referrer-Policy: no-referrer\n')
