import sys,subprocess,numpy as np,wave
from playwright.sync_api import sync_playwright
v=sys.argv[1];L=sys.argv[2] if len(sys.argv)>2 else 'pt';SUF='' if L=='pt' else '-'+L;FPS=24
def music(d,seed,path):
  sr=44100;n=int(d*sr);out=np.zeros(n);rng=np.random.default_rng(seed)
  bpm=108;beat=60/bpm;scale=[0,2,4,7,9,12,14,16];root=60+int(rng.integers(0,5))
  f=lambda m:440*2**((m-69)/12)
  def note(t0,dur,midi,vol,kind='tri'):
    i0=int(t0*sr);L=int(dur*sr)
    if i0>=n:return
    L=min(L,n-i0);tt=np.arange(L)/sr;ph=f(midi)*tt
    w=2*np.abs(2*(ph%1)-1)-1 if kind=='tri' else np.sin(2*np.pi*ph)
    env=np.minimum(1,tt/0.01)*np.exp(-tt*(3.2 if kind=='tri' else 1.2))
    out[i0:i0+L]+=w*env*vol
  prog=[0,5,7,4];t=0;bar=0
  phrase=[scale[int(x)] for x in rng.integers(0,len(scale),8)]
  while t<d:
    ch=prog[bar%4]
    for k,iv in enumerate([0,4,7]):note(t,beat*4,root-12+ch+iv,.05,'sin')
    note(t,beat*1.8,root-24+ch,.12,'sin');note(t+beat*2,beat*1.8,root-24+ch+7,.1,'sin')
    for s in range(8):
      if (bar*8+s)%3!=2:note(t+s*beat/2,beat*.6,root+phrase[(s+bar*3)%8]+(ch if s%4==0 else 0)%12,.09)
    t+=beat*4;bar+=1
  fade=np.ones(n);a=int(.8*sr);fade[:a]=np.linspace(0,1,a);b=int(1.5*sr);fade[-b:]=np.linspace(1,0,b)
  out=out*fade;out=out/np.max(np.abs(out))*0.45
  with wave.open(path,'wb') as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((out*32767).astype(np.int16).tobytes())
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page(viewport={'width':1280,'height':720})
  pg.goto('file:///home/claude/media/anim.html');pg.evaluate('document.fonts.ready');pg.evaluate(f'setLang("{L}")')
  d=pg.evaluate(f'dur("{v}")');music(d,sum(map(ord,v)),f'/tmp/{v}{SUF}.wav')
  ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate',str(FPS),'-c:v','mjpeg','-i','-','-i',f'/tmp/{v}{SUF}.wav','-c:v','libx264','-preset','veryfast','-crf','24','-pix_fmt','yuv420p','-c:a','aac','-b:a','96k','-shortest','-movflags','+faststart',f'out/{v}{SUF}.mp4'],stdin=subprocess.PIPE)
  for i in range(int(d*FPS)):
    pg.evaluate(f'render("{v}",{i/FPS})');ff.stdin.write(pg.screenshot(type='jpeg',quality=92))
  ff.stdin.close();ff.wait()
  pt={'contas':17,'maos':15,'dentes':12,'magicas':8,'cores':6,'dia':27}[v]
  pg.evaluate(f'render("{v}",{pt})');pg.screenshot(path=f'out/{v}{SUF}.jpg',type='jpeg',quality=82)
  b.close();print(v,L,'done',d)
