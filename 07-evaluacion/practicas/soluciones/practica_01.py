"""Enunciado: Mide posiciones de documentos de referencia con una lista pequeña y controlada.

Completa la función indicada y ejecuta el fichero. Las comprobaciones del final
fallan hasta que la función cumple el contrato.
"""

def metricas(ranking: list[str], relevantes: set[str], k: int) -> tuple[float, float]:
    posiciones = [posicion for posicion, doc in enumerate(ranking, start=1) if doc in relevantes]
    reciprocal_rank = 1 / posiciones[0] if posiciones else 0.0
    recall = len(set(ranking[:k]) & relevantes) / len(relevantes) if relevantes else 0.0
    return reciprocal_rank, recall


mrr, recall = metricas(["ruido", "guia-b", "guia-a"], {"guia-a", "guia-b"}, 2)
assert round(mrr, 2) == 0.5, "El primer documento relevante ocupa la posición dos"
assert round(recall, 2) == 0.5, "Solo uno de los dos relevantes aparece en los dos primeros"
print("Práctica superada.")
