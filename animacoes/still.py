import sys
from playwright.sync_api import sync_playwright
shots=[a.split(':') for a in sys.argv[1:]]
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page(viewport={'width':1280,'height':720})
  errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto('file:///home/claude/media/anim.html');pg.evaluate('document.fonts.ready')
  for v,t in shots:
    pg.evaluate(f'render("{v}",{t})');pg.screenshot(path=f'/tmp/st_{v}_{t}.jpg',type='jpeg',quality=80)
  print('errors',errs)
  print({v:pg.evaluate(f'dur("{v}")') for v in ['contas','maos','dentes','magicas','cores','dia']})
  b.close()
