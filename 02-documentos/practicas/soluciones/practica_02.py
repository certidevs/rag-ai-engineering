"""Enunciado: Combina metadatos de tipo y fecha para elegir documentos que puedan responder.

Completa la función indicada y ejecuta el fichero. Las comprobaciones del final
fallan hasta que la función cumple el contrato.
"""

from datetime import date


def filtrar_vigentes(fragmentos: list[dict], hoy: date, tipo: str) -> list[dict]:
    return [
        fragmento
        for fragmento in fragmentos
        if fragmento["tipo"] == tipo and date.fromisoformat(fragmento["desde"]) <= hoy
    ]


fragmentos = [
    {"id": "a", "tipo": "manual", "desde": "2025-02-01"},
    {"id": "b", "tipo": "manual", "desde": "2025-05-01"},
    {"id": "c", "tipo": "aviso", "desde": "2025-01-01"},
]
assert [f["id"] for f in filtrar_vigentes(fragmentos, date(2025, 3, 1), "manual")] == ["a"], (
    "Filtra por tipo y no incluyas documentos futuros"
)
print("Práctica superada.")
