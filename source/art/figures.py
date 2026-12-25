import http.server,threading,functools,io,base64
from playwright.sync_api import sync_playwright as P
D='../../site'
class H(http.server.SimpleHTTPRequestHandler):
  def log_message(s,*a):pass
  def do_GET(s):
    if s.path=='/look':
      s.send_response(200);s.send_header('content-type','text/html');s.end_headers();s.wfile.write(b'<body style="margin:0"><div id=e style="width:100vw;height:100vh"></div>')
    else:super().do_GET()
s=http.server.ThreadingHTTPServer(('',0),functools.partial(H,directory=D));threading.Thread(target=s.serve_forever,daemon=True).start()
with P() as p:
  b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);g=b.new_page(viewport={'width':460,'height':720});g.set_default_timeout(80000);g.goto(f'http://localhost:{s.server_port}/look');g.evaluate("import('/hero3d.js').then(m=>{window.v=m.mount(document.getElementById('e'))})")
  for n,(i,y) in {'cap':(0,0),'b0':(0,3.1),'b1':(1,3.3),'b2':(2,3.0),'b3':(3,3.2)}.items():
    c=f"v.shot({i},{{}},{y},1)";g.evaluate(c+".then(()=>0)");u=g.evaluate(c+".then(()=>document.querySelector('canvas').toDataURL())");open(f'raw/fig_{n}.png','wb').write(base64.b64decode(u.split(',')[1]))
