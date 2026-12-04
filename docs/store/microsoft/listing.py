# Microsoft Store listing for the Kamo desktop app, in the eight package languages.
# Plain text only (the Store rejects URLs and HTML in the description).

COMMON = {
    'ShortTitle': 'Kamo',
    'VoiceTitle': 'Kamo',
    'DevStudio': 'DSiqueira Studio',
    'CopyrightTrademarkInformation': '© 2026 Kamo contributors. MIT License.',
}

L = {}

L['en-us'] = dict(
    ShortDescription="A free screen recorder that edits for you: automatic zoom on every click, a smooth cursor and a framed, designed look. Captions made on your computer, MP4 up to 4K and GIF in 16:9, 1:1 and 9:16. No account, no watermark, no telemetry.",
    Description="""Hit record. It's already edited.

Kamo is a free screen recorder that zooms in on every click, smooths your cursor and frames it all like a designer did. Record the whole screen, a window or just a slice of it, use your app as usual, and when you stop, the video already has a camera that follows the action, a cursor that glides instead of jittering and a frame with a background, padding and rounded corners. Time spent editing: zero minutes.

If you want to touch it anyway, everything is editable. The zooms sit on a timeline: drag, stretch or delete them, and trim the start and the end. Your manual zooms are never overwritten, and the original video is never touched. Pick one of the ready-made wallpapers or drop your own image. The webcam goes in a bubble in any corner, shrinks while the camera zooms and comes back after, and in 9:16 it can be its own card.

Captions come in 12 styles and are transcribed on your computer. Fix a word on the timeline and the transcript follows. The transcription program ships inside the app; the speech model (Light, about 148 MB, or Accurate, about 488 MB) downloads once from Hugging Face, the first time you ask for captions.

One recording, every format: MP4 up to 4K at 60 fps, GIF and .srt captions, in 16:9, 1:1 and 9:16 at once. No watermark, no time limit.

Private by default, and not as a slogan. Recording, editing and exporting work offline, with no account. The app has no analytics and no telemetry, not even the "anonymized" kind. Kamo listens to the mouse to know where to zoom, never to the keyboard, and your projects are folders on your own disk.

Working with AI agents? Kamo has a local, read-only MCP server, so Claude Code or another MCP client can search your transcripts, read the click timeline and grab screenshots from your recordings. "Turn this recording into docs" becomes a one-line request.

Free and open source under the MIT license, with every feature. Kamo speaks eight languages: English, Português, Español, Deutsch, Français, 日本語, 한국어 and 简体中文.""",
    Features=[
        "Record the whole screen, a window or a selected area, with microphone, computer sound and webcam",
        "Automatic zoom on every click, with a spring camera that never jumps around",
        "A bigger, smoother cursor redrawn over the video, with a small ripple on each click",
        "Timeline editor: drag, stretch or delete zooms and trim the ends; the original video is never touched",
        "Webcam bubble in any corner, round, square or wide, or its own card in 9:16",
        "Captions in 12 styles, transcribed on your computer; burn them in or export an .srt",
        "Export MP4 up to 4K at 60 fps and GIF, in 16:9, 1:1 and 9:16 at once",
        "Eight ready-made wallpapers or your own image, with padding, rounded corners and shadow",
        "Start recording from the tray or the taskbar jump list, with a 3-2-1 countdown",
        "Works offline, with no account, no telemetry and no watermark",
        "Listens to the mouse only, never the keyboard",
        "Local MCP server, so AI agents can search and read your recordings",
        "Light and dark themes, in eight languages",
        "Free and open source (MIT), with every feature",
    ],
    Captions=[
        "Every click becomes a smooth zoom, already on the timeline.",
        "Screen, window or selection. Mic, computer sound and camera are one switch each.",
        "Select records just a slice of the screen, with exact pixel sizes.",
        "Captions transcribed on your computer, in 12 styles.",
        "A short tour on first launch, then you're recording.",
        "Dark theme included.",
    ],
    SearchTerms=["screen recorder", "screen recording", "auto zoom", "screencast", "video tutorial", "webcam recorder", "captions"],
)

L['pt-br'] = dict(
    ShortDescription="Um gravador de tela grátis que edita por você: zoom automático em cada clique, cursor suave e um enquadramento com cara de designer. Legendas feitas no seu computador, MP4 até 4K e GIF em 16:9, 1:1 e 9:16. Sem conta, sem marca d'água, sem telemetria.",
    Description="""Aperte gravar. Já sai editado.

O Kamo é um gravador de tela grátis que dá zoom em cada clique, suaviza o cursor e enquadra tudo como se um designer tivesse passado por ali. Grave a tela inteira, uma janela ou só um pedaço dela, use o seu app normalmente e, quando parar, o vídeo já vem com uma câmera que acompanha a ação, um cursor que desliza em vez de tremer e uma moldura com fundo, margem e cantos arredondados. Tempo gasto editando: zero minuto.

Se quiser mexer mesmo assim, tudo é editável. Os zooms ficam numa linha do tempo: arraste, estique ou apague, e corte o começo e o fim. Seus zooms manuais nunca são sobrescritos, e o vídeo original nunca é alterado. Escolha um dos fundos prontos ou solte a sua própria imagem. A webcam vai numa bolha em qualquer canto, encolhe enquanto a câmera dá zoom e volta depois, e no 9:16 pode virar um cartão próprio.

As legendas vêm em 12 estilos e são transcritas no seu computador. Corrija uma palavra na linha do tempo e a transcrição acompanha. O programa de transcrição já vem dentro do app; o modelo de voz (Leve, cerca de 148 MB, ou Precisa, cerca de 488 MB) é baixado uma vez só do Hugging Face, na primeira vez que você pede legendas.

Uma gravação, todos os formatos: MP4 até 4K a 60 fps, GIF e legendas .srt, em 16:9, 1:1 e 9:16 de uma vez. Sem marca d'água, sem limite de tempo.

Privado por padrão, e não como slogan. Gravar, editar e exportar funcionam offline, sem conta. O app não tem analytics nem telemetria, nem a tal "anonimizada". O Kamo escuta o mouse para saber onde dar zoom, nunca o teclado, e os seus projetos são pastas no seu próprio disco.

Trabalha com agentes de IA? O Kamo tem um servidor MCP local e somente leitura, então o Claude Code ou outro cliente MCP consegue buscar nas suas transcrições, ler a linha do tempo de cliques e pegar capturas das suas gravações. "Transforma essa gravação em documentação" vira um pedido de uma linha.

Grátis e de código aberto, sob a licença MIT, com todos os recursos. O Kamo fala oito idiomas: English, Português, Español, Deutsch, Français, 日本語, 한국어 e 简体中文.""",
    Features=[
        "Grave a tela inteira, uma janela ou uma área, com microfone, som do computador e webcam",
        "Zoom automático em cada clique, com uma câmera de mola que nunca fica pulando",
        "Um cursor maior e mais suave, redesenhado sobre o vídeo, com uma ondinha a cada clique",
        "Editor com linha do tempo: arraste, estique ou apague zooms e corte as pontas; o vídeo original nunca é alterado",
        "Bolha da webcam em qualquer canto, redonda, quadrada ou larga, ou um cartão próprio no 9:16",
        "Legendas em 12 estilos, transcritas no seu computador; grave no vídeo ou exporte um .srt",
        "Exporte MP4 até 4K a 60 fps e GIF, em 16:9, 1:1 e 9:16 de uma vez",
        "Oito fundos prontos ou a sua própria imagem, com margem, cantos arredondados e sombra",
        "Comece a gravar pela bandeja do sistema ou pela lista de atalhos da barra de tarefas, com contagem 3-2-1",
        "Funciona offline, sem conta, sem telemetria e sem marca d'água",
        "Escuta só o mouse, nunca o teclado",
        "Servidor MCP local, para agentes de IA buscarem e lerem suas gravações",
        "Temas claro e escuro, em oito idiomas",
        "Grátis e de código aberto (MIT), com todos os recursos",
    ],
    Captions=[
        "Cada clique vira um zoom suave, já na linha do tempo.",
        "Tela, janela ou seleção. Microfone, som do computador e câmera são um botão cada.",
        "O modo Selecionar grava só um pedaço da tela, com o tamanho exato em pixels.",
        "Legendas transcritas no seu computador, em 12 estilos.",
        "Um tour curtinho na primeira vez, e você já está gravando.",
        "Tema escuro incluso.",
    ],
    SearchTerms=["gravador de tela", "gravar tela", "zoom automático", "screencast", "tutorial em vídeo", "legendas", "gravador de webcam"],
)

L['es-es'] = dict(
    ShortDescription="Un grabador de pantalla gratis que edita por ti: zoom automático en cada clic, un cursor suave y un encuadre con aire de diseñador. Subtítulos hechos en tu equipo, MP4 hasta 4K y GIF en 16:9, 1:1 y 9:16. Sin cuenta, sin marca de agua, sin telemetría.",
    Description="""Dale a grabar. Ya está editado.

Kamo es un grabador de pantalla gratis que hace zoom en cada clic, suaviza tu cursor y lo encuadra todo como si lo hubiera hecho un diseñador. Graba la pantalla completa, una ventana o solo un trozo, usa tu app como siempre y, cuando pares, el vídeo ya tiene una cámara que sigue la acción, un cursor que se desliza en vez de temblar y un marco con fondo, margen y esquinas redondeadas. Tiempo dedicado a editar: cero minutos.

Si aun así quieres tocarlo, todo es editable. Los zooms están en una línea de tiempo: arrástralos, estíralos o bórralos, y recorta el principio y el final. Tus zooms manuales nunca se sobrescriben y el vídeo original nunca se toca. Elige uno de los fondos listos o suelta tu propia imagen. La webcam va en una burbuja en cualquier esquina, se encoge mientras la cámara hace zoom y vuelve después, y en 9:16 puede ir en su propia tarjeta.

Los subtítulos vienen en 12 estilos y se transcriben en tu equipo. Corrige una palabra en la línea de tiempo y la transcripción se actualiza. El programa de transcripción viene dentro de la app; el modelo de voz (Ligera, unos 148 MB, o Precisa, unos 488 MB) se descarga una sola vez desde Hugging Face, la primera vez que pides subtítulos.

Una grabación, todos los formatos: MP4 hasta 4K a 60 fps, GIF y subtítulos .srt, en 16:9, 1:1 y 9:16 a la vez. Sin marca de agua, sin límite de tiempo.

Privado por defecto, y no como eslogan. Grabar, editar y exportar funcionan sin conexión y sin cuenta. La app no tiene analíticas ni telemetría, ni siquiera de la "anonimizada". Kamo escucha el ratón para saber dónde hacer zoom, nunca el teclado, y tus proyectos son carpetas en tu propio disco.

¿Trabajas con agentes de IA? Kamo tiene un servidor MCP local y de solo lectura, así que Claude Code u otro cliente MCP puede buscar en tus transcripciones, leer la línea de tiempo de clics y tomar capturas de tus grabaciones. "Convierte esta grabación en documentación" pasa a ser una petición de una línea.

Gratis y de código abierto con licencia MIT, con todas las funciones. Kamo habla ocho idiomas: English, Português, Español, Deutsch, Français, 日本語, 한국어 y 简体中文.""",
    Features=[
        "Graba la pantalla completa, una ventana o un área, con micrófono, sonido del equipo y webcam",
        "Zoom automático en cada clic, con una cámara de resorte que nunca va dando saltos",
        "Un cursor más grande y suave, redibujado sobre el vídeo, con una pequeña onda en cada clic",
        "Editor con línea de tiempo: arrastra, estira o borra zooms y recorta los extremos; el vídeo original nunca se toca",
        "Burbuja de webcam en cualquier esquina, redonda, cuadrada o panorámica, o en su propia tarjeta en 9:16",
        "Subtítulos en 12 estilos, transcritos en tu equipo; incrústalos o exporta un .srt",
        "Exporta MP4 hasta 4K a 60 fps y GIF, en 16:9, 1:1 y 9:16 a la vez",
        "Ocho fondos listos o tu propia imagen, con margen, esquinas redondeadas y sombra",
        "Empieza a grabar desde la bandeja del sistema o la lista de accesos de la barra de tareas, con cuenta atrás 3-2-1",
        "Funciona sin conexión, sin cuenta, sin telemetría y sin marca de agua",
        "Solo escucha el ratón, nunca el teclado",
        "Servidor MCP local, para que los agentes de IA busquen y lean tus grabaciones",
        "Temas claro y oscuro, en ocho idiomas",
        "Gratis y de código abierto (MIT), con todas las funciones",
    ],
    Captions=[
        "Cada clic se convierte en un zoom suave, ya en la línea de tiempo.",
        "Pantalla, ventana o selección. Micrófono, sonido del equipo y cámara: un interruptor cada uno.",
        "Seleccionar graba solo un trozo de la pantalla, con el tamaño exacto en píxeles.",
        "Subtítulos transcritos en tu equipo, en 12 estilos.",
        "Un tour cortito la primera vez, y ya estás grabando.",
        "Tema oscuro incluido.",
    ],
    SearchTerms=["grabador de pantalla", "grabar pantalla", "zoom automático", "screencast", "videotutorial", "subtítulos", "grabar webcam"],
)

L['de-de'] = dict(
    ShortDescription="Ein kostenloser Bildschirmrekorder, der für dich schneidet: Auto-Zoom bei jedem Klick, ein flüssiger Cursor und ein Rahmen wie vom Designer. Untertitel direkt auf deinem Rechner, MP4 bis 4K und GIF in 16:9, 1:1 und 9:16. Kein Konto, kein Wasserzeichen, keine Telemetrie.",
    Description="""Einfach aufnehmen. Schon geschnitten.

Kamo ist ein kostenloser Bildschirmrekorder, der bei jedem Klick reinzoomt, deinen Cursor glättet und alles in Szene setzt, als hätte ein Designer drübergeschaut. Nimm den ganzen Bildschirm, ein Fenster oder nur einen Ausschnitt auf, benutz deine App wie immer, und wenn du stoppst, hat das Video schon eine Kamera, die der Aktion folgt, einen Cursor, der gleitet statt zu zittern, und einen Rahmen mit Hintergrund, Abstand und runden Ecken. Zeitaufwand fürs Schneiden: null Minuten.

Wenn du trotzdem Hand anlegen willst: Alles ist bearbeitbar. Die Zooms liegen auf einer Timeline. Zieh, streck oder lösch sie und trimm Anfang und Ende. Deine manuellen Zooms werden nie überschrieben, und das Originalvideo bleibt unangetastet. Nimm eines der fertigen Hintergrundbilder oder zieh dein eigenes Bild rein. Die Webcam sitzt als Bubble in jeder Ecke, schrumpft, während die Kamera zoomt, und kommt danach zurück. In 9:16 kann sie eine eigene Karte sein.

Untertitel gibt es in 12 Stilen, transkribiert auf deinem Rechner. Korrigier ein Wort in der Timeline, und das Transkript zieht mit. Das Transkriptionsprogramm steckt schon in der App; das Sprachmodell (Leicht, etwa 148 MB, oder Genau, etwa 488 MB) wird einmal von Hugging Face geladen, wenn du zum ersten Mal Untertitel willst.

Eine Aufnahme, alle Formate: MP4 bis 4K mit 60 fps, GIF und .srt-Untertitel, in 16:9, 1:1 und 9:16 auf einmal. Kein Wasserzeichen, kein Zeitlimit.

Privat ab Werk, und zwar nicht als Slogan. Aufnehmen, Bearbeiten und Exportieren klappen offline, ganz ohne Konto. Die App hat keine Analytics und keine Telemetrie, nicht mal "anonymisiert". Kamo hört auf die Maus, um zu wissen, wo gezoomt wird, nie auf die Tastatur, und deine Projekte sind Ordner auf deiner eigenen Festplatte.

Du arbeitest mit KI-Agenten? Kamo hat einen lokalen MCP-Server, der nur lesen kann. Claude Code oder ein anderer MCP-Client kann deine Transkripte durchsuchen, die Klick-Timeline lesen und Screenshots aus deinen Aufnahmen holen. "Mach aus dieser Aufnahme eine Doku" wird zur Bitte in einer Zeile.

Kostenlos und Open Source unter der MIT-Lizenz, mit allen Funktionen. Kamo spricht acht Sprachen: English, Português, Español, Deutsch, Français, 日本語, 한국어 und 简体中文.""",
    Features=[
        "Nimm den ganzen Bildschirm, ein Fenster oder einen Ausschnitt auf, mit Mikro, Systemaudio und Webcam",
        "Automatischer Zoom bei jedem Klick, mit einer Feder-Kamera, die nie springt",
        "Ein größerer, flüssigerer Cursor, neu über das Video gezeichnet, mit einer kleinen Welle bei jedem Klick",
        "Timeline-Editor: Zooms ziehen, strecken oder löschen und die Enden trimmen; das Originalvideo bleibt unangetastet",
        "Webcam-Bubble in jeder Ecke, rund, quadratisch oder breit, oder als eigene Karte in 9:16",
        "Untertitel in 12 Stilen, transkribiert auf deinem Rechner; eingebrannt oder als .srt",
        "Export als MP4 bis 4K mit 60 fps und als GIF, in 16:9, 1:1 und 9:16 auf einmal",
        "Acht fertige Hintergrundbilder oder dein eigenes Bild, mit Abstand, runden Ecken und Schatten",
        "Aufnahme direkt aus dem Infobereich oder der Sprungliste der Taskleiste starten, mit 3-2-1-Countdown",
        "Funktioniert offline, ohne Konto, ohne Telemetrie und ohne Wasserzeichen",
        "Hört nur auf die Maus, nie auf die Tastatur",
        "Lokaler MCP-Server, damit KI-Agenten deine Aufnahmen durchsuchen und lesen können",
        "Helles und dunkles Design, in acht Sprachen",
        "Kostenlos und Open Source (MIT), mit allen Funktionen",
    ],
    Captions=[
        "Jeder Klick wird zum weichen Zoom, schon in der Timeline.",
        "Bildschirm, Fenster oder Ausschnitt. Mikro, Systemaudio und Kamera sind je ein Schalter.",
        "Bereich nimmt nur einen Teil des Bildschirms auf, auf den Pixel genau.",
        "Untertitel, transkribiert auf deinem Rechner, in 12 Stilen.",
        "Eine kurze Tour beim ersten Start, dann nimmst du schon auf.",
        "Dunkles Design inklusive.",
    ],
    SearchTerms=["Bildschirmrekorder", "Bildschirmaufnahme", "Auto-Zoom", "Screencast", "Videotutorial", "Untertitel", "Webcam-Aufnahme"],
)

L['fr-fr'] = dict(
    ShortDescription="Un enregistreur d'écran gratuit qui monte pour vous : zoom automatique sur chaque clic, curseur fluide et cadrage digne d'un designer. Sous-titres créés sur votre ordinateur, MP4 jusqu'en 4K et GIF en 16:9, 1:1 et 9:16. Sans compte, sans filigrane, sans télémétrie.",
    Description="""Appuyez sur REC. C'est déjà monté.

Kamo est un enregistreur d'écran gratuit qui zoome sur chaque clic, adoucit votre curseur et cadre le tout comme l'aurait fait un designer. Enregistrez l'écran entier, une fenêtre ou juste une partie, utilisez votre appli normalement et, quand vous arrêtez, la vidéo a déjà une caméra qui suit l'action, un curseur qui glisse au lieu de trembler et un cadre avec un fond, des marges et des coins arrondis. Temps passé au montage : zéro minute.

Si vous voulez quand même y toucher, tout est modifiable. Les zooms sont sur une timeline : déplacez-les, étirez-les ou supprimez-les, et coupez le début et la fin. Vos zooms manuels ne sont jamais écrasés, et la vidéo d'origine n'est jamais modifiée. Choisissez un des fonds prêts à l'emploi ou déposez votre propre image. La webcam se place dans une bulle dans n'importe quel coin, rétrécit pendant que la caméra zoome et revient ensuite, et en 9:16 elle peut avoir sa propre carte.

Les sous-titres existent en 12 styles et sont transcrits sur votre ordinateur. Corrigez un mot sur la timeline et la transcription suit. Le programme de transcription est intégré à l'appli ; le modèle vocal (Léger, environ 148 Mo, ou Précis, environ 488 Mo) se télécharge une seule fois depuis Hugging Face, la première fois que vous demandez des sous-titres.

Un enregistrement, tous les formats : MP4 jusqu'en 4K à 60 i/s, GIF et sous-titres .srt, en 16:9, 1:1 et 9:16 d'un coup. Sans filigrane, sans limite de durée.

Privé par défaut, et pas comme slogan. Enregistrer, monter et exporter fonctionnent hors ligne, sans compte. L'appli n'a ni outil d'analyse ni télémétrie, même pas « anonymisée ». Kamo écoute la souris pour savoir où zoomer, jamais le clavier, et vos projets sont des dossiers sur votre propre disque.

Vous travaillez avec des agents IA ? Kamo a un serveur MCP local, en lecture seule : Claude Code ou un autre client MCP peut chercher dans vos transcriptions, lire la timeline des clics et récupérer des captures de vos enregistrements. « Transforme cet enregistrement en doc » devient une demande d'une ligne.

Gratuit et open source sous licence MIT, toutes fonctionnalités comprises. Kamo parle huit langues : English, Português, Español, Deutsch, Français, 日本語, 한국어 et 简体中文.""",
    Features=[
        "Enregistrez l'écran entier, une fenêtre ou une zone, avec micro, son de l'ordinateur et webcam",
        "Zoom automatique sur chaque clic, avec une caméra à ressort qui ne saute jamais",
        "Un curseur plus grand et plus fluide, redessiné sur la vidéo, avec une petite onde à chaque clic",
        "Éditeur avec timeline : déplacez, étirez ou supprimez les zooms et coupez les extrémités ; la vidéo d'origine n'est jamais modifiée",
        "Bulle webcam dans n'importe quel coin, ronde, carrée ou large, ou sa propre carte en 9:16",
        "Sous-titres en 12 styles, transcrits sur votre ordinateur ; incrustés ou exportés en .srt",
        "Export MP4 jusqu'en 4K à 60 i/s et GIF, en 16:9, 1:1 et 9:16 d'un coup",
        "Huit fonds prêts à l'emploi ou votre propre image, avec marges, coins arrondis et ombre",
        "Lancez un enregistrement depuis la zone de notification ou la liste de raccourcis de la barre des tâches, avec un décompte 3-2-1",
        "Fonctionne hors ligne, sans compte, sans télémétrie et sans filigrane",
        "N'écoute que la souris, jamais le clavier",
        "Serveur MCP local, pour que les agents IA cherchent et lisent vos enregistrements",
        "Thèmes clair et sombre, en huit langues",
        "Gratuit et open source (MIT), toutes fonctionnalités comprises",
    ],
    Captions=[
        "Chaque clic devient un zoom fluide, déjà sur la timeline.",
        "Écran, fenêtre ou sélection. Micro, son de l'ordinateur et caméra : un bouton chacun.",
        "Le mode Sélection n'enregistre qu'une partie de l'écran, au pixel près.",
        "Sous-titres transcrits sur votre ordinateur, en 12 styles.",
        "Une courte visite au premier lancement, et vous enregistrez déjà.",
        "Thème sombre inclus.",
    ],
    SearchTerms=["enregistreur d'écran", "enregistrer l'écran", "zoom automatique", "screencast", "tutoriel vidéo", "sous-titres", "enregistrer webcam"],
)

L['ja-jp'] = dict(
    ShortDescription="編集までやってくれる無料の画面録画ソフト。クリックごとの自動ズーム、なめらかなカーソル、デザイナーが整えたような画面構成。字幕はパソコン上で作成、最大 4K の MP4 と GIF を 16:9・1:1・9:16 で。アカウント不要、透かしなし、テレメトリなし。",
    Description="""録画ボタンを押す。もう編集済み。

Kamo は、クリックするたびにズームし、カーソルをなめらかにして、デザイナーが仕上げたような画面に整えてくれる無料の画面録画ソフトです。画面全体、ウィンドウ、または一部だけを録画して、いつもどおりアプリを使うだけ。停止した時点で、動きを追いかけるカメラ、震えずにすべるカーソル、背景・余白・角丸のついたフレームがもう入っています。編集にかけた時間は、ゼロ分。

それでも手を入れたいなら、すべて編集できます。ズームはタイムライン上にあり、ドラッグ、伸縮、削除、そして前後のカットも自由。手動で設定したズームは上書きされず、元の動画にも一切手を加えません。用意された壁紙から選ぶことも、自分の画像をドロップすることもできます。Web カメラは四隅のどこにでも置けるバブルに。カメラがズームしている間は小さくなり、終わると元に戻ります。9:16 では独立したカードにもできます。

字幕は 12 種類のスタイルで、文字起こしはあなたのパソコン上で行います。タイムラインで単語を直せば、文字起こしも追従します。文字起こしのプログラムはアプリに内蔵。音声モデル（ライト 約 148 MB、高精度 約 488 MB）は、初めて字幕を頼んだときに Hugging Face から一度だけダウンロードされます。

ひとつの録画から、すべての形式を。最大 4K・60 fps の MP4、GIF、.srt 字幕を、16:9、1:1、9:16 で一度に書き出せます。透かしなし、時間制限なし。

プライバシーは標準装備。スローガンではありません。録画、編集、書き出しはオフラインで、アカウントなしで使えます。アプリにはアナリティクスもテレメトリもなく、「匿名化」すらしていません。Kamo がズーム位置を知るために見るのはマウスだけで、キーボードは見ません。プロジェクトはあなたのディスク上のフォルダーです。

AI エージェントを使っていますか？Kamo には読み取り専用のローカル MCP サーバーがあり、Claude Code などの MCP クライアントが文字起こしを検索し、クリックのタイムラインを読み、録画からスクリーンショットを取得できます。「この録画をドキュメントにして」と一行頼むだけです。

MIT ライセンスのオープンソースで、全機能が無料。Kamo は 8 つの言語に対応しています：English、Português、Español、Deutsch、Français、日本語、한국어、简体中文。""",
    Features=[
        "画面全体、ウィンドウ、選択範囲を、マイク・パソコンの音・Web カメラと一緒に録画",
        "クリックごとに自動ズーム。スプリングのカメラで画面が跳ねません",
        "大きくなめらかなカーソルを動画の上に描き直し、クリックごとに小さな波紋",
        "タイムライン編集：ズームのドラッグ・伸縮・削除、前後のカット。元の動画には一切手を加えません",
        "Web カメラのバブルを四隅に。丸・四角・横長、9:16 では独立したカードにも",
        "12 種類のスタイルの字幕をパソコン上で文字起こし。焼き込みも .srt 書き出しも",
        "最大 4K・60 fps の MP4 と GIF を、16:9・1:1・9:16 で一度に書き出し",
        "8 種類の壁紙または自分の画像に、余白・角丸・影を設定",
        "通知領域やタスクバーのジャンプリストから録画開始。3-2-1 のカウントダウンつき",
        "オフラインで動作。アカウント、テレメトリ、透かしなし",
        "見るのはマウスだけ。キーボードは見ません",
        "ローカル MCP サーバーで、AI エージェントが録画を検索・読み取り",
        "ライトとダークのテーマ、8 言語に対応",
        "無料のオープンソース（MIT）、全機能込み",
    ],
    Captions=[
        "クリックはなめらかなズームに。タイムラインにもう入っています。",
        "画面、ウィンドウ、選択範囲。マイク、パソコンの音、カメラはそれぞれワンクリック。",
        "「選択」モードなら画面の一部だけを、ピクセル単位で録画。",
        "パソコン上で文字起こしした字幕を、12 種類のスタイルで。",
        "初回は短いツアーのあと、すぐに録画できます。",
        "ダークテーマもあります。",
    ],
    SearchTerms=["画面録画", "録画ソフト", "自動ズーム", "スクリーンキャスト", "動画チュートリアル", "字幕", "ウェブカメラ録画"],
)

L['ko-kr'] = dict(
    ShortDescription="편집까지 해 주는 무료 화면 녹화 프로그램. 클릭마다 자동 줌, 부드러운 커서, 디자이너가 손본 듯한 화면 구성. 자막은 내 컴퓨터에서 만들고, 최대 4K MP4와 GIF를 16:9, 1:1, 9:16으로. 계정도, 워터마크도, 텔레메트리도 없어요.",
    Description="""녹화 버튼만 누르면 편집은 끝.

Kamo는 클릭할 때마다 확대하고, 커서를 부드럽게 다듬고, 디자이너가 손본 것처럼 화면을 잡아 주는 무료 화면 녹화 프로그램이에요. 전체 화면, 창 하나, 또는 화면 일부만 녹화하고 평소처럼 앱을 쓰세요. 멈추는 순간 영상에는 이미 동작을 따라가는 카메라, 떨리지 않고 미끄러지는 커서, 배경과 여백과 둥근 모서리를 갖춘 프레임이 들어가 있어요. 편집에 쓴 시간은 0분.

그래도 손대고 싶다면 전부 편집할 수 있어요. 줌은 타임라인에 있어요. 끌고, 늘리고, 지우고, 앞뒤를 잘라내세요. 직접 넣은 줌은 절대 덮어쓰지 않고, 원본 영상도 그대로 남아요. 준비된 배경 중에서 고르거나 내 이미지를 끌어다 놓으세요. 웹캠은 아무 모서리에나 버블로 들어가고, 카메라가 줌할 땐 작아졌다가 끝나면 돌아와요. 9:16에선 따로 카드로 뺄 수도 있어요.

자막은 12가지 스타일이고, 내 컴퓨터에서 받아써요. 타임라인에서 단어 하나 고치면 스크립트도 같이 바뀌어요. 받아쓰기 프로그램은 앱에 들어 있고, 음성 모델(가벼움 약 148MB, 정확함 약 488MB)은 처음 자막을 만들 때 Hugging Face에서 한 번만 받아요.

녹화 하나로 모든 포맷을. 최대 4K 60fps MP4, GIF, .srt 자막을 16:9, 1:1, 9:16으로 한 번에 내보내요. 워터마크도, 시간 제한도 없어요.

기본이 프라이버시예요. 슬로건이 아니라요. 녹화, 편집, 내보내기는 계정 없이 오프라인으로 돼요. 앱에는 분석 도구도 텔레메트리도 없어요. '익명화'된 것조차요. Kamo는 어디를 줌할지 알려고 마우스만 보고 키보드는 절대 안 봐요. 프로젝트는 내 디스크에 있는 폴더예요.

AI 에이전트와 일하나요? Kamo에는 읽기 전용 로컬 MCP 서버가 있어서 Claude Code나 다른 MCP 클라이언트가 스크립트를 검색하고, 클릭 타임라인을 읽고, 녹화에서 스크린샷을 가져올 수 있어요. "이 녹화로 문서 만들어 줘" 한 줄이면 돼요.

MIT 라이선스의 무료 오픈 소스이고, 모든 기능이 들어 있어요. Kamo는 8개 언어를 지원해요: English, Português, Español, Deutsch, Français, 日本語, 한국어, 简体中文.""",
    Features=[
        "전체 화면, 창, 선택 영역을 마이크, 컴퓨터 소리, 웹캠과 함께 녹화",
        "클릭마다 자동 줌, 튀지 않는 스프링 카메라",
        "영상 위에 다시 그린 더 크고 부드러운 커서, 클릭마다 작은 물결",
        "타임라인 편집: 줌을 끌고, 늘리고, 지우고, 앞뒤 자르기. 원본 영상은 그대로",
        "아무 모서리에나 웹캠 버블. 원형, 사각형, 와이드, 9:16에선 따로 카드로",
        "12가지 스타일 자막을 내 컴퓨터에서 받아쓰기. 영상에 입히거나 .srt로 내보내기",
        "최대 4K 60fps MP4와 GIF를 16:9, 1:1, 9:16으로 한 번에",
        "기본 배경 8종 또는 내 이미지, 여백, 둥근 모서리, 그림자까지",
        "트레이나 작업 표시줄 점프 목록에서 바로 녹화 시작, 3-2-1 카운트다운",
        "오프라인 작동. 계정, 텔레메트리, 워터마크 없음",
        "마우스만 보고 키보드는 절대 안 봐요",
        "로컬 MCP 서버로 AI 에이전트가 녹화를 검색하고 읽기",
        "라이트와 다크 테마, 8개 언어",
        "무료 오픈 소스(MIT), 모든 기능 포함",
    ],
    Captions=[
        "클릭마다 부드러운 줌이 이미 타임라인에 들어가 있어요.",
        "화면, 창, 선택 영역. 마이크, 컴퓨터 소리, 카메라는 각각 버튼 하나.",
        "선택 모드로 화면 일부만 픽셀 단위로 정확하게 녹화.",
        "내 컴퓨터에서 받아쓴 자막, 12가지 스타일.",
        "처음 실행하면 짧은 둘러보기, 그다음 바로 녹화.",
        "다크 테마도 있어요.",
    ],
    SearchTerms=["화면 녹화", "녹화 프로그램", "자동 줌", "스크린캐스트", "튜토리얼 영상", "자막", "웹캠 녹화"],
)

L['zh-cn'] = dict(
    ShortDescription="一款替你剪辑的免费录屏软件：每次点击自动放大，光标顺滑，画面框得像设计师调过。字幕在你的电脑上生成，MP4 最高 4K，还有 GIF，16:9、1:1、9:16 一次导出。无需账号，无水印，无遥测。",
    Description="""点下录制。已经剪好了。

Kamo 是一款免费录屏软件：每次点击都会自动放大，光标顺滑移动，画面框得像设计师亲手调过。录制整个屏幕、单个窗口或其中一块区域，照常使用你的应用；停止录制时，视频里已经有跟随操作的镜头、平滑滑动而不抖动的光标，以及带背景、边距和圆角的画框。花在剪辑上的时间：零分钟。

如果还想自己动手，一切都可以编辑。缩放都在时间轴上：拖动、拉伸或删除，再剪掉首尾。你手动设置的缩放永远不会被覆盖，原始视频也永远不会被改动。可以从现成的壁纸里挑一张，也可以拖入自己的图片。摄像头以气泡形式放在任意角落，镜头放大时它会缩小，之后再恢复；在 9:16 中还可以变成单独的卡片。

字幕有 12 种样式，在你的电脑上本地转录。在时间轴上改一个词，转录文本也会跟着更新。转录程序内置在应用中；语音模型（轻量版约 148 MB，精准版约 488 MB）只在你第一次生成字幕时从 Hugging Face 下载一次。请注意：目前在中国大陆可能无法访问 Hugging Face，因此暂时无法下载转录模型；录制、编辑和导出不受影响。

一次录制，全部画幅：MP4 最高 4K 60 fps，还有 GIF 和 .srt 字幕，16:9、1:1、9:16 一次全部导出。无水印，无时长限制。

默认保护隐私，这不是口号。录制、编辑和导出都能离线完成，不用任何账号。应用里没有任何数据分析和遥测，连“匿名化”的都没有。Kamo 只通过鼠标判断在哪里放大，从不看键盘；你的项目就是你磁盘上的文件夹。

在用 AI 智能体？Kamo 自带只读的本地 MCP 服务器，Claude Code 或其他 MCP 客户端可以搜索你的转录文本、读取点击时间线，并从录制中获取截图。“把这段录制整理成文档”只需要一句话。

基于 MIT 许可证免费开源，所有功能都在。Kamo 支持 8 种语言：English、Português、Español、Deutsch、Français、日本語、한국어 和简体中文。""",
    Features=[
        "录制整个屏幕、单个窗口或选区，可同时录入麦克风、电脑声音和摄像头",
        "每次点击自动放大，弹簧镜头不会乱跳",
        "在视频上重新绘制更大、更顺滑的光标，每次点击都有一圈小涟漪",
        "时间轴编辑：拖动、拉伸或删除缩放，剪掉首尾；原始视频永不改动",
        "摄像头气泡可放在任意角落，圆形、方形或宽屏，9:16 中还可做成单独卡片",
        "12 种字幕样式，在你的电脑上转录；可烧录进视频或导出 .srt",
        "导出最高 4K 60 fps 的 MP4 和 GIF，16:9、1:1、9:16 一次完成",
        "8 款现成壁纸或你自己的图片，可调边距、圆角和阴影",
        "从系统托盘或任务栏跳转列表直接开始录制，带 3-2-1 倒计时",
        "离线可用，无需账号，无遥测，无水印",
        "只看鼠标，从不看键盘",
        "本地 MCP 服务器，让 AI 智能体搜索和读取你的录制",
        "浅色和深色主题，支持 8 种语言",
        "免费开源（MIT），所有功能都在",
    ],
    Captions=[
        "每次点击都变成顺滑的缩放，已经放在时间轴上。",
        "屏幕、窗口或选区。麦克风、电脑声音和摄像头，各一个开关。",
        "选择模式只录屏幕的一部分，尺寸精确到像素。",
        "在你的电脑上转录的字幕，12 种样式。",
        "首次启动有一段简短引导，然后就能开始录制。",
        "也有深色主题。",
    ],
    SearchTerms=["录屏", "录屏软件", "屏幕录制", "自动缩放", "视频教程", "字幕", "摄像头录制"],
)

SHOTS = ['01-editor.png', '02-home.png', '03-select.png', '04-captions.png', '05-welcome.png', '06-dark.png']
