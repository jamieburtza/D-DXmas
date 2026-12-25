import sys
from playwright.sync_api import sync_playwright as P
with P() as p:
  b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);er=[]
  def ck(n,ok,i=''):print('PASS' if ok else 'FAIL',n,i,flush=True)
  for w,h in[((1440,900),(390,844))[int(sys.argv[1])]]:
    g=b.new_context(viewport={'width':w,'height':h}).new_page();g.set_default_timeout(40000);g.on('pageerror',lambda e:er.append(str(e)));g.goto('http://localhost:'+sys.argv[2]+'/');g.click('[data-w=Jamie]');g.wait_for_function("document.getElementById('lv')?.textContent==='Live'");g.wait_for_timeout(500);g.screenshot(path=f'me{w}a.png');ck('button',g.is_visible('#meb'),g.inner_text('#meb').replace('\n',' '))
    g.click('#meb');g.wait_for_selector('#mef canvas');g.wait_for_timeout(3500);g.screenshot(path=f'me{w}b.png');ck('stats',all(x in g.inner_text('#mei').lower() for x in('might','heart','heal a friend')))
    n=g.locator('#me #mei .chips i.on').count();g.click('#me [data-v="-1"]');ck('lose chip',g.locator('#mei .chips i.on').count()==n-1)
    if w>999:
      g.click('#me [data-a=heal]');g.click('#dlg #db button >> nth=0');ck('heal used','used' in g.inner_text('#mei').lower());g.click('#me [data-shop]');g.wait_for_timeout(600);ck('to market, figure back',g.locator('#market #fig canvas').count()==1 and not g.evaluate("document.getElementById('me').open"));g.click('[data-buy=potion]');g.wait_for_timeout(700);g.click('#meb');g.click('#me [data-pot]');g.wait_for_timeout(900);ck('potion drunk',g.locator('#mei .chips i.on').count()==5 and '[data-pot]' and g.locator('[data-pot]').count()==0)
    g.click('#mex');ck('closes, width ok',not g.evaluate("document.getElementById('me').open") and g.evaluate('document.documentElement.scrollWidth')<=w)
  ck('no errors',not er,er)
