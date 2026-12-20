# Instalar a Escola Feliz

## Windows
1. Abre `Escola-Feliz-Instalar-Windows.exe`.
2. Escolhe a língua e carrega em «Seguinte» até ao fim.
3. Fica um atalho «Escola Feliz» no ambiente de trabalho e no menu Iniciar.
   Não precisa de internet nem de permissões de administrador.
   Se o Windows mostrar «O Windows protegeu o seu PC», carrega em «Mais informações» → «Executar mesmo assim»
   (aparece porque o instalador não tem assinatura digital paga).
Para desinstalar: menu Iniciar → Escola Feliz → «Desinstalar Escola Feliz».

## Mac
1. Usa `Escola-Feliz-Mac-x64.zip` (Mac com processador Intel) ou `Escola-Feliz-Mac-arm64.zip` (Mac com chip M1, M2, M3 ou M4).
   Para saber: menu  → «Acerca deste Mac».
2. Faz duplo clique no ZIP e arrasta «Escola Feliz» para a pasta Aplicações.
3. Da primeira vez: clica com o botão direito em «Escola Feliz» → «Abrir» → «Abrir».
   Se o Mac disser que a app «está danificada» ou não a deixar abrir, vai a Definições do Sistema → Privacidade e Segurança → «Abrir mesmo assim».
   Isto acontece porque a app não tem assinatura da Apple (exige conta de programador Apple paga).

## Android
- **Mais simples:** abre o site no Chrome do telefone → menu ⋮ → «Instalar aplicação» (ou «Adicionar ao ecrã principal»).
  Fica como uma app e funciona sem internet.
- **Ficheiro APK:** o pacote traz `.github/workflows/construir-android.yml`. Põe a pasta num repositório GitHub,
  abre «Actions» → «Construir APK Android» → «Run workflow». Ao fim de uns minutos descarregas o APK.
  Também podes gerá-lo no Android Studio: abre `app-nativa/android` → Build → Build APK(s).

## iPhone e iPad
- Abre o site no **Safari** → botão Partilhar (quadrado com seta) → «Adicionar ao ecrã principal».
  Fica com ícone próprio, abre em ecrã inteiro e funciona sem internet.
- Uma app na App Store exige conta de programador Apple (99 USD por ano) e um Mac com Xcode:
  abre `app-nativa/ios/App/App.xcworkspace` no Xcode, escolhe a tua equipa e carrega em ▶.
