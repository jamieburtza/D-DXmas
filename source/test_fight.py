import sys,re
from playwright.sync_api import sync_playwright as P
U=sys.argv[1]
with P() as p:
  b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium');er=[]
  def pg(w,h):
    g=b.new_context(viewport={'width':w,'height':h}).new_page();g.set_default_timeout(6000);g.on('pageerror',lambda e:er.append(str(e)));g.add_init_script("Math.random=()=>0");g.goto(U,wait_until='domcontentloaded');return g
  d=pg(1440,900);d.click('[data-w=Holly]');d.wait_for_function("document.getElementById('lv')?.textContent==='Live'");d.wait_for_timeout(500);d.click('nav [data-t=party]');d.click('[data-a=camp][data-v="1"]');d.click('#db button:first-child')
  n=pg(390,844);n.click('[data-w=Navi]');n.wait_for_selector('.chips')
  F=lambda v:d.click(f'[data-a=f][data-v={v}]');T=lambda:d.inner_text('#scene');hp=lambda:int(re.search(r'(\d+) of (?:8|16) health',T())[1])
  def ck(a,ok,i=''):print('PASS' if ok else 'FAIL',a,i)
  d.click('#steps button:nth-child(3)');F('start');ck('warning and opening','iron fists' in T() and 'Opening: Might or Cunning' in T());n.wait_for_timeout(2600);t=n.inner_text('#now');ck('phone turn','iron fists' in t and 'your turn' in t.lower() and 'Set up a friend' in t and 'Opening: Might' not in t);n.locator('.foe').screenshot(path='f_phone.png');d.locator('.st',has=d.locator('[data-v=guard]')).screenshot(path='f_dm.png')
  F('attack');ck('opening doubles','removes 2' in T());F('at3');ck('wrong attribute is 1','removes 1' in T());F('at0');F('die4');ck('8 to 6',hp()==6);F('white')
  F('guard');ck('guard shown','on guard' in T());c=d.inner_text('.strip');F('red');ck('guard blocks red',d.inner_text('.strip')==c and 'guard holds' in T())
  F('setup');F('red');ck('red hurts again',d.inner_text('.strip')!=c);ck('set up shown','has been set up' in T());n.wait_for_timeout(2400);ck('phone sees set up','Set up:' in n.inner_text('#now'))
  F('attack');ck('set up roll','1 set up' in T());h=hp();F('at3');F('die3');ck('set up hit',h-hp() in(2,3),h-hp());F('white');ck('set up used once','has been set up' not in T())
  h=hp();F('setup');F('yellow');F('noise');F('white');ck('set up lost if unused','has been set up' not in T());d.click('[data-a=undo]');ck('undo works','colour die' in T());F('white')
  for i in range(30):
    if 'fight is over' in T().lower():break
    F('attack');F('die6');T().find('x');(F('white') if d.locator('[data-v=white]').count() else None)
  ck('enemy falls','fight is over' in T().lower())
  d.click('#steps button:nth-child(6)');F('start');s=[]
  for i in range(60):
    x=T()
    if 'is healed' in x:break
    H=lambda v:d.locator(f'[data-a=f][data-v={v}]:not([disabled])').count()
    for v in('cool','die6','white','step','setup'):
      if H(v):F(v);break
  ck('Veyra healed','is healed' in T());
  ck('phone width',n.evaluate('document.documentElement.scrollWidth')==390);ck('no errors',not er,er)
