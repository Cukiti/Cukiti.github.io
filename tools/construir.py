"""Genera la web estática en docs/ (la carpeta que publica GitHub Pages).

    python tools/construir.py

Lee los textos de tools/contenido.py, las imágenes de fuentes/ y copia estatico/ tal cual.
Todos los enlaces son relativos, así que la web funciona en cualquier dirección.
"""
import hashlib
import html
import shutil
from pathlib import Path

from PIL import Image

import contenido as C

RAIZ = Path(__file__).resolve().parent.parent
FUENTES = RAIZ / "fuentes"
SALIDA = RAIZ / "docs"
LANGS = ("es", "en")
OTRO = {"es": "en", "en": "es"}

# Dirección pública final (sin barra al final). Con ella se generan las etiquetas para
# compartir en redes y el sitemap. Vacía mientras no se publique.
SITIO = "https://starvinggames.com"

# --- Rutas de cada página: id -> (ruta ES, ruta EN) ---------------------------

RUTAS = {
    "inicio": ("", "en/"),
    "juegos": ("juegos/", "en/games/"),
    "novedades": ("novedades/", "en/news/"),
    "prensa": ("prensa/", "en/press/"),
    "contacto": ("contacto/", "en/contact/"),
    "legal": ("legal/", "en/legal/"),
    "privacidad": ("legal/privacidad/", "en/legal/privacy/"),
    "terminos": ("legal/terminos/", "en/legal/terms/"),
    "borrar": ("legal/borrar-datos/", "en/legal/delete-data/"),
    "anuncios": ("legal/anuncios/", "en/legal/ads/"),
}
for _j in C.JUEGOS:
    RUTAS[f"juego_{_j['slug']}"] = (f"juegos/{_j['slug']}/", f"en/games/{_j['slug']}/")
    if _j["privacidad"]:
        RUTAS[f"{_j['slug']}_privacidad"] = (f"juegos/{_j['slug']}/privacidad/", f"en/games/{_j['slug']}/privacy/")

T = {  # Textos cortos de la interfaz
    "juegos": {"es": "Juegos", "en": "Games"},
    "novedades": {"es": "Novedades", "en": "News"},
    "prensa": {"es": "Prensa", "en": "Press"},
    "contacto": {"es": "Contacto", "en": "Contact"},
    "legal": {"es": "Legal", "en": "Legal"},
    "saltar": {"es": "Saltar al contenido", "en": "Skip to content"},
    "idioma": {"es": "English", "en": "Español"},
    "ver_juegos": {"es": "Ver los juegos", "en": "See the games"},
    "ver_intro": {"es": "Ver la intro", "en": "Watch the intro"},
    "pronto": {"es": "pronto", "en": "soon"},
    "ficha": {"es": "Ver ficha", "en": "View game"},
    "todas_novedades": {"es": "Todas las novedades", "en": "All news"},
    "actualizado": {"es": "Última actualización", "en": "Last updated"},
    "resumen": {"es": "En pocas palabras", "en": "In short"},
    "sin_cookies": {"es": "Esta web no usa cookies ni rastreadores.", "en": "This site uses no cookies or trackers."},
    "politicas": {"es": "Políticas", "en": "Policies"},
    "privacidad_de": {"es": "Privacidad de", "en": "Privacy –"},
    "hueco": {"es": "[correo del estudio]", "en": "[studio email]"},
    "volver": {"es": "Volver al inicio", "en": "Back to home"},
    "jugar": {"es": "Jugar ahora", "en": "Play now"},
    "kofi": {"es": "Invítanos a un café", "en": "Buy us a coffee"},
    "kofi_nota": {
        "es": "Nuestros juegos en la web son gratis y sin anuncios. Si te gustan, puedes apoyarnos.",
        "en": "Our web games are free and ad-free. If you enjoy them, you can support us.",
    },
    "jugar_navegador": {"es": "Jugar en el navegador", "en": "Play in your browser"},
    "pantalla_completa": {"es": "Pantalla completa", "en": "Fullscreen"},
    "jugar_nota": {
        "es": "Gratis y sin anuncios. Funciona en el navegador del PC y del móvil (mejor en horizontal). "
              "La primera vez descarga unos {MB} MB; tu progreso se guarda en este navegador.",
        "en": "Free and ad-free. Works in desktop and mobile browsers (best in landscape). "
              "The first time it downloads about {MB} MB; your progress is saved in this browser.",
    },
}

TAMANOS = {}  # ruta de imagen generada -> (ancho, alto), para poner width/height en las etiquetas

# Huella del CSS para que los navegadores no usen una copia vieja tras cada cambio.
VERSION_CSS = hashlib.md5((RAIZ / "estatico/estilo.css").read_bytes()).hexdigest()[:8]

ESTADO_CLASE = {"disponible": "cian", "prueba": "oro", "desarrollo": "naranja", "concepto": "morado"}


def esc(texto):
    return html.escape(texto, quote=True)


def rel(desde, hasta):
    """Ruta relativa entre dos rutas del sitio ('' es la raíz; las carpetas terminan en '/')."""
    profundidad = desde.count("/")
    return ("../" * profundidad + hasta) or "./"


def url(pid, lang, desde):
    return rel(desde, RUTAS[pid][LANGS.index(lang)])


def boton_kofi(lang, clase="boton kofi"):
    """Enlace normal (sin el widget de Ko-fi) para no cargar scripts de terceros."""
    if not C.KOFI:
        return ""
    return f'<a class="{clase}" href="{esc(C.KOFI)}" rel="noopener" target="_blank">☕ {T["kofi"][lang]}</a>'


def correo(lang):
    if C.CORREO:
        return f'<a href="mailto:{esc(C.CORREO)}">{esc(C.CORREO)}</a>'
    return f'<span class="hueco">{T["hueco"][lang]}</span>'


# --- Imágenes -----------------------------------------------------------------

def imagen_juego(slug, nombre, lang):
    return f"img/juegos/{slug}/" + Path(nombre.format(lang=lang)).stem + ".webp"


def procesar_imagenes():
    destino = SALIDA / "img"
    (destino / "marca").mkdir(parents=True, exist_ok=True)

    icono = Image.open(FUENTES / "marca/icono_512.png").convert("RGBA")
    for lado in (32, 180, 192, 512):
        icono.resize((lado, lado), Image.NEAREST if lado == 512 else Image.LANCZOS).save(
            destino / f"marca/icono_{lado}.png")
    encabezado = Image.open(FUENTES / "marca/encabezado_4096x2304.png").convert("RGB")
    encabezado.resize((2048, 1152), Image.NEAREST).save(destino / "marca/encabezado_2048.png", optimize=True)
    encabezado.resize((1024, 576), Image.LANCZOS).save(destino / "marca/encabezado_1024.webp", quality=88)
    # Imagen para compartir en redes (1200x630), recortada del centro.
    social = encabezado.resize((1200, 675), Image.LANCZOS).crop((0, 22, 1200, 652))
    social.save(destino / "marca/compartir_1200x630.jpg", quality=88)

    for juego in C.JUEGOS:
        slug = juego["slug"]
        nombres = {n.format(lang=lang) for n in juego["imagenes"] for lang in LANGS}
        for nombre in sorted(nombres):
            img = Image.open(FUENTES / "juegos" / slug / nombre).convert("RGB")
            limite = (720, 1280) if juego["vertical"] else (1280, 720)
            img.thumbnail(limite, Image.LANCZOS)
            salida = destino / "juegos" / slug / (Path(nombre).stem + ".webp")
            salida.parent.mkdir(parents=True, exist_ok=True)
            img.save(salida, quality=86, method=6)
            TAMANOS[salida.relative_to(SALIDA).as_posix()] = img.size


def copiar_descargas():
    """Material de prensa en tamaño original y vídeos de la intro."""
    d = SALIDA / "descargas"
    d.mkdir(parents=True, exist_ok=True)
    shutil.copy2(FUENTES / "marca/icono_512.png", d / "starving-games-icono-512.png")
    shutil.copy2(FUENTES / "marca/encabezado_4096x2304.png", d / "starving-games-encabezado-4096x2304.png")
    shutil.copy2(FUENTES / "marca/intro_horizontal_2520x1440.mp4", d / "starving-games-intro-2520x1440.mp4")
    shutil.copy2(FUENTES / "marca/intro_vertical_1440x2520.mp4", d / "starving-games-intro-1440x2520.mp4")
    for juego in C.JUEGOS:
        for nombre in sorted({n.format(lang=lang) for n in juego["imagenes"] for lang in LANGS}):
            shutil.copy2(FUENTES / "juegos" / juego["slug"] / nombre,
                         d / f"{juego['slug']}-{Path(nombre).stem}.png")


# --- Plantilla ------------------------------------------------------------------

def pagina(pid, lang, titulo, cuerpo, descripcion=None, clase=""):
    ruta = RUTAS[pid][LANGS.index(lang)]
    otra = url(pid, OTRO[lang], ruta)
    raiz = rel(ruta, "")
    descripcion = descripcion or C.DESCRIPCION[lang][:155]
    titulo_completo = f"{titulo} · STARVING GAMES" if pid != "inicio" else f"STARVING GAMES · {C.LEMA[lang]}"

    def actual(p):
        seccion = "juegos" if pid.startswith("juego_") else "legal" if pid in RUTAS and RUTAS[pid][0].startswith("legal/") else pid
        return ' aria-current="page"' if p == seccion else ""

    nav = "".join(f'<a href="{url(p, lang, ruta)}"{actual(p)}>{T[p][lang]}</a>'
                  for p in ("juegos", "novedades", "prensa", "contacto", "legal"))

    extra = ""
    if SITIO:
        extra = (f'<link rel="canonical" href="{SITIO}/{ruta}">\n'
                 f'<link rel="alternate" hreflang="es" href="{SITIO}/{RUTAS[pid][0]}">\n'
                 f'<link rel="alternate" hreflang="en" href="{SITIO}/{RUTAS[pid][1]}">\n'
                 f'<meta property="og:image" content="{SITIO}/img/marca/compartir_1200x630.jpg">\n'
                 f'<meta property="og:url" content="{SITIO}/{ruta}">\n')

    pie_legal = " · ".join(
        f'<a href="{url(p, lang, ruta)}">{esc(C.LEGAL[k][lang]["titulo"])}</a>'
        for p, k in (("privacidad", "privacidad"), ("terminos", "terminos"), ("borrar", "borrar"), ("anuncios", "anuncios")))

    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(titulo_completo)}</title>
<meta name="description" content="{esc(descripcion)}">
<meta name="theme-color" content="#0b0612">
<meta property="og:type" content="website">
<meta property="og:site_name" content="STARVING GAMES">
<meta property="og:title" content="{esc(titulo_completo)}">
<meta property="og:description" content="{esc(descripcion)}">
{extra}<link rel="icon" type="image/png" sizes="32x32" href="{raiz}img/marca/icono_32.png">
<link rel="icon" type="image/png" sizes="192x192" href="{raiz}img/marca/icono_192.png">
<link rel="apple-touch-icon" href="{raiz}img/marca/icono_180.png">
<link rel="stylesheet" href="{raiz}estilo.css?v={VERSION_CSS}">
</head>
<body class="{clase}">
<a class="saltar" href="#contenido">{T["saltar"][lang]}</a>
<header class="cabecera">
  <a class="marca" href="{url('inicio', lang, ruta)}"><img src="{raiz}img/marca/icono_192.png" alt="" width="40" height="40"><span>STARVING <b>GAMES</b></span></a>
  <nav class="menu" aria-label="{'Principal' if lang == 'es' else 'Main'}">{nav}</nav>
  <a class="idioma" href="{otra}" hreflang="{OTRO[lang]}" lang="{OTRO[lang]}">{T["idioma"][lang]}</a>
</header>
<main id="contenido">
{cuerpo}
</main>
<footer class="pie">
  <p class="pie-marca"><img src="{raiz}img/marca/icono_192.png" alt="" width="32" height="32"> STARVING GAMES · <span>{C.LEMA[lang]}</span></p>
  {f'<p class="pie-kofi">{boton_kofi(lang, "kofi-enlace")}</p>' if C.KOFI else ''}
  <p class="pie-legal">{pie_legal}</p>
  <p class="pie-nota">{T["sin_cookies"][lang]} · <a href="{url('contacto', lang, ruta)}">{T["contacto"][lang]}</a> · © 2026 STARVING GAMES</p>
</footer>
</body>
</html>
"""


def escribir(pid, lang, contenido_html):
    ruta = RUTAS[pid][LANGS.index(lang)]
    archivo = SALIDA / ruta / "index.html"
    archivo.parent.mkdir(parents=True, exist_ok=True)
    archivo.write_text(contenido_html, encoding="utf-8")


# --- Piezas ---------------------------------------------------------------------

def etiqueta_estado(juego, lang):
    return f'<span class="estado {ESTADO_CLASE[juego["estado"]]}">{C.ESTADOS[juego["estado"]][lang]}</span>'


def botones_tienda(juego, lang):
    partes = []
    for tienda, enlace in juego["tiendas"].items():
        if enlace:
            partes.append(f'<a class="boton tienda" href="{esc(enlace)}">{tienda}</a>')
        else:
            partes.append(f'<span class="boton tienda apagado">{tienda} · {T["pronto"][lang]}</span>')
    return f'<div class="tiendas">{"".join(partes)}</div>'


def etiqueta_img(ruta, archivo, alt, clase="", perezosa=True):
    ancho, alto = TAMANOS[archivo]
    carga = ' loading="lazy" decoding="async"' if perezosa else ' fetchpriority="high"'
    clase = f' class="{clase}"' if clase else ""
    return f'<img{clase} src="{rel(ruta, archivo)}" alt="{esc(alt)}" width="{ancho}" height="{alto}"{carga}>'


def portada_juego(juego, lang, ruta, grande=False):
    if juego["imagenes"]:
        clase = "captura vertical" if juego["vertical"] else "captura"
        return etiqueta_img(ruta, imagen_juego(juego["slug"], juego["imagenes"][0], lang), juego["nombre"], clase,
                            perezosa=not grande)
    return f'<div class="sin-imagen {juego["slug"]}" role="img" aria-label="{esc(juego["nombre"])}"><span>{esc(juego["nombre"])}</span></div>'


def tarjetas_juegos(lang, ruta):
    tarjetas = []
    for j in C.JUEGOS:
        enlace = url(f"juego_{j['slug']}", lang, ruta)
        tarjetas.append(f"""<article class="tarjeta juego">
  <a class="tarjeta-img" href="{enlace}" tabindex="-1" aria-hidden="true">{portada_juego(j, lang, ruta)}</a>
  <div class="tarjeta-texto">
    <p class="meta">{etiqueta_estado(j, lang)} <span>{esc(j['genero'][lang])}</span></p>
    <h3><a href="{enlace}">{esc(j['nombre'])}</a></h3>
    <p>{esc(j['corto'][lang])}</p>
    <p class="plataformas">{' · '.join((['Web'] if j.get('web') else []) + list(j['tiendas']))}</p>
    {f'<a class="boton principal pequeno" href="{enlace}#jugar">▶ {T["jugar"][lang]}</a>' if j.get('web') else ''}
  </div>
</article>""")
    return f'<div class="rejilla">{"".join(tarjetas)}</div>'


def lista_novedades(lang, ruta, limite=None):
    items = []
    for n in C.NOVEDADES[:limite]:
        enlace = ""
        if n.get("juego"):
            j = next(x for x in C.JUEGOS if x["slug"] == n["juego"])
            enlace = f' <a href="{url("juego_" + j["slug"], lang, ruta)}">{esc(j["nombre"])} →</a>'
        if n.get("video"):
            enlace = f' <a href="{url("inicio", lang, ruta)}#intro">{T["ver_intro"][lang]} →</a>'
        items.append(f"""<article class="novedad">
  <time datetime="{n['fecha']}">{fecha(n['fecha'], lang)}</time>
  <h3>{esc(n['titulo'][lang])}</h3>
  <p>{esc(n['texto'][lang])}{enlace}</p>
</article>""")
    return f'<div class="novedades">{"".join(items)}</div>'


MESES = {
    "es": ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre",
           "noviembre", "diciembre"],
    "en": ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
           "November", "December"],
}


def fecha(iso, lang):
    a, m, d = (int(x) for x in iso.split("-"))
    return f"{d} de {MESES['es'][m - 1]} de {a}" if lang == "es" else f"{MESES['en'][m - 1]} {d}, {a}"


def rellenar_legal(texto, lang, ruta):
    politicas = [f'<li><a href="{url(j["slug"] + "_privacidad", lang, ruta)}">{esc(j["nombre"])}</a></li>'
                 for j in C.JUEGOS if j["privacidad"]]
    anuncios = [f'<li><a href="{url("juego_" + s, lang, ruta)}">{esc(next(j["nombre"] for j in C.JUEGOS if j["slug"] == s))}</a>: {esc(t[lang])}</li>'
                for s, t in C.JUEGOS_CON_ANUNCIOS.items()]
    reemplazos = {
        "{CORREO}": correo(lang),
        "{URL_BORRAR}": url("borrar", lang, ruta),
        "{URL_JUGAR}": url("juego_dyeflow", lang, ruta) + "#jugar",
        "{URL_ANUNCIOS}": url("anuncios", lang, ruta),
        "{URL_APPADS}": rel(ruta, "app-ads.txt"),
        "{GOOGLE_PRIV}": C.GOOGLE_PRIV,
        "{GOOGLE_SOCIOS}": C.GOOGLE_SOCIOS,
        "{GOOGLE_ANUNCIOS}": C.GOOGLE_ANUNCIOS,
        "{GITHUB_PRIV}": C.GITHUB_PRIV,
        "{URL_TERMINOS}": url("terminos", lang, ruta),
        "{LISTA_POLITICAS}": f'<ul>{"".join(politicas)}</ul>',
        "{LISTA_ANUNCIOS}": f'<ul>{"".join(anuncios)}</ul>',
    }
    for clave, valor in reemplazos.items():
        texto = texto.replace(clave, valor)
    return texto


# --- Páginas ----------------------------------------------------------------------

def p_inicio(lang):
    ruta = RUTAS["inicio"][LANGS.index(lang)]
    raiz = rel(ruta, "")
    cuerpo = f"""
<section class="portada">
  <picture>
    <source media="(max-width: 700px)" srcset="{raiz}img/marca/encabezado_1024.webp">
    <img src="{raiz}img/marca/encabezado_2048.png" alt="STARVING GAMES · Hungry for play" width="2048" height="1152" fetchpriority="high">
  </picture>
  <div class="chispas" aria-hidden="true"></div>
</section>
<section class="bienvenida envoltura">
  <h1 class="lema">{C.LEMA[lang]}</h1>
  <p class="entradilla">{esc(C.DESCRIPCION[lang])}</p>
  <div class="acciones">
    <a class="boton principal" href="{url('juegos', lang, ruta)}">{T['ver_juegos'][lang]}</a>
    <a class="boton" href="#intro">▶ {T['ver_intro'][lang]}</a>
  </div>
</section>
<section class="envoltura" aria-labelledby="t-juegos">
  <h2 id="t-juegos">{T['juegos'][lang]}</h2>
  {tarjetas_juegos(lang, ruta)}
</section>
<section class="envoltura" aria-labelledby="t-novedades">
  <h2 id="t-novedades">{T['novedades'][lang]}</h2>
  {lista_novedades(lang, ruta, 3)}
  <p><a href="{url('novedades', lang, ruta)}">{T['todas_novedades'][lang]} →</a></p>
</section>
<section class="envoltura" id="intro" aria-labelledby="t-intro">
  <h2 id="t-intro">{T['ver_intro'][lang]}</h2>
  <video class="video" controls preload="none" playsinline poster="{raiz}img/marca/encabezado_1024.webp">
    <source src="{raiz}descargas/starving-games-intro-2520x1440.mp4" type="video/mp4">
  </video>
</section>
"""
    escribir("inicio", lang, pagina("inicio", lang, C.LEMA[lang], cuerpo, clase="inicio"))


def p_juegos(lang):
    ruta = RUTAS["juegos"][LANGS.index(lang)]
    intro = ("Juegos con sabor arcade. Estos son los que estamos cocinando."
             if lang == "es" else
             "Games with an arcade flavor. These are the ones we're cooking.")
    cuerpo = f"""<section class="envoltura">
  <h1>{T['juegos'][lang]}</h1>
  <p class="entradilla">{intro}</p>
  {tarjetas_juegos(lang, ruta)}
</section>"""
    escribir("juegos", lang, pagina("juegos", lang, T["juegos"][lang], cuerpo, intro))


def reproductor(juego, lang, ruta):
    """Recuadro con el juego web. El juego solo se descarga al pulsar «Jugar»."""
    if not juego.get("web"):
        return ""
    carpeta = RAIZ / "juegos_web" / juego["slug"]
    mb = round(sum(f.stat().st_size for f in carpeta.iterdir()) / 1e6)
    juego_url = rel(ruta, f"jugar/{juego['slug']}/index.html")
    portada = rel(ruta, imagen_juego(juego["slug"], juego["imagenes"][-1], lang))
    return f"""<section class="envoltura" id="jugar" aria-labelledby="t-jugar">
  <h2 id="t-jugar">{T['jugar_navegador'][lang]}</h2>
  <div class="reproductor" data-src="{juego_url}" data-titulo="{esc(juego['nombre'])}">
    <img src="{portada}" alt="" loading="lazy">
    <button type="button" class="boton principal jugar-boton">▶ {T['jugar'][lang]}</button>
  </div>
  <div class="reproductor-barra">
    <p class="nota">{T['jugar_nota'][lang].replace('{MB}', str(mb))}</p>
    <button type="button" class="boton completa" hidden>⛶ {T['pantalla_completa'][lang]}</button>
  </div>
</section>
<script>
(function () {{
  var caja = document.querySelector('.reproductor');
  var completa = document.querySelector('.reproductor-barra .completa');
  caja.querySelector('.jugar-boton').addEventListener('click', function () {{
    var marco = document.createElement('iframe');
    marco.src = caja.dataset.src;
    marco.title = caja.dataset.titulo;
    marco.allow = 'fullscreen; autoplay; gamepad';
    marco.addEventListener('load', function () {{ marco.focus({{ preventScroll: true }}); }});
    caja.replaceChildren(marco);
    caja.classList.add('activo');
    caja.scrollIntoView({{ block: 'center', behavior: 'smooth' }});
    if (caja.requestFullscreen) completa.hidden = false;
    if (window.matchMedia('(max-width: 760px)').matches && caja.requestFullscreen) {{
      caja.requestFullscreen().catch(function () {{}});
    }}
  }});
  completa.addEventListener('click', function () {{
    caja.requestFullscreen().then(function () {{
      if (screen.orientation && screen.orientation.lock) screen.orientation.lock('landscape').catch(function () {{}});
    }}).catch(function () {{}});
    var marco = caja.querySelector('iframe'); if (marco) marco.focus({{ preventScroll: true }});
  }});
}})();
</script>"""


def p_juego(juego, lang):
    pid = f"juego_{juego['slug']}"
    ruta = RUTAS[pid][LANGS.index(lang)]
    galeria = ""
    if len(juego["imagenes"]) > 1:
        imgs = "".join(
            f'<a href="{rel(ruta, imagen_juego(juego["slug"], n, lang))}">{etiqueta_img(ruta, imagen_juego(juego["slug"], n, lang), juego["nombre"])}</a>'
            for n in juego["imagenes"][1:])
        galeria = f'<div class="galeria {"vertical" if juego["vertical"] else ""}">{imgs}</div>'
    nota = f'<p class="nota-img">{esc(juego["nota"][lang])}</p>' if juego.get("nota") else ""

    politicas = []
    if juego["privacidad"]:
        politicas.append(f'<a href="{url(juego["slug"] + "_privacidad", lang, ruta)}">{esc(C.LEGAL[juego["slug"] + "_privacidad"][lang]["titulo"])}</a>')
    if juego["slug"] in C.JUEGOS_CON_ANUNCIOS:
        politicas.append(f'<a href="{url("anuncios", lang, ruta)}">{esc(C.LEGAL["anuncios"][lang]["titulo"])}</a>')
    politicas.append(f'<a href="{url("borrar", lang, ruta)}">{esc(C.LEGAL["borrar"][lang]["titulo"])}</a>')
    politicas.append(f'<a href="{url("terminos", lang, ruta)}">{esc(C.LEGAL["terminos"][lang]["titulo"])}</a>')

    parrafos = "".join(f"<p>{esc(p)}</p>" for p in juego["largo"][lang])
    cuerpo = f"""<article class="envoltura ficha {'es-vertical' if juego['vertical'] else ''}">
  <div class="ficha-img">{portada_juego(juego, lang, ruta, grande=True)}{nota}</div>
  <div class="ficha-texto">
    <p class="meta">{etiqueta_estado(juego, lang)} <span>{esc(juego['genero'][lang])}</span></p>
    <h1>{esc(juego['nombre'])}</h1>
    <p class="formato">{esc(juego['formato'][lang])}</p>
    <p class="entradilla">{esc(juego['corto'][lang])}</p>
    {parrafos}
    {f'<div class="acciones"><a class="boton principal" href="#jugar">▶ {T["jugar_navegador"][lang]}</a></div>' if juego.get('web') else ''}
    {botones_tienda(juego, lang)}
  </div>
</article>
{reproductor(juego, lang, ruta)}
<section class="envoltura">
  {galeria}
  {f'<aside class="apoyo"><p>{T["kofi_nota"][lang]}</p>{boton_kofi(lang)}</aside>' if C.KOFI else ''}
  <h2>{T['politicas'][lang]}</h2>
  <p class="enlaces-politicas">{' · '.join(politicas)}</p>
</section>"""
    escribir(pid, lang, pagina(pid, lang, juego["nombre"], cuerpo, juego["corto"][lang]))


def p_legal_doc(pid, clave, lang):
    ruta = RUTAS[pid][LANGS.index(lang)]
    doc = C.LEGAL[clave][lang]
    resumen = "".join(f"<li>{esc(r)}</li>" for r in doc["resumen"])
    fecha = doc.get("actualizado", C.ACTUALIZADO[lang])
    cuerpo = f"""<article class="envoltura legal">
  <h1>{esc(doc['titulo'])}</h1>
  <p class="fecha">{T['actualizado'][lang]}: {fecha}</p>
  <aside class="resumen"><h2>{T['resumen'][lang]}</h2><ul>{resumen}</ul></aside>
  {rellenar_legal(doc['cuerpo'], lang, ruta)}
</article>"""
    escribir(pid, lang, pagina(pid, lang, doc["titulo"], cuerpo, " ".join(doc["resumen"])[:155]))


def p_legal(lang):
    ruta = RUTAS["legal"][LANGS.index(lang)]
    tarjetas = []
    docs = [("privacidad", "privacidad"), ("terminos", "terminos"), ("borrar", "borrar"), ("anuncios", "anuncios")]
    docs += [(f"{j['slug']}_privacidad", f"{j['slug']}_privacidad") for j in C.JUEGOS if j["privacidad"]]
    for pid, clave in docs:
        d = C.LEGAL[clave][lang]
        tarjetas.append(f'<a class="tarjeta doc" href="{url(pid, lang, ruta)}"><h3>{esc(d["titulo"])}</h3><p>{esc(d["resumen"][0])}</p></a>')
    intro = ("Todas las políticas del estudio y de cada juego, en español y en inglés."
             if lang == "es" else "Every studio and game policy, in English and Spanish.")
    cuerpo = f"""<section class="envoltura">
  <h1>{T['legal'][lang]}</h1>
  <p class="entradilla">{intro}</p>
  <div class="rejilla docs">{''.join(tarjetas)}</div>
</section>"""
    escribir("legal", lang, pagina("legal", lang, T["legal"][lang], cuerpo, intro))


def p_novedades(lang):
    ruta = RUTAS["novedades"][LANGS.index(lang)]
    cuerpo = f"""<section class="envoltura estrecha">
  <h1>{T['novedades'][lang]}</h1>
  {lista_novedades(lang, ruta)}
</section>"""
    escribir("novedades", lang, pagina("novedades", lang, T["novedades"][lang], cuerpo))


PALETA = [("Violeta noche", "Night violet", "#0b0612"), ("Morado cartucho", "Cartridge purple", "#5f4895"),
          ("Oro", "Gold", "#ffc93c"), ("Naranja brasa", "Ember orange", "#ff7a1f"), ("Rojo", "Red", "#e83b3b"),
          ("Cian", "Cyan", "#3be8d0")]

ESLOGANES = [("Hungry for play.", "Hambre de jugar."), ("Pixel-perfect. Never full.", "Pixel a pixel. Nunca saciados."),
             ("We don't play games. We devour them.", "No jugamos videojuegos: los devoramos."),
             ("Bite-sized games, endless hunger.", "Juegos de un bocado, hambre infinita.")]


def p_prensa(lang):
    ruta = RUTAS["prensa"][LANGS.index(lang)]
    raiz = rel(ruta, "")
    es = lang == "es"
    texto_prensa = (
        "STARVING GAMES es un estudio independiente centrado en juegos en pixel art para móviles y PC. Su identidad, "
        "un cartucho de videojuego con un mordisco, resume su filosofía: experiencias cortas, intensas y adictivas, "
        "diseñadas píxel a píxel para jugadores con hambre de jugar." if es else
        "STARVING GAMES is an independent studio focused on pixel-art games for mobile and PC. Its identity, a game "
        "cartridge with a bite taken out of it, sums up its philosophy: short, intense and addictive experiences, "
        "designed pixel by pixel for players who are hungry for play.")
    datos = [("Estudio", "Studio", "STARVING GAMES"), ("Fundado", "Founded", "2026"),
             ("Plataformas", "Platforms", "Google Play · Steam"), ("Estilo", "Style", "Pixel art" if es else "Pixel art"),
             ("Contacto", "Contact", None)]
    filas = "".join(f"<dt>{a if es else b}</dt><dd>{v if v else correo(lang)}</dd>" for a, b, v in datos)
    descargas = [
        ("starving-games-icono-512.png", "Icono 512×512 (PNG)", "Icon 512×512 (PNG)"),
        ("starving-games-encabezado-4096x2304.png", "Encabezado 4096×2304 (PNG)", "Header 4096×2304 (PNG)"),
        ("starving-games-intro-2520x1440.mp4", "Intro horizontal 2520×1440 (MP4, 13 MB)", "Landscape intro 2520×1440 (MP4, 13 MB)"),
        ("starving-games-intro-1440x2520.mp4", "Intro vertical 1440×2520 (MP4, 13 MB)", "Portrait intro 1440×2520 (MP4, 13 MB)"),
    ]
    lista = "".join(f'<li><a href="{raiz}descargas/{f}" download>{a if es else b}</a></li>' for f, a, b in descargas)
    capturas = []
    for j in C.JUEGOS:
        for n in j["imagenes"]:
            nombre = n.format(lang=lang)
            capturas.append(f'<a href="{raiz}descargas/{j["slug"]}-{Path(nombre).stem}.png" download>{etiqueta_img(ruta, imagen_juego(j["slug"], n, lang), j["nombre"])}<span>{esc(j["nombre"])}</span></a>')
    paleta = "".join(f'<li><span class="muestra" style="background:{c}"></span><b>{a if es else b}</b><code>{c}</code></li>' for a, b, c in PALETA)
    esloganes = "".join(f"<li><b>{e}</b> <span>{s}</span></li>" for e, s in ESLOGANES)
    cuerpo = f"""<section class="envoltura">
  <h1>{T['prensa'][lang]}</h1>
  <p class="entradilla">{texto_prensa}</p>
  <div class="prensa-columnas">
    <div><h2>{'Datos' if es else 'Fact sheet'}</h2><dl class="datos">{filas}</dl></div>
    <div><h2>{'Descargas' if es else 'Downloads'}</h2><ul class="descargas">{lista}</ul></div>
  </div>
  <h2>{'Logo' if es else 'Logo'}</h2>
  <div class="logos">
    <img src="{raiz}img/marca/icono_512.png" alt="{'Icono de STARVING GAMES' if es else 'STARVING GAMES icon'}" width="160" height="160">
    <img src="{raiz}img/marca/encabezado_1024.webp" alt="{'Encabezado de STARVING GAMES' if es else 'STARVING GAMES header'}" class="ancho">
  </div>
  <p class="nota">{'Usa el logo sin deformarlo ni cambiar sus colores. Para escalar el pixel art, usa múltiplos enteros (×2, ×3…).' if es else 'Please keep the logo undistorted and in its original colors. Scale the pixel art by whole numbers (×2, ×3…).'}</p>
  <h2>{'Colores' if es else 'Colors'}</h2>
  <ul class="paleta">{paleta}</ul>
  <h2>{'Eslóganes' if es else 'Taglines'}</h2>
  <ul class="esloganes">{esloganes}</ul>
  <h2>{'Capturas de los juegos' if es else 'Game screenshots'}</h2>
  <div class="capturas">{''.join(capturas)}</div>
</section>"""
    escribir("prensa", lang, pagina("prensa", lang, T["prensa"][lang], cuerpo, texto_prensa[:155]))


def p_contacto(lang):
    ruta = RUTAS["contacto"][LANGS.index(lang)]
    es = lang == "es"
    faq = "".join(f"<details><summary>{esc(q)}</summary><p>{rellenar_legal(a, lang, ruta)}</p></details>"
                  for q, a in C.FAQ[lang])
    cuerpo = f"""<section class="envoltura estrecha">
  <h1>{T['contacto'][lang]}</h1>
  <p class="entradilla">{'¿Dudas, errores, prensa o ideas? Escríbenos y te respondemos lo antes posible.' if es else 'Questions, bugs, press or ideas? Write to us and we will get back to you as soon as we can.'}</p>
  <p class="correo-grande">{correo(lang)}</p>
  {f'<aside class="apoyo"><p>{T["kofi_nota"][lang]}</p>{boton_kofi(lang)}</aside>' if C.KOFI else ''}
  <p class="nota">{'Para pedir que borremos tus datos, sigue' if es else 'To ask us to delete your data, follow'} <a href="{url('borrar', lang, ruta)}">{esc(C.LEGAL['borrar'][lang]['titulo'])}</a>.</p>
  <h2>{'Preguntas frecuentes' if es else 'FAQ'}</h2>
  <div class="faq">{faq}</div>
</section>"""
    escribir("contacto", lang, pagina("contacto", lang, T["contacto"][lang], cuerpo))


def p_404():
    cuerpo = """<!doctype html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>404 · STARVING GAMES</title><link rel="stylesheet" href="/estilo.css"><meta name="robots" content="noindex"></head>
<body><main class="envoltura estrecha error404">
<img src="/img/marca/icono_192.png" alt="" width="128" height="128">
<h1>404</h1>
<p>Esta página se la ha comido alguien. · Someone ate this page.</p>
<p><a class="boton principal" href="/">Volver al inicio</a> <a class="boton" href="/en/">Back to home</a></p>
</main></body></html>
"""
    (SALIDA / "404.html").write_text(cuerpo, encoding="utf-8")


# --- Principal --------------------------------------------------------------------

def main():
    # Se vacía docs/ sin borrar la carpeta, por si un servidor local la tiene abierta.
    SALIDA.mkdir(exist_ok=True)
    for hijo in SALIDA.iterdir():
        shutil.rmtree(hijo) if hijo.is_dir() else hijo.unlink()
    shutil.copytree(RAIZ / "estatico", SALIDA, dirs_exist_ok=True)
    procesar_imagenes()
    copiar_descargas()
    for lang in LANGS:
        p_inicio(lang)
        p_juegos(lang)
        for juego in C.JUEGOS:
            p_juego(juego, lang)
            if juego["privacidad"]:
                p_legal_doc(f"{juego['slug']}_privacidad", f"{juego['slug']}_privacidad", lang)
        p_legal(lang)
        for clave in ("privacidad", "terminos", "borrar", "anuncios"):
            p_legal_doc(clave, clave, lang)
        p_novedades(lang)
        p_prensa(lang)
        p_contacto(lang)
    p_404()
    for juego in C.JUEGOS:
        if juego.get("web"):
            shutil.copytree(RAIZ / "juegos_web" / juego["slug"], SALIDA / "jugar" / juego["slug"])
    if SITIO:
        urls = "".join(f"<url><loc>{SITIO}/{r}</loc></url>" for par in RUTAS.values() for r in par)
        (SALIDA / "sitemap.xml").write_text(
            f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>',
            encoding="utf-8")
    paginas = len(list(SALIDA.rglob("index.html")))
    print(f"Web generada en docs/: {paginas} páginas.")
    if not C.CORREO:
        print("AVISO: falta el correo de contacto (CORREO en tools/contenido.py).")


if __name__ == "__main__":
    main()
