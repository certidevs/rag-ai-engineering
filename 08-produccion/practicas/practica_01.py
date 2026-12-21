"""Enunciado: Aplica el filtro de organización a resultados ficticios antes de generar una respuesta.

Completa la función indicada y ejecuta el fichero. Las comprobaciones del final
fallan hasta que la función cumple el contrato.
"""

def filtrar_tenant(documentos: list[dict], tenant: str) -> list[dict]:
    # TODO: conserva solo documentos que pertenecen al tenant autenticado.
    return []


documentos = [
    {"id": "a", "tenant": "norte", "texto": "Plano de montaje"},
    {"id": "b", "tenant": "sur", "texto": "Parte de mantenimiento"},
]
assert [d["id"] for d in filtrar_tenant(documentos, "norte")] == ["a"], (
    "No mezcles documentos de organizaciones distintas"
)
print("Práctica superada.")
