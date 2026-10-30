# STARVING GAMES — web del estudio

Web estática en español e inglés: portada, juegos, novedades, prensa, contacto y todas las políticas
(privacidad, términos, borrado de datos, anuncios y `app-ads.txt`). Sin cookies, sin analítica y sin recursos
externos. Pensada para **GitHub Pages** (publica la carpeta `docs/`).

## Cómo se cambia

1. Textos, juegos, novedades y políticas: `tools/contenido.py`.
2. Estilo: `estatico/estilo.css`. Archivos de la raíz (`app-ads.txt`, `robots.txt`): `estatico/`.
3. Capturas nuevas de un juego: añádelas a `tools/traer_fuentes.py` y ejecuta `python tools/traer_fuentes.py`.
4. Genera la web: `python tools/construir.py` (vuelve a crear `docs/` entera; no se edita a mano).
5. Para verla: `python -m http.server 8765 -d docs` y abre http://127.0.0.1:8765/

## Direcciones estables

| Página | Español | Inglés |
|---|---|---|
| Privacidad de Dyeflow (la que pide Google Play) | `/juegos/dyeflow/privacidad/` | `/en/games/dyeflow/privacy/` |
| Borrar tus datos (la que pide Google Play) | `/legal/borrar-datos/` | `/en/legal/delete-data/` |
| Privacidad general | `/legal/privacidad/` | `/en/legal/privacy/` |
| Términos | `/legal/terminos/` | `/en/legal/terms/` |
| Anuncios | `/legal/anuncios/` | `/en/legal/ads/` |
| app-ads.txt | `/app-ads.txt` | — |

No cambies estas rutas una vez publicadas: Google Play las tiene guardadas.

## Publicar en GitHub Pages (necesita permiso del usuario)

`app-ads.txt` tiene que estar en la **raíz del dominio**. Por eso el repositorio debe llamarse
`Cukiti.github.io` (web en `https://cukiti.github.io/`) o usar un dominio propio. Un repositorio con otro nombre
quedaría en `https://cukiti.github.io/otro-nombre/` y AdMob no encontraría el archivo.

1. Crear el repositorio público `Cukiti.github.io` en GitHub y subir esta carpeta.
2. En GitHub: *Settings › Pages › Build and deployment › Deploy from a branch › main / docs*.
3. Poner la dirección final en `SITIO` (en `tools/construir.py`) y volver a generar: así salen las etiquetas
   para compartir en redes y el `sitemap.xml`.
4. Con dominio propio: añadir `estatico/CNAME` con el dominio y configurar el DNS.
