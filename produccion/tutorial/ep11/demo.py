r"""Demo del episodio 11: sesiones y el flujo completo. Solo usa la caché; no gasta saldo.
Correr desde la raíz del repo: .venv\Scripts\python.exe produccion\tutorial\ep11\demo.py
Todo lo que se guarda va a una carpeta temporal: no toca datos/ ni resultados/ reales."""
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))   # raíz del repo

import httpx

from pasos import paso6_metricas
from v3 import exportar, flujo, sesion

llamadas = []   # cuántas veces intentó ir a internet


def internet_falso(*args, **kwargs):
    llamadas.append(args[0])
    raise RuntimeError("sin internet en la demo")


httpx.get = internet_falso
tmp = Path(tempfile.mkdtemp())
sesion.SESIONES = tmp / "sesiones"
paso6_metricas.ETIQUETAS = tmp / "etiquetas"
exportar.RESULTADOS = tmp / "resultados"

CONSULTA = '"earth-to-air heat exchanger" OR "earth-air heat exchanger"'

print("== 1. Nueva sesión: busca (caché) y guarda el JSON ==")
s = sesion.nueva({"pregunta": CONSULTA, "modo": "estudiante", "intencion": "como_lo_hicieron"})
sid = s["id"]
print("id:", sid, "| paso:", s["paso"], "| registros:", len(s["registros"]))
archivo = sesion.SESIONES / f"{sid}.json"
print("archivo guardado:", archivo.name, "| existe:", archivo.exists())
print("historial:", sesion.historial())
print("abrir() devuelve la misma sesión:", sesion.abrir(sid)["pregunta"] == CONSULTA)

print("\n== 2. enfoque: grupos y pregunta (sin LLM, con el respaldo) ==")
v = flujo.enfoque({"id": sid, "sin_llm": True})
print("paso:", v["paso"], "| grupos:", len(v["grupos"]), "| puntos del mapa:", len(v["puntos"]))
for i, g in enumerate(v["grupos"]):
    print(f"  grupo {i}: {g['etiqueta']}")
print("pregunta:", v["pregunta"]["pregunta"])
print("segunda llamada devuelve lo ya calculado:", flujo.enfoque({"id": sid, "sin_llm": True}) == v)

print("\n== 3. elegir: ronda 1 a ciegas ==")
v = flujo.elegir({"id": sid, "opcion": 0})
print("paso:", v["paso"], "| ronda:", v["ronda"], "| tarjetas:", len(v["tarjetas"]))
print("llaves de una tarjeta:", list(v["tarjetas"][0]))
print("¿trae el 'por qué'?", "por_que" in v["tarjetas"][0])
indices = [t["i"] for t in v["tarjetas"]]

print("\n== 4. ronda: dejo 3, tiro el resto ==")
d = {"id": sid, "dejados": indices[:3], "tirados": indices[3:]}
v = flujo.ronda(d)
print("ronda:", v["ronda"], "| tarjetas nuevas:", len(v["tarjetas"]), "| repetidas:", len(set(indices) & {t["i"] for t in v["tarjetas"]}))
print("suben:", v["aviso"]["suben"])
print("bajan:", v["aviso"]["bajan"])
nuevos = [t["i"] for t in v["tarjetas"]]
v = flujo.ronda({"id": sid, "dejados": nuevos[:2], "tirados": nuevos[2:], "terminar": True})
print("con terminar=True salta a:", v["paso"])

print("\n== 5. resultado: lista de lectura ==")
print("lista:", len(v["lista"]), "documentos | nodos del grafo:", len(v["red"]["nodos"]))
for r in v["lista"][:3]:
    print(f"  {r['titulo'][:60]} ({r['anio']}) por qué: {', '.join(r['por_que'])}")

print("\n== 6. Retomar: la sesión guardada recuerda dónde iba ==")
g = sesion.abrir(sid)
print("paso guardado:", g["paso"], "| rondas:", len(g["rondas"]), "| conceptos:", len(g["conceptos"]))

print("\n== 7. exportar_sesion ==")
for ruta in flujo.exportar_sesion({"id": sid})["archivos"]:
    print(Path(ruta).name, "-", Path(ruta).stat().st_size > 0)

print("\n== 8. Modo general (evaluación): la pregunta tal cual ==")
import time
time.sleep(1.1)   # los id son la hora al segundo
s2 = sesion.nueva({"pregunta": CONSULTA, "modo": "estudiante", "intencion": "como_lo_hicieron"})
flujo.enfoque({"id": s2["id"], "sin_llm": True})
flujo.elegir({"id": s2["id"], "general": True})
print("opcion:", sesion.abrir(s2["id"])["opcion"])
print("llamadas a internet:", len(llamadas))
