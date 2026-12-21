"""Vectoriza el corpus con un modelo de fastembed y busca por similitud coseno.

- cargar_corpus(): lee corpus.jsonl, un fragmento por línea.
- indexar(corpus, nombre, prefijo_texto, prefijo_pregunta): un vector por fragmento,
  con el tiempo que tarda.
- buscar(indice, pregunta, k): los k fragmentos más parecidos a la pregunta,
  con su puntuación.
"""

import json
import time
from pathlib import Path

import numpy as np
from fastembed import TextEmbedding


def cargar_corpus(ruta: Path = Path("corpus.jsonl")) -> list[dict]:
    lineas = ruta.read_text(encoding="utf-8").splitlines()
    return [json.loads(linea) for linea in lineas]


def indexar(
    corpus: list[dict],
    nombre: str,
    prefijo_texto: str = "",
    prefijo_pregunta: str = "",
) -> dict:
    modelo = TextEmbedding(model_name=nombre)
    inicio = time.perf_counter()
    textos = [prefijo_texto + f["texto"] for f in corpus]
    vectores = np.array(list(modelo.embed(textos)))
    segundos = time.perf_counter() - inicio
    vectores = vectores / np.linalg.norm(vectores, axis=1, keepdims=True)
    return {
        "nombre": nombre,
        "corpus": corpus,
        "modelo": modelo,
        "vectores": vectores,
        "segundos": segundos,
        "prefijo_pregunta": prefijo_pregunta,
    }


def buscar(indice: dict, pregunta: str, k: int = 3) -> list[dict]:
    v = next(indice["modelo"].embed([indice["prefijo_pregunta"] + pregunta]))
    puntos = indice["vectores"] @ (v / np.linalg.norm(v))
    mejores = np.argsort(-puntos)[:k]
    return [{**indice["corpus"][i], "puntuacion": float(puntos[i])} for i in mejores]
