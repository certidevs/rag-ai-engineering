"""Índice de los fragmentos del corpus, con dos vectores cada uno, en Qdrant.

- cargar_corpus(ruta): lee corpus.jsonl y deja fuera las versiones sustituidas.
- Indice(corpus, idioma, carpeta, modelo, coleccion, cliente): guarda por cada fragmento
  un vector denso (por significado), otro disperso (BM25, por palabras) y su acceso.
  Sin corpus, solo sirve para buscar en una colección o un alias que ya existen.
- Indice.buscar(pregunta, k, modo, perfil): los k fragmentos con más puntuación. modo
  puede ser "significado", "palabras" o "hibrida", que fusiona las dos listas con RRF.
  Con un perfil, Qdrant solo puntúa los fragmentos que ese perfil puede ver.
- Indice.quitar(fuentes) e Indice.agregar(corpus): cambian el índice sin rehacerlo.
- cambiar_alias(cliente, alias, coleccion): hace que el alias apunte a otra colección.
"""

import json
import re
import uuid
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


def cambiar_alias(cliente: QdrantClient, alias: str, coleccion: str) -> None:
    operaciones = []
    if alias in [a.alias_name for a in cliente.get_aliases().aliases]:
        borrar = models.DeleteAlias(alias_name=alias)
        operaciones.append(models.DeleteAliasOperation(delete_alias=borrar))
    crear = models.CreateAlias(collection_name=coleccion, alias_name=alias)
    operaciones.append(models.CreateAliasOperation(create_alias=crear))
    cliente.update_collection_aliases(change_aliases_operations=operaciones)


def identificador(fragmento: dict) -> str:
    """El mismo fragmento cae en el mismo punto y los nuevos no pisan a los viejos."""
    return str(uuid.uuid5(uuid.NAMESPACE_URL, fragmento["id"]))


class Indice:
    def __init__(
        self,
        corpus: list[dict] | None = None,
        idioma: str = "spanish",
        carpeta: Path = Path("indice_hibrido"),
        modelo: str = MODELO,
        coleccion: str = COLECCION,
        cliente: QdrantClient | None = None,
    ):
        self.coleccion = coleccion
        self.denso = TextEmbedding(modelo)
        self.cliente = cliente or QdrantClient(path=str(carpeta))
        media = 1.0
        if corpus:
            palabras = [len(re.findall(r"\w+", f["texto"])) for f in corpus]
            media = sum(palabras) / len(palabras)
        self.bm25 = Bm25("Qdrant/bm25", language=idioma, avg_len=media)
        if corpus is None:
            return
        if self.cliente.collection_exists(coleccion):
            self.cliente.delete_collection(coleccion)
        self.cliente.create_collection(
            collection_name=coleccion,
            vectors_config={
                "significado": models.VectorParams(
                    size=self.denso.embedding_size, distance=models.Distance.COSINE
                )
            },
            sparse_vectors_config={
                "palabras": models.SparseVectorParams(modifier=models.Modifier.IDF)
            },
        )
        self.agregar(corpus)

    def agregar(self, corpus: list[dict]) -> None:
        textos = [f["texto"] for f in corpus]
        vectores = zip(self.denso.embed(textos), self.bm25.embed(textos))
        self.cliente.upsert(
            collection_name=self.coleccion,
            points=[
                models.PointStruct(
                    id=identificador(f),
                    vector={"significado": d.tolist(), "palabras": disperso(p)},
                    payload={
                        "fuente": f["fuente"],
                        "acceso": f["acceso"],
                        "texto": f["texto"],
                    },
                )
                for f, (d, p) in zip(corpus, vectores)
            ],
        )

    def quitar(self, fuentes: set[str]) -> None:
        condicion = models.FieldCondition(
            key="fuente", match=models.MatchAny(any=sorted(fuentes))
        )
        self.cliente.delete(
            collection_name=self.coleccion,
            points_selector=models.FilterSelector(filter=models.Filter(must=[condicion])),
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
            collection_name=self.coleccion, limit=k, query_filter=filtro, **peticion
        )
        return [{**p.payload, "puntuacion": p.score} for p in respuesta.points]
