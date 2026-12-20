"""Gera lang/<código>.js (pacotes), i18n-boot.js (escolha da língua) e i18n-keys.js (todas as frases, para a ferramenta de tradução)."""
import json,sys,subprocess,os
sys.path.insert(0,'tools')
from packs import CORE,PACKS
from dict_src import D
for code,p in PACKS.items():
  if 'd' in p: d=p['d']
  else:
    assert len(p['t'])==len(CORE),(code,len(p['t']),len(CORE))
    d=dict(zip(CORE,p['t']))
  for k,v in d.items():
    for ph in ['{0}','{1}']:
      assert (ph in k)==(ph in v),(code,k,v)
  head='/* Escola Feliz — %s (%s). Frases traduzidas: %d; o resto usa «%s». Para rever por falantes nativos. */\n'%(p['name'],code,len(d),p['fb'])
  open(f'lang/{code}.js','w').write(head+'window.I18N=window.I18N||{};window.I18N['+json.dumps(code)+']='+json.dumps(d,ensure_ascii=False)+';\n')
meta={c:{'name':p['name'],'fb':p['fb'],**({'dir':p['dir']} if p.get('dir') else {})} for c,p in PACKS.items()}
boot='''/* Escola Feliz — escolhe a língua antes de a página aparecer e carrega o pacote dessa língua. */
(function(){
var CORE=['pt','en','fr','ln'];
var PACKS=window.EF_PACKS=%s;
var L=null,FB=null;try{L=localStorage.getItem('ef_lang');FB=localStorage.getItem('ef_langfb')}catch(e){}
if(!L||!/^[a-z]{2,3}$/.test(L)){var n=((navigator.languages&&navigator.languages[0])||navigator.language||'pt').slice(0,2).toLowerCase();L=(CORE.indexOf(n)>=0||PACKS[n])?n:'pt'}
window.LANG=L;
window.LANGFB=CORE.indexOf(L)>=0?L:(PACKS[L]?PACKS[L].fb:(CORE.indexOf(FB)>=0?FB:'pt'));
document.documentElement.lang=L;
if(PACKS[L]&&PACKS[L].dir)document.documentElement.dir=PACKS[L].dir;
if(PACKS[L])document.write('<script src="lang/'+L+'.js"><\\/script>');
})();
'''%json.dumps(meta,ensure_ascii=False)
open('i18n-boot.js','w').write(boot)
# todas as frases: site + África
af=json.loads(subprocess.run(['node','-e',"""
global.window={};require('./africa-data.js');require('./africa-langs.js');const AF=window.AF,AFL=window.AFL,out=[];
const add=(a,g)=>{if(a&&a[0])out.push({k:a[0],en:a[1],fr:a[2],g})};
for(const k in AF.ui){const u=AF.ui[k];if(Array.isArray(u[0]))u.forEach(x=>add(x,'africa'));else add(u,'africa')}
for(const k in AF.regions)add(AF.regions[k].t,'africa');
for(const k in AFL.ui)add(AFL.ui[k],'africa');
AF.countries.forEach(c=>{add(c[2],'paises');if(c[4])add(c[4],'paises')});
for(const k in AFL.notes)add(AFL.notes[k],'paises');
for(const t in AF.topics){AF.topics[t].facts.forEach(f=>{add(f.t,t);add(f.d,t)});AF.topics[t].quiz.forEach(q=>{add(q.q,t);q.o.forEach(o=>add(o,t))})}
console.log(JSON.stringify(out))"""],capture_output=True,text=True,check=True).stdout)
seen=set();keys=[]
core=set(CORE)
for pt,e,f in D:
  if pt in seen: continue
  seen.add(pt);keys.append({'k':pt,'en':e,'fr':f,'g':'principais' if pt in core else 'site'})
for x in af:
  if x['k'] in seen: continue
  seen.add(x['k']);x['g']='principais' if x['k'] in core else x['g'];keys.append(x)
keys.sort(key=lambda x:0 if x['g']=='principais' else 1)
open('i18n-keys.js','w').write('/* Todas as frases da Escola Feliz (chave = português), para a ferramenta de tradução. */\nwindow.EF_KEYS='+json.dumps(keys,ensure_ascii=False)+';\n')
print(len(PACKS),'pacotes |',len(keys),'frases no total |',sum(1 for k in keys if k['g']=='principais'),'principais')
