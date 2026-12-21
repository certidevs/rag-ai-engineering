"""Enunciado: Comprueba la forma de un conjunto de evaluación antes de medir un buscador.

Completa la función indicada y ejecuta el fichero. Las comprobaciones del final
fallan hasta que la función cumple el contrato.
"""

def validar_casos(casos: list[dict]) -> list[str]:
    # TODO: señala ids repetidos, preguntas vacías y casos contestables sin referencia.
    return []


casos = [
    {"id": "p1", "pregunta": "¿Cómo se almacena?", "documentos": ["guia.md"]},
    {"id": "p1", "pregunta": "", "documentos": []},
    {"id": "p3", "pregunta": "¿Cómo se recicla?", "documentos": []},
]
problemas = validar_casos(casos)
assert len(problemas) == 3, "Detecta los tres defectos del conjunto de pruebas"
assert any("id repetido" in problema for problema in problemas)
assert any("pregunta vacía" in problema for problema in problemas)
assert any("sin documentos" in problema for problema in problemas)
print("Práctica superada.")
