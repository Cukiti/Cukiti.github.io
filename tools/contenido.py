"""Todo el texto de la web. Editar aquí y volver a ejecutar `python tools/construir.py`.

Los textos legales usan HTML sencillo. {CORREO} se sustituye por el correo de contacto.
"""

# --- Datos del estudio -------------------------------------------------------

ESTUDIO = "STARVING GAMES"
# Pon aquí el correo real antes de publicar (Google Play exige un contacto visible).
CORREO = "developercukiti@gmail.com"
# Cuenta de desarrollador y web, para enlaces de tienda.
ACTUALIZADO = {"es": "30 de octubre de 2026", "en": "October 30, 2026"}

LEMA = {"es": "Hambre de jugar", "en": "Hungry for play"}
DESCRIPCION = {
    "es": "STARVING GAMES es un estudio independiente con hambre de jugar. Creamos juegos en pixel art "
          "pensados para el móvil y para Steam: partidas rápidas, controles precisos y ese sabor arcade "
          "que te hace decir «una más». Cada píxel está colocado a mano y cada juego está hecho para devorarse.",
    "en": "STARVING GAMES is an indie studio that's hungry for play. We craft pixel-art games for mobile "
          "and Steam: quick sessions, tight controls and that arcade flavor that keeps you saying "
          "\"one more run\". Every pixel is placed by hand, and every game is made to be devoured.",
}

# --- Juegos ------------------------------------------------------------------
# estado: "disponible", "prueba" (prueba cerrada), "desarrollo" o "concepto".
# tiendas: nombre -> URL (None = todavía no hay ficha en esa tienda).
# imagenes: rutas dentro de fuentes/juegos/<slug>/ ; {lang} se cambia por es/en.

JUEGOS = [
    {
        "slug": "dyeflow",
        "nombre": "Dyeflow",
        "estado": "desarrollo",
        "tiendas": {"Google Play": None},
        "formato": {"es": "Móvil · horizontal · un jugador", "en": "Mobile · landscape · single player"},
        "genero": {"es": "Puzle de arena y líquidos", "en": "Sand & liquid puzzle"},
        "corto": {
            "es": "Excava canales en la arena y guía los líquidos de colores hasta sus vasos. Por el camino se mezclan.",
            "en": "Dig channels through the sand and guide colored liquids to their jars. They mix along the way.",
        },
        "largo": {
            "es": [
                "Dibuja túneles con el dedo y deja que la gravedad haga el resto: el rojo y el azul se juntan en morado, "
                "el amarillo y el azul en verde, y el barro lo estropea todo. Cada vaso pide su color.",
                "22 niveles con compuertas, desagües y charcas escondidas, un modo sin fin con oleadas y un reto del día "
                "con el mismo mapa para todo el mundo.",
                "Será gratis. Los anuncios son siempre opcionales: solo ves uno si quieres una pista o una vida extra. "
                "Nunca entre niveles.",
            ],
            "en": [
                "Draw tunnels with your finger and let gravity do the rest: red and blue blend into purple, yellow and "
                "blue into green, and mud ruins everything. Every jar wants its own color.",
                "22 levels with gates, drains and hidden pools, an endless mode with waves and a daily challenge with "
                "the same map for everyone.",
                "It will be free. Ads are always optional: you only watch one if you want a hint or an extra life. "
                "Never between levels.",
            ],
        },
        "imagenes": ["{lang}_2.png", "{lang}_3.png", "{lang}_4.png", "{lang}_1.png"],
        "vertical": False,
        "privacidad": True,
    },
    {
        "slug": "lumbra",
        "nombre": "Lumbra",
        "estado": "desarrollo",
        "tiendas": {"Google Play": None},
        "formato": {"es": "Móvil · vertical · un jugador", "en": "Mobile · portrait · single player"},
        "genero": {"es": "Puzle de sombras", "en": "Shadow puzzle"},
        "corto": {
            "es": "Mueve el farol y las piezas hasta que la sombra dibuje la silueta que buscas.",
            "en": "Move the lantern and the blocks until their shadow draws the shape you're after.",
        },
        "largo": {
            "es": [
                "Una mazmorra, un farol y unas cuantas piedras. Coloca la luz en el hueco justo y la sombra formará "
                "una llave, una puerta o algo que no esperabas.",
                "Puzles cortos, tranquilos y pensados para jugar con una mano.",
            ],
            "en": [
                "A dungeon, a lantern and a few stones. Put the light in the right spot and the shadow becomes a key, "
                "a door or something you didn't expect.",
                "Short, relaxed puzzles made to be played with one hand.",
            ],
        },
        "imagenes": ["1.png", "2.png"],
        "vertical": True,
        "privacidad": False,
    },
    {
        "slug": "colmadon",
        "nombre": "Colmadón",
        "estado": "desarrollo",
        "tiendas": {"Steam": None, "Google Play": None},
        "formato": {"es": "PC y móvil · por parejas · online", "en": "PC & mobile · teams of two · online"},
        "genero": {"es": "Dominó de colmado", "en": "Corner-store dominoes"},
        "corto": {
            "es": "Dominó por parejas en un colmado, con aumentos que se acumulan y bebidas pagadas con lo que ganas.",
            "en": "Team dominoes in a corner store, with stacking boosts and drinks bought with your winnings.",
        },
        "largo": {
            "es": [
                "Siéntate a la mesa con tu pareja, escucha a Don Fello y juega el dominó de siempre con un giro: "
                "aumentos que cambian la mano y bebidas que compras con lo ganado.",
                "Contra la máquina o con amigos en salas online.",
            ],
            "en": [
                "Take a seat with your partner, listen to Don Fello and play classic dominoes with a twist: boosts that "
                "change the hand and drinks you buy with your winnings.",
                "Against the computer or with friends in online rooms.",
            ],
        },
        "imagenes": ["1.png"],
        "vertical": False,
        "privacidad": False,
    },
    {
        "slug": "castoff",
        "nombre": "Castoff",
        "estado": "concepto",
        "tiendas": {"Steam": None, "Google Play": None},
        "formato": {"es": "PC y móvil · un jugador", "en": "PC & mobile · single player"},
        "genero": {"es": "Roguelite de hordas", "en": "Horde roguelite"},
        "corto": {
            "es": "Sobrevive a las hordas eligiendo cartas. Las que rechazas forman el jefe de la fase.",
            "en": "Survive the hordes by picking cards. The ones you reject build the stage boss.",
        },
        "largo": {
            "es": [
                "Cada vez que subes de nivel eliges una carta y las otras van a la pila de descartes. Al final de la "
                "fase, el jefe aparece con los poderes que no quisiste. Si lo vences, recuperas uno.",
            ],
            "en": [
                "Every level-up you pick one card and the rest go to the discard pile. At the end of the stage the "
                "boss shows up with the powers you turned down. Beat it and you get one back.",
            ],
        },
        "imagenes": ["1.png"],
        "vertical": False,
        "privacidad": False,
        "nota": {"es": "Maqueta del concepto", "en": "Concept mock-up"},
    },
    {
        "slug": "greedytower",
        "nombre": "GreedyTower",
        "estado": "concepto",
        "tiendas": {"Steam": None, "Google Play": None},
        "formato": {"es": "PC y móvil · un jugador · clasificaciones", "en": "PC & mobile · single player · leaderboards"},
        "genero": {"es": "Idle de torre física", "en": "Physics tower idle"},
        "corto": {
            "es": "Cada piso suma ingresos, pero la torre se tambalea. ¿Arriesgas un piso más o cobras?",
            "en": "Every floor adds income, but the tower wobbles. Risk one more floor or cash out?",
        },
        "largo": {
            "es": ["Apila, gana y decide cuándo parar antes de que todo se venga abajo."],
            "en": ["Stack, earn and decide when to stop before it all comes crashing down."],
        },
        "imagenes": [],
        "vertical": False,
        "privacidad": False,
    },
    {
        "slug": "coinflung",
        "nombre": "Coinflung",
        "estado": "concepto",
        "tiendas": {"Steam": None, "Google Play": None},
        "formato": {"es": "PC y móvil · 2 contra 2 · juego cruzado", "en": "PC & mobile · 2 vs 2 · cross-play"},
        "genero": {"es": "Arena competitiva", "en": "Competitive arena"},
        "corto": {
            "es": "Arena 2 contra 2 donde tu munición es tu puntuación: cada disparo es una moneda que pierdes.",
            "en": "A 2v2 arena where your ammo is your score: every shot is a coin you lose.",
        },
        "largo": {
            "es": ["Cuantas más monedas llevas, más lento vas. Dispara con cabeza."],
            "en": ["The more coins you carry, the slower you get. Shoot wisely."],
        },
        "imagenes": [],
        "vertical": False,
        "privacidad": False,
    },
]

ESTADOS = {
    "disponible": {"es": "Disponible", "en": "Available"},
    "prueba": {"es": "Prueba cerrada", "en": "Closed test"},
    "desarrollo": {"es": "En desarrollo", "en": "In development"},
    "concepto": {"es": "En concepto", "en": "Concept"},
}

# --- Novedades (la más reciente arriba) -------------------------------------

NOVEDADES = [
    {
        "fecha": "2026-10-30",
        "titulo": {"es": "Abrimos la web del estudio", "en": "The studio website is live"},
        "texto": {
            "es": "Aquí encontrarás nuestros juegos, las novedades, el material de prensa y todas las políticas. "
                  "Sin cookies ni rastreadores.",
            "en": "Here you'll find our games, news, press kit and every policy. No cookies, no trackers.",
        },
    },
    {
        "fecha": "2026-10-30",
        "titulo": {"es": "Dyeflow: 22 niveles, modo sin fin y reto del día",
                   "en": "Dyeflow: 22 levels, endless mode and a daily challenge"},
        "texto": {
            "es": "Dyeflow ya tiene sus 22 niveles, un modo sin fin con oleadas y un reto del día con el mismo mapa "
                  "para todos. Será gratis, con anuncios solo si tú los pides.",
            "en": "Dyeflow now has 22 levels, an endless mode with waves and a daily challenge with the same map "
                  "for everyone. It will be free, with ads only when you ask for them.",
        },
        "juego": "dyeflow",
    },
    {
        "fecha": "2026-10-30",
        "titulo": {"es": "Nace STARVING GAMES", "en": "STARVING GAMES is born"},
        "texto": {
            "es": "Un cartucho con un mordisco: tenemos tanta hambre de jugar que nos comemos los juegos. "
                  "Estrenamos logo e intro.",
            "en": "A cartridge with a bite taken out of it: we're so hungry for play we eat the games. "
                  "New logo and intro, fresh out of the oven.",
        },
        "video": True,
    },
]

# --- Textos legales ----------------------------------------------------------
# Cada uno: título, resumen corto (lista) y cuerpo HTML.

GOOGLE_PRIV = "https://policies.google.com/privacy"
GOOGLE_SOCIOS = "https://policies.google.com/technologies/partner-sites"
GOOGLE_ANUNCIOS = "https://adssettings.google.com"
GITHUB_PRIV = "https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement"

LEGAL = {}

LEGAL["dyeflow_privacidad"] = {
    "es": {
        "titulo": "Política de privacidad de Dyeflow",
        "resumen": [
            "Dyeflow se juega sin cuenta y casi todo funciona sin conexión.",
            "Tu progreso se guarda solo en tu dispositivo. Nosotros no tenemos servidores para este juego.",
            "Los anuncios son opcionales y los sirve Google AdMob, que puede usar datos de tu dispositivo.",
            "La compra «Quitar anuncios» la gestiona Google Play. No vemos tus datos de pago.",
        ],
        "cuerpo": """
<h2>Quiénes somos</h2>
<p>Dyeflow es un juego de puzles para un jugador de <strong>STARVING GAMES</strong>, un estudio independiente.
Para cualquier duda sobre privacidad, escríbenos a {CORREO}.</p>

<h2>Lo que se guarda en tu dispositivo</h2>
<p>Tu progreso (niveles superados, estrellas y récords), la racha del reto del día y tus ajustes (sonido, idioma
y accesibilidad). Todo se queda en tu móvil o tableta: no lo enviamos a ningún sitio. Se borra al desinstalar el
juego o al borrar sus datos desde los ajustes de Android.</p>

<h2>Anuncios recompensados (opcionales)</h2>
<p>Dyeflow es gratis. En algunos momentos te ofrece ver un anuncio a cambio de una pista o una vida extra.
Solo aparece si pulsas el botón para verlo: nunca hay anuncios a la fuerza ni entre niveles.</p>
<p>Los anuncios los sirve <strong>Google AdMob</strong>. Para mostrarlos, medirlos y evitar fraudes, AdMob puede
recoger el identificador de publicidad de tu dispositivo, tu dirección IP (de la que se deduce una ubicación
aproximada), datos técnicos del dispositivo y del sistema, cómo interactúas con el anuncio y datos de
diagnóstico. Google trata estos datos según su <a href="{GOOGLE_PRIV}">política de privacidad</a> y explica
cómo los usa en <a href="{GOOGLE_SOCIOS}">esta página</a>.</p>
<ul>
<li><strong>Consentimiento:</strong> en el Espacio Económico Europeo, Reino Unido y Suiza te preguntamos antes
de mostrar anuncios personalizados, con el formulario de consentimiento de Google. Puedes cambiar tu elección
cuando quieras desde los ajustes del juego.</li>
<li><strong>Tu identificador de publicidad:</strong> puedes restablecerlo o eliminarlo en Android, en
<em>Ajustes › Google › Anuncios</em> (o <em>Ajustes › Privacidad › Anuncios</em>, según el móvil).</li>
<li><strong>Público infantil:</strong> Dyeflow es apto para todas las edades. Si juega un menor, los anuncios
se piden como no personalizados y con contenido apto para familias.</li>
</ul>

<h2>Compra «Quitar anuncios»</h2>
<p>La compra la gestiona <strong>Google Play</strong>. Nosotros no recibimos tu nombre, tu correo ni tus datos de
pago: Google Play solo le confirma al juego que la compra existe para activarla. Si cambias de móvil, puedes
recuperarla con la misma cuenta de Google Play.</p>

<h2>Conexión a internet</h2>
<p>Dyeflow solo usa internet para los anuncios y la compra. Todos los niveles, el modo sin fin y el reto del día
funcionan sin conexión.</p>

<h2>Lo que no hacemos</h2>
<ul>
<li>No pedimos cuenta, nombre, correo ni teléfono.</li>
<li>No usamos analítica propia ni vendemos datos.</li>
<li>No pedimos acceso a tu ubicación, contactos, cámara, micrófono ni fotos.</li>
</ul>

<h2>Tus derechos y el borrado de datos</h2>
<p>Como no guardamos datos tuyos en servidores, no hay nada que borrar por nuestra parte: basta con desinstalar el
juego. Puedes ver todos los pasos en <a href="{URL_BORRAR}">Borrar tus datos</a>. Para los datos que trata Google
por los anuncios, usa las herramientas de tu cuenta de Google. Si tienes cualquier pregunta o quieres ejercer tus
derechos de acceso, rectificación u oposición, escríbenos a {CORREO}.</p>

<h2>Cambios en esta política</h2>
<p>Si Dyeflow añade algo nuevo que use datos (por ejemplo, logros o clasificaciones con Google Play Games),
actualizaremos esta página antes de que llegue la actualización y cambiaremos la fecha de arriba.</p>
""",
    },
    "en": {
        "titulo": "Dyeflow Privacy Policy",
        "resumen": [
            "Dyeflow needs no account and almost everything works offline.",
            "Your progress is stored only on your device. We have no servers for this game.",
            "Ads are optional and served by Google AdMob, which may use data from your device.",
            "The \"Remove ads\" purchase is handled by Google Play. We never see your payment details.",
        ],
        "cuerpo": """
<h2>Who we are</h2>
<p>Dyeflow is a single-player puzzle game by <strong>STARVING GAMES</strong>, an independent studio.
For any privacy question, write to us at {CORREO}.</p>

<h2>What is stored on your device</h2>
<p>Your progress (levels completed, stars and records), your daily challenge streak and your settings (sound,
language and accessibility). Everything stays on your phone or tablet: we don't send it anywhere. It is removed
when you uninstall the game or clear its data from Android settings.</p>

<h2>Rewarded ads (optional)</h2>
<p>Dyeflow is free. At some points it offers you an ad in exchange for a hint or an extra life. It only plays if
you tap the button to watch it: there are never forced ads or ads between levels.</p>
<p>Ads are served by <strong>Google AdMob</strong>. To show and measure ads and to prevent fraud, AdMob may
collect your device's advertising ID, your IP address (from which an approximate location is inferred), technical
device and system data, how you interact with the ad, and diagnostic data. Google processes this data under its
<a href="{GOOGLE_PRIV}">privacy policy</a> and explains how it uses it on <a href="{GOOGLE_SOCIOS}">this page</a>.</p>
<ul>
<li><strong>Consent:</strong> in the European Economic Area, the United Kingdom and Switzerland we ask you before
showing personalized ads, using Google's consent form. You can change your choice at any time from the game's
settings.</li>
<li><strong>Your advertising ID:</strong> you can reset or delete it on Android under
<em>Settings › Google › Ads</em> (or <em>Settings › Privacy › Ads</em>, depending on your phone).</li>
<li><strong>Children:</strong> Dyeflow is suitable for all ages. If a child is playing, ads are requested as
non-personalized and family-friendly.</li>
</ul>

<h2>"Remove ads" purchase</h2>
<p>The purchase is handled by <strong>Google Play</strong>. We don't receive your name, email or payment details:
Google Play only tells the game that the purchase exists so it can be unlocked. If you change phones, you can
restore it with the same Google Play account.</p>

<h2>Internet connection</h2>
<p>Dyeflow only uses the internet for ads and the purchase. All levels, the endless mode and the daily challenge
work offline.</p>

<h2>What we don't do</h2>
<ul>
<li>We don't ask for an account, name, email or phone number.</li>
<li>We don't use our own analytics and we don't sell data.</li>
<li>We don't ask for access to your location, contacts, camera, microphone or photos.</li>
</ul>

<h2>Your rights and data deletion</h2>
<p>Since we don't keep any of your data on servers, there is nothing to delete on our side: just uninstall the
game. See every step in <a href="{URL_BORRAR}">Delete your data</a>. For data Google processes for ads, use your
Google account tools. If you have any question or want to exercise your rights of access, correction or
objection, write to us at {CORREO}.</p>

<h2>Changes to this policy</h2>
<p>If Dyeflow adds something new that uses data (for example achievements or leaderboards with Google Play Games),
we will update this page before that update ships and change the date above.</p>
""",
    },
}

LEGAL["privacidad"] = {
    "es": {
        "titulo": "Política de privacidad de STARVING GAMES",
        "resumen": [
            "Esta web no usa cookies, analítica ni rastreadores.",
            "Cada juego tiene su propia política con el detalle de lo que usa.",
            "No vendemos datos personales.",
        ],
        "cuerpo": """
<h2>Esta web</h2>
<p>La web de STARVING GAMES no usa cookies, no tiene analítica, no carga fuentes ni scripts de terceros y no
tiene formularios. Está alojada en <strong>GitHub Pages</strong>: como cualquier servidor, GitHub puede registrar
tu dirección IP al servir las páginas, por seguridad. Lo explica en su
<a href="{GITHUB_PRIV}">declaración de privacidad</a>.</p>
<p>Si nos escribes por correo, usaremos tu dirección y tu mensaje solo para responderte y los borraremos cuando
ya no hagan falta.</p>

<h2>Nuestros juegos</h2>
<p>Cada juego tiene su propia política de privacidad, porque cada uno usa cosas distintas (anuncios, compras,
partidas online…). Antes de publicar un juego en una tienda, su política aparece aquí:</p>
{LISTA_POLITICAS}

<h2>Principios que seguimos en todos los juegos</h2>
<ul>
<li>Pedimos los mínimos datos posibles y solo para que el juego funcione.</li>
<li>Los anuncios, cuando los hay, son opcionales.</li>
<li>No vendemos datos personales a nadie.</li>
<li>Puedes pedir que borremos tus datos en cualquier momento: <a href="{URL_BORRAR}">Borrar tus datos</a>.</li>
</ul>

<h2>Contacto</h2>
<p>Responsable: STARVING GAMES. Correo: {CORREO}.</p>
""",
    },
    "en": {
        "titulo": "STARVING GAMES Privacy Policy",
        "resumen": [
            "This website uses no cookies, analytics or trackers.",
            "Every game has its own policy describing exactly what it uses.",
            "We don't sell personal data.",
        ],
        "cuerpo": """
<h2>This website</h2>
<p>The STARVING GAMES website uses no cookies, has no analytics, loads no third-party fonts or scripts and has no
forms. It is hosted on <strong>GitHub Pages</strong>: like any server, GitHub may log your IP address when serving
the pages, for security. It explains this in its <a href="{GITHUB_PRIV}">privacy statement</a>.</p>
<p>If you email us, we'll use your address and message only to reply and delete them once they're no longer
needed.</p>

<h2>Our games</h2>
<p>Every game has its own privacy policy, because each one uses different things (ads, purchases, online
matches…). Before a game is released in a store, its policy is listed here:</p>
{LISTA_POLITICAS}

<h2>Principles we follow in every game</h2>
<ul>
<li>We ask for as little data as possible, and only to make the game work.</li>
<li>Ads, when there are any, are optional.</li>
<li>We never sell personal data.</li>
<li>You can ask us to delete your data at any time: <a href="{URL_BORRAR}">Delete your data</a>.</li>
</ul>

<h2>Contact</h2>
<p>Controller: STARVING GAMES. Email: {CORREO}.</p>
""",
    },
}

LEGAL["terminos"] = {
    "es": {
        "titulo": "Términos de uso",
        "resumen": [
            "Puedes jugar a nuestros juegos para uso personal.",
            "Las compras se hacen y se reembolsan a través de la tienda (Google Play o Steam).",
            "En las partidas online, juega limpio y con respeto.",
        ],
        "cuerpo": """
<h2>Uso de los juegos</h2>
<p>Al descargar o jugar a un juego de STARVING GAMES te damos permiso para usarlo de forma personal y no comercial.
El juego, su arte, su música y su código son nuestros o de sus autores; no puedes copiarlos, venderlos ni
modificarlos para distribuirlos.</p>

<h2>Compras</h2>
<p>Las compras dentro de los juegos (como «Quitar anuncios») y los juegos de pago se hacen en la tienda donde los
descargas: Google Play o Steam. Los precios, los pagos y los reembolsos siguen las normas de esa tienda. Si algo
no funciona, escríbenos a {CORREO} y lo resolvemos.</p>

<h2>Anuncios</h2>
<p>Algunos juegos gratuitos muestran anuncios recompensados opcionales. Las recompensas se dan tal y como las
describe el juego; si un anuncio falla, puedes volver a intentarlo. Más detalles en
<a href="{URL_ANUNCIOS}">Anuncios</a>.</p>

<h2>Partidas online</h2>
<p>En los juegos con partidas o salas online no se permite hacer trampas, aprovechar errores para perjudicar a
otros, suplantar a nadie ni usar nombres o mensajes ofensivos. Podemos suspender a quien lo haga.</p>

<h2>Sin garantías</h2>
<p>Hacemos los juegos con cariño y los mantenemos lo mejor que podemos, pero se ofrecen «tal cual». Podemos
cambiar, actualizar o retirar contenido. En la medida en que la ley lo permita, no respondemos de daños
indirectos por el uso de los juegos; nada de esto limita los derechos que te da la ley como consumidor.</p>

<h2>Cambios</h2>
<p>Si cambiamos estos términos, publicaremos la nueva versión aquí con su fecha. Para dudas: {CORREO}.</p>
""",
    },
    "en": {
        "titulo": "Terms of use",
        "resumen": [
            "You can play our games for personal use.",
            "Purchases are made and refunded through the store (Google Play or Steam).",
            "In online matches, play fair and be respectful.",
        ],
        "cuerpo": """
<h2>Using the games</h2>
<p>When you download or play a STARVING GAMES game, we give you permission to use it for personal, non-commercial
purposes. The game, its art, music and code belong to us or their authors; you may not copy, sell or modify them
for distribution.</p>

<h2>Purchases</h2>
<p>In-game purchases (such as "Remove ads") and paid games are bought in the store you download them from: Google
Play or Steam. Prices, payments and refunds follow that store's rules. If something doesn't work, write to us at
{CORREO} and we'll sort it out.</p>

<h2>Ads</h2>
<p>Some free games show optional rewarded ads. Rewards are given as the game describes them; if an ad fails, you
can try again. More details in <a href="{URL_ANUNCIOS}">Ads</a>.</p>

<h2>Online play</h2>
<p>In games with online matches or rooms, cheating, abusing bugs to harm others, impersonating anyone or using
offensive names or messages is not allowed. We may suspend players who do.</p>

<h2>No warranty</h2>
<p>We make our games with care and maintain them as best we can, but they are provided "as is". We may change,
update or remove content. To the extent permitted by law, we are not liable for indirect damages from using the
games; nothing here limits your statutory consumer rights.</p>

<h2>Changes</h2>
<p>If we change these terms, we'll publish the new version here with its date. Questions: {CORREO}.</p>
""",
    },
}

LEGAL["borrar"] = {
    "es": {
        "titulo": "Borrar tus datos",
        "resumen": [
            "Vale para todos los juegos de STARVING GAMES, incluido Dyeflow.",
            "Si el juego no tiene cuenta, basta con desinstalarlo.",
            "Si tiene cuenta u online, escríbenos y lo borramos en 30 días como mucho.",
        ],
        "cuerpo": """
<p>Esta página explica cómo pedir que se borren tu cuenta y tus datos de cualquier juego de
<strong>STARVING GAMES</strong> (desarrollador de Dyeflow, Lumbra, Colmadón y otros).</p>

<h2>1. Datos guardados en tu dispositivo</h2>
<p>El progreso y los ajustes de nuestros juegos se guardan en tu móvil. Para borrarlos:</p>
<ol>
<li>Abre <em>Ajustes › Aplicaciones</em> en Android.</li>
<li>Elige el juego (por ejemplo, Dyeflow).</li>
<li>Pulsa <em>Almacenamiento › Borrar datos</em>, o desinstala el juego.</li>
</ol>
<p>Hoy ninguno de nuestros juegos publicados guarda datos tuyos en nuestros servidores, así que con esto basta.</p>

<h2>2. Cuenta o datos online</h2>
<p>Si un juego tiene cuenta, partidas online, salas o clasificaciones, puedes pedir que borremos todo:</p>
<ol>
<li>Escribe a {CORREO} con el asunto <strong>«Borrar mis datos – [nombre del juego]»</strong>.</li>
<li>Indica tu nombre de jugador o el identificador que aparece en los ajustes del juego.</li>
<li>Te confirmaremos el borrado en un plazo máximo de <strong>30 días</strong>.</li>
</ol>
<p><strong>Qué borramos:</strong> tu cuenta, tu nombre de jugador, tu progreso guardado en la nube, tus puntuaciones
en las clasificaciones y tus mensajes.<br>
<strong>Qué se conserva y cuánto tiempo:</strong> las copias de seguridad se renuevan solas y desaparecen en un
máximo de 90 días. Los registros de compras los guarda Google Play o Steam según sus propias normas, no nosotros.</p>

<h2>3. Datos de anuncios</h2>
<p>Los datos que Google usa para los anuncios recompensados no los guardamos nosotros. Puedes restablecer tu
identificador de publicidad en los ajustes de Android y gestionar tus datos en tu cuenta de Google
(<a href="{GOOGLE_ANUNCIOS}">configuración de anuncios</a>).</p>

<h2>4. Logros y clasificaciones de Google Play Games</h2>
<p>Si un juego los usa, puedes borrar tu perfil de Play Games y sus datos desde la app de Google Play Games o desde
tu cuenta de Google.</p>
""",
    },
    "en": {
        "titulo": "Delete your data",
        "resumen": [
            "This applies to every STARVING GAMES game, including Dyeflow.",
            "If the game has no account, uninstalling it is enough.",
            "If it has an account or online play, email us and we'll delete it within 30 days.",
        ],
        "cuerpo": """
<p>This page explains how to request deletion of your account and data from any game by
<strong>STARVING GAMES</strong> (developer of Dyeflow, Lumbra, Colmadón and others).</p>

<h2>1. Data stored on your device</h2>
<p>Progress and settings in our games are stored on your phone. To delete them:</p>
<ol>
<li>Open <em>Settings › Apps</em> on Android.</li>
<li>Choose the game (for example, Dyeflow).</li>
<li>Tap <em>Storage › Clear data</em>, or uninstall the game.</li>
</ol>
<p>Right now none of our released games keep your data on our servers, so this is all you need.</p>

<h2>2. Account or online data</h2>
<p>If a game has an account, online matches, rooms or leaderboards, you can ask us to delete everything:</p>
<ol>
<li>Email {CORREO} with the subject <strong>"Delete my data – [game name]"</strong>.</li>
<li>Include your player name or the ID shown in the game's settings.</li>
<li>We'll confirm the deletion within <strong>30 days</strong> at most.</li>
</ol>
<p><strong>What we delete:</strong> your account, player name, cloud-saved progress, leaderboard scores and
messages.<br>
<strong>What is kept and for how long:</strong> backups rotate automatically and are gone within 90 days at most.
Purchase records are kept by Google Play or Steam under their own rules, not by us.</p>

<h2>3. Ad data</h2>
<p>We don't store the data Google uses for rewarded ads. You can reset your advertising ID in Android settings and
manage your data in your Google account (<a href="{GOOGLE_ANUNCIOS}">ad settings</a>).</p>

<h2>4. Google Play Games achievements and leaderboards</h2>
<p>If a game uses them, you can delete your Play Games profile and its data from the Google Play Games app or your
Google account.</p>
""",
    },
}

LEGAL["anuncios"] = {
    "es": {
        "titulo": "Anuncios",
        "resumen": [
            "Nuestros anuncios son siempre opcionales y recompensados.",
            "Nunca hay anuncios a la fuerza ni entre niveles.",
            "Los sirve Google AdMob. Puedes quitarlos con una compra única.",
        ],
        "cuerpo": """
<h2>Cómo usamos los anuncios</h2>
<p>Algunos de nuestros juegos son gratis y se mantienen con <strong>anuncios recompensados</strong>: el juego te
ofrece ver un anuncio a cambio de algo útil (una pista, una vida extra). Si no quieres, no lo ves y sigues jugando.
No usamos anuncios que salten solos, ni banners, ni anuncios entre niveles.</p>

<h2>Juegos con anuncios</h2>
{LISTA_ANUNCIOS}

<h2>Quién sirve los anuncios</h2>
<p><strong>Google AdMob</strong>. Qué datos usa y por qué está en la política de privacidad de cada juego y en la
<a href="{GOOGLE_SOCIOS}">página de Google para sitios y apps asociados</a>. En Europa, Reino Unido y Suiza te
pedimos consentimiento antes de mostrar anuncios personalizados, y puedes cambiarlo desde los ajustes del juego.</p>

<h2>Quitar anuncios</h2>
<p>Los juegos con anuncios tienen una compra única, <strong>«Quitar anuncios»</strong>, que te da las mismas
recompensas sin ver ningún anuncio.</p>

<h2>app-ads.txt</h2>
<p>Publicamos el archivo <a href="{URL_APPADS}">app-ads.txt</a> en la raíz de esta web para que los anunciantes
puedan comprobar que los anuncios de nuestros juegos los vendemos nosotros y nadie más.</p>
""",
    },
    "en": {
        "titulo": "Ads",
        "resumen": [
            "Our ads are always optional and rewarded.",
            "There are never forced ads or ads between levels.",
            "They are served by Google AdMob. You can remove them with a one-time purchase.",
        ],
        "cuerpo": """
<h2>How we use ads</h2>
<p>Some of our games are free and supported by <strong>rewarded ads</strong>: the game offers you an ad in exchange
for something useful (a hint, an extra life). If you don't want it, you skip it and keep playing. We don't use
ads that pop up on their own, banners or ads between levels.</p>

<h2>Games with ads</h2>
{LISTA_ANUNCIOS}

<h2>Who serves the ads</h2>
<p><strong>Google AdMob</strong>. What data it uses and why is explained in each game's privacy policy and on
<a href="{GOOGLE_SOCIOS}">Google's page for partner sites and apps</a>. In Europe, the UK and Switzerland we ask for
your consent before showing personalized ads, and you can change it from the game's settings.</p>

<h2>Remove ads</h2>
<p>Games with ads have a one-time <strong>"Remove ads"</strong> purchase that gives you the same rewards without
watching any ad.</p>

<h2>app-ads.txt</h2>
<p>We publish the <a href="{URL_APPADS}">app-ads.txt</a> file at the root of this website so advertisers can check
that ads in our games are sold by us and nobody else.</p>
""",
    },
}

# Juegos con anuncios (para la página de anuncios).
JUEGOS_CON_ANUNCIOS = {
    "dyeflow": {
        "es": "recompensados opcionales (pista o vida extra en el modo sin fin) y «Quitar anuncios».",
        "en": "optional rewarded ads (hint or extra life in endless mode) and \"Remove ads\".",
    },
}

# Preguntas frecuentes de soporte.
FAQ = {
    "es": [
        ("He cambiado de móvil, ¿pierdo mi progreso?",
         "El progreso se guarda en tu dispositivo. Si Android hace copia de seguridad de las apps, se recupera al "
         "restaurar el móvil. Las compras sí se recuperan siempre con tu cuenta de Google Play."),
        ("He comprado «Quitar anuncios» y siguen apareciendo.",
         "Abre los ajustes del juego y pulsa «Restaurar compras» con la misma cuenta de Google Play. Si no se "
         "arregla, escríbenos con la fecha de la compra."),
        ("¿Puedo jugar sin conexión?",
         "Sí. Nuestros juegos para un jugador funcionan sin internet; solo los anuncios y las compras lo necesitan."),
        ("¿Cómo borro mis datos?", "Sigue los pasos de <a href=\"{URL_BORRAR}\">Borrar tus datos</a>."),
        ("He encontrado un error.",
         "¡Gracias! Escríbenos contando el juego, tu modelo de móvil y qué pasó. Una captura ayuda mucho."),
    ],
    "en": [
        ("I changed phones. Do I lose my progress?",
         "Progress is stored on your device. If Android backs up your apps, it comes back when you restore your "
         "phone. Purchases can always be restored with your Google Play account."),
        ("I bought \"Remove ads\" and still see them.",
         "Open the game's settings and tap \"Restore purchases\" with the same Google Play account. If that doesn't "
         "fix it, email us with the purchase date."),
        ("Can I play offline?",
         "Yes. Our single-player games work without internet; only ads and purchases need it."),
        ("How do I delete my data?", "Follow the steps in <a href=\"{URL_BORRAR}\">Delete your data</a>."),
        ("I found a bug.",
         "Thank you! Email us with the game, your phone model and what happened. A screenshot helps a lot."),
    ],
}
