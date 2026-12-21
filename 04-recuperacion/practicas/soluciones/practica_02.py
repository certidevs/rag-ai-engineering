"""Enunciado: Aplica una segunda ordenación a candidatos con puntuaciones ya calculadas.

Completa la función indicada y ejecuta el fichero. Las comprobaciones del final
fallan hasta que la función cumple el contrato.
"""

def reordenar(candidatos: list[dict]) -> list[dict]:
    return sorted(
        candidatos,
        key=lambda candidato: 0.7 * candidato["semantica"] + 0.3 * candidato["palabras"],
        reverse=True,
    )


candidatos = [
    {"id": "a", "semantica": 0.9, "palabras": 0.1},
    {"id": "b", "semantica": 0.7, "palabras": 0.9},
]
assert [c["id"] for c in reordenar(candidatos)] == ["b", "a"], (
    "La puntuación combinada debe colocar primero el candidato b"
)
print("Práctica superada.")
