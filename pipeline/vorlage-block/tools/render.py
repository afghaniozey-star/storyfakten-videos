#!/usr/bin/env python3
"""Rendert Einzelbilder. Aufruf: render.py test <t1> <t2> ...   |   render.py video <von> <bis>   (Arbeitsordner = cwd, braucht story.json, assets/vo/timing.json)
Umgebung: W,H (Standard 720x1280), FPS (24), PORT. Vorlage-Ordner: BLOCK_DIR (Standard: Ordner dieser Datei/..)"""
import sys,os,time,json,subprocess,shutil
from playwright.sync_api import sync_playwright
mode=sys.argv[1];W=int(os.environ.get('W',720));H=int(os.environ.get('H',1280));FPS=int(os.environ.get('FPS',24));PORT=os.environ.get('PORT','8765')
blk=os.environ.get('BLOCK_DIR',os.path.abspath(os.path.join(os.path.dirname(__file__),'..')))
for f in ('index.html',):
    shutil.copy(os.path.join(blk,f),f)
if not os.path.exists('node_modules'):
    os.symlink(os.path.join(blk,'node_modules'),'node_modules')
srv=subprocess.Popen([sys.executable,'-m','http.server',PORT],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
try:
  with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=b.new_page(viewport={'width':W,'height':H})
    pg.on('pageerror',lambda e:print('pageerror:',e))
    pg.on('console',lambda m:print('console:',m.text) if m.type=='error' else None)
    pg.goto(f'http://localhost:{PORT}/index.html?w={W}&h={H}')
    st=json.load(open('story.json',encoding='utf-8'));tm=json.load(open(os.environ.get('TM','assets/vo/timing.json')))
    pg.evaluate('([s,t])=>window.setStory(s,t)',[st,tm]);total=pg.evaluate('window.TOTAL');print('Länge',round(total,2),'s')
    if mode=='test':
      os.makedirs('t',exist_ok=True)
      for t in [float(x) for x in sys.argv[2:]]:
        pg.evaluate(f'window.renderFrame({t})');pg.screenshot(path=f't/t_{t:06.2f}.png')
    else:
      n=int(total*FPS)+1;a=int(sys.argv[2]);bn=min(int(sys.argv[3]),n);os.makedirs('frames',exist_ok=True)
      for i in range(a,bn):
        pg.evaluate(f'window.renderFrame({i/FPS})');pg.screenshot(path=f'frames/f{i:05d}.jpg',type='jpeg',quality=92)
      print('fertig',a,bn)
    b.close()
finally: srv.terminate()
