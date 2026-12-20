# Escola Feliz: app para telemóvel e tablet

Este pacote tem duas versões da app:

| Pasta | O que é | Para quê |
|---|---|---|
| `app-instalavel/` | App web instalável (PWA) | Instalar no Android e no iPhone **sem loja**, em poucos minutos |
| `app-nativa/` | Projeto Android + iOS (Capacitor) | Gerar o **APK**, publicar na **Google Play** e na **App Store** |

As duas versões funcionam **sem internet** e em **português, inglês, francês e lingala**, com pacotes em 22 línguas africanas e as **83 línguas nacionais de África** no seletor (a língua escolhe-se no topo da app). As contas das crianças ficam guardadas no próprio telemóvel.

**Vídeos sem internet:** na app instalável, cada vídeo fica guardado depois de ser visto uma vez com internet. Na app nativa (APK), os vídeos já vêm todos dentro da app.

---

## 1. Caminho mais fácil: instalar sem loja (recomendado)

A app tem de estar num endereço **https**. A forma mais simples e gratuita:

1. No computador, abra **app.netlify.com/drop**.
2. Arraste para lá a pasta **`app-instalavel`**.
3. O Netlify dá-lhe um endereço, por exemplo `https://escola-feliz-123.netlify.app`. Pode mudar o nome nas definições.
4. Envie esse endereço para os telemóveis (por WhatsApp, SMS…).

**No Android (Chrome):**
- Abra o endereço. Aparece um aviso "Instala a Escola Feliz": toque em **Instalar**.
- Se o aviso não aparecer, toque no menu **⋮** e depois em **Instalar aplicação**.

**No iPhone ou iPad (Safari):**
- Abra o endereço **no Safari**.
- Toque em **Partilhar** (o quadrado com a seta) e depois em **Adicionar ao ecrã principal**.

A Escola Feliz fica no ecrã com o seu ícone e abre em ecrã inteiro. As páginas, os jogos, o mapa de África e as bandeiras funcionam logo sem internet.

> Também serve o GitHub Pages, o Cloudflare Pages ou o servidor da escola, desde que use **https**.

---

## 2. Gerar o APK para Android

### Opção A: sem programar (PWABuilder)
1. Faça primeiro o passo 1 para ter o endereço https.
2. Abra **pwabuilder.com**, cole o endereço e toque em **Start**.
3. Escolha **Android** e depois **Generate Package**.
4. Recebe um ZIP com o **APK** (para instalar diretamente) e o **AAB** (para a Google Play), já assinados. Guarde bem o ficheiro de assinatura (*signing key*): vai precisar dele para publicar atualizações.

### Opção B: com o Android Studio (projeto `app-nativa`)
Precisa de: Node.js 20 ou mais recente, Android Studio e JDK 21.
Os projetos Android e iPhone já trazem a versão mais recente do site (versão 1.1, com a página Exercícios).
```
cd app-nativa
npm install
npx cap sync
npx cap open android
```
No Android Studio: **Build → Build App Bundle(s) / APK(s) → Build APK(s)**.
O APK fica em `android/app/build/outputs/apk/debug/`. Para a Google Play use **Build → Generate Signed App Bundle**.

**Publicar na Google Play:** crie uma conta na Google Play Console (paga uma única vez) e carregue o ficheiro AAB. Como a app é para crianças, preencha a secção **Público-alvo e conteúdo** e indique a política de privacidade.

---

## 3. iPhone e iPad (App Store)

Precisa de um **Mac** com o **Xcode**.
```
cd app-nativa
npm install
npx cap sync
npx cap open ios
```
- No Xcode, escolha a sua equipa em **Signing & Capabilities** e toque em ▶ para instalar no seu iPhone ligado por cabo.
- Para publicar na **App Store** precisa de uma conta Apple Developer (paga todos os anos). Depois use **Product → Archive → Distribute App**.
- Sem Mac, use o caminho 1: no iPhone, a app web instalável é a forma mais simples.

---

## 4. Mudar o conteúdo ou atualizar a app

- **Textos, perguntas e jogos:** edite `index.html` (veja a tabela no `LEIA-ME.md`).
- **Países, factos e perguntas de África:** edite `africa-data.js` (cada texto tem português, inglês e francês).
- **Traduções do resto do site:** edite `site/tools/dict_src.py` e corra `python3 tools/build_dict.py` dentro da pasta `site`.
- **Gerar de novo a app a partir do site:** `python3 site/tools/make_app.py site app-instalavel app-instalavel/fonts app-instalavel/icons`.
- **App instalável:** depois de editar, abra `sw.js` e aumente o número da versão em `escola-feliz-v6` (para `v7`, `v8`…). Depois volte a carregar a pasta no Netlify. Os telemóveis recebem a atualização na abertura seguinte.
- **App nativa:** edite os ficheiros em `app-nativa/www/` e corra `npx cap sync`. Depois gere outra vez o APK ou o AAB e aumente o `versionCode` em `android/app/build.gradle`.

## 5. Sobre as línguas africanas

Na página **Traduzir** do site (dentro do Claude), professores e famílias traduzem o site para qualquer língua, e a tradução fica partilhada com todos. Na app instalada, as traduções ficam só no aparelho: use «Copiar ficheiro da língua» e guarde o texto como `lang/<código>.js` para a incluir na app.

A tradução para lingala e os pacotes de árabe, kiswahili, hauçá, iorubá, amárico, zulu, somali e malgaxe foram feitos com cuidado, mas devem ser revistos por um falante nativo (por exemplo, um professor) antes de publicar a app numa loja. As correções fazem-se em `site/tools/dict_ln.py` e `site/africa-data-ln.js`.

## 6. Dados técnicos

- Identificador da app: `ao.escolafeliz.app` (pode mudar em `capacitor.config.json` **antes** da primeira publicação).
- Android 7 ou mais recente, iOS 15 ou mais recente.
- Ícones: `app-instalavel/icons/` (PWA), `android/app/src/main/res/mipmap-*` e `ios/App/App/Assets.xcassets/AppIcon.appiconset`.
