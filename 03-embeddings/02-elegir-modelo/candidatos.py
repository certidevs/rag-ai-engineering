"""Compara jina con dos modelos más recientes, cada uno con los prefijos de su ficha.

Cuenta los aciertos y mira si query_embed() o passage_embed() de fastembed
devuelven algo distinto de embed(), es decir, si fastembed pone algún prefijo.
"""

import numpy as np
from fastembed import TextEmbedding

from indice import buscar, cargar_corpus, indexar
from medir import cargar_preguntas, medir

INSTRUCCION = (
    "Instruct: Given a web search query, retrieve relevant passages "
    "that answer the query\nQuery:"
)
CANDIDATOS = [
    ("jinaai/jina-embeddings-v2-base-es", "", ""),
    ("google/embeddinggemma-300m", "title: none | text: ", "task: search result | query: "),
    ("Qwen/Qwen3-Embedding-0.6B-Q", "", INSTRUCCION),
]

fichas = {m["model"]: m for m in TextEmbedding.list_supported_models()}
corpus, preguntas = cargar_corpus(), cargar_preguntas()
texto = "¿Hacéis envíos a Canarias?"

columnas = f"{'modelo':<27}{'licencia':<11}{'GB':>5}{'seg':>5}{'primero':>8}{'tres':>5}"
print(columnas + "  prefijo")
for nombre, prefijo_texto, prefijo_pregunta in CANDIDATOS:
    indice = indexar(corpus, nombre, prefijo_texto, prefijo_pregunta)
    primero, tres = medir(lambda p: buscar(indice, p, k=20), preguntas)
    modelo = indice["modelo"]
    vector = next(modelo.embed([texto]))
    otros = [next(modelo.query_embed(texto)), next(modelo.passage_embed([texto]))]
    anade = not all(np.allclose(vector, v) for v in otros)
    ficha = fichas[nombre]
    gb = f"{ficha['size_in_GB']:.2f}".replace(".", ",")
    print(
        f"{nombre.split('/')[1]:<27}{ficha['license']:<11}{gb:>5}{indice['segundos']:>5.0f}"
        f"{primero:>8}{tres:>5}  {'alguno' if anade else 'ninguno'}"
    )
