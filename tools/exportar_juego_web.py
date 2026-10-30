"""Exporta un juego de Godot a web (HTML5) y lo deja en juegos_web/<slug>/ para que la web lo publique.

    python tools/exportar_juego_web.py dyeflow

No toca la carpeta del juego: saca su último commit (git archive HEAD) a una carpeta temporal, le añade el
preset «Web» de tools/preset_web.cfg y exporta desde ahí. Así lo que se publica es siempre una versión
guardada, aunque otra sesión esté trabajando en el juego.
Después, `python tools/construir.py` copia el juego a docs/jugar/<slug>/.
"""
import io
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
JUEGOS = RAIZ.parent
GODOT = Path(r"C:\Users\ander\AndroidStudioProjects\Godot_4.7.2\Godot_v4.7.2-stable_win64_console.exe")

# slug -> carpeta del juego y título de la pestaña del navegador
PROYECTOS = {
    "dyeflow": {"carpeta": "Dyeflow", "titulo": "Dyeflow · STARVING GAMES"},
}


def main(slug):
    datos = PROYECTOS[slug]
    repo = JUEGOS / datos["carpeta"]
    commit = subprocess.run(["git", "-C", str(repo), "rev-parse", "--short", "HEAD"],
                            capture_output=True, text=True, check=True).stdout.strip()
    archivo = subprocess.run(["git", "-C", str(repo), "archive", "HEAD"], capture_output=True, check=True).stdout

    with tempfile.TemporaryDirectory() as tmp:
        copia = Path(tmp) / "proyecto"
        with tarfile.open(fileobj=io.BytesIO(archivo)) as tar:
            tar.extractall(copia, filter="data")

        presets = copia / "export_presets.cfg"
        texto = presets.read_text(encoding="utf-8")
        siguiente = len(re.findall(r"^\[preset\.\d+\]$", texto, flags=re.M))
        plantilla = (RAIZ / "tools/preset_web.cfg").read_text(encoding="utf-8")
        # El preset Web excluye lo mismo que el de Android del juego.
        excluir = re.search(r'^exclude_filter="(.*)"$', texto, flags=re.M)
        plantilla = plantilla.replace("{N}", str(siguiente)).replace("{EXCLUIR}", excluir.group(1) if excluir else "")
        presets.write_text(texto.rstrip() + "\n\n" + plantilla, encoding="utf-8")

        salida = Path(tmp) / "web"
        salida.mkdir()
        subprocess.run([str(GODOT), "--headless", "--path", str(copia), "--import"], capture_output=True)
        r = subprocess.run([str(GODOT), "--headless", "--path", str(copia), "--export-release", "Web",
                            str(salida / "index.html")], capture_output=True, text=True)
        if not (salida / "index.wasm").exists():
            print(r.stdout[-3000:], r.stderr[-3000:])
            sys.exit("La exportación web ha fallado.")

        html = salida / "index.html"
        html.write_text(re.sub(r"<title>.*?</title>", f"<title>{datos['titulo']}</title>",
                               html.read_text(encoding="utf-8"), count=1), encoding="utf-8")

        destino = RAIZ / "juegos_web" / slug
        if destino.exists():
            shutil.rmtree(destino)
        shutil.copytree(salida, destino)
        (destino / "VERSION.txt").write_text(f"{datos['carpeta']} commit {commit}\n", encoding="utf-8")

    total = sum(f.stat().st_size for f in destino.iterdir()) / 1e6
    print(f"{datos['carpeta']} (commit {commit}) exportado a juegos_web/{slug}/: {total:.1f} MB")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "dyeflow")
