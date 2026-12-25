# Writes theme.css, the shared fantasy look for the player and DM screens.
from urllib.parse import quote
def u(svg): return 'url("data:image/svg+xml,'+quote(svg,safe="/:=' ()")+'")'
N="xmlns='http://www.w3.org/2000/svg'"
def corner(r): return u(f"<svg {N} width='34' height='34' viewBox='0 0 34 34'><g transform='rotate({r} 17 17)' fill='none' stroke='#c9984f' stroke-width='1.3'><path d='M4 32V12Q4 4 12 4H32'/><path d='M8 26V14Q8 8 14 8H26' opacity='.5'/><path d='M4 20Q13 19 12 12Q19 13 20 4' opacity='.85'/><path d='M12 9l3 3-3 3-3-3z' fill='#e8bf78' stroke='none'/></g></svg>")
H="M16 28C6 20 2 15 2 9.5 2 5 5.300 2.500 9 2.500c3 0 5.500 1.700 7 4.500 1.500-2.800 4-4.500 7-4.500 3.700 0 7 2.500 7 7C30 15 26 20 16 28z"
full=u(f"<svg {N} viewBox='0 0 32 32'><defs><radialGradient id='g' cx='.35' cy='.28' r='.85'><stop offset='0' stop-color='#ff9aa8'/><stop offset='.35' stop-color='#d93a55'/><stop offset='1' stop-color='#6b0f22'/></radialGradient></defs><path d='{H}' fill='url(#g)' stroke='#e0b06a' stroke-width='1.6'/><path d='M7 9q1-3 4-3' stroke='#fff' stroke-opacity='.7' stroke-width='1.8' fill='none' stroke-linecap='round'/></svg>")
empty=u(f"<svg {N} viewBox='0 0 32 32'><path d='{H}' fill='#120c0b' stroke='#7d6038' stroke-width='1.6'/></svg>")
def ic(p): return u(f"<svg {N} viewBox='0 0 24 24' fill='none' stroke='#000' stroke-width='1.8' stroke-linejoin='round' stroke-linecap='round'>{p}</svg>")
I={'now':"<path d='M19 14.500A8 8 0 1 1 10 4a6.500 6.500 0 0 0 9 10.500zM18 3v4M16 5h4'/>",
'hero':"<path d='M12 3l8 3v6c0 5-4 8-8 9-4-1-8-4-8-9V6zM12 7v10M8.500 11h7'/>",
'notes':"<path d='M12 6C9 4 6 4 3 5v14c3-1 6-1 9 1 3-2 6-2 9-1V5c-3-1-6-1-9 1zM12 6v14'/>",
'rules':"<path d='M7 4h12v13a3 3 0 0 1-3 3H6a3 3 0 0 1-3-3h10v0a3 3 0 0 0 3 3M7 4v13M10 8h6M10 12h6'/>"}
I['games']="<circle cx='12' cy='12' r='9'/><circle cx='12' cy='12' r='4.500'/><path d='M12 12l8-8M17 4v3h3'/>"
I['figure']="<path d='M12 2.500l8.500 4.800v9.400L12 21.500l-8.500-4.800V7.300zM3.500 7.300L12 12l8.500-4.700M12 12v9.500'/>"
I['shop']=I['market']="<path d='M9 7L7 3h10l-2 4M9 7h6c4 3 6 7 6 10 0 3-2 4-4 4H7c-2 0-4-1-4-4 0-3 2-7 6-10zM12 11v6M10 12.500h3M11 15.500h3'/>"
I['story']=I['now'];I['party']=I['hero'];I['examples']=I['notes']
css=f''':root{{color-scheme:dark;--bg:#0c090d;--deep:#17100e;--up:#1d1512;--line:#7d6038;--ink:#eee0c4;--head:#e8bf78;--slate:#2a1c2e;--ice:#2a1c2e;--hot:#c98a3c;--gold:#c9984f;--arc:#7fbcff;
--cn:{corner(0)} 0 0/30px no-repeat,{corner(90)} 100% 0/30px no-repeat,{corner(180)} 100% 100%/30px no-repeat,{corner(270)} 0 100%/30px no-repeat;
--panel:linear-gradient(165deg,#241812f2,#120c0ff5 60%,#1a1110f2);
--paper:radial-gradient(ellipse at 50% 45%,#0000 45%,#7a4a1a59 100%),linear-gradient(160deg,#ecd9ae,#d8bd86);--ser:Alegreya,Georgia,serif;--cz:Cinzel,Georgia,serif}}
'''+'''html{background:#0c090d}
html body{background:none;font-family:var(--ser);font-size:18px;color:var(--ink)}
body::before{content:"";position:fixed;inset:0;z-index:-3;background:radial-gradient(ellipse at 12% 100%,#c4702566,#0000 48%),radial-gradient(ellipse at 95% 4%,#2b4a8f59,#0000 50%),linear-gradient(#0c090dc7,#0c090de6),url(img/0.jpg) center/cover,#0c090d}
body::after{content:"";position:fixed;inset:-120px 0;z-index:-2;pointer-events:none;opacity:.6;background:radial-gradient(circle,#ffc87a 1px,#0000 2.500px) 10px 20px/190px 230px,radial-gradient(circle,#8cc4ff 1px,#0000 3px) 90px 120px/270px 310px;animation:motes 24s linear infinite}
@keyframes motes{to{transform:translateY(-110px)}}@keyframes glow{50%{box-shadow:0 0 26px #e59a4470,inset 0 0 24px #e59a4426}}
html h1,html h2{color:#f6e3b8;text-shadow:0 0 18px #e59a4473,0 2px 3px #000}html h3{font-family:var(--cz);color:var(--head)}
.say2,.hand,#bpan,.scroll{--ink:#2b1a0d;--head:#7a2a10;--line:#8a6533}
html .card,html .box,html .st,html .know,html .next,html dialog{background:var(--cn),var(--panel);color:var(--ink);border:1px solid var(--line);border-radius:6px;box-shadow:0 0 0 3px #0c090dcc,0 0 0 4px #5a4326,0 10px 28px #000a,inset 0 0 30px #0009}
html .card{padding:20px}html .card+.card,html .card{margin:20px 0}
html .dark,html .know{background:var(--cn),radial-gradient(ellipse at 50% 0,#3b5fa866,#0000 70%),linear-gradient(#17152a,#0f0c18);box-shadow:0 0 0 3px #0c090dcc,0 0 0 4px #3c4a78,0 0 24px #5b9dff40,inset 0 0 30px #0007}html .dark h3,html .know b{color:#a9d2ff;text-shadow:0 0 12px #5b9dff99}
html .say2,html .hand,html #bpan,html .scroll{background:var(--paper);color:var(--ink);border:1px solid #8a6533;border-radius:4px;box-shadow:0 3px 12px #000a,inset 0 0 22px #6b3d1059}html .scroll{box-shadow:0 0 22px #ffb45e40,0 6px 18px #000a,inset 0 0 22px #6b3d1059}
html .hand h1,html .hand h2,html #bpan h1,html #bpan h2,html .hand h3,html .scroll h3,html #bpan h3,html .scroll h2{color:#7a2a10;text-shadow:none}
html button:not(#x),html #bbar button:not(#x){font-family:var(--cz);font-weight:700;color:#f0dcb0;background:linear-gradient(#3a271a,#1e130e);border:1px solid #a67c42;border-radius:5px;box-shadow:inset 0 0 0 2px #140d0a,inset 0 0 0 3px #6d512e,0 3px 8px #000a;text-shadow:0 1px 2px #000}
html button.go:not(#x){background:linear-gradient(#a9601f,#5c2409);border-color:#f0c274;color:#fff3d6;box-shadow:inset 0 0 0 2px #3a1706,inset 0 0 0 3px #d39a4c,0 0 16px #e5863c66}
@media(hover:hover){html button:not(#x):not(:disabled):hover{filter:brightness(1.25)}}html button:not(#x):not(:disabled):active{transform:translateY(1px);filter:brightness(.9)}
html button.link:not(#x){background:none;border:0;box-shadow:none;color:var(--head)}:focus-visible{outline-color:var(--arc)!important}
html nav{background:linear-gradient(#22160f,#0e090b);border-color:var(--gold);box-shadow:0 0 0 3px #0c090d,0 0 0 4px #5a4326,0 0 26px #000}
html nav [data-t]:not(#x){display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px;font-size:14px;line-height:1.15}
nav [data-t]::before{content:"";width:22px;height:22px;background:currentColor;-webkit-mask:var(--i) center/contain no-repeat;mask:var(--i) center/contain no-repeat}
html nav [aria-current=true]:not(#x),html #steps [aria-current=true]:not(#x){color:#cfe6ff;background:radial-gradient(ellipse at 50% 100%,#3f73c9b3,#0000 75%),linear-gradient(#1f1c38,#120f1f);border-color:#8fc3ff;box-shadow:inset 0 0 0 2px #0f0c18,inset 0 0 0 3px #4a6296,0 0 18px #5b9dff66}
html .chips i,html .chips i.on{border:0;border-radius:0;background:EMPTY center/contain no-repeat}html .chips i.on{background-image:FULL;filter:drop-shadow(0 0 7px #ff3d5c99)}
html input,html textarea,html select{font-family:var(--ser)!important;font-size:18px!important;background:#0e090bd9;color:var(--ink);border:1px solid #a67c42!important;border-radius:5px!important;box-shadow:inset 0 0 14px #000}::placeholder{color:#b8a17a;opacity:1}
html #nt{background:repeating-linear-gradient(#0000 0 31px,#8a653340 31px 32px) 0 14px local,var(--paper);color:#2b1a0d;line-height:32px;padding:14px 18px;font-style:italic;box-shadow:0 0 0 3px #0c090d,0 0 0 4px #5a4326,inset 0 0 26px #6b3d1066}
html .pic,html .art img,html #art img{border:1px solid var(--gold)!important;border-radius:6px!important;outline:0!important;box-shadow:0 0 0 3px #0c090d,0 0 0 4px #6d512e,0 0 34px #e5863c4d;filter:brightness(.82) sepia(.22) saturate(1.15) contrast(1.08)}
.tags{display:flex;flex-wrap:wrap;gap:8px}html .tags span{margin:0;border-radius:5px;padding:10px 14px;background:radial-gradient(circle at 50% 0,#3f73c966,#0000 80%),#120d14;border-color:#a67c42;color:#cfe6ff;box-shadow:inset 0 0 0 2px #0c090d,inset 0 0 0 3px #4d3b24}
html .ally,html .use,html .hero,html .ex{border-color:#7d603880}
html .who button:not(#x){background:var(--cn),var(--panel);padding:18px 24px;border-color:var(--line);box-shadow:0 0 0 3px #0c090dcc,0 0 0 4px #5a4326,0 8px 20px #000a}html .who b{color:#f6e3b8;font-size:21px}html .who span{font:500 17px var(--ser);color:#d9c49a}html .who .dm:not(#x){background:var(--cn),radial-gradient(ellipse at 50% 100%,#3f73c980,#0000 75%),linear-gradient(#1f1c38,#120f1f)}html .who .dm b{color:#cfe6ff}
html .err{color:#ff9d8c}html #off{background:#8c2416;border:1px solid #e8bf78}
html .st.now{border-color:#f0c274;box-shadow:0 0 0 3px #0c090d,0 0 0 5px #b97b32,0 0 24px #e59a4459,inset 0 0 24px #e59a441f;animation:glow 4s ease-in-out infinite}html .st.did{background:#120d0ecc;opacity:.8}
html .num{color:#f6e3b8}html .st h2{color:#f6e3b8}html .next h3{color:var(--head)}#wm{color:#c9984f;opacity:.1}html .fight{border-color:#c4482c}
html .die{border:1px solid #c9984f;background:#2a2446;color:#e4eeff}html .die.tb{background:#8a3a12;color:#fff3d6}html .die.co{background:#efe0bb;color:#2b1a0d;border-color:#c9984f}html .die.no{background:#3a2c20;color:#eee0c4}
html .code i{background:linear-gradient(#3b2748,#1a1024);color:#f6e3b8}html #table{background:radial-gradient(ellipse at 50% 100%,#c4702540,#0000 60%),#0c090d}
html .st .hand{background:var(--paper)}html .row+.say2,html button+.say2{margin-top:12px}html .die.co{background:#1a1110;color:#eee0c4}
html img[src*="0.jpg"]:not(#x){filter:brightness(.5) contrast(1.3) saturate(1.25)}
@media(min-width:960px){html .side{top:92px}}html .ex{scroll-margin-top:92px}
.dice{display:flex;flex-wrap:wrap;gap:8px}html .dice button:not(#x):not(.go){width:50px;height:50px;padding:0;font-size:21px;color:#2b1a0d;text-shadow:none;background:var(--paper)}html .dice .go{min-height:50px}
.rollbox{border:1px solid #8fc3ff;border-radius:6px;padding:14px;margin-top:8px;background:radial-gradient(ellipse at 50% 100%,#3f73c94d,#0000 75%),#120f1f}
.stats{display:flex;flex-wrap:wrap;gap:8px;margin:10px 0}.stats span{display:flex;align-items:center;gap:8px;border:1px solid var(--line);border-radius:5px;padding:4px 12px;background:#120c0fcc}.stats b{font-size:20px;color:var(--head)}
.strip small{display:block;font-weight:400;font-size:13px;color:#d9c49a}
.roll{text-align:center}.sum{font:700 30px/1.2 var(--cz);margin:8px 0 12px}.sum i{display:inline-grid;place-items:center;width:58px;height:58px;font-style:normal;border-radius:10px;color:#2b1a0d;background:var(--paper);box-shadow:0 0 22px #5b9dff99}.sum b{color:#ffe2a3}
.hp{height:14px;border:1px solid var(--gold);border-radius:3px;background:#0a0708;margin-top:12px}.hp i{display:block;height:100%;background:linear-gradient(#e2475f,#75101f)}
.objs{display:grid;gap:0 32px}.objs>div{display:flex;justify-content:space-between;align-items:center;gap:12px;padding:9px 0;border-top:1px solid #7d603880}.stg{display:flex;gap:5px;flex:none}.stg i{display:grid;place-items:center;width:28px;height:28px;font:700 15px var(--cz);border:1px solid var(--line);border-radius:4px;background:#120c0f;color:#d9c49a}.stg .on{color:#e4f1ff;border-color:#8fc3ff;background:#2c4a86;box-shadow:0 0 12px #5b9dff80}
.gms{display:grid;gap:18px;margin:22px 0}html .gms .box{margin:0;padding:22px;display:flex;flex-direction:column;align-items:flex-start}.gms h2{margin:2px 0 10px}.gms .where{margin:0}.gms p{margin:0 0 8px}.gms button{margin-top:auto}.gms .objx{color:#f6e3b8}html .gms .here{border-color:#8fc3ff;box-shadow:0 0 0 3px #0c090d,0 0 0 4px #4a6296,0 0 24px #5b9dff59}
@media(min-width:760px){.objs,.gms{grid-template-columns:1fr 1fr}}@media(min-width:1200px){.objs,.gms{grid-template-columns:1fr 1fr 1fr}}@media(min-width:960px){html #games{max-width:1320px;width:100%;margin:auto}}
@media(max-width:480px){html nav:has(:nth-child(5)){gap:5px;padding-inline:8px}html nav:has(:nth-child(5)) [data-t]:not(#x){font-size:11.500px;padding-inline:1px}}
.fig{height:min(58dvh,560px);margin:14px 0 12px;display:grid;place-items:center;overflow:hidden;border:1px solid var(--gold);border-radius:6px;box-shadow:0 0 0 3px #0c090d,0 0 0 4px #6d512e,0 0 34px #5b9dff33;background:radial-gradient(ellipse at 50% 78%,#c4702559,#0000 55%),radial-gradient(ellipse at 50% 35%,#34508f8c,#0000 65%),#0d0a12;touch-action:pan-y;user-select:none}.fig canvas{place-self:stretch}
.figc{display:flex;justify-content:center;gap:8px;margin-bottom:14px}html .figc button:not(#x){flex:none;width:52px;padding:0;font-size:22px}.figw button{padding-inline:4px}
.purse{display:flex;align-items:center;gap:10px;font:700 20px var(--cz);color:var(--head);margin:8px 0 14px}.purse b{font-size:32px;color:#ffe2a3}.purse i{width:32px;height:32px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff0b8,#e0a63f 45%,#8a5a18);border:2px solid #f6d48a;box-shadow:0 0 16px #e5a63c80}
.shop{display:grid;gap:16px}.ware{display:flex;gap:16px;padding:18px;background:var(--cn),var(--panel);border:1px solid var(--line);border-radius:6px;box-shadow:0 0 0 3px #0c090dcc,0 0 0 4px #5a4326,inset 0 0 30px #0009}.ware>div{flex:1}.ware h3{margin:0 0 4px}.ware p{margin:0 0 8px}.ware svg{flex:none;width:60px;height:60px;padding:11px;fill:none;stroke:#ffe2a3;stroke-width:1.500;stroke-linejoin:round;stroke-linecap:round;border:1px solid #a67c42;border-radius:5px;background:radial-gradient(circle at 50% 0,#3f73c980,#0000 85%),#120d14;box-shadow:inset 0 0 0 2px #0c090d,inset 0 0 0 3px #4d3b24}.ware.had{border-color:#8fc3ff}.ware.had svg{stroke:#a9d2ff}.ware .row{flex-wrap:wrap}
.gp{display:block;font-weight:500;font-size:14px;color:var(--head);text-align:right}
.gd{display:grid;grid-template-columns:1fr 44px 52px 52px 52px;gap:8px;align-items:center;padding:7px 0;border-top:1px solid #7d603880}.gd button{padding:0}.gn{font-size:22px;color:#ffe2a3;text-align:center}
@media(min-width:960px){html #market{max-width:1320px;width:100%;margin:auto}.mk{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:32px;align-items:start}.mk>div:last-child>h3{margin-top:14px}.mk .shop{grid-template-columns:1fr 1fr}.mk .fig{height:480px}}
@media(max-width:959px){html nav:has(:nth-child(6)){gap:4px;padding-inline:6px}}@media(max-width:480px){html nav:has(:nth-child(6)) [data-t]:not(#x){font-size:10.500px;padding-inline:0;letter-spacing:-.02em}}
@media(max-width:959px){html #steps{padding-top:62px}main .pad{padding-top:56px}html .know{margin-top:16px}html nav [data-t]:not(#x){min-height:54px}}
#meb:not(#x){position:fixed;right:14px;bottom:14px;z-index:4;display:flex;align-items:center;gap:10px;min-height:48px;padding:6px 16px;margin:0;border-color:var(--gold)}
#meb .chips{display:flex;gap:3px;margin:0}html #meb .chips i{width:15px;height:15px;margin:0}
html #me{max-width:min(900px,94vw);width:900px;max-height:90vh;padding:18px 20px;overflow:auto}#me h2{margin:0}#me #mer{margin:2px 0 0}#me h3{margin:18px 0 6px}#me p{margin:4px 0}
.meh{display:flex;justify-content:space-between;align-items:start;gap:12px;margin-bottom:12px}.meg{display:grid;grid-template-columns:1fr 1fr;gap:22px;align-items:start}#me summary{cursor:pointer;min-height:44px;display:flex;align-items:center;font-weight:700;margin-top:10px}
@media(max-width:959px){#meb:not(#x){top:8px;bottom:auto;right:8px;min-height:44px;padding:4px 10px;gap:7px;font-size:14px}}@media(min-width:960px){body:has(#meb) main{padding-bottom:84px}}#me summary::before{content:"+";color:var(--gold);font-size:22px;margin-right:8px}#me details[open] summary::before{content:"−"}@media(max-width:700px){.meg{grid-template-columns:1fr}}
'''.replace('EMPTY',empty).replace('FULL',full)+''.join(f'nav [data-t={k}]{{--i:{ic(v)}}}' for k,v in I.items())+'\n'
open('theme.css','w').write(css)
