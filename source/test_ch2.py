import sys,re
from playwright.sync_api import sync_playwright as P
U=sys.argv[1]
with P() as p:
  b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium');er=[]
  def pg(w,h):
    g=b.new_context(viewport={'width':w,'height':h}).new_page();g.set_default_timeout(7000);g.on('pageerror',lambda e:er.append(str(e)[:200]));g.on('response',lambda r:er.append(r.url) if r.status>=400 and 'localhost' in r.url and 'favicon' not in r.url else 0);g.add_init_script("Math.random=()=>0");g.goto(U,wait_until='domcontentloaded');return g
  d=pg(1440,900);d.click('[data-w=Holly]');d.wait_for_function("document.getElementById('lv')?.textContent==='Live'");d.wait_for_timeout(700)
  F=lambda v:d.click(f'[data-a=f][data-v={v}]');T=lambda:d.inner_text('#scene');strip=lambda:re.findall(r'(\d) / 5',d.inner_text('.strip'));hp=lambda:int(re.search(r'(\d+) of (?:8|14) health',T())[1])
  def ck(a,ok,i=''):print('PASS' if ok else 'FAIL',a,'' if ok else i)
  ck('old game moves to chapter two','The feast' in d.inner_text('#head') and 'last ember' in d.inner_text('#head').lower(),d.inner_text('#head'));ck('chips and gold kept',strip()==['3','4','5'],strip())
  n=pg(390,844);n.click('[data-w=Navi]');n.wait_for_selector('.chips');n.wait_for_timeout(2300)
  ck('phone on chapter two','The feast' in n.inner_text('#now') and n.locator('#now .pic').get_attribute('src')=='img/7.jpg');n.click('nav [data-t=hero]');t=n.inner_text('#hero');ck('hero story and ability','Shield of honour' in t and 'The story so far'.lower() in t.lower() and 'Jamison’s wife' in t);n.click('nav [data-t=now]')
  j=pg(390,844);j.click('[data-w=Jamie]');j.wait_for_selector('.chips');j.wait_for_timeout(400);ck('Jamie is a player','Narrator' in j.inner_text('#now') and j.locator('#nav').is_visible());j.click('nav [data-t=hero]');q=j.inner_text('#hero').lower();ck('Jamie sees Jamison','brother jamison' in q and 'your ability: healer' in q and 'vial' in q and 'corin cast' not in q)
  d.click('#steps button:nth-child(5)');d.click('[data-a=whis]');j.click('nav [data-t=now]');j.wait_for_timeout(2600);ck('whisper reaches Jamie','You know this handwriting' in j.inner_text('#wh'));d.click('#steps button:nth-child(1)')
  d.click('[data-a=setout]');ck('set out chips',strip()==['3','5','5'],strip())
  for k in range(7):
    d.click(f'#steps button:nth-child({k+1})');d.wait_for_timeout(120);x=T()+d.inner_text('#head');bad=[w for w in('undefined','NaN','${','[object','Osric’s diary','Sentinel','Navarion’s crest') if w in x];ck(f'stage {k+1} clean',not bad and ('Why they go on' in x or k==6) and d.locator('#art img').get_attribute('src')==f'img/{k+7}.jpg',bad)
  d.click('#steps button:nth-child(5)');d.click('[data-a=phone][data-v=hand]');n.wait_for_timeout(2600);ck('letter on phone','eleven times' in n.inner_text('#now'))
  # captain
  d.click('#steps button:nth-child(3)');F('start');ck('captain 8 at 7','8 of 8' in T() and 'number is 7' in T());ck('Navi has no daggers',not d.locator('[data-v=twin]').count())
  F('guard');F('red');ck('honour heals Navi',strip()==['4','5','5'] and 'gains 1 chip' in T(),strip())
  h=hp();F('twin');F('die6');ck('daggers add 1',h-hp()==3 or h-hp()==2,h-hp());F('white')
  ck("Jamie's turn next",'Jamie\'s turn' in T() or 'jamie\'s turn' in T().lower());F('virus');h=hp();F('white');ck('vial ticks 1',h-hp()==1);ck('Holly gets no turn','navi\'s turn' in T().lower())
  ck('vial only once',d.locator('[data-v=virus]').first.is_disabled());F('guard');h=hp();F('white');ck('vial ticks 2',h-hp()==1);ck('daggers once',d.locator('[data-v=twin]').first.is_disabled())
  for i in range(30):
    if 'fight is over' in T().lower():break
    F('attack');F('die6')
    if d.locator('[data-v=white]').count():F('white')
  ck('captain falls','captain sinks' in T())
  # wyrm cure
  d.click('#steps button:nth-child(6)');F('start');ck('wyrm 14','14 of 14' in T());seen=0
  for i in range(60):
    x=T();seen|='The ash storm' in x and 'turning the racket' in x
    if 'Corin is cured' in x:break
    for v in('cool','die6','white','step','setup'):
      if d.locator(f'[data-a=f][data-v={v}]:not([disabled])').count():F(v);break
  ck('wyrm cured','Corin is cured' in T());ck('storm came',bool(seen));d.click('#steps button:nth-child(6)')
  F('again');[F(q) for q in('guard','red','guard','red','guard','red')];ck('three turns make a round','navi\'s turn' in T().lower())
  for i in range(60):
    if 'fight is over' in T().lower():break
    for v in('cool','die6','white','attack'):
      if d.locator(f'[data-a=f][data-v={v}]:not([disabled])').count():F(v);break
  ck('wyrm slain','The wyrm falls' in T())
  for t in('games','examples','rules','party'):
    d.click(f'nav [data-t={t}]');x=d.inner_text(f'#{t}');ck(f'{t} tab clean','undefined' not in x and '${' not in x and (t in('rules','party') or 'Sentinel' not in x))
  ck('no Jamison button for Holly',d.locator('#meb').is_hidden());ck('Holly shown as narrator','Holly. Narrator' in d.inner_text('#heroes'));ck('whisper list',d.locator('#wt option').all_inner_texts()==['Navi','Georgie','Jamie'])
  # chapters keep progress
  def go(k):d.click('nav [data-t=party]');d.click(f'[data-a=camp][data-v="{k}"]');d.click('#db button:first-child');d.wait_for_timeout(300)
  go(1);ck('chapter one is kept','Harrowmere' in d.inner_text('#head') and d.locator('.st.did').count()==1,d.inner_text('#head'));n.wait_for_timeout(2600);ck('phone follows',n.locator('#now .pic').get_attribute('src')=='img/0.jpg')
  d.click('#steps button:nth-child(6)');ck('chapter one text back','Bargain' in T() and 'Corin' not in d.inner_text('#head'))
  go(2);d.click('#steps button:nth-child(6)');ck('chapter two is kept','The wyrm falls' in T());d.wait_for_timeout(1200);d.reload();d.wait_for_function("document.getElementById('lv')?.textContent==='Live'");d.wait_for_timeout(900);ck('survives a refresh','The wyrm falls' in T())
  src=n.request.get(U).text();ck('no spoilers in public page',not [w for w in('cursed her','Low Harrow','Green</p>','captain in the snow','Jamison’s wife') if w in src])
  ck('widths',n.evaluate('document.documentElement.scrollWidth')==390 and d.evaluate('document.documentElement.scrollWidth')<=1440);ck('no errors',not er,er[:4])
