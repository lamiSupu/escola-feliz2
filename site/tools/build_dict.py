import json,sys
sys.path.insert(0,'tools')
from dict_src import D
from dict_ln import LN
en={};fr={};ln={}
for pt,e,f in D:
  en[pt]=e;fr[pt]=f
  if pt in LN: ln[pt]=LN[pt]
en['Olá']='Hello';fr['Olá']='Bonjour';ln['Olá']=LN.get('Olá','Mbote')
en['Lingala']='Lingala';fr['Lingala']='Lingala'
for k in LN:
  if k not in ln: ln[k]=LN[k]
missing=[pt for pt,e,f in D if pt not in LN and any(c.isalpha() for c in pt)]
open('i18n-dict.js','w').write('/* Dicionário gerado a partir de tools/dict_src.py e tools/dict_ln.py */\nwindow.I18N=Object.assign(window.I18N||{},'+json.dumps({'en':en,'fr':fr,'ln':ln},ensure_ascii=False)+');\n')
print(len(en),'en |',len(ln),'ln | sem lingala:',missing)
