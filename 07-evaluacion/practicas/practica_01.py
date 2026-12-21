"""Enunciado: Mide posiciones de documentos de referencia con una lista pequeña y controlada.

Completa la función indicada y ejecuta el fichero. Las comprobaciones del final
fallan hasta que la función cumple el contrato.
"""

def metricas(ranking: list[str], relevantes: set[str], k: int) -> tuple[float, float]:
    # TODO: devuelve reciprocal rank del primer relevante y recall en los k primeros.
    return 0.0, 0.0


mrr, recall = metricas(["ruido", "guia-b", "guia-a"], {"guia-a", "guia-b"}, 2)
assert round(mrr, 2) == 0.5, "El primer documento relevante ocupa la posición dos"
assert round(recall, 2) == 0.5, "Solo uno de los dos relevantes aparece en los dos primeros"
print("Práctica superada.")
