/* Escola Feliz — sistema de línguas.
   O português é a língua de origem: cada tradução usa o texto português como chave.
   Ordem de procura: língua escolhida → língua de recurso (LANGFB) → português.
   Textos com partes variáveis usam {0}, {1}… */
(function(){
const CORE=['pt','en','fr','ln'];
const L=window.LANG||'pt',FB=window.LANGFB||'pt';
const I=window.I18N||{};
let D={};
function rebuild(extra){D=Object.assign({},FB!==L&&FB!=='pt'?I[FB]||{}:{},I[L]||{},extra||{});buildPats()}
const esc=s=>s.replace(/[.*+?^$()|[\]\\{}]/g,'\\$&');
let pats=[];
function buildPats(){pats=[];for(const k in D){if(!/\{\d\}/.test(k))continue;const idx=[];const src='^'+esc(k).replace(/\\\{(\d)\\\}/g,(m,i)=>{idx.push(+i);return '([\\s\\S]+?)'})+'$';pats.push({re:new RegExp(src),idx,t:D[k]})}
 pats.sort((a,b)=>b.re.source.length-a.re.source.length)}
rebuild();
function T(s){if(s==null)return s;s=String(s);if(Object.prototype.hasOwnProperty.call(D,s)&&D[s])return D[s];
 for(const p of pats){const m=p.re.exec(s);if(m){const a=[];p.idx.forEach((i,j)=>a[i]=T(m[j+1]));return p.t.replace(/\{(\d)\}/g,(x,i)=>a[+i]!=null?a[+i]:x)}}return s}
function F(k,...a){return T(k).replace(/\{(\d)\}/g,(x,i)=>a[+i]!=null?a[+i]:x)}
window.T=T;window.F=F;window.FMT=F;
/* tradução automática da página */
const SKIP='script,style,[data-noi18n]';
function trText(n){const p=n.parentElement;if(!p||p.closest(SKIP))return;if(p.closest('svg')&&!p.closest('text,title'))return;
 const m=/^(\s*)([\s\S]*?)(\s*)$/.exec(n.data);if(!m[2]||!/[A-Za-zÀ-ú]/.test(m[2]))return;const key=m[2].replace(/\s+/g,' ');const t=T(key);if(t!==key){const nd=m[1]+t+m[3];if(n.data!==nd)n.data=nd}}
const ATTR=['placeholder','aria-label','title','alt'];
function trAttr(el){if(el.closest(SKIP))return;for(const a of ATTR){const v=el.getAttribute(a);if(v){const t=T(v.trim());if(t!==v.trim()&&el.getAttribute(a)!==t)el.setAttribute(a,t)}}}
function walk(root){if(root.nodeType===3){trText(root);return}if(root.nodeType!==1||root.closest&&root.closest(SKIP))return;trAttr(root);
 const w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT|NodeFilter.SHOW_ELEMENT,{acceptNode:n=>n.nodeType===1&&n.matches(SKIP)?NodeFilter.FILTER_REJECT:NodeFilter.FILTER_ACCEPT});let n;
 while(n=w.nextNode()){if(n.nodeType===3)trText(n);else trAttr(n)}}
let obs=null;
function start(){walk(document.body);if(obs)return;obs=new MutationObserver(ms=>{for(const m of ms){if(m.type==='characterData')trText(m.target);else if(m.type==='attributes'){if(m.target.nodeType===1)trAttr(m.target)}else m.addedNodes.forEach(walk)}});
 obs.observe(document.body,{subtree:true,childList:true,characterData:true,attributes:true,attributeFilter:ATTR})}
if(L!=='pt')start();
/* traduções feitas na ferramenta (partilhadas ou deste aparelho) */
window.efI18nApply=function(extra){if(!extra)return;rebuild(extra);start()};
/* vídeos e capas na língua escolhida (ou na de recurso) */
const VL=CORE.indexOf(L)>=0?L:FB;
function media(){if(VL==='pt')return;document.querySelectorAll('video').forEach(v=>{const p=v.getAttribute('poster');if(p&&/\/(\w+)\.jpg$/.test(p))v.setAttribute('poster',p.replace(/\.jpg$/,'-'+VL+'.jpg'));v.querySelectorAll('source').forEach(s=>{const u=s.getAttribute('src');if(u&&/\/\w+\.mp4$/.test(u))s.setAttribute('src',u.replace(/\.mp4$/,'-'+VL+'.mp4'))});try{v.load()}catch(e){}})}
media();
/* seletores de língua: línguas principais, pacotes africanos e línguas da comunidade */
const PACKS=window.EF_PACKS||{};
const NAMES={pt:'Português',en:'English',fr:'Français',ln:'Lingála'};
const AFL=window.AFL||{names:{},c:{}};const CL=CORE.indexOf(L)>=0?L:(CORE.indexOf(FB)>=0?FB:'en');const NI={pt:0,en:1,fr:2,ln:3}[CL]||0;
function fbOf(code){const ord=[];for(const k in AFL.c){const c=AFL.c[k];if([...(c.o||[]),...(c.w||[]),...(c.s||[])].includes(code))[...(c.o||[]),...(c.w||[])].forEach(x=>{if(['pt','fr','en'].includes(x))ord.push(x)})}return ord[0]||'fr'}
window.efFbOf=fbOf;
function fill(sel,extra){const cur=L;sel.innerHTML='';const add=(v,t,g)=>{const o=document.createElement('option');o.value=v;o.textContent=t;(g||sel).appendChild(o)};
 CORE.forEach(c=>add(c,NAMES[c]));const g1=document.createElement('optgroup');g1.label='Afrika';Object.keys(PACKS).sort((a,b)=>PACKS[a].name.localeCompare(PACKS[b].name)).forEach(c=>add(c,PACKS[c].name,g1));
 (extra||[]).forEach(x=>{if(!CORE.includes(x.code)&&!PACKS[x.code])add(x.code,x.name+' ('+x.pct+'%)',g1)});
 sel.appendChild(g1);const g2=document.createElement('optgroup');g2.label='+';
 Object.keys(AFL.names).filter(c=>!CORE.includes(c)&&!PACKS[c]&&!(extra||[]).some(x=>x.code===c)).map(c=>[c,(AFL.names[c][NI]||AFL.names[c][0])]).sort((a,b)=>a[1].localeCompare(b[1])).forEach(([c,n])=>add(c,n.charAt(0).toUpperCase()+n.slice(1)+' ('+c+')',g2));
 sel.appendChild(g2);if(![...sel.options].some(o=>o.value===cur))add(cur,cur,g2);sel.value=cur}
function bind(sel){sel.addEventListener('change',()=>{const v=sel.value;try{localStorage.setItem('ef_lang',v);const x=(window.EF_COMMUNITY||[]).find(y=>y.code===v);if(x&&x.fb)localStorage.setItem('ef_langfb',x.fb);else if(!PACKS[v]&&CORE.indexOf(v)<0)localStorage.setItem('ef_langfb',fbOf(v))}catch(e){}
 if(window.efBeforeLang)window.efBeforeLang().then(()=>location.reload());else location.reload()})}
document.querySelectorAll('select.langSel').forEach(s=>{fill(s);bind(s)});
window.efLangOptions=function(list){window.EF_COMMUNITY=list;document.querySelectorAll('select.langSel').forEach(s=>fill(s,list))};
})();
