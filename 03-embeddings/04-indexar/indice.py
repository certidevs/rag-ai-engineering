"""Guarda el corpus en Qdrant y lo mantiene al día, solo con lo que cambia.

- cargar_corpus(ruta): lee corpus.jsonl, un fragmento por línea.
- id_fragmento(registro): ID fijo del fragmento, sacado de su documento, su acceso
  y su texto.
- sincronizar(cliente, corpus, modelo): guarda los fragmentos nuevos, borra los que
  ya no están y devuelve cuántos ha hecho de cada cosa.
- buscar(cliente, modelo, pregunta, k): los k fragmentos más parecidos a la pregunta.
"""

import json
import uuid
from pathlib import Path

from qdrant_client import models

COLECCION = "brujula"
MODELO = "jinaai/jina-embeddings-v2-base-es"
TAMANO_LOTE = 64


def cargar_corpus(ruta: Path = Path("corpus.jsonl")) -> list[dict]:
    lineas = ruta.read_text(encoding="utf-8").splitlines()
    return [json.loads(linea) for linea in lineas]


def id_fragmento(registro: dict) -> str:
    """El mismo documento, con el mismo acceso y texto, siempre da el mismo ID."""
    contenido = "\n".join([registro["fuente"], registro["acceso"], registro["texto"]])
    return str(uuid.uuid5(uuid.NAMESPACE_URL, contenido))


def ids_guardados(cliente) -> set[str]:
    ids = set()
    siguiente = None
    while True:
        puntos, siguiente = cliente.scroll(
            collection_name=COLECCION,
            limit=256,
            offset=siguiente,
            with_payload=False,
            with_vectors=False,
        )
        ids.update(str(punto.id) for punto in puntos)
        if siguiente is None:
            return ids


def sincronizar(cliente, corpus: list[dict], modelo) -> dict:
    if not cliente.collection_exists(COLECCION):
        cliente.create_collection(
            collection_name=COLECCION,
            vectors_config=models.VectorParams(size=768, distance=models.Distance.COSINE),
        )
    esperados = {id_fragmento(r): r for r in corpus}
    guardados = ids_guardados(cliente)
    nuevos = [r for i, r in esperados.items() if i not in guardados]
    sobran = list(guardados - set(esperados))
    for inicio in range(0, len(nuevos), TAMANO_LOTE):
        lote = nuevos[inicio : inicio + TAMANO_LOTE]
        vectores = modelo.embed([r["texto"] for r in lote])
        puntos = [
            models.PointStruct(
                id=id_fragmento(r),
                vector=vector.tolist(),
                payload={"fuente": r["fuente"], "acceso": r["acceso"], "texto": r["texto"]},
            )
            for r, vector in zip(lote, vectores)
        ]
        cliente.upsert(collection_name=COLECCION, points=puntos)
    if sobran:
        cliente.delete(
            collection_name=COLECCION,
            points_selector=models.PointIdsList(points=sobran),
        )
    return {
        "nuevos": len(nuevos),
        "borrados": len(sobran),
        "sin_cambios": len(esperados) - len(nuevos),
    }


def buscar(cliente, modelo, pregunta: str, k: int = 3) -> list[dict]:
    vector = next(modelo.embed([pregunta]))
    resultados = cliente.query_points(
        collection_name=COLECCION,
        query=vector.tolist(),
        limit=k,
    ).points
    return [{**p.payload, "puntuacion": p.score} for p in resultados]
