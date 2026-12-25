// Shared by the player portal and the DM app. Prices are enforced by the database (see schema.sql): keep them the same.
const SHOP=[['potion','Healing draught',4,'use','Drink it to gain 2 chips, even when you’re down.','<path d="M9 3h6M10 3v5l-5 9a3 3 0 0 0 3 4h8a3 3 0 0 0 3-4l-5-9V3M7 14h10"/>'],
['coin','Lucky coin',3,'one','Add 1 to a roll that just missed. Tell the Dungeon Master to spend it.','<circle cx="12" cy="12" r="9"/><path d="M12 7l1.500 3.300 3.500.4-2.600 2.400.7 3.500-3.100-1.800-3.100 1.800.7-3.500L7 10.700l3.500-.4z"/>'],
['scroll','Scroll of whispers',5,'one','One free puzzle hint. Tell the Dungeon Master to open it.','<path d="M7 4h12v13a3 3 0 0 1-3 3H6a3 3 0 0 1-3-3h10a3 3 0 0 0 3 3M7 4v13M10 8h6M10 12h6"/>'],
['might','Giant’s gauntlets',8,0,'Add 1 to your Might for good.','<path d="M6 21v-6l-2-4 2-1 2 3V4h2.500v6V3H13v7V4h2.500v6V6H18v9l-2 6z"/>'],
['cunning','Cloak of midnight',8,1,'Add 1 to your Cunning for good.','<path d="M12 3c3 0 4 2 4 5l4 13H4L8 8c0-3 1-5 4-5zM12 8v13M9 8h6"/>'],
['magic','Orbiting crystals',8,2,'Add 1 to your Magic for good.','<path d="M12 2l4 7-4 13-4-13zM8 9h8M4 13l2 3-2 4-2-4zM20 13l2 3-2 4-2-4z"/>'],
['heart','Emberheart amulet',8,3,'Add 1 to your Heart for good.','<path d="M12 21c-5-4-7-6-7-9a3.500 3.500 0 0 1 7-1 3.500 3.500 0 0 1 7 1c0 3-2 5-7 9zM6 3l6 5 6-5"/>'],
['crown','Crown of Low Kings',6,'look','No powers. You just look magnificent.','<path d="M3 8l4 5 5-8 5 8 4-5-2 11H5z"/>'],
['dragon','Baby dragon',9,'look','Rides on your shoulder. Breathes very small fire.','<path d="M4 18c0-7 4-11 10-11l2-3 1 4 3 3-4 3c0 4-3 7-7 7zM14 10v.1M9 14l-5-6M4 18l-1 3"/>'],
['wings','Wings of frost',12,'look','They don’t fly. Nobody needs to know.','<path d="M12 20C5 20 2 13 2 4c5 1 9 5 10 10 1-5 5-9 10-10 0 9-3 16-10 16z"/>']];
const own=(m,k)=>+(m&&m.items&&m.items[k]||0);
const bonus=(m,a)=>SHOP.reduce((n,q)=>n+(q[3]===a&&own(m,q[0])?1:0),0);
const shopHTML=(m,chips)=>`<p class="purse"><i></i><b>${+m.gold}</b> gold</p><div class="shop">${SHOP.map(q=>{const n=own(m,q[0]),many=q[3]==='use'||q[3]==='one',had=n&&!many;return `<div class="ware${had?' had':''}"><svg viewBox="0 0 24 24" aria-hidden="true">${q[5]}</svg><div><h3>${q[1]}</h3><p>${q[4]}</p>${many&&n?`<p><b>In the bag: ${n}</b></p>`:''}<div class="row"><button data-buy="${q[0]}" ${had||m.gold<q[2]?'disabled':''}>${had?'Owned':`Buy for ${q[2]} gold`}</button>${q[3]==='use'&&n?`<button class="go" data-use="${q[0]}" ${chips>4?'disabled':''}>Drink one</button>`:''}</div></div></div>`}).join('')}</div>`;
const FIG={};
const showFig=async(el,i,k,on)=>{Object.assign(FIG,{i,k,on});if(!on)return FIG.v&&FIG.v.run(false);try{await(FIG.p||(FIG.p=import('./hero3d.js').then(m=>{el.textContent='';FIG.v=m.mount(el)})));FIG.v.set(FIG.i,FIG.k);FIG.v.run(FIG.on)}catch(e){FIG.p=null;el.textContent='The 3D figures can’t load on this device. Everything else still works.'}};
const FIGBOX='<div id="fig" class="fig" role="img" aria-label="3D figure of the chosen hero">Summoning your hero…</div><div class="row figc"><button data-spin="-.6" aria-label="Turn left">↶</button><button data-spin=".6" aria-label="Turn right">↷</button><button data-zoom="-.12" aria-label="Zoom in">+</button><button data-zoom=".12" aria-label="Zoom out">−</button></div>';
document.addEventListener('click',e=>{const b=e.target.closest('[data-spin],[data-zoom]');if(b&&FIG.v)FIG.v.spin(+(b.dataset.spin||0),+(b.dataset.zoom||0))});
