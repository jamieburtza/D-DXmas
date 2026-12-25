# Tests attribute rolls. Run beside local-server.mjs, on a fresh database.
import sys
from playwright.sync_api import sync_playwright as P
U=sys.argv[1] if len(sys.argv)>1 else 'http://localhost:8099/'
with P() as p:
  b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium');er=[]
  def pg(w,h):
    g=b.new_context(viewport={'width':w,'height':h}).new_page();g.set_default_timeout(5000);g.on('pageerror',lambda e:er.append(str(e)));g.goto(U,wait_until='domcontentloaded');return g
  d=pg(1440,900);d.click('[data-w=Jamie]');d.wait_for_selector('#steps button');d.wait_for_function("document.getElementById('lv').textContent==='Live'");d.wait_for_timeout(500);d.click('nav [data-t=party]');d.click('[data-a=camp][data-v="1"]');d.click('#db button:first-child')
  n=pg(390,844);n.click('[data-w=Navi]');n.wait_for_selector('.chips')
  R=lambda v:d.click(f'[data-a=rl][data-v={v}]');F=lambda v:d.click(f'[data-a=f][data-v={v}]')
  box=lambda:d.inner_text('.rollbox').replace('\n',' ')
  def ck(name,ok,info=''):print('PASS' if ok else 'FAIL',name,info)
  # normal scene roll: Georgie, Cunning 3
  R('o1') if d.locator('[data-a=rl][data-v=o1]').count() else R('x6')
  R('h1');n.wait_for_timeout(2600);ck('phone shows waiting roll','Georgie is rolling' in n.inner_text('#now') or 'GEORGIE IS ROLLING' in n.inner_text('#now').upper())
  R('die3');ck('3+3 meets 6','Success' in box(),box());n.wait_for_timeout(2600);t=n.inner_text('#now');ck('phone shows result','Success' in t and '= 6' in t);n.screenshot(path='r_phone.png');R('close')
  # weak attribute, relic, boom, natural 6
  d.click('[data-a=rel]');R('x6');R('h0');R('a1');R('die4');ck('4+1 misses 6','Not enough' in box());R('relic');ck('relic makes 6','Success' in box(),box());R('close')
  R('x7');R('h2');R('a0');R('die6');ck('natural 6','Success' in box(),box());R('close')
  R('x7');R('h0');R('die3');R('boom');ck('boom costs a chip','Boom' in box() and '4 / 5' in d.inner_text('.strip'));R('undo');ck('undo boom','Not enough' in box() and '4 / 5' not in d.inner_text('.strip'));R('close')
  # Sentinel
  d.click('#steps button:nth-child(3)');F('start');F('attack');ck('sentinel 7','against 7' in d.inner_text('#scene'));F('die4');ck('hit','7 of 8' in d.inner_text('#scene') or '6 of 8' in d.inner_text('#scene'));import re;hp=lambda:int(re.search(r'(\d+) of 8 health',d.inner_text('#scene'))[1]);h0=hp();d.screenshot(path='r_x.png');F('white')
  F('noise');F('white');F('attack');ck('distracted 6','against 6' in d.inner_text('#scene'));n.wait_for_timeout(2600);n.screenshot(path='r_foe.png');d.locator('[data-a=f][data-v=dieR]').scroll_into_view_if_needed();d.screenshot(path='r_fight.png')
  F('die3');ck('noise adds 1',h0-hp() in(2,3));F('yellow')
  F('attack');ck('stumble bonus','1 stumble' in d.inner_text('#scene'));F('dieR');ck('app roll',d.locator('[data-a=f][data-v=white],[data-a=f][data-v=boom]').count()>0);d.click('[data-a=undo]')
  # Veyra: heal route
  d.click('#steps button:nth-child(6)');F('start')
  for i in range(80):
    s=d.inner_text('#scene')
    if 'is healed' in s:break
    has=lambda v:d.locator(f'[data-a=f][data-v={v}]:not([disabled])').count()
    if has('cool'):F('cool')
    elif has('die6'):F('die6')
    elif has('white'):F('white')
    elif has('step'):F('step')
    else:F('other')
  ck('Veyra healed by six steps','is healed' in d.inner_text('#scene'))
  n.wait_for_timeout(2600);n.click('nav [data-t=hero]');n.screenshot(path='r_hero.png',full_page=True);d.click('nav [data-t=party]');d.screenshot(path='r_party.png')
  ck('phone width',n.evaluate('document.documentElement.scrollWidth')==390);ck('no errors',not er,er)
