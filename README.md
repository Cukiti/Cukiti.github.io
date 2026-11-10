# STARVING GAMES — web del estudio

Web estática en español e inglés: portada, juegos, novedades, prensa, contacto y todas las políticas
(privacidad, términos, borrado de datos, anuncios y `app-ads.txt`). Sin cookies, sin analítica y sin recursos
externos. Pensada para **GitHub Pages** (publica la carpeta `docs/`).

## Cómo se cambia

1. Textos, juegos, novedades y políticas: `tools/contenido.py`.
2. Estilo: `estatico/estilo.css`. Archivos de la raíz (`app-ads.txt`, `robots.txt`): `estatico/`.
3. Capturas nuevas de un juego: añádelas a `tools/traer_fuentes.py` y ejecuta `python tools/traer_fuentes.py`.
4. Juego jugable en la web: `python tools/exportar_juego_web.py dyeflow` exporta el **último commit** de Dyeflow
   (sin tocar su carpeta) a `juegos_web/dyeflow/`. Vuelve a ejecutarlo cuando el juego tenga una versión nueva.
   Sale sin hilos (GitHub Pages no permite las cabeceras que los necesitan) y sin anuncios ni compras.
5. Genera la web: `python tools/construir.py` (vuelve a crear `docs/` entera; no se edita a mano).
6. Para verla: `python -m http.server 8765 -d docs` y abre http://127.0.0.1:8765/

## Direcciones estables

| Página | Español | Inglés |
|---|---|---|
| Privacidad de Dyeflow (la que pide Google Play) | `/juegos/dyeflow/privacidad/` | `/en/games/dyeflow/privacy/` |
| Privacidad de Greedy Tower (la que pide Google Play) | `/juegos/greedytower/privacidad/` | `/en/games/greedytower/privacy/` |
| Borrar tus datos (la que pide Google Play) | `/legal/borrar-datos/` | `/en/legal/delete-data/` |
| Privacidad general | `/legal/privacidad/` | `/en/legal/privacy/` |
| Términos | `/legal/terminos/` | `/en/legal/terms/` |
| Anuncios | `/legal/anuncios/` | `/en/legal/ads/` |
| app-ads.txt | `/app-ads.txt` | — |

No cambies estas rutas una vez publicadas: Google Play las tiene guardadas.

## Dónde está publicada

- **https://starvinggames.com** (dominio comprado en Cloudflare el 30-10-2026; caduca el 30-10-2027).
- GitHub Pages: repositorio público `Cukiti/Cukiti.github.io`, rama `main`, carpeta `/docs`. Cada `git push`
  la actualiza en uno o dos minutos. `https://cukiti.github.io` redirige al dominio.
- DNS en Cloudflare, en modo «solo DNS» (nube gris): cuatro registros A y cuatro AAAA de GitHub Pages en la raíz
  y `www` como CNAME a `cukiti.github.io`. No actives el proxy naranja: GitHub no podría renovar el certificado.
- `estatico/CNAME` le dice a GitHub qué dominio usar; no lo borres.
- Más adelante, el servidor de juego (Oracle, Nakama) irá en un subdominio, por ejemplo `api.starvinggames.com`.
