from playwright.sync_api import sync_playwright as P
with P() as p:
  b=p.chromium.launch();er=[];U='http://localhost:8099/'
  def pg(w,h):
    g=b.new_context(viewport={'width':w,'height':h}).new_page();g.on('pageerror',lambda e:er.append(str(e)));g.goto(U,wait_until='domcontentloaded');return g
  def login(g,n):g.click(f'[data-w={n}]')
  d=pg(1440,900);d.screenshot(path='l0.png');login(d,'Jamie');d.wait_for_selector('#steps button');d.wait_for_function("document.getElementById('lv').textContent==='Live'")
  d.click('nav [data-t=party]');d.screenshot(path='l1.png');d.click('nav [data-t=story]')
  n=pg(390,844);n.screenshot(path='l5.png',full_page=True);login(n,'Navi');n.wait_for_selector('.chips');h=pg(390,844);login(h,'Holly');h.wait_for_selector('.chips')
  d.click('#steps button:nth-child(3)');d.click('[data-a=phone][data-v=rid]');d.click('[data-a=whis]');n.click('[data-n="-1"]');n.wait_for_timeout(3500)
  er.append(('dm sees navi',d.inner_text('.strip b:nth-of-type(2)')));er.append(('navi',n.inner_text('#now')[:60].replace('\n','|'),n.locator('#wh').inner_text()));er.append(('holly sees whisper?',h.locator('#wh').count(),'riddle',h.locator('text=drank the sun').count()))
  n.screenshot(path='l2.png',full_page=True);d.screenshot(path='l3.png')
  d2=pg(390,844);login(d2,'Jamie');d2.wait_for_selector('.st');d2.wait_for_timeout(2500);er.append(('second dm',d2.inner_text('#head h1'),d2.evaluate('document.documentElement.scrollWidth')))
  d2.click('#steps button:nth-child(5)');d.click('[data-a=chip][data-i="0"][data-v="-1"]');d.click('[data-a=chip][data-i="0"][data-v="-1"]');n.wait_for_timeout(4500);er.append(('laptop follows',d.inner_text('#head h1'),'navi',n.locator('.chips').get_attribute('aria-label'),n.inner_text('h1')))
  n.click('nav [data-t=notes]');n.fill('#nt','Osric is lying');n.wait_for_timeout(1500);n.reload();n.wait_for_selector('.chips');er.append(('note kept',n.input_value('#nt')))
  n.click('nav [data-t=hero]');n.screenshot(path='l4.png');d.reload();d.wait_for_selector('.st');d.wait_for_timeout(2500);er.append(('reload',d.inner_text('#head h1')))
  src=n.request.get(U).text();er.append(('spoilers in source',[w for w in ['been here before','monoxide','A, Q, 10','Low Harrow'] if w in src]))
  for x in er:print(x)
