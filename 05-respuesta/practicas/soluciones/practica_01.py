"""Enunciado: Prepara un bloque de contexto que permite rastrear cada afirmación.

Completa la función indicada y ejecuta el fichero. Las comprobaciones del final
fallan hasta que la función cumple el contrato.
"""

def citar(fragmentos: list[dict]) -> str:
    return "\n".join(
        f"[{numero}] {fragmento['fuente']}: {fragmento['texto']}"
        for numero, fragmento in enumerate(fragmentos, start=1)
    )


fragmentos = [
    {"fuente": "guia/limpieza.md", "texto": "Desconecta antes de limpiar."},
    {"fuente": "manual/filtro.pdf", "texto": "Deja secar el filtro."},
]
assert citar(fragmentos) == (
    "[1] guia/limpieza.md: Desconecta antes de limpiar.\n"
    "[2] manual/filtro.pdf: Deja secar el filtro."
), "Cada afirmacion debe mantener el identificador de su fuente"
print("Práctica superada.")
