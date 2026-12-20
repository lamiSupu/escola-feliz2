/* Escola Feliz — línguas dos 54 países de África.
   names: nome de cada língua em [português, inglês, francês, lingala]
   c: o = línguas oficiais, w = línguas de trabalho, s = outras línguas muito faladas, n = nota
   Fontes: constituições e leis de cada país; Mali 2023, Burkina Faso 2023-2024, Níger 2025, Etiópia 2020. */
window.AFL = {
names: {
 pt:['português','Portuguese','portugais','portugais'], en:['inglês','English','anglais','anglais'], fr:['francês','French','français','français'],
 ar:['árabe','Arabic','arabe','arabe'], es:['espanhol','Spanish','espagnol','espagnol'], sw:['kiswahili','Swahili','swahili','kiswahili'],
 am:['amárico','Amharic','amharique','amharique'], om:['oromo','Oromo','oromo','oromo'], ti:['tigrínia','Tigrinya','tigrigna','tigrigna'],
 so:['somali','Somali','somali','somali'], aa:['afar','Afar','afar','afar'], ber:['tamazight (berbere)','Tamazight (Berber)','tamazight (berbère)','tamazight (berbère)'],
 ha:['hauçá','Hausa','haoussa','haoussa'], yo:['iorubá','Yoruba','yoruba','yoruba'], ig:['igbo','Igbo','igbo','igbo'], ff:['fula','Fula','peul','peul'],
 wo:['wolof','Wolof','wolof','wolof'], srr:['serere','Serer','sérère','sérère'], bm:['bambara','Bambara','bambara','bambara'], dyu:['diula','Dyula','dioula','dioula'],
 mos:['mooré','Mooré','mooré','mooré'], snk:['soninké','Soninke','soninké','soninké'], son:['songai','Songhay','songhaï','songhaï'], tmh:['tamasheq','Tamasheq','tamasheq','tamasheq'],
 zar:['zarma','Zarma','zarma','zarma'], kr:['kanuri','Kanuri','kanouri','kanouri'], mnk:['mandinga','Mandinka','mandinka','mandinka'], man:['malinké','Malinké','malinké','malinké'],
 sus:['susu','Susu','soussou','soussou'], pov:['crioulo da Guiné-Bissau','Guinea-Bissau Creole','créole bissau-guinéen','créole bissau-guinéen'], bsk:['balanta','Balanta','balante','balante'],
 kri:['krio','Krio','krio','krio'], men:['mende','Mende','mendé','mendé'], tem:['temne','Temne','temné','temné'], kpe:['kpelle','Kpelle','kpellé','kpellé'], bsq:['bassa','Bassa','bassa','bassa'],
 bci:['baulé','Baoulé','baoulé','baoulé'], ak:['akan (twi)','Akan (Twi)','akan (twi)','akan (twi)'], ee:['ewe','Ewe','éwé','éwé'], gaa:['ga','Ga','ga','ga'], kbp:['kabiyé','Kabiye','kabiyè','kabiyè'],
 fon:['fon','Fon','fon','fon'], kea:['crioulo cabo-verdiano','Cape Verdean Creole','créole capverdien','créole capverdien'], ewo:['ewondo','Ewondo','ewondo','ewondo'],
 sg:['sango','Sango','sango','sango'], sar:['sara','Sara','sara','sara'], fan:['fang','Fang','fang','fang'], ln:['lingala','Lingala','lingala','lingala'], kt:['kituba','Kituba','kituba','kituba'],
 kg:['kikongo','Kikongo','kikongo','kikongo'], lua:['tshiluba','Tshiluba','tshiluba','tshiluba'], bvb:['bubi','Bubi','bubi','bubi'], cri:['forro','Forro','forro','forro'],
 umb:['umbundu','Umbundu','umbundu','umbundu'], kmb:['kimbundu','Kimbundu','kimbundu','kimbundu'], cjk:['cokwe','Chokwe','tchokwé','tchokwé'],
 bem:['bemba','Bemba','bemba','bemba'], ny:['chichewa (nyanja)','Chichewa (Nyanja)','chichewa (nyanja)','chichewa (nyanja)'], loz:['lozi','Lozi','lozi','lozi'],
 vmw:['emakhuwa','Emakhuwa','emakhuwa','emakhuwa'], ts:['xichangana','Xichangana (Tsonga)','xichangana (tsonga)','xichangana (tsonga)'], seh:['cisena','Cisena','cisena','cisena'],
 sn:['shona','Shona','shona','shona'], nd:['ndebele','Ndebele','ndébélé','ndébélé'], ng:['oshiwambo','Oshiwambo','oshiwambo','oshiwambo'], af:['africâner','Afrikaans','afrikaans','afrikaans'],
 tn:['setswana','Setswana','setswana','setswana'], st:['sesotho','Sesotho','sesotho','sesotho'], ss:['siswati','Siswati','siswati','siswati'], zu:['zulu','Zulu','zoulou','zoulou'], xh:['xhosa','Xhosa','xhosa','xhosa'],
 rw:['kinyarwanda','Kinyarwanda','kinyarwanda','kinyarwanda'], rn:['kirundi','Kirundi','kirundi','kirundi'], mg:['malgaxe','Malagasy','malgache','malgache'], lg:['luganda','Luganda','luganda','luganda'],
 ki:['kikuyu','Kikuyu','kikuyu','kikuyu'], luo:['luo','Luo','luo','luo'], mfe:['crioulo mauriciano','Mauritian Creole','créole mauricien','créole mauricien'],
 crs:['crioulo seichelense','Seychellois Creole','créole seychellois','créole seychellois'], zdj:['comoriano','Comorian','comorien','comorien'],
 apd:['árabe de Juba','Juba Arabic','arabe de Juba','arabe de Juba'], din:['dinka','Dinka','dinka','dinka'], nus:['nuer','Nuer','nuer','nuer']
},
c: {
 dz:{o:['ar','ber'],s:['fr']}, ao:{o:['pt'],s:['umb','kmb','kg','cjk']}, bj:{o:['fr'],s:['fon','yo']}, bw:{o:['en'],s:['tn'],n:'bw'},
 bf:{o:['mos','dyu','ff'],w:['fr','en'],n:'bf'}, bi:{o:['rn','fr','en'],s:['sw']}, cv:{o:['pt'],s:['kea']}, cm:{o:['fr','en'],s:['ff','ewo']},
 cf:{o:['fr','sg']}, td:{o:['fr','ar'],s:['sar']}, km:{o:['zdj','fr','ar']}, cg:{o:['fr'],s:['ln','kt'],n:'cg'},
 cd:{o:['fr'],s:['ln','sw','kg','lua'],n:'cd'}, ci:{o:['fr'],s:['dyu','bci']}, dj:{o:['fr','ar'],s:['so','aa']}, eg:{o:['ar']},
 gq:{o:['es','fr','pt'],s:['fan','bvb']}, er:{w:['ti','ar','en'],n:'er'}, sz:{o:['ss','en']}, et:{o:['am','om','ti','so','aa'],n:'et'},
 ga:{o:['fr'],s:['fan']}, gm:{o:['en'],s:['mnk','wo','ff']}, gh:{o:['en'],s:['ak','ee','gaa']}, gn:{o:['fr'],s:['ff','man','sus']},
 gw:{o:['pt'],s:['pov','ff','bsk']}, ke:{o:['sw','en'],s:['ki','luo']}, ls:{o:['st','en']}, lr:{o:['en'],s:['kpe','bsq']},
 ly:{o:['ar'],s:['ber']}, mg:{o:['mg','fr']}, mw:{o:['en'],s:['ny']}, ml:{o:['bm','ff','snk','son','tmh'],w:['fr'],n:'ml'},
 mr:{o:['ar'],s:['ff','snk','wo','fr']}, mu:{o:['en','fr'],s:['mfe'],n:'mu'}, ma:{o:['ar','ber'],s:['fr']}, mz:{o:['pt'],s:['vmw','ts','seh']},
 na:{o:['en'],s:['ng','af']}, ne:{o:['ha'],w:['fr','en'],s:['zar','ff','kr'],n:'ne'}, ng:{o:['en'],s:['ha','yo','ig']}, rw:{o:['rw','en','fr','sw']},
 st:{o:['pt'],s:['cri']}, sn:{o:['fr'],s:['wo','ff','srr']}, sc:{o:['crs','en','fr']}, sl:{o:['en'],s:['kri','men','tem']},
 so:{o:['so','ar']}, za:{o:['zu','xh','af','en','tn','st'],n:'za'}, ss:{o:['en'],s:['apd','din','nus']}, sd:{o:['ar','en']},
 tz:{o:['sw','en']}, tg:{o:['fr'],s:['ee','kbp']}, tn:{o:['ar'],s:['fr']}, ug:{o:['en','sw'],s:['lg']}, zm:{o:['en'],s:['bem','ny','loz']},
 zw:{o:['en','sn','nd'],n:'zw'}
},
notes: {
 bw:['O setswana é a língua nacional.','Setswana is the national language.','Le setswana est la langue nationale.','Setswana ezali lokota ya ekolo.'],
 bf:['Desde 2024, as línguas nacionais são as oficiais. O francês e o inglês são línguas de trabalho.','Since 2024, national languages are the official ones. French and English are working languages.','Depuis 2024, les langues nationales sont officielles. Le français et l\'anglais sont langues de travail.','Banda 2024, nkota ya ekolo nde ezali nkota ya leta. Français na anglais ezali nkota ya mosala.'],
 cg:['O lingala e o kituba são línguas nacionais.','Lingala and Kituba are national languages.','Le lingala et le kituba sont langues nationales.','Lingala na kituba ezali nkota ya ekolo.'],
 cd:['O lingala, o kiswahili, o kikongo e o tshiluba são as quatro línguas nacionais.','Lingala, Swahili, Kikongo and Tshiluba are the four national languages.','Le lingala, le swahili, le kikongo et le tshiluba sont les quatre langues nationales.','Lingala, kiswahili, kikongo na tshiluba ezali nkota minei ya ekolo.'],
 er:['Não tem língua oficial: usa três línguas de trabalho.','It has no official language: it uses three working languages.',"Il n'a pas de langue officielle : il utilise trois langues de travail.",'Ezali na lokota ya leta te: esalelaka nkota misato ya mosala.'],
 et:['Desde 2020 tem cinco línguas de trabalho federais.','Since 2020 it has five federal working languages.','Depuis 2020, il a cinq langues de travail fédérales.','Banda 2020, ezali na nkota mitano ya mosala ya leta.'],
 ml:['Desde 2023, as 13 línguas nacionais são oficiais. O francês é língua de trabalho.','Since 2023, the 13 national languages are official. French is a working language.','Depuis 2023, les 13 langues nationales sont officielles. Le français est langue de travail.','Banda 2023, nkota 13 ya ekolo ezali nkota ya leta. Français ezali lokota ya mosala.'],
 mu:['O crioulo mauriciano é a língua mais falada.','Mauritian Creole is the most spoken language.','Le créole mauricien est la langue la plus parlée.','Créole mauricien nde lokota balobaka mingi.'],
 ne:['Desde 2025, o hauçá é a língua nacional. O francês e o inglês são línguas de trabalho.','Since 2025, Hausa is the national language. French and English are working languages.','Depuis 2025, le haoussa est la langue nationale. Le français et l\'anglais sont langues de travail.','Banda 2025, haoussa ezali lokota ya ekolo. Français na anglais ezali nkota ya mosala.'],
 za:['Tem 12 línguas oficiais, incluindo a língua gestual sul-africana.','It has 12 official languages, including South African Sign Language.','Elle a 12 langues officielles, dont la langue des signes sud-africaine.','Ezali na nkota 12 ya leta, ata lokota ya bilembo ya maboko.'],
 zw:['Tem 16 línguas oficiais: das mais faladas estão o shona e o ndebele.','It has 16 official languages: the most spoken include Shona and Ndebele.','Il a 16 langues officielles : les plus parlées sont le shona et le ndébélé.','Ezali na nkota 16 ya leta: oyo balobaka mingi ezali shona na ndébélé.']
},
ui: {
 off:['Línguas oficiais','Official languages','Langues officielles','Nkota ya leta'],
 work:['Línguas de trabalho','Working languages','Langues de travail','Nkota ya mosala'],
 also:['Também se fala','Also spoken','On parle aussi','Balobaka mpe'],
 mode:['Línguas','Languages','Langues','Nkota'],
 q:['{0}: qual destas línguas é oficial ou de trabalho?','{0}: which of these is an official or working language?','{0} : laquelle de ces langues est officielle ou de travail ?','{0}: lokota nini kati na oyo ezali ya leta to ya mosala?']
}
};
