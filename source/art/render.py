import sys,io,base64
from playwright.sync_api import sync_playwright as P
from concurrent.futures import ThreadPoolExecutor
SP='raw/'
def one(k):
  with P() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);g=b.new_page();g.set_default_timeout(100000);g.on('pageerror',lambda e:print(k,'ERR',str(e)[:200]));g.set_content('<body></body>');g.add_script_tag(path=SP+'scenes.js')
    u=g.evaluate(f'shoot({k})');open(f'{SP}raw{k}.png','wb').write(base64.b64decode(u.split(',')[1]));b.close();return k
with ThreadPoolExecutor(3) as x:print(list(x.map(one,[int(q) for q in sys.argv[1:]])))
