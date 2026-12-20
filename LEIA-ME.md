# Escola Feliz — código-fonte

Site educativo para crianças dos 5 aos 12 anos, em **português, inglês, francês e lingala**, com pacotes em 22 línguas africanas, as 83 línguas nacionais de África no seletor e uma página **Traduzir** para as completar. Tem contas, línguas, higiene, respeito aos pais, trabalho de casa, horário, **cultura geral de África** (54 países com mapa, bandeiras e as línguas de cada país, natureza, história e culturas), vídeos animados nas quatro línguas e contas de criança com progresso guardado.

## Conteúdo

```
site/
  index.html        o site (HTML, CSS e JavaScript)
  i18n-boot.js      escolhe a língua e carrega o pacote dessa língua
  i18n-keys.js      todas as frases do site, para a página Traduzir
  lang/*.js         pacotes de 22 línguas africanas (8 com as 172 frases principais, 14 com as 46 frases essenciais)
  i18n.js           o sistema de línguas (deteta a língua do aparelho e traduz a página)
  i18n-dict.js      as traduções em inglês, francês e lingala (gerado por tools/build_dict.py)
  africa-data.js    países, capitais, factos e perguntas de África nas 3 línguas
  africa-data-ln.js a secção África em lingala
  africa-langs.js   as línguas oficiais e faladas de cada um dos 54 países
  africa-map.js     o mapa de África (Natural Earth, domínio público)
  flags/*.svg       as 54 bandeiras (flag-icons, licença MIT)
  media/*.mp4       os vídeos: contas.mp4 (português), contas-en.mp4, contas-fr.mp4…
  media/*.jpg       as capas dos vídeos
  tools/            dict_src.py (traduções), build_dict.py, make_app.py (gera a app)
animacoes/
  anim.html         o motor que desenha as animações (SVG + JavaScript)
  render.py         gera os vídeos MP4 e a música
  still.py          tira fotografias de teste das animações
  package.json      as fontes necessárias para as animações
```

## Abrir o site no computador

1. Abra a pasta `site`.
2. Faça duplo clique em `index.html`. Se os vídeos não tocarem, sirva a pasta com um pequeno servidor:
   `python3 -m http.server 8000` (dentro da pasta `site`) e abra `http://localhost:8000`.

## Publicar na internet

Qualquer alojamento de sites estáticos serve: GitHub Pages, Netlify, Cloudflare Pages ou o servidor da escola. Basta carregar a pasta `site` tal como está, com o `index.html` e a pasta `media`.

## Onde ficam as contas das crianças

- **Dentro do Claude**, o site usa a base de dados privada do Claude. As contas acompanham a pessoa em qualquer aparelho onde tenha sessão iniciada.
- **Fora do Claude** (no seu computador ou num alojamento próprio), essa base de dados não existe. O site passa a guardar as contas no `localStorage` do navegador, ou seja, só nesse aparelho e nesse navegador.
- Para guardar as contas num servidor seu (Firebase, Supabase ou outra API), altere as funções `persist()` e `openWho()` no `index.html`. São as únicas que falam com a base de dados.

## Mudar o conteúdo

No `index.html`, dentro da última etiqueta `<script>`, procure:

| O que mudar | Procure por |
|---|---|
| Perguntas de línguas | `const LQ=` |
| Problemas com histórias | `const STORIES=` |
| Frases para ordenar | `const SENT=` |
| Cartões de palavras | `const FC=` |
| Situações sobre os pais | `quiz($('parQuiz')` |
| Perguntas de higiene | `quiz($('hygQuiz')` |
| Rotina de exemplo | `const ROT0=` |
| Medalhas | `const MEDALS=` |
| Frases do dia | `const QUOTES=` |
| Países, capitais e factos de África | ficheiro `africa-data.js` |
| Traduções em inglês e francês | `tools/dict_src.py`, depois `python3 tools/build_dict.py` |
| Traduções em lingala | `tools/dict_ln.py` e `africa-data-ln.js`, depois `python3 tools/build_dict.py` |
| Línguas de cada país | ficheiro `africa-langs.js` |
| Pacotes de línguas africanas | `tools/packs.py`, depois `python3 tools/build_packs.py` |
| Traduções das 79 línguas africanas (uma frase por linha, pela ordem de `CORE`) | `tools/tr/<código>.txt`, depois `python3 tools/build_packs.py` |
| Nomes das línguas novas e língua de recurso | `tools/new_langs.py` |
| Menu (Exercícios, Traduzir, Aprender, Crescer, Descobrir, Mais) em cada língua | `tools/tr_menu.py` |
| Uma língua nova | página **Traduzir** do site; depois «Copiar ficheiro da língua», guardar como `lang/<código>.js` e juntar o código a `tools/packs.py` |
| Gramática em inglês e francês (jogo de línguas) | `const GR=` |
| Exercícios por classe (Iniciação à 6.ª): perguntas de conhecimento, palavras de Língua Portuguesa, províncias, problemas | `classes-data.js` |
| Tipos de exercício por classe (classe mínima e máxima de cada tipo) | `index.html`, procura `const TYPES=` |
| Meses, formas e contrários dos Exercícios | `const MONTHS=`, `const SHAPES=`, `const OPP=` |

## Gerar os vídeos outra vez

Precisa de Python 3, Node.js e ffmpeg.

```
cd animacoes
npm install
pip install playwright numpy
python -m playwright install chromium
mkdir out
python render.py contas      # português; ou: maos, dentes, magicas, cores, dia
python render.py contas en   # inglês (en), francês (fr) ou lingala (ln)
```

Os vídeos ficam em `animacoes/out/`. Copie-os para `site/media/`.

### Voz dos vídeos

A narração é feita com o Kokoro, um modelo de voz livre (português, inglês e francês; o lingala usa a pronúncia do kiswahili):

```
pip install kokoro-onnx soundfile
# descarregue kokoro-v1.0.onnx e voices-v1.0.bin de github.com/thewh1teagle/kokoro-onnx (releases)
python narrate.py contas pt     # vídeo e língua: pt, en, fr ou ln
```

O texto dito está em `narrate.py` (função `cues` e lista `SAY`). Para usar uma voz gravada por uma pessoa, troque o áudio com o ffmpeg.

- Os textos de cada vídeo estão no `anim.html`: procure `caps=`, `STEPS=`, `DT=`, `MW=`, `CL=` e `DAY=`. As traduções dos vídeos estão em `const TR=`.
- Para ver uma imagem de teste sem gerar o vídeo: `python still.py contas:5 maos:12`.
- Os ficheiros `render.py` e `still.py` usam o caminho `/home/claude/media/anim.html`. Mude-o para a pasta onde guardou os ficheiros.

## Créditos

- Mapa: Natural Earth, domínio público (via o pacote `world-atlas`).
- Bandeiras: `flag-icons`, licença MIT.
- Fontes: Baloo 2 e Nunito, SIL Open Font License.

## Tecnologias

- HTML, CSS e JavaScript puros, sem bibliotecas.
- Fontes Baloo 2 e Nunito (Google Fonts).
- Animações em SVG, gravadas com Playwright (Chromium) e codificadas com ffmpeg (H.264 + AAC).
- Música sintetizada com NumPy.
