"""Enunciado: Compara vectores cortos a mano y controla también la norma cero.

Completa la función indicada y ejecuta el fichero. Las comprobaciones del final
fallan hasta que la función cumple el contrato.
"""

import math


def similitud_coseno(a: list[float], b: list[float]) -> float:
    norma_a = math.sqrt(sum(valor * valor for valor in a))
    norma_b = math.sqrt(sum(valor * valor for valor in b))
    if not norma_a or not norma_b:
        return 0.0
    producto = sum(x * y for x, y in zip(a, b, strict=True))
    return producto / (norma_a * norma_b)


assert math.isclose(similitud_coseno([3, 0], [1, 0]), 1.0), (
    "Vectores con la misma direccion tienen similitud uno"
)
assert math.isclose(similitud_coseno([1, 0], [0, 1]), 0.0), (
    "Vectores perpendiculares tienen similitud cero"
)
print("Práctica superada.")
