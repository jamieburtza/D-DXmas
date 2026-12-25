from playwright.sync_api import sync_playwright as P
with P() as p:
  b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium');er=[];g=b.new_context(viewport={'width':1440,'height':900}).new_page();g.set_default_timeout(9000);g.on('pageerror',lambda e:er.append(str(e)));g.goto('http://localhost:8099/');g.click('[data-w=Jamie]');g.wait_for_function("document.getElementById('lv')?.textContent==='Live'");g.wait_for_timeout(400)
  for k in range(7):
    g.click(f'#steps button:nth-child({k+1})');g.wait_for_timeout(300);t=g.inner_text('#scene');u=t.lower();ok=('carry the story on' in u)==(k<6) and 'then read what they found' in u and 'undefined' not in u and 'why they go on' in u or k==6 and 'tonight, you kept it' in u;print('PASS' if ok else 'FAIL',k+1)
    if k==2:
      e=g.locator('.st').last;e.scroll_into_view_if_needed();e.screenshot(path='k1.png');g.locator('.st').nth(2).screenshot(path='k2.png')
  g.locator('.st').nth(8).screenshot(path='k3.png');print('width ok',g.evaluate('document.documentElement.scrollWidth')<=1440,'errors',er)
