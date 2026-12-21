"""Enunciado: Filtra modelos ficticios según idioma y tamaño sin descargar ninguno.

Completa la función indicada y ejecuta el fichero. Las comprobaciones del final
fallan hasta que la función cumple el contrato.
"""

def elegir_modelos(modelos: list[dict], idioma: str, limite: int) -> list[str]:
    return [
        modelo["nombre"]
        for modelo in modelos
        if idioma in modelo["idiomas"] and modelo["dimensiones"] <= limite
    ]


modelos = [
    {"nombre": "vector-a", "idiomas": {"es", "en"}, "dimensiones": 384},
    {"nombre": "vector-b", "idiomas": {"en"}, "dimensiones": 256},
    {"nombre": "vector-c", "idiomas": {"es"}, "dimensiones": 768},
]
assert elegir_modelos(modelos, "es", 500) == ["vector-a"], (
    "El modelo debe admitir el idioma y caber en el límite"
)
print("Práctica superada.")
