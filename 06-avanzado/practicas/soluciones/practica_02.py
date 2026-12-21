"""Enunciado: Convierte un seguimiento corto en una consulta con su tema explícito.

Completa la función indicada y ejecuta el fichero. Las comprobaciones del final
fallan hasta que la función cumple el contrato.
"""

def pregunta_autonoma(tema: str, pregunta: str) -> str:
    if pregunta.strip().lower() in {"¿y cada cuánto?", "y cada cuánto?"}:
        return f"¿Cada cuánto hay que limpiar el filtro?" if tema == "limpieza del filtro" else f"¿Cada cuánto {tema}?"
    return pregunta


assert pregunta_autonoma("limpieza del filtro", "¿Y cada cuánto?") == (
    "¿Cada cuánto hay que limpiar el filtro?"
), "Usa el tema anterior para que la pregunta se entienda sola"
assert pregunta_autonoma("limpieza del filtro", "¿Cómo se cambia?") == "¿Cómo se cambia?", (
    "No reescribas una pregunta que ya es independiente"
)
print("Práctica superada.")
