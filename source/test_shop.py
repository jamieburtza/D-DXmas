# Tests gold, the shop and the 3D figures. Run beside local-server.mjs, on a fresh database.
import sys
from playwright.sync_api import sync_playwright as P
U=sys.argv[1] if len(sys.argv)>1 else 'http://localhost:8099/'
with P() as p:
  b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);er=[]
  def pg(w,h):
    g=b.new_context(viewport={'width':w,'height':h},has_touch=w<500).new_page();g.set_default_timeout(9000);g.on('pageerror',lambda e:er.append(str(e)));g.goto(U,wait_until='domcontentloaded');return g
  def ck(n,ok,i=''):print('PASS' if ok else 'FAIL',n,i,flush=True)
  d=pg(1440,900);d.click('[data-w=Holly]');d.wait_for_function("document.getElementById('lv')?.textContent==='Live'");d.wait_for_timeout(500);d.click('nav [data-t=party]');d.click('[data-a=camp][data-v="1"]');d.click('#db button:first-child');d.wait_for_timeout(300)
  n=pg(390,844);n.click('[data-w=Navi]');n.wait_for_selector('.chips');n.click('nav [data-t=shop]')
  ck('starts with 10',n.inner_text('.purse').startswith('10'));n.click('[data-buy=might]');n.wait_for_function("document.querySelector('.purse b').textContent==='2'")
  ck('gauntlets owned',n.inner_text('[data-buy=might]').lower()=='owned');ck('too poor',n.is_disabled('[data-buy=crown]'))
  ck('server refuses overspend','error' in n.evaluate("fetch('/rest/v1/rpc/oath',{method:'POST',body:JSON.stringify({a:'buy',t:localStorage.getItem('oath-token'),p:{item:'wings'}})}).then(r=>r.json())"))
  ck('players cannot mint gold','error' in n.evaluate("fetch('/rest/v1/rpc/oath',{method:'POST',body:JSON.stringify({a:'gold',t:localStorage.getItem('oath-token'),p:{n:50}})}).then(r=>r.json())"))
  n.screenshot(path='s1.png');n.click('nav [data-t=hero]');ck('Might now 4','+4' in n.inner_text('#hero'))
  d.click('nav [data-t=market]');d.wait_for_function("document.querySelector('.gn').textContent==='2'",timeout=20000);ck('DM sees 2 gold',d.locator('.gn').first.inner_text()=='2')
  for _ in range(4):d.click('[data-gold="5"]:not([data-i])');d.wait_for_timeout(250)
  n.click('nav [data-t=shop]');n.wait_for_function("document.querySelector('.purse b').textContent==='22'");ck('gold arrives',True)
  for k in('wings','potion','coin'):n.click(f'[data-buy={k}]');n.wait_for_timeout(350)
  ck('bag','In the bag: 1' in n.inner_text('#shg') and n.inner_text('.purse').startswith('3'))
  n.click('nav [data-t=now]');n.click('[data-n="-1"]');n.wait_for_timeout(300);n.click('[data-n="-1"]');n.wait_for_timeout(300);n.click('nav [data-t=shop]');n.click('[data-use=potion]');n.wait_for_timeout(400);n.click('nav [data-t=now]');ck('potion heals',n.locator('.chips').get_attribute('aria-label').startswith('5'))
  d.click('nav [data-t=story]');d.click('[data-a=rl][data-v=x6]');d.click('[data-a=rl][data-v=h0]');d.click('[data-a=rl][data-v=a0]');ck('roll uses +4','Might +4' in d.inner_text('.rollbox') or 'MIGHT +4' in d.inner_text('.rollbox').upper());d.click('[data-a=rl][data-v=die1]');d.click('[data-a=rl][data-v=coin]');ck('coin 1+4+1=6','Success' in d.inner_text('.rollbox'),d.inner_text('.rollbox p'))
  d.wait_for_timeout(800);d.click('[data-a=rl][data-v=close]');d.click('nav [data-t=market]');d.click('[data-who="0"]');d.wait_for_selector('#fig canvas');ck('coin spent','coin' not in [q for q in ['coin'] if 'In the bag' in d.inner_text('#mks')]);d.wait_for_timeout(1500);d.screenshot(path='s2.png')
  d.click('nav [data-t=story]')
  n.click('nav [data-t=figure]');n.wait_for_selector('#fig canvas');n.wait_for_timeout(2000);n.screenshot(path='s3.png');ck('figure name','Navarion' in n.inner_text('#fign'));n.click('[data-w3="2"]');n.wait_for_timeout(1500);n.screenshot(path='s4.png')
  ck('phone fits',n.evaluate('document.documentElement.scrollWidth')==390 and not n.evaluate("[...document.querySelectorAll('nav button')].filter(b=>b.scrollWidth>b.clientWidth).length"));ck('no errors',not er,er)
