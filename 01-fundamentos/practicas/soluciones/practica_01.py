"""Enunciado: Distingue si la incidencia nace al preparar documentos, recuperar fragmentos o generar la respuesta.

Completa la función indicada y ejecuta el fichero. Las comprobaciones del final
fallan hasta que la función cumple el contrato.
"""

def diagnosticar(incidencia: str) -> str:
    if "no se incorporó" in incidencia:
        return "ingesta"
    if "no aparece" in incidencia:
        return "recuperación"
    if "lo omite" in incidencia:
        return "generación"
    raise ValueError("La incidencia no describe un fallo conocido")


casos = [
    ("El aviso de baterías no se incorporó al índice.", "ingesta"),
    ("La ficha está indexada, pero no aparece entre los resultados.", "recuperación"),
    ("El fragmento correcto llega al contexto, pero la respuesta lo omite.", "generación"),
]
for incidencia, esperado in casos:
    assert diagnosticar(incidencia) == esperado, f"Clasifica está incidencia: {incidencia}"
print("Práctica superada.")
