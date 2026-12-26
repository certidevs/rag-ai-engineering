"""Búsqueda por palabras (BM25) sobre fragmentos, en el propio ordenador.

- IndiceBm25(fragmentos): cada fragmento es un diccionario con "fuente" y "texto".
- buscar(pregunta, k): devuelve los k fragmentos con más puntuación para la pregunta.
"""

import math
import re
from collections import Counter

from fastembed.sparse.bm25 import Bm25


class IndiceBm25:
    def __init__(self, fragmentos: list[dict]):
        self.fragmentos = fragmentos
        media = sum(len(re.findall(r"\w+", f["texto"])) for f in fragmentos)
        media /= len(fragmentos)
        self.modelo = Bm25("Qdrant/bm25", language="spanish", avg_len=media)
        vectores = list(self.modelo.embed([f["texto"] for f in fragmentos]))
        self.pesos = [dict(zip(v.indices.tolist(), v.values.tolist())) for v in vectores]
        n = len(self.pesos)
        df = Counter(t for peso in self.pesos for t in peso)
        self.idf = {t: math.log((n - d + 0.5) / (d + 0.5) + 1) for t, d in df.items()}

    def buscar(self, pregunta: str, k: int = 5) -> list[tuple[dict, float]]:
        palabras = set(next(self.modelo.query_embed(pregunta)).indices.tolist())
        puntos = [
            sum(self.idf.get(t, 0) * peso[t] for t in palabras if t in peso)
            for peso in self.pesos
        ]
        orden = sorted(range(len(puntos)), key=lambda i: puntos[i], reverse=True)[:k]
        return [(self.fragmentos[i], puntos[i]) for i in orden]
