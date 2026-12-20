"""Gera a versão app (PWA) da Escola Feliz a partir do site.
Uso: python3 tools/make_app.py <pasta-do-site> <pasta-de-saída>
- fontes guardadas localmente, manifesto, service worker (sem internet), botão Instalar,
  margens para o entalhe do iPhone e texto de privacidade da app."""
import os, re, shutil, sys, json

SITE, OUT = sys.argv[1], sys.argv[2]
FONTS = sys.argv[3] if len(sys.argv) > 3 else os.path.join(SITE, 'fonts')
ICONS = sys.argv[4] if len(sys.argv) > 4 else os.path.join(SITE, 'icons')

if os.path.exists(OUT):
    shutil.rmtree(OUT)
shutil.copytree(SITE, OUT, ignore=shutil.ignore_patterns('tools', '*.py'))
if not os.path.exists(os.path.join(OUT, 'fonts')):
    shutil.copytree(FONTS, os.path.join(OUT, 'fonts'))
if not os.path.exists(os.path.join(OUT, 'icons')):
    shutil.copytree(ICONS, os.path.join(OUT, 'icons'))

s = open(os.path.join(SITE, 'index.html'), encoding='utf-8').read()
def rep(a, b):
    global s
    assert a in s, ('não encontrado', a[:80])
    s = s.replace(a, b, 1)

s = re.sub(r'<link rel="preconnect"[^>]*>\n', '', s)
s = re.sub(r'<link href="https://fonts.googleapis.com[^>]*>\n', '', s)
s = s.replace('<link rel="artifact-thumbnail" href="media/contas.jpg">\n', '')
rep('<meta name="viewport" content="width=device-width,initial-scale=1">', '''<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#ffc93c">
<meta name="description" content="Escola Feliz: contas, línguas, higiene, respeito, horários e África para crianças.">
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" type="image/png" sizes="32x32" href="icons/favicon-32.png">
<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Escola Feliz">''')
rep('<style>\n/* VOICE', '''<style>
@font-face{font-family:"Baloo 2";src:url(fonts/baloo-2-latin-700-normal.woff2) format("woff2");font-weight:700;font-display:swap}
@font-face{font-family:"Baloo 2";src:url(fonts/baloo-2-latin-800-normal.woff2) format("woff2");font-weight:800;font-display:swap}
@font-face{font-family:Nunito;src:url(fonts/nunito-latin-500-normal.woff2) format("woff2");font-weight:500;font-display:swap}
@font-face{font-family:Nunito;src:url(fonts/nunito-latin-700-normal.woff2) format("woff2");font-weight:700;font-display:swap}
@font-face{font-family:Nunito;src:url(fonts/nunito-latin-800-normal.woff2) format("woff2");font-weight:800;font-display:swap}
.hd{padding-top:env(safe-area-inset-top)}.hd .wrap{padding-left:max(4vw,12px,env(safe-area-inset-left));padding-right:max(4vw,12px,env(safe-area-inset-right))}
footer{padding-bottom:calc(clamp(28px,4vw,56px) + env(safe-area-inset-bottom))}
#mascot{bottom:calc(14px + env(safe-area-inset-bottom));right:calc(16px + env(safe-area-inset-right))}
.who{padding-top:calc(clamp(24px,5vw,60px) + env(safe-area-inset-top))}
html{-webkit-tap-highlight-color:transparent}body{overscroll-behavior-y:none}
.inst{position:fixed;left:50%;bottom:calc(16px + env(safe-area-inset-bottom));transform:translateX(-50%);z-index:45;background:#1b2a4e;color:#fff;border-radius:20px;padding:12px 12px 12px 16px;display:flex;gap:12px;align-items:center;box-shadow:0 12px 30px -10px #0008;width:min(560px,calc(100% - 24px))}
.inst[hidden]{display:none}.inst img{width:46px;height:46px;border-radius:12px;flex:none}.inst p{margin:0;flex:1;font-weight:700;font-size:15px;line-height:1.3}.inst b{display:block;font:800 18px "Baloo 2",sans-serif}
.inst .x{border:0;background:none;color:#fff;opacity:.7;font-size:22px;min-width:44px;min-height:44px;cursor:pointer}
.ios ol{text-align:left;margin:0 0 18px;padding-left:22px}.ios li{margin-bottom:8px}
/* VOICE''')
rep('<footer class="band"><div class="wrap">', '''<div class="inst" id="inst" hidden role="region" aria-label="Instalar a aplicação">
 <img src="icons/icon-192.png" alt=""><p><b>Instala a Escola Feliz</b>Fica no ecrã do telemóvel e funciona sem internet.</p>
 <button class="btn alt" id="instGo" type="button">Instalar</button><button class="x" id="instX" type="button" aria-label="Fechar">×</button>
</div>
<div class="cel" id="iosBox" hidden role="dialog" aria-modal="true" aria-labelledby="iosT"><div class="cbox ios">
 <img src="icons/icon-192.png" alt="" width="84" height="84" style="border-radius:20px">
 <h2 id="iosT">Instalar no iPhone ou iPad</h2>
 <ol id="iosSteps" data-noi18n></ol>
 <button class="btn alt" id="iosGo" type="button">Percebi</button>
</div></div>

<footer class="band"><div class="wrap">''')
rep('<div class="card"><h3>Privacidade</h3>', '''<div class="card"><h3>Instalar a aplicação</h3><p>A Escola Feliz pode ficar no ecrã do telemóvel ou do tablet, como qualquer app, e funciona sem internet, vídeos incluídos.</p><p id="instHow" data-noi18n></p><button class="btn" id="instGo2" type="button">Instalar agora</button></div>
  <div class="card"><h3>Privacidade</h3>''')
rep('Quando tem sessão iniciada no Claude, as contas ficam guardadas na área privada da sua conta: só a pessoa com sessão iniciada as vê, nem o autor do site. Sem sessão iniciada, ficam só neste aparelho.',
    'Na aplicação, as contas ficam guardadas só neste aparelho: nada é enviado para a internet.')
rep('</script>\n</body>', r'''</script>
<script>
{
/* App: funcionamento sem internet e instalação */
const C4=['pt','en','fr','ln'];const L=C4.includes(window.LANG)?window.LANG:(C4.includes(window.LANGFB)?window.LANGFB:'en');
const nativeApp=!!(window.Capacitor&&window.Capacitor.isNativePlatform&&window.Capacitor.isNativePlatform());
const standalone=nativeApp||matchMedia('(display-mode: standalone)').matches||navigator.standalone===true;
const ios=/iphone|ipad|ipod/i.test(navigator.userAgent)||(navigator.platform==='MacIntel'&&navigator.maxTouchPoints>1);
const STEPS={pt:['No Safari, toca no botão Partilhar (o quadrado com uma seta para cima).','Desce e escolhe «Adicionar ao ecrã principal».','Toca em «Adicionar». A Escola Feliz aparece no ecrã como uma app.'],
 en:['In Safari, tap the Share button (the square with an arrow pointing up).','Scroll down and choose “Add to Home Screen”.','Tap “Add”. Escola Feliz appears on your screen like an app.'],
 fr:["Dans Safari, touche le bouton Partager (le carré avec une flèche vers le haut).","Fais défiler et choisis « Sur l'écran d'accueil ».","Touche « Ajouter ». L'Escola Feliz apparaît sur l'écran comme une appli."],
 ln:['Na Safari, simba bouton Partager (kare na flèche oyo ezali kotala likolo).','Kita na nse mpe pona « Sur l\'écran d\'accueil ».','Simba « Ajouter ». Escola Feliz ekobima na ecran lokola application.']}[L];
const HOW={pt:'Android: no Chrome, toque em «Instalar» ou no menu ⋮ e depois em «Instalar aplicação». iPhone e iPad: no Safari, toque em Partilhar e depois em «Adicionar ao ecrã principal».',
 en:'Android: in Chrome, tap “Install” or the ⋮ menu, then “Install app”. iPhone and iPad: in Safari, tap Share, then “Add to Home Screen”.',
 fr:"Android : dans Chrome, touchez « Installer » ou le menu ⋮, puis « Installer l'application ». iPhone et iPad : dans Safari, touchez Partager, puis « Sur l'écran d'accueil ».",
 ln:"Android: na Chrome, simba « Installer » to menu ⋮, sima « Installer l'application ». iPhone mpe iPad: na Safari, simba Partager, sima « Sur l'écran d'accueil »."}[L];
const ol=document.getElementById('iosSteps');STEPS.forEach(t=>{const li=document.createElement('li');li.textContent=t;ol.appendChild(li)});
document.getElementById('instHow').textContent=HOW;
const dismissed=()=>{try{return localStorage.getItem('ef_inst_x')==='1'}catch(e){return false}};
let deferred=null;const inst=document.getElementById('inst');
if(!nativeApp&&'serviceWorker' in navigator&&location.protocol!=='file:'){addEventListener('load',()=>{navigator.serviceWorker.register('sw.js').catch(()=>{})})}
addEventListener('beforeinstallprompt',e=>{e.preventDefault();deferred=e;if(!standalone&&!dismissed())inst.hidden=false});
if(ios&&!standalone&&!dismissed())setTimeout(()=>{inst.hidden=false},4000);
async function doInstall(){if(deferred){deferred.prompt();await deferred.userChoice;deferred=null;inst.hidden=true;return}
 if(ios){document.getElementById('iosBox').hidden=false;return}
 document.getElementById('instGo2').textContent=T('Use o menu do navegador: Instalar aplicação')}
document.getElementById('instGo').addEventListener('click',doInstall);
document.getElementById('instGo2').addEventListener('click',doInstall);
if(standalone){document.getElementById('instHow').textContent=T('A Escola Feliz já está instalada neste aparelho. Bom estudo!');document.getElementById('instGo2').hidden=true}
document.getElementById('instX').addEventListener('click',()=>{inst.hidden=true;try{localStorage.setItem('ef_inst_x','1')}catch(e){}});
document.getElementById('iosGo').addEventListener('click',()=>{document.getElementById('iosBox').hidden=true;inst.hidden=true});
addEventListener('appinstalled',()=>{inst.hidden=true});
}
</script>
</body>''')
open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write(s)

manifest = {
 "name": "Escola Feliz", "short_name": "Escola Feliz",
 "description": "Contas, línguas, higiene, respeito, trabalho de casa, horários e África para crianças, em português, inglês, francês e lingala.",
 "lang": "pt", "id": "./", "start_url": "./index.html", "scope": "./", "display": "standalone", "orientation": "any",
 "background_color": "#ffc93c", "theme_color": "#ffc93c", "categories": ["education", "kids"],
 "icons": [
  {"src": "icons/icon-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any"},
  {"src": "icons/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any"},
  {"src": "icons/maskable-192.png", "sizes": "192x192", "type": "image/png", "purpose": "maskable"},
  {"src": "icons/maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}],
 "shortcuts": [{"name": n, "url": "./index.html#" + h, "icons": [{"src": "icons/icon-192.png", "sizes": "192x192"}]} for n, h in [("Contas", "contas"), ("África", "africa"), ("Vídeos", "videos")]]
}
json.dump(manifest, open(os.path.join(OUT, 'manifest.webmanifest'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# ficheiros guardados na instalação (os vídeos guardam-se quando são vistos pela primeira vez)
pre = ['./', './index.html', './manifest.webmanifest', './i18n-boot.js', './i18n.js', './i18n-dict.js', './i18n-keys.js', './africa-data.js', './africa-data-ln.js', './africa-langs.js', './africa-map.js', './classes-data.js']
for d in ['icons', 'fonts', 'flags', 'lang']:
    pre += ['./%s/%s' % (d, f) for f in sorted(os.listdir(os.path.join(OUT, d)))]
pre += ['./media/%s' % f for f in sorted(os.listdir(os.path.join(OUT, 'media'))) if f.endswith('.jpg')]
sw = '''/* Escola Feliz: guarda a app no aparelho para funcionar sem internet.
   Ao mudar o conteúdo, aumente o número da versão abaixo. */
const C='escola-feliz-v15';
const FILES=%s;
self.addEventListener('install',e=>{e.waitUntil(caches.open(C).then(c=>c.addAll(FILES)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==C).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
async function videoRange(req){
  const cache=await caches.open(C);let res=await cache.match(req.url,{ignoreSearch:true});
  if(!res){res=await fetch(req.url);if(res.ok)await cache.put(req.url,res.clone())}
  const buf=await res.arrayBuffer();const m=/bytes=(\\d*)-(\\d*)/.exec(req.headers.get('range')||'');
  const size=buf.byteLength;let start=m&&m[1]?+m[1]:0,end=m&&m[2]?+m[2]:size-1;end=Math.min(end,size-1);
  return new Response(buf.slice(start,end+1),{status:206,headers:{'Content-Type':'video/mp4','Content-Range':'bytes '+start+'-'+end+'/'+size,'Content-Length':String(end-start+1),'Accept-Ranges':'bytes'}});
}
self.addEventListener('fetch',e=>{
  const req=e.request;if(req.method!=='GET')return;const u=new URL(req.url);if(u.origin!==location.origin)return;
  if(u.pathname.endsWith('.mp4')&&req.headers.get('range')){e.respondWith(videoRange(req));return}
  if(req.mode==='navigate'){e.respondWith(fetch(req).then(r=>{const c=r.clone();caches.open(C).then(ca=>ca.put('./index.html',c));return r}).catch(()=>caches.match('./index.html')));return}
  e.respondWith(caches.match(req,{ignoreSearch:true}).then(r=>r||fetch(req).then(res=>{if(res.ok){const c=res.clone();caches.open(C).then(ca=>ca.put(req,c))}return res})));
});
''' % json.dumps(pre)
open(os.path.join(OUT, 'sw.js'), 'w', encoding='utf-8').write(sw)
print('app gerada em', OUT, '|', len(pre), 'ficheiros guardados na instalação')
