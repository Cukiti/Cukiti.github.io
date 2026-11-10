"""Todo el texto de la web. Editar aquí y volver a ejecutar `python tools/construir.py`.

Los textos legales usan HTML sencillo. {CORREO} se sustituye por el correo de contacto.
"""

# --- Datos del estudio -------------------------------------------------------

ESTUDIO = "STARVING GAMES"
# Pon aquí el correo real antes de publicar (Google Play exige un contacto visible).
CORREO = "developercukiti@gmail.com"
# Enlace de Ko-fi para apoyo voluntario (por ejemplo https://ko-fi.com/starvinggames). Vacío = sin botón.
KOFI = "https://ko-fi.com/starvinggames"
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
        "formato": {"es": "Móvil y navegador · horizontal · un jugador", "en": "Mobile & browser · landscape · single player"},
        "genero": {"es": "Puzle de arena y líquidos", "en": "Sand & liquid puzzle"},
        "corto": {
            "es": "Excava canales en la arena y guía los líquidos de colores hasta sus vasos. Por el camino se mezclan.",
            "en": "Dig channels through the sand and guide colored liquids to their jars. They mix along the way.",
        },
        "largo": {
            "es": [
                "Dibuja túneles con el dedo y deja que la gravedad haga el resto: el rojo y el azul se juntan en morado, "
                "el amarillo y el azul en verde, y el barro lo estropea todo. Cada vaso pide su color.",
                "26 niveles con grifos, compuertas, desagües, lava que se vuelve roca y tres gemas escondidas en cada uno; "
                "un modo sin fin con oleadas y herramientas, y un reto del día con el mismo mapa para todo el mundo. "
                "Gana gotas y logros para ponerles gorros a los vasos y cambiar la cueva, los tubos y la estela del dedo.",
                "Será gratis. Los anuncios son siempre opcionales: solo ves uno si quieres una pista o una vida extra. "
                "Nunca entre niveles.",
            ],
            "en": [
                "Draw tunnels with your finger and let gravity do the rest: red and blue blend into purple, yellow and "
                "blue into green, and mud ruins everything. Every jar wants its own color.",
                "26 levels with taps, gates, drains, lava that turns to rock and three hidden gems in each one; an endless "
                "mode with waves and tools, and a daily challenge with the same map for everyone. Earn drops and "
                "achievements to put hats on your jars and change the cave, the pipes and your finger trail.",
                "It will be free. Ads are always optional: you only watch one if you want a hint or an extra life. "
                "Never between levels.",
            ],
        },
        "imagenes": ["{lang}_2.png", "{lang}_3.png", "{lang}_4.png", "{lang}_1.png"],
        "vertical": False,
        "privacidad": True,
        "web": True,  # se juega en la ficha; exportar con tools/exportar_juego_web.py
    },
    {
        "slug": "greedytower",
        "nombre": "Greedy Tower",
        "estado": "desarrollo",
        "tiendas": {"Google Play": None},
        "formato": {"es": "Móvil · vertical · un jugador", "en": "Mobile · portrait · single player"},
        "genero": {"es": "Apilar y arriesgar", "en": "Stack and risk"},
        "corto": {
            "es": "Apila fichas, arriesga el dinero y cobra antes de que la torre se caiga.",
            "en": "Stack pieces, risk the money and cash out before the tower falls.",
        },
        "largo": {
            "es": [
                "Cada ficha hace crecer la torre y suma dinero, pero la pila es física: se tambalea, y un mal golpe lo tira todo. Toca para soltarla. Si encaja, subes. Si se sale, se cae.",
                "Cuando el riesgo apriete, cobra. Lo asegurado pasa al banco; lo pendiente se pierde si la torre se derrumba. En el taller, ese dinero compra mejoras de ingresos, de estabilidad y de tiempo.",
                "Geo usa fichas geométricas, etapas con suelo nuevo y la luna a 50 metros. Zoo, que se abre al llegar a la luna, apila criaturas que caen cada una a su manera. Hay clasificación mundial y semanal con el apodo que elijas. Sin cuenta.",
            ],
            "en": [
                "Every piece grows the tower and adds money, but the stack is physical: it wobbles, and one bad drop brings it down. Tap to drop. Land it and you climb. Miss and it falls.",
                "When the risk gets tight, cash out. What's banked stays; what's still pending is lost if the tower collapses. In the workshop, that money buys income, stability and time upgrades.",
                "Geo uses geometric pieces, stages with a new floor and the moon at 50 meters. Zoo, which opens when you reach the moon, stacks creatures that each fall their own way. World and weekly leaderboards use a nickname you choose. No account.",
            ],
        },
        "imagenes": ["1.png", "2.png", "3.png", "4.png"],
        "vertical": True,
        "privacidad": True,
        "web": False,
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
        "fecha": "2026-11-10",
        "titulo": {"es": "Greedy Tower: apila, arriesga y cobra", "en": "Greedy Tower: stack, risk and cash out"},
        "texto": {
            "es": "Greedy Tower entra en la web del estudio. Es un juego de apilar en vertical: la torre suma dinero y se tambalea, y entre partida y partida el taller guarda lo cobrado. "
                  "La política de privacidad y los términos de uso ya están publicados.",
            "en": "Greedy Tower joins the studio site. It's a portrait stacking game: the tower earns money and wobbles, and between runs the workshop keeps what you cashed out. "
                  "Its privacy policy and the terms of use are now published.",
        },
        "juego": "greedytower",
    },
    {
        "fecha": "2026-10-31",
        "titulo": {"es": "Dyeflow: lava, gemas y cosméticos", "en": "Dyeflow: lava, gems and cosmetics"},
        "texto": {
            "es": "Ya son 26 niveles. Llega la lava, que se vuelve roca al tocar un color; cada nivel esconde tres gemas "
                  "que dan las estrellas; el modo sin fin trae herramientas como la bomba y la esponja; y con gotas y "
                  "12 logros puedes ponerles gorros a los vasos y cambiar la cueva. Pruébalo aquí, en el navegador.",
            "en": "Now with 26 levels. Lava arrives and turns to rock when it touches a color; every level hides three "
                  "gems that give the stars; endless mode brings tools like the bomb and the sponge; and with drops and "
                  "12 achievements you can put hats on your jars and change the cave. Try it here, in your browser.",
        },
        "juego": "dyeflow",
    },
    {
        "fecha": "2026-10-30",
        "titulo": {"es": "Juega a Dyeflow en el navegador", "en": "Play Dyeflow in your browser"},
        "texto": {
            "es": "Dyeflow ya se puede jugar entero en la web, gratis y sin anuncios: todos los niveles, el modo sin fin "
                  "y el reto del día. En el PC con el ratón y en el móvil con el dedo.",
            "en": "Dyeflow can now be played in full on the web, free and ad-free: every level, endless mode and the "
                  "daily challenge. With a mouse on PC or your finger on mobile.",
        },
        "juego": "dyeflow",
    },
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

<h2>Versión para navegador</h2>
<p>En <a href="{URL_JUGAR}">nuestra web</a> puedes jugar a Dyeflow sin instalar nada. Esa versión no tiene
anuncios ni compras: tu progreso y tus ajustes se guardan en el almacenamiento de tu navegador y solo en él. Se
borran al borrar los datos de navegación de este sitio.</p>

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

<h2>Browser version</h2>
<p>On <a href="{URL_JUGAR}">our website</a> you can play Dyeflow without installing anything. That version has
no ads or purchases: your progress and settings are saved in your browser's storage and nowhere else. They are
removed when you clear this site's browsing data.</p>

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

LEGAL["greedytower_privacidad"] = {
    "es": {
        "titulo": "Política de privacidad de Greedy Tower",
        "actualizado": "10 de noviembre de 2026",
        "resumen": [
            "Se juega sin cuenta. El progreso y los ajustes se quedan en tu dispositivo.",
            "Si pones un apodo, publicamos tu altura en la clasificación con un identificador anónimo.",
            "No pedimos nombre, correo ni teléfono, y no vendemos datos.",
            "Hoy no hay anuncios ni compras. Si eso cambia, actualizaremos esta página antes.",
        ],
        "cuerpo": """
<h2>Quiénes somos</h2>
<p>Greedy Tower es un juego de apilar para un jugador de <strong>STARVING GAMES</strong>, un estudio independiente.
Para cualquier duda sobre privacidad, escríbenos a {CORREO}. Los términos de uso están en
<a href="{URL_TERMINOS}">esta página</a>.</p>

<h2>Lo que se guarda en tu dispositivo</h2>
<p>El progreso del taller (dinero, mejoras y récords), tus ajustes (sonido, idioma y el resto) y un identificador
anónimo que crea el propio juego. Ese identificador no es tu cuenta de Google ni el identificador de publicidad.
Se borra al desinstalar el juego o al borrar sus datos desde los ajustes de Android.</p>

<h2>Clasificación</h2>
<p>La clasificación es opcional. El juego se puede terminar sin ella. Solo si eliges un apodo, y solo cuando hay
un récord que enviar, mandamos a nuestro servidor:</p>
<ul>
<li>el apodo (de 3 a 12 letras, números o «_»);</li>
<li>el identificador anónimo;</li>
<li>la altura de la partida de Geo, en centímetros, y la etapa alcanzada.</li>
</ul>
<p>Otros jugadores ven el apodo, la altura y la etapa en las listas mundial y semanal. No ven el identificador.
Rechazamos los apodos que no cumplen las normas. Puedes cambiar el apodo en los ajustes del juego.</p>
<p>Esos datos los guarda <strong>Supabase</strong> (procesador, servidores en Estados Unidos) solo para hacer
funcionar la clasificación. No los vendemos ni los usamos para publicidad. Supabase los trata según su
<a href="https://supabase.com/privacy">política de privacidad</a>. El envío va cifrado (HTTPS). Sin conexión,
el récord espera en el dispositivo y se manda al volver a tener red.</p>

<h2>Lo que no recogemos</h2>
<ul>
<li>No pedimos cuenta, nombre real, correo ni teléfono.</li>
<li>No usamos el identificador de publicidad, ni la ubicación, ni los contactos, la cámara, el micrófono o las fotos.</li>
<li>Hoy el juego no tiene anuncios ni compras. No hay analítica propia.</li>
</ul>

<h2>Google Play</h2>
<p>El juego se distribuye en Google Play. Google puede recoger datos de fallos y de rendimiento de la app
(Android vitals) según su <a href="{GOOGLE_PRIV}">política de privacidad</a>. Esos datos no nos llegan a nosotros
como un informe con tu identidad.</p>

<h2>Público</h2>
<p>Greedy Tower está pensado para personas de 13 años o más. No está dirigido a menores de 13.</p>

<h2>Borrar tus datos</h2>
<p>Desinstalar el juego borra lo que hay en el dispositivo, incluido el identificador anónimo. Para borrar también
el apodo y las alturas del servidor, escribe a {CORREO} con el asunto <strong>«Borrar mis datos – Greedy Tower»</strong>
y el apodo. Lo haremos en un plazo máximo de 30 días. Los pasos están en <a href="{URL_BORRAR}">Borrar tus datos</a>.</p>

<h2>Qué puede cambiar</h2>
<p>Antes de añadir un anuncio opcional, compras de cosméticos, inicio de sesión con Google Play Games o el envío
de datos de uso, actualizaremos esta página y la fecha de arriba. Nada de eso está en el juego hoy.</p>
""",
    },
    "en": {
        "titulo": "Greedy Tower Privacy Policy",
        "actualizado": "November 10, 2026",
        "resumen": [
            "You play without an account. Progress and settings stay on your device.",
            "If you set a nickname, we publish your height on the leaderboard with an anonymous identifier.",
            "We don't ask for your name, email or phone number, and we don't sell data.",
            "There are no ads or purchases today. If that changes, we will update this page first.",
        ],
        "cuerpo": """
<h2>Who we are</h2>
<p>Greedy Tower is a single-player stacking game from <strong>STARVING GAMES</strong>, an independent studio.
For any privacy question, email {CORREO}. The terms of use are on <a href="{URL_TERMINOS}">this page</a>.</p>

<h2>What stays on your device</h2>
<p>Workshop progress (money, upgrades and records), your settings (sound, language and the rest) and an anonymous
identifier created by the game itself. That identifier is not your Google account and not the advertising ID.
It is deleted when you uninstall the game or clear its data in Android settings.</p>

<h2>Leaderboard</h2>
<p>The leaderboard is optional. You can finish the game without it. Only if you choose a nickname, and only when
there is a record to send, we send our server:</p>
<ul>
<li>the nickname (3 to 12 letters, numbers or "_");</li>
<li>the anonymous identifier;</li>
<li>the Geo run's height, in centimeters, and the stage reached.</li>
</ul>
<p>Other players see the nickname, height and stage on the world and weekly lists. They do not see the identifier.
We reject nicknames that break the rules. You can change the nickname in the game's settings.</p>
<p>That data is stored by <strong>Supabase</strong> (our processor, servers in the United States) only to run the
leaderboard. We don't sell it and we don't use it for advertising. Supabase handles it under its
<a href="https://supabase.com/privacy">privacy policy</a>. The transfer is encrypted (HTTPS). Offline, the record
waits on the device and is sent when you are back online.</p>

<h2>What we don't collect</h2>
<ul>
<li>We don't ask for an account, your real name, email or phone number.</li>
<li>We don't use the advertising ID, location, contacts, camera, microphone or photos.</li>
<li>The game has no ads and no purchases today. There is no analytics of our own.</li>
</ul>

<h2>Google Play</h2>
<p>The game is distributed on Google Play. Google may collect crash and performance data for the app (Android
vitals) under its <a href="{GOOGLE_PRIV}">privacy policy</a>. That data does not reach us as a report tied to
your identity.</p>

<h2>Audience</h2>
<p>Greedy Tower is intended for people aged 13 and over. It is not directed at children under 13.</p>

<h2>Deleting your data</h2>
<p>Uninstalling the game deletes what is on the device, including the anonymous identifier. To also delete the
nickname and heights from the server, email {CORREO} with the subject <strong>"Delete my data – Greedy Tower"</strong>
and the nickname. We will do it within 30 days. The steps are in <a href="{URL_BORRAR}">Delete your data</a>.</p>

<h2>What may change</h2>
<p>Before we add an optional ad, cosmetic purchases, Google Play Games sign-in or usage-data sharing, we will
update this page and the date above. None of that is in the game today.</p>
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
        "actualizado": "10 de noviembre de 2026",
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

<h2>Clasificaciones</h2>
<p>Si un juego tiene clasificación, el apodo que elijas se muestra a otros jugadores junto con tu marca. No uses
nombres ofensivos, de otras personas o que suplanten a nadie. Podemos quitar un apodo o una marca, y rechazar
los que no cumplan estas normas.</p>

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
        "actualizado": "November 10, 2026",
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

<h2>Leaderboards</h2>
<p>If a game has a leaderboard, the nickname you choose is shown to other players along with your score. Don't use
offensive names, someone else's name, or a name that impersonates anyone. We may remove a nickname or a score,
and reject those that break these rules.</p>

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
        "actualizado": "10 de noviembre de 2026",
        "resumen": [
            "Vale para todos los juegos de STARVING GAMES, incluidos Dyeflow y Greedy Tower.",
            "Si el juego no tiene cuenta, basta con desinstalarlo.",
            "Si tiene cuenta u online, escríbenos y lo borramos en 30 días como mucho.",
        ],
        "cuerpo": """
<p>Esta página explica cómo pedir que se borren tu cuenta y tus datos de cualquier juego de
<strong>STARVING GAMES</strong> (desarrollador de Dyeflow y Greedy Tower).</p>

<h2>1. Datos guardados en tu dispositivo</h2>
<p>El progreso y los ajustes de nuestros juegos se guardan en tu móvil. Para borrarlos:</p>
<ol>
<li>Abre <em>Ajustes › Aplicaciones</em> en Android.</li>
<li>Elige el juego (por ejemplo, Dyeflow o Greedy Tower).</li>
<li>Pulsa <em>Almacenamiento › Borrar datos</em>, o desinstala el juego.</li>
</ol>
<p>Dyeflow no guarda datos tuyos en nuestros servidores: con borrar los del dispositivo basta.</p>
<p>Greedy Tower, si pusiste un apodo, guarda en nuestro servidor ese apodo, un identificador anónimo y las alturas
de tus partidas de Geo. Para borrarlos sigue el paso 2 e indica el apodo.</p>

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
        "actualizado": "November 10, 2026",
        "resumen": [
            "This applies to every STARVING GAMES game, including Dyeflow and Greedy Tower.",
            "If the game has no account, uninstalling it is enough.",
            "If it has an account or online play, email us and we'll delete it within 30 days.",
        ],
        "cuerpo": """
<p>This page explains how to request deletion of your account and data from any game by
<strong>STARVING GAMES</strong> (developer of Dyeflow and Greedy Tower).</p>

<h2>1. Data stored on your device</h2>
<p>Progress and settings in our games are stored on your phone. To delete them:</p>
<ol>
<li>Open <em>Settings › Apps</em> on Android.</li>
<li>Choose the game (for example, Dyeflow or Greedy Tower).</li>
<li>Tap <em>Storage › Clear data</em>, or uninstall the game.</li>
</ol>
<p>Dyeflow keeps none of your data on our servers, so clearing the device is enough.</p>
<p>Greedy Tower, if you set a nickname, stores that nickname, an anonymous identifier and your Geo heights on our
server. To delete them, follow step 2 and include the nickname.</p>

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
         "Sí. La partida funciona sin internet. Solo los anuncios, las compras y, en Greedy Tower, publicar la "
         "clasificación lo necesitan. Sin conexión, la marca espera y se envía después."),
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
         "Yes. A run works without internet. Only ads, purchases and, in Greedy Tower, publishing a leaderboard "
         "score need it. Offline, the score waits and is sent later."),
        ("How do I delete my data?", "Follow the steps in <a href=\"{URL_BORRAR}\">Delete your data</a>."),
        ("I found a bug.",
         "Thank you! Email us with the game, your phone model and what happened. A screenshot helps a lot."),
    ],
}
