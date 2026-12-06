"""Una sola llamada al LLM por sesion: propone como acotar la busqueda."""
import concurrent.futures as cf
import json
import ollama

MODELOS = {"rapido": "gemma3:4b", "cuidadoso": "qwen3.5:9b"}
LIMITE = 180  # segundos maximos de espera (qwen con 6 grupos tarda >120 s)

# Forma que debe tener la respuesta del LLM
ESQUEMA = {
    "type": "object",
    "properties": {
        "pregunta": {"type": "string"},
        "opciones": {"type": "array", "items": {
            "type": "object",
            "properties": {"texto": {"type": "string"},
                           "consulta_acotada": {"type": "string"}},
            "required": ["texto", "consulta_acotada"]}},
    },
    "required": ["pregunta", "opciones"],
}


def respaldo(grupos, consulta):
    """Respuesta fija sin LLM: una opcion por grupo con su etiqueta."""
    opciones = [{"texto": g["etiqueta"], "consulta_acotada": f"{consulta} {g['etiqueta']}"}
                for g in grupos]
    return {"pregunta": "¿Cuál de estos temas se acerca más a lo que buscas?",
            "opciones": opciones, "generado_por_llm": False}


def valido(r, grupos):
    """Revisa que haya una opcion por grupo y ninguna consulta vacia."""
    ops = r.get("opciones", [])
    return len(ops) == len(grupos) and all(o.get("consulta_acotada", "").strip() for o in ops)


def preguntar_enfoque(grupos, consulta, modo, modelo="cuidadoso"):
    """grupos: [{'etiqueta': str, 'titulos': [str]}]. Devuelve {pregunta, opciones, generado_por_llm}."""
    nombre = MODELOS.get(modelo, modelo)
    lista = "\n".join(f"{i+1}. {g['etiqueta']}: " + "; ".join(g.get("titulos", [])[:3])
                      for i, g in enumerate(grupos))
    texto = (f"Un {modo} busco: '{consulta}'. Los articulos se agruparon asi:\n{lista}\n"
             f"Escribe en espanol una pregunta corta para que elija enfoque y exactamente "
             f"{len(grupos)} opciones, una por grupo y en el mismo orden, cada una con una "
             "consulta_acotada en ingles para OpenAlex. No juzgues la calidad de los articulos.")
    try:
        nombres = [m.model for m in ollama.list().models]
        if not any(n.startswith(nombre) for n in nombres):
            return respaldo(grupos, consulta)  # modelo no instalado
        ex = cf.ThreadPoolExecutor(1)  # hilo aparte para poder cortar por tiempo
        tarea = ex.submit(ollama.chat, model=nombre, format=ESQUEMA, think=False,
                          messages=[{"role": "user", "content": texto}])
        ex.shutdown(wait=False)
        r = tarea.result(timeout=LIMITE)
        datos = json.loads(r.message.content)
    except Exception:
        return respaldo(grupos, consulta)  # Ollama apagado, lento o JSON roto
    if not valido(datos, grupos):
        return respaldo(grupos, consulta)
    datos["generado_por_llm"] = True
    return datos
