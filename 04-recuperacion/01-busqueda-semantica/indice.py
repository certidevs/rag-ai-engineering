"""Índice de búsqueda por significado, con los fragmentos guardados en Qdrant.

- cargar_corpus(ruta): lee corpus.jsonl y deja fuera las versiones sustituidas.
- Indice(corpus, carpeta): vectoriza cada fragmento y lo guarda en Qdrant.
- Indice.buscar(pregunta, k): los k fragmentos más parecidos a la pregunta.
"""

import json
from pathlib import Path

from fastembed import TextEmbedding
from qdrant_client import QdrantClient, models

MODELO = "jinaai/jina-embeddings-v2-base-es"
COLECCION = "brujula"


def cargar_corpus(ruta: Path = Path("corpus.jsonl")) -> list[dict]:
    lineas = ruta.read_text(encoding="utf-8").splitlines()
    registros = [json.loads(linea) for linea in lineas]
    return [r for r in registros if not r["sustituido_por"]]


class Indice:
    def __init__(self, corpus: list[dict], carpeta: Path = Path("indice_significado")):
        self.modelo = TextEmbedding(MODELO)
        vectores = self.modelo.embed([f["texto"] for f in corpus])
        self.cliente = QdrantClient(path=str(carpeta))
        if self.cliente.collection_exists(COLECCION):
            self.cliente.delete_collection(COLECCION)
        self.cliente.create_collection(
            collection_name=COLECCION,
            vectors_config=models.VectorParams(size=768, distance=models.Distance.COSINE),
        )
        self.cliente.upsert(
            collection_name=COLECCION,
            points=[
                models.PointStruct(
                    id=i,
                    vector=vector.tolist(),
                    payload={"fuente": f["fuente"], "texto": f["texto"]},
                )
                for i, (f, vector) in enumerate(zip(corpus, vectores))
            ],
        )

    def buscar(self, pregunta: str, k: int = 5) -> list[dict]:
        vector = next(self.modelo.embed([pregunta])).tolist()
        puntos = self.cliente.query_points(
            collection_name=COLECCION, query=vector, limit=k
        ).points
        return [{**p.payload, "puntuacion": p.score} for p in puntos]
