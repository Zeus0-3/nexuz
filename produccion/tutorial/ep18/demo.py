r"""Episodio 18. Demo de publicar: usa el .gitignore REAL de NexuZ en un repositorio de juguete
que se crea en una carpeta temporal (no toca el repositorio de NexuZ ni usa red ni caché).
Correr desde la raíz: .venv\Scripts\python.exe produccion\tutorial\ep18\demo.py
"""
import os
import shutil
import subprocess
import tempfile
from pathlib import Path

RAIZ = Path.cwd()
FECHA = "2026-01-01T12:00:00"
ENTORNO = dict(os.environ, GIT_AUTHOR_DATE=FECHA, GIT_COMMITTER_DATE=FECHA)
PERFIL = ["-c", "user.name=Demo NexuZ", "-c", "user.email=demo@example.com", "-c", "core.autocrlf=false"]


def git(carpeta, *args):
    r = subprocess.run(["git", *PERFIL, *args], cwd=carpeta, env=ENTORNO,
                       capture_output=True, text=True, encoding="utf-8")
    return (r.stdout + r.stderr).strip()


def crear(carpeta, ruta, texto):
    p = carpeta / ruta
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(texto.encode("utf-8"))


print("== 1. Los tres archivos del episodio ==")
for nombre in (".gitignore", "NOTICE.md", "LICENSE"):
    lineas = (RAIZ / nombre).read_text(encoding="utf-8").splitlines()
    print(f"{nombre}: {len(lineas)} líneas")
print("Primera línea útil de LICENSE:", (RAIZ / "LICENSE").read_text(encoding="utf-8").split("\n")[0].strip())

with tempfile.TemporaryDirectory() as tmp:
    repo = Path(tmp) / "juguete"
    repo.mkdir()
    print("\n== 2. git init en una carpeta de juguete ==")
    print(git(repo, "init", "-b", "main").replace(repo.as_posix(), "<carpeta temporal>/juguete"))
    shutil.copyfile(RAIZ / ".gitignore", repo / ".gitignore")

    # Archivos de mentira: unos se publican y otros no
    crear(repo, "README.md", "# Juguete\n")
    crear(repo, "nexuz.py", "print('hola')\n")
    crear(repo, ".env", "CLAVE=secreta-de-ejemplo\n")
    crear(repo, "__pycache__/nexuz.cpython-312.pyc", "x")
    crear(repo, "datos/cache/consulta.json", "{}")
    crear(repo, "libros/curso/_book/index.html", "<html></html>")
    crear(repo, "produccion/ep01/salida/video.mp4", "x")
    crear(repo, "resultados/borrador.txt", "x")
    crear(repo, "resultados/evaluacion/final.csv", "a,b\n")

    print("\n== 3. git status: lo que git ve como nuevo (lo ignorado no aparece) ==")
    print(git(repo, "status", "--short", "-uall"))

    print("\n== 4. git check-ignore -v: qué línea de .gitignore ignora cada archivo ==")
    for ruta in (".env", "__pycache__/nexuz.cpython-312.pyc", "datos/cache/consulta.json",
                 "libros/curso/_book/index.html", "produccion/ep01/salida/video.mp4",
                 "resultados/borrador.txt", "resultados/evaluacion/final.csv"):
        res = git(repo, "check-ignore", "-v", ruta)
        print(f"{ruta:42s} -> {res.split(chr(9))[0] if res else 'NO se ignora (se publica)'}")

    print("\n== 5. git add + git commit + git log ==")
    git(repo, "add", ".")
    print(git(repo, "commit", "-m", "Primer commit: README, código y .gitignore").splitlines()[0].split("]")[0] + "]")
    print(git(repo, "log", "--format=%h %an %ad %s", "--date=short"))
    print("Archivos que quedaron guardados en el commit:")
    print(git(repo, "ls-files"))

print("\n== 6. Comandos de subida (solo de ejemplo, NO se ejecutan; el repo aún no se publica) ==")
for comando in ("git remote add origin https://github.com/zeus0-3/nexuz.git",
                "git branch -M main",
                "git push -u origin main"):
    print("$", comando)
