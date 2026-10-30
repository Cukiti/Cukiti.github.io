"""Copia a fuentes/ las imágenes y vídeos que usa la web (marca y capturas de los juegos).

Se ejecuta a mano cuando cambian las capturas de un juego:
    python tools/traer_fuentes.py
Después, `python tools/construir.py` genera la web en docs/.
"""
import shutil
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
JUEGOS = RAIZ.parent
MARCA = Path(r"C:\Users\ander\AppData\Roaming\Claude\scratch-workspaces\fa64722b-9cdc-4dce-a688-5f27d2cf3a09"
             r"\9d9629fa-a4eb-4d70-a558-fd0987a873c1\scratch-2026-10-30-a69cca\output")

COPIAS = {
    # Marca
    MARCA / "google_play/starving_games_icono_512x512.png": "marca/icono_512.png",
    MARCA / "google_play/starving_games_encabezado_4096x2304.png": "marca/encabezado_4096x2304.png",
    MARCA / "starving_games_intro_horizontal_2520x1440.mp4": "marca/intro_horizontal_2520x1440.mp4",
    MARCA / "starving_games_intro_vertical_1440x2520.mp4": "marca/intro_vertical_1440x2520.mp4",
    MARCA / "textos_promocionales.md": "marca/textos_promocionales.md",
    # Dyeflow
    JUEGOS / "Dyeflow/docs/tienda/icono_512.png": "juegos/dyeflow/icono.png",
    JUEGOS / "Dyeflow/docs/tienda/capturas_es_1080/1_titulo.png": "juegos/dyeflow/es_1.png",
    JUEGOS / "Dyeflow/docs/tienda/capturas_es_1080/2_mezclas.png": "juegos/dyeflow/es_2.png",
    JUEGOS / "Dyeflow/docs/tienda/capturas_es_1080/3_compuerta.png": "juegos/dyeflow/es_3.png",
    JUEGOS / "Dyeflow/docs/tienda/capturas_es_1080/4_sin_fin.png": "juegos/dyeflow/es_4.png",
    JUEGOS / "Dyeflow/docs/tienda/capturas_en_1080/1_titulo.png": "juegos/dyeflow/en_1.png",
    JUEGOS / "Dyeflow/docs/tienda/capturas_en_1080/2_mezclas.png": "juegos/dyeflow/en_2.png",
    JUEGOS / "Dyeflow/docs/tienda/capturas_en_1080/3_compuerta.png": "juegos/dyeflow/en_3.png",
    JUEGOS / "Dyeflow/docs/tienda/capturas_en_1080/4_sin_fin.png": "juegos/dyeflow/en_4.png",
}


def main():
    for origen, destino in COPIAS.items():
        final = RAIZ / "fuentes" / destino
        final.parent.mkdir(parents=True, exist_ok=True)
        if not origen.exists():
            print(f"FALTA  {origen}")
            continue
        shutil.copy2(origen, final)
        print(f"ok     {destino}")


if __name__ == "__main__":
    main()
