from pathlib import Path

import numpy as np
from fastembed import TextEmbedding

modelo = TextEmbedding(model_name="jinaai/jina-embeddings-v2-base-es")


def trocear(texto):
    """Un fragmento por párrafo, sin los títulos sueltos."""
    parrafos = [p.strip() for p in texto.split("\n\n")]
    return [p for p in parrafos if p and not p.startswith("#")]


def construir_indice(carpeta=Path("datos/politicas")):
    fragmentos = []
    for ruta in sorted(carpeta.glob("*.md")):
        for texto in trocear(ruta.read_text(encoding="utf-8")):
            fragmentos.append({"fuente": f"politicas/{ruta.name}", "texto": texto})
    vectores = np.array(list(modelo.embed([f["texto"] for f in fragmentos])))
    return fragmentos, vectores / np.linalg.norm(vectores, axis=1, keepdims=True)


def buscar(pregunta, fragmentos, vectores, k=3):
    consulta = next(modelo.embed([pregunta]))
    consulta = consulta / np.linalg.norm(consulta)
    similitudes = vectores @ consulta
    orden = np.argsort(-similitudes)[:k]
    return [(fragmentos[i], float(similitudes[i])) for i in orden]
