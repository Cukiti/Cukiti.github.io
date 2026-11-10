# Web de STARVING GAMES — Estado

**Fase:** publicada el 30-10-2026 en https://starvinggames.com (dominio en Cloudflare, DNS solo DNS; GitHub Pages desde `main/docs` del repositorio público `Cukiti/Cukiti.github.io`).

## Decidido por el usuario (30-10-2026)
- Secciones: portada, fichas de los juegos, novedades, prensa, contacto con preguntas frecuentes y políticas.
- Alojamiento: GitHub Pages (gratis, sin mantenimiento) con dominio propio starvinggames.com comprado en Cloudflare. Oracle se deja para cuando haga falta un servidor
  propio (Nakama, clasificaciones, online).
- Responsable en las políticas: STARVING GAMES (no Cukiti).
- Correo de contacto: developercukiti@gmail.com (puesto el 30-10-2026).

- 30-10-2026: el usuario quitó de la web Lumbra, Colmadón, Castoff y GreedyTower; quedan Dyeflow y Coinflung. Después quitó también Coinflung: solo queda Dyeflow.

- 30-10-2026: **la web se queda sin anuncios** (ni banners ni anuncios en el juego web). El dinero viene de
  Google Play (AdMob y «Quitar anuncios»); la web es escaparate de la marca. Posible más adelante: Dyeflow en
  CrazyGames/Poki, solo si el usuario lo pide.
- 30-10-2026: botón de apoyo voluntario de Ko-fi (https://ko-fi.com/starvinggames) en Contacto, ficha de Dyeflow y pie; enlace simple, sin widget ni rastreadores.

## Hecho
- Páginas en español e inglés generadas con `tools/construir.py` desde `tools/contenido.py`.
- Política de privacidad de Dyeflow puesta al día con lo decidido el 30-10: anuncios recompensados opcionales
  de AdMob, compra «Quitar anuncios» por Google Play, consentimiento en Europa y público infantil.
- Página de borrado de datos con los pasos, qué se borra, qué se conserva y plazos (lo que pide Google Play).
- `app-ads.txt` preparado con la línea de AdMob comentada hasta tener el ID de editor.
- Probado en el navegador en escritorio (1366 px) y móvil (375 px): sin desplazamiento horizontal y sin
  enlaces rotos.

- **Dyeflow jugable en la web** (30-10-2026, decisión del usuario: juego completo): botón «Jugar» en la ficha que
  carga el juego en un recuadro 16:9 con pantalla completa. Exportado con `tools/exportar_juego_web.py` desde el
  commit indicado en `juegos_web/dyeflow/VERSION.txt` (44 MB). Probado en escritorio y móvil: menú, nivel 1 superado
  y progreso guardado en el navegador. La política de Dyeflow explica la versión web (sin anuncios ni compras).

- **Intro nueva** (30-10-2026): MP4 de 2520×1440 y 1440×2520 a 60 fps (generador en `Dyeflow/tools/intro/`, copia en la carpeta de marca). El vídeo de la portada usa 7:4. Dyeflow web reexportado (commit a787761) con la intro nítida, el menú vivo y la accesibilidad. Subido el 30-10 y comprobado en starvinggames.com.

- **31-10-2026:** Dyeflow web reexportado (commit e11c41f: 26 niveles, lava, gemas, power-ups y cosméticos); ficha y novedad nueva «lava, gemas y cosméticos». Probado en local (menú y cosméticos) y subido.

## Falta (la web ya está publicada)
1. **ID de editor de AdMob** → quitar la almohadilla de la última línea de `estatico/app-ads.txt`.
2. Revisar los textos legales (los escribió Claude; no son asesoría legal). No hay ley aplicable ni dirección
   postal en los términos; añadirlas si el usuario lo quiere.

## Compromisos que la política de Dyeflow pide al juego
La política describe cómo funcionará Dyeflow con anuncios; el juego tiene que cumplirlo al implementarlos:
- Opción en Ajustes para cambiar el consentimiento de anuncios (formulario UMP de Google).
- Botón «Restaurar compras» (lo menciona la página de contacto).
- Anuncios no personalizados y aptos para familias si juega un menor (según la edad que se declare en Play Console).
- Internet solo para anuncios y compra; sin analítica propia.
Si algo de esto cambia, hay que cambiar la política antes de publicar la actualización.

- **10-11-2026:** ficha de Greedy Tower (en desarrollo), política de privacidad propia, términos con clasificaciones y página de borrado que distingue el apodo y las alturas guardadas en el servidor. Capturas verticales del juego.

## Más adelante
- Reto del día y clasificaciones en la web, página para apuntarse a las pruebas cerradas.
- Políticas propias de cada juego cuando se publique.
