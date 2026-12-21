"""Enunciado: Aplica una segunda ordenación a candidatos con puntuaciones ya calculadas.

Completa la función indicada y ejecuta el fichero. Las comprobaciones del final
fallan hasta que la función cumple el contrato.
"""

def reordenar(candidatos: list[dict]) -> list[dict]:
    # TODO: usa 70 % de similitud y 30 % de coincidencia de palabras.
    return []


candidatos = [
    {"id": "a", "semantica": 0.9, "palabras": 0.1},
    {"id": "b", "semantica": 0.7, "palabras": 0.9},
]
assert [c["id"] for c in reordenar(candidatos)] == ["b", "a"], (
    "La puntuación combinada debe colocar primero el candidato b"
)
print("Práctica superada.")
