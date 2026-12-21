"""Índice de los fragmentos del corpus, con dos vectores cada uno, en Qdrant.

- cargar_corpus(ruta): lee corpus.jsonl y deja fuera las versiones sustituidas.
- Indice(corpus, idioma, carpeta): guarda por cada fragmento un vector denso (por
  significado), otro disperso (BM25, por palabras) y su nivel de acceso.
- Indice.buscar(pregunta, k, modo, perfil): los k fragmentos con más puntuación. modo
  puede ser "significado", "palabras" o "hibrida", que fusiona las dos listas con RRF.
  Con un perfil, Qdrant solo puntúa los fragmentos que ese perfil puede ver.
"""

import json
import re
from pathlib import Path

from fastembed import TextEmbedding
from fastembed.sparse.bm25 import Bm25
from qdrant_client import QdrantClient, models

MODELO = "jinaai/jina-embeddings-v2-base-es"
COLECCION = "brujula"
ACCESOS_POR_PERFIL = {
    "cliente": ["publico"],
    "empleado": ["publico", "interno"],
    "direccion": ["publico", "interno", "direccion"],
}


def cargar_corpus(ruta: Path = Path("corpus.jsonl")) -> list[dict]:
    lineas = ruta.read_text(encoding="utf-8").splitlines()
    registros = [json.loads(linea) for linea in lineas]
    return [r for r in registros if not r["sustituido_por"]]


def disperso(vector) -> models.SparseVector:
    return models.SparseVector(
        indices=vector.indices.tolist(), values=vector.values.tolist()
    )


def filtro_de(perfil: str | None) -> models.Filter | None:
    if perfil is None:
        return None
    accesos = ACCESOS_POR_PERFIL[perfil]
    condicion = models.FieldCondition(key="acceso", match=models.MatchAny(any=accesos))
    return models.Filter(must=[condicion])


class Indice:
    def __init__(
        self,
        corpus: list[dict],
        idioma: str = "spanish",
        carpeta: Path = Path("indice_hibrido"),
    ):
        textos = [f["texto"] for f in corpus]
        media = sum(len(re.findall(r"\w+", t)) for t in textos) / len(textos)
        self.denso = TextEmbedding(MODELO)
        self.bm25 = Bm25("Qdrant/bm25", language=idioma, avg_len=media)
        vectores = zip(self.denso.embed(textos), self.bm25.embed(textos))
        self.cliente = QdrantClient(path=str(carpeta))
        if self.cliente.collection_exists(COLECCION):
            self.cliente.delete_collection(COLECCION)
        self.cliente.create_collection(
            collection_name=COLECCION,
            vectors_config={
                "significado": models.VectorParams(
                    size=768, distance=models.Distance.COSINE
                )
            },
            sparse_vectors_config={
                "palabras": models.SparseVectorParams(modifier=models.Modifier.IDF)
            },
        )
        self.cliente.upsert(
            collection_name=COLECCION,
            points=[
                models.PointStruct(
                    id=i,
                    vector={"significado": d.tolist(), "palabras": disperso(p)},
                    payload={
                        "fuente": f["fuente"],
                        "acceso": f["acceso"],
                        "texto": f["texto"],
                    },
                )
                for i, (f, (d, p)) in enumerate(zip(corpus, vectores))
            ],
        )

    def buscar(
        self, pregunta: str, k: int = 5, modo: str = "hibrida", perfil: str | None = None
    ) -> list[dict]:
        filtro = filtro_de(perfil)
        consultas = {}
        if modo != "palabras":
            consultas["significado"] = next(self.denso.embed([pregunta])).tolist()
        if modo != "significado":
            consultas["palabras"] = disperso(next(self.bm25.query_embed(pregunta)))
        if modo == "hibrida":
            peticion = {
                "prefetch": [
                    models.Prefetch(query=consulta, using=nombre, limit=20, filter=filtro)
                    for nombre, consulta in consultas.items()
                ],
                "query": models.FusionQuery(fusion=models.Fusion.RRF),
            }
        else:
            peticion = {"query": consultas[modo], "using": modo}
        respuesta = self.cliente.query_points(
            collection_name=COLECCION, limit=k, query_filter=filtro, **peticion
        )
        return [{**p.payload, "puntuacion": p.score} for p in respuesta.points]
